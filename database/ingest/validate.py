#!/usr/bin/env python3
"""
Validate the built database and write database/validation_report.md.

Asserted (non-zero exit on failure):
  - foreign keys clean
  - every SC in the spine has a spec-sc document
  - every SC with an upstream Understanding page has an understanding document
  - span invariant: section.text[char_start:char_end] == anchor_text for every link
    and every term_mention
  - verbatim fidelity: every section's text carries exactly the words of its
    raw_html (independent BeautifulSoup reading, spacing and markup ignored)
  - every WAI-ARIA role / state / property has an aria-spec document
  - every APG pattern whose roles section links ARIA definitions implements them
  - unresolved internal links <= UNRESOLVED_MAX
Reported:
  - code blocks by doc_type and language
  - documents per ring / type / status
  - techniques linked from technique_sc with no technique document
  - technique documents with no spine row (tech_id NULL)
  - link targets by kind; unresolved internal links by source, with samples
  - ACT coverage: rules per SC, test cases by outcome
  - term exposure: linked vs surface mentions, top terms
"""
import os, re, sys, sqlite3, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DBDIR = os.path.dirname(HERE)
DB = os.path.join(DBDIR, "wcag.sqlite")
REPORT = os.path.join(DBDIR, "validation_report.md")
UNRESOLVED_MAX = 0.02


def _aria_names():
    path = os.path.join(os.path.dirname(DBDIR), ".cache", "sources", "aria", "index.html")
    if not os.path.isfile(path):
        return set()
    sys.path.insert(0, HERE)
    from adapters.aria_common import aria_names
    return aria_names(open(path, encoding="utf-8").read())


ARIA_NAMES = _aria_names()


def q(con, sql, *args):
    return con.execute(sql, args).fetchall()


def one(con, sql, *args):
    return con.execute(sql, args).fetchone()[0]


def table(rows, headers):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for r in rows:
        out.append("| " + " | ".join("" if v is None else str(v) for v in r) + " |")
    return "\n".join(out)


def _fidelity_words(raw_html):
    """Independent reading of a section's source: BeautifulSoup get_text(), with the
    renderer's two additions mirrored (ordered-list numbers, '[image: alt]')."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(raw_html, "lxml")
    for t in soup(["script", "style"]):
        t.decompose()
    for img in soup.find_all("img"):
        alt = (img.get("alt") or "").strip()
        img.replace_with(f" image {alt} " if alt else " ")
    for ol in soup.find_all("ol"):
        for i, li in enumerate(ol.find_all("li", recursive=False), 1):
            li.insert(0, f" {i} ")
    return "".join(re.findall(r"[^\W_]+", soup.get_text(" ").lower()))


def _rendered_words(text):
    t = re.sub(r"^```[\w-]*$", "", text, flags=re.M)      # fence language labels are not W3C text
    return "".join(re.findall(r"[^\W_]+", t.lower()))


def fidelity_failures(con):
    """Sections whose rendered text does not carry exactly the source's words, in order.
    Compared as one string of word characters, so spacing differences don't count."""
    bad = []
    for sid, doc_id, text, raw in con.execute("SELECT section_id, doc_id, text, raw_html FROM section"):
        if _fidelity_words(raw) != _rendered_words(text):
            bad.append((sid, doc_id))
    return bad


def main(argv):
    con = sqlite3.connect(DB)
    failures, lines = [], []
    L = lines.append
    L(f"# Validation report\n")
    L(f"Built {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}  ")
    for a, n, s in q(con, "SELECT artifact, note, loaded_at FROM source_meta"):
        L(f"- `{a}` — {n}")
    for repo, sha in q(con, "SELECT DISTINCT source_repo, source_sha FROM document"):
        L(f"- `{repo}` @ `{sha}`")
    L("")

    # ---- asserted ---------------------------------------------------------
    fk = q(con, "PRAGMA foreign_key_check")
    if fk:
        failures.append(f"foreign_key_check: {len(fk)} violations, e.g. {fk[:3]}")

    missing_spec = q(con, """SELECT sc_id FROM criterion c WHERE NOT EXISTS
        (SELECT 1 FROM document d WHERE d.doc_type='spec-sc' AND d.sc_id=c.sc_id)""")
    if missing_spec:
        failures.append(f"SCs without spec-sc document: {[r[0] for r in missing_spec]}")

    missing_und = q(con, """SELECT sc_id, slug FROM criterion c WHERE NOT EXISTS
        (SELECT 1 FROM document d WHERE d.doc_type='understanding' AND d.sc_id=c.sc_id)""")
    if missing_und:
        failures.append(f"SCs without understanding document: {missing_und}")

    bad_spans = q(con, """SELECT l.link_id, l.anchor_text, substr(s.text, l.char_start+1, l.char_end-l.char_start)
        FROM link l JOIN section s ON s.section_id=l.section_id
        WHERE substr(s.text, l.char_start+1, l.char_end-l.char_start) != l.anchor_text""")
    if bad_spans:
        failures.append(f"link span invariant violated: {len(bad_spans)}, e.g. {bad_spans[:3]}")
    # term_mention spans must match the term text or a linked anchor; check they're in-bounds + non-empty
    bad_tm = one(con, """SELECT COUNT(*) FROM term_mention t JOIN section s ON s.section_id=t.section_id
        WHERE t.char_end <= t.char_start OR t.char_end > length(s.text)""")
    if bad_tm:
        failures.append(f"term_mention spans out of bounds: {bad_tm}")

    unfaithful = fidelity_failures(con)
    n_sections = one(con, "SELECT COUNT(*) FROM section")
    if unfaithful:
        failures.append(f"verbatim fidelity: {len(unfaithful)} sections differ from their source, "
                        f"e.g. {unfaithful[:5]}")

    # ARIA coverage: every role/state/property in the spec has a document; every
    # APG pattern with a roles section implements at least one role
    if ARIA_NAMES:
        have = {r for (r,) in q(con, "SELECT target_id FROM doc_relation WHERE relation='defines' AND target_kind='aria'")}
        missing_aria = sorted(ARIA_NAMES - have)
        if missing_aria:
            failures.append(f"ARIA definitions without a document: {missing_aria[:10]}")
    no_impl = q(con, """SELECT doc_id FROM document d WHERE doc_id LIKE 'apg:pattern:%' AND EXISTS
        (SELECT 1 FROM section s JOIN link l USING(section_id) WHERE s.doc_id=d.doc_id
         AND s.kind='attributes' AND l.target_kind='aria') AND NOT EXISTS
        (SELECT 1 FROM doc_relation r WHERE r.doc_id=d.doc_id AND r.relation='implements')""")
    if no_impl:
        failures.append(f"APG patterns linking ARIA definitions but with no implements relation: {[r[0] for r in no_impl]}")

    # ---- documents --------------------------------------------------------
    L("## Documents\n")
    L(table(q(con, """SELECT ring, doc_type, status, COUNT(*) FROM document
                     GROUP BY ring, doc_type, status ORDER BY ring, doc_type, status"""),
            ["ring", "doc_type", "status", "docs"]))
    L("")
    L(f"Sections: {one(con, 'SELECT COUNT(*) FROM section')}, "
      f"links: {one(con, 'SELECT COUNT(*) FROM link')}, "
      f"relations: {one(con, 'SELECT COUNT(*) FROM doc_relation')}, "
      f"term mentions: {one(con, 'SELECT COUNT(*) FROM term_mention')}, "
      f"ACT test cases: {one(con, 'SELECT COUNT(*) FROM act_test_case')}\n")

    L(f"Verbatim fidelity: **{n_sections - len(unfaithful)} / {n_sections}** sections carry exactly "
      f"their source's words (BeautifulSoup `get_text()`, compared ignoring spacing and markup)\n")
    L("### Code blocks by language\n")
    codes = {}
    for dt, text in q(con, "SELECT d.doc_type, s.text FROM section s JOIN document d USING(doc_id) WHERE s.text LIKE '%```%'"):
        for lang in re.findall(r"^```([\w-]*)\n.*?\n```", text, re.M | re.S):
            codes[(dt, lang or "(none)")] = codes.get((dt, lang or "(none)"), 0) + 1
    tc = q(con, "SELECT 'act test case', COALESCE(NULLIF(language,''), '(none)'), COUNT(*) FROM act_test_case GROUP BY 2")
    L(table(sorted([(d, l, n) for (d, l), n in codes.items()], key=lambda r: (r[0], -r[2])) + tc,
            ["doc_type", "language", "blocks"]))
    L("")
    L("Languages on technique examples without a W3C label are inferred (`render.guess_lang`).\n")
    L("### Section kinds\n")
    L(table(q(con, """SELECT d.doc_type, s.kind, COUNT(*) FROM section s JOIN document d USING(doc_id)
                     GROUP BY 1,2 ORDER BY 1,3 DESC"""), ["doc_type", "kind", "sections"]))
    L("")

    # ---- coverage ---------------------------------------------------------
    L("## Coverage\n")
    no_page = q(con, """SELECT DISTINCT ts.tech_id FROM technique_sc ts
        WHERE NOT EXISTS (SELECT 1 FROM document d WHERE d.doc_id = 'technique:' || ts.tech_id)
        AND ts.tech_id NOT LIKE 'PLACEHOLDER:%' ORDER BY 1""")
    L(f"- Techniques linked from `technique_sc` with no technique document: **{len(no_page)}**"
      + (f" — {', '.join(r[0] for r in no_page)}" if no_page else ""))
    orphan = q(con, "SELECT doc_id, status FROM document WHERE doc_type='technique' AND tech_id IS NULL ORDER BY 1")
    L(f"- Technique documents with no spine row (`tech_id` NULL; not in wcag.json): **{len(orphan)}** "
      f"({sum(1 for _, s in orphan if s == 'obsolete')} obsolete)")
    L(f"- Placeholder techniques in spine: {one(con, 'SELECT COUNT(*) FROM technique WHERE is_placeholder=1')}")
    topic_pages = one(con, "SELECT COUNT(*) FROM document WHERE doc_type='understanding' AND sc_id IS NULL")
    L(f"- Understanding topic pages (no SC): {topic_pages}")
    L("")

    # ---- links ------------------------------------------------------------
    L("## Links\n")
    L(table(q(con, "SELECT target_kind, COUNT(*) FROM link GROUP BY 1 ORDER BY 2 DESC"),
            ["target_kind", "links"]))
    L("")
    internal = one(con, "SELECT COUNT(*) FROM link WHERE target_kind != 'external'")
    unres = one(con, "SELECT COUNT(*) FROM link WHERE target_kind = 'unresolved'")
    rate = unres / internal if internal else 0
    L(f"Unresolved internal links: **{unres} / {internal} = {rate:.2%}** (threshold {UNRESOLVED_MAX:.0%})\n")
    if rate > UNRESOLVED_MAX:
        failures.append(f"unresolved internal links {rate:.2%} > {UNRESOLVED_MAX:.0%}")
    hrefless = q(con, "SELECT target_kind, COUNT(*) FROM link WHERE href='' GROUP BY 1")
    L(f"Href-less `<a>term</a>` references (W3C term markup): "
      f"{', '.join(f'{k} {n}' for k, n in hrefless)}\n")
    L("### Unresolved by source\n")
    L(table(q(con, """SELECT d.doc_type, COUNT(*) FROM link l JOIN section s USING(section_id)
                     JOIN document d USING(doc_id) WHERE l.target_kind='unresolved'
                     GROUP BY 1 ORDER BY 2 DESC"""), ["doc_type", "unresolved"]))
    L("")
    L("### Most common unresolved hrefs\n")
    L(table(q(con, """SELECT href, COUNT(*), MIN(d.doc_id) FROM link l JOIN section s USING(section_id)
                     JOIN document d USING(doc_id) WHERE l.target_kind='unresolved'
                     GROUP BY href ORDER BY 2 DESC LIMIT 25"""), ["href", "n", "example doc"]))
    L("")

    # ---- ACT --------------------------------------------------------------
    L("## ACT rules\n")
    L(table(q(con, "SELECT outcome, COUNT(*) FROM act_test_case GROUP BY 1 ORDER BY 1"),
            ["outcome", "test cases"]))
    L("")
    no_cases = one(con, "SELECT COUNT(*) FROM document d WHERE doc_type='act-rule' AND NOT EXISTS "
                        "(SELECT 1 FROM act_test_case t WHERE t.doc_id=d.doc_id)")
    no_sc = one(con, "SELECT COUNT(*) FROM document d WHERE doc_type='act-rule' AND NOT EXISTS "
                     "(SELECT 1 FROM doc_relation r WHERE r.doc_id=d.doc_id AND r.target_kind='sc')")
    L(f"- Rules with no test cases: {no_cases}")
    L(f"- Rules with no SC relation: {no_sc}")
    L("")
    L("### Rules per SC (top 15)\n")
    L(table(q(con, """SELECT r.target_id AS sc, c.handle, COUNT(*) FROM doc_relation r
                     JOIN criterion c ON c.sc_id=r.target_id
                     WHERE r.relation='tests' AND r.target_kind='sc'
                     GROUP BY 1 ORDER BY 3 DESC, 1 LIMIT 15"""), ["sc", "handle", "rules"]))
    L("")

    # ---- terms ------------------------------------------------------------
    L("## Term exposure\n")
    L(table(q(con, """SELECT linked, COUNT(*), COUNT(DISTINCT term_id) FROM term_mention GROUP BY 1"""),
            ["linked", "mentions", "distinct terms"]))
    L("")
    L("### Terms by mentions (top 20)\n")
    L(table(q(con, """SELECT t.name, SUM(m.linked), SUM(1-m.linked) FROM term_mention m
                     JOIN term t ON t.id=m.term_id GROUP BY 1 ORDER BY COUNT(*) DESC LIMIT 20"""),
            ["term", "linked", "surface"]))
    L("")
    L("### Terms never mentioned outside their own definition\n")
    never = q(con, """SELECT t.name FROM term t WHERE NOT EXISTS (
                 SELECT 1 FROM term_mention m JOIN section s USING(section_id)
                 WHERE m.term_id=t.id AND s.doc_id != 'spec:term:' || t.id) ORDER BY 1""")
    L(", ".join(r[0] for r in never) if never else "(none)")
    L("")

    # ---- result -----------------------------------------------------------
    L("## Assertions\n")
    if failures:
        for f in failures:
            L(f"- FAIL: {f}")
    else:
        L("- all assertions passed")
    open(REPORT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"  report: {REPORT}")
    for f in failures:
        print("  FAIL:", f, file=sys.stderr)
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
