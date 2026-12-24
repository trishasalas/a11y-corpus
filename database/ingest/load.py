#!/usr/bin/env python3
"""
Full rebuild of database/wcag.sqlite:

    build_db.build()           spine from source/wcag2.2.json (+ ARRM csv)
    adapters -> render -> resolve -> document/section/link/doc_relation/act_test_case
    derive term_mention        from links (linked=1) + surface matches (linked=0)
    validate                   -> database/validation_report.md

Usage:
    python load.py              # rebuild everything
    python load.py --no-fetch   # don't check source SHAs first

The database is never edited by hand.
"""
import os, re, sys, sqlite3, time, importlib
from dataclasses import dataclass, field

HERE = os.path.dirname(os.path.abspath(__file__))
DBDIR = os.path.dirname(HERE)
ROOT = os.path.dirname(DBDIR)
sys.path.insert(0, DBDIR)
sys.path.insert(0, HERE)

import build_db                      # noqa: E402
import fetch as fetchmod             # noqa: E402
from render import render            # noqa: E402
from resolve import Resolver         # noqa: E402

DOC_LICENSE = "W3C Document License"
CODE_LICENSE = "W3C Document License (prose); W3C Software License (code)"
LICENSE = {"apg-example": CODE_LICENSE}    # by doc_type; everything else is DOC_LICENSE

ADAPTERS = ["wcag_spec", "wcag_understanding", "wcag_technique", "act",
            "aria_spec", "apg", "html_aria"]


@dataclass
class Context:
    sources: dict                     # name -> {repo, sha, ...}
    wcag_json: str
    slug_to_sc: dict
    known_scs: set
    known_techs: set
    known_terms: set
    obsolete_scs: set = field(default_factory=set)
    tech_doc_ids: set = field(default_factory=set)   # every techniques/<tech>/<ID>.html upstream
    term_aliases: dict = field(default_factory=dict) # lowercased name/synonym -> term id
    aria_names: set = field(default_factory=set)     # 'role:button', 'attr:aria-pressed' (ARIA spec)
    sc_techniques: dict = field(default_factory=dict) # sc_id -> [(relation_type, tech_id, title, technology)]

    def source_dir(self, name):
        return os.path.join(fetchmod.CACHE, name)

    def sha(self, name):
        return self.sources[name]["sha"]


def make_context(con):
    sources = {s["name"]: s for s in fetchmod.read_sources()}
    slug_to_sc = {slug: sc for sc, slug in con.execute("SELECT sc_id, slug FROM criterion")}
    known_scs = set(slug_to_sc.values())
    known_techs = {t for (t,) in con.execute("SELECT tech_id FROM technique")}
    known_terms = {t for (t,) in con.execute("SELECT id FROM term")}
    all_v = {sc for (sc,) in con.execute("SELECT sc_id FROM criterion_version WHERE version='2.2'")}
    obsolete = known_scs - all_v
    ctx = Context(sources, build_db.WCAG, slug_to_sc, known_scs, known_techs, known_terms, obsolete)
    import glob
    for p in glob.glob(os.path.join(ctx.source_dir("wcag"), "techniques", "*", "*.html")):
        tid = os.path.splitext(os.path.basename(p))[0]
        if re.match(r"^[A-Z]+\d+$", tid):
            ctx.tech_doc_ids.add(tid)
    ctx.term_aliases = load_term_aliases(con, ctx)
    for sc, rel, tid, title, tech in con.execute("""
            SELECT ts.sc_id, ts.relation_type, ts.tech_id, t.title, t.technology
            FROM technique_sc ts JOIN technique t USING(tech_id)
            WHERE t.is_placeholder = 0 ORDER BY ts.id"""):
        lst = ctx.sc_techniques.setdefault(sc, [])
        if not any(r == rel and x == tid for r, x, _, _ in lst):
            lst.append((rel, tid, title, tech))
    aria_index = os.path.join(ctx.source_dir("aria"), "index.html")
    if os.path.isfile(aria_index):
        from adapters.aria_common import aria_names
        ctx.aria_names = aria_names(open(aria_index, encoding="utf-8").read())
    return ctx


def load_term_aliases(con, ctx):
    """guidelines/terms/*/*.html: <dfn id="dfn-x" data-lt="a|b">name</dfn> -> term_alias rows."""
    from bs4 import BeautifulSoup
    import glob
    aliases = {}
    rows = []
    for p in glob.glob(os.path.join(ctx.source_dir("wcag"), "guidelines", "terms", "*", "*.html")):
        soup = BeautifulSoup(open(p, encoding="utf-8").read(), "lxml")
        for dfn in soup.find_all("dfn"):
            tid = dfn.get("id")
            if not tid or tid not in ctx.known_terms:
                continue
            name = re.sub(r"\s+", " ", dfn.get_text()).strip().lower()
            names = [(name, "name")] + [(a.strip().lower(), "lt")
                                       for a in (dfn.get("data-lt") or "").split("|") if a.strip()]
            for a, kind in names:
                if a and a not in aliases:
                    aliases[a] = tid
                    rows.append((tid, a, kind))
    con.executemany("INSERT OR IGNORE INTO term_alias (term_id, alias, kind) VALUES (?,?,?)", rows)
    return aliases


def load_documents(con, ctx):
    guideline_ids = {g for (g,) in con.execute("SELECT id FROM guideline")}
    resolver = Resolver(ctx.slug_to_sc, ctx.known_terms, ctx.known_techs | ctx.tech_doc_ids,
                        guideline_ids=guideline_ids, term_aliases=ctx.term_aliases,
                        aria_names=ctx.aria_names)
    counts = {}
    for name in ADAPTERS:
        mod = importlib.import_module(f"adapters.{name}")
        n = 0
        for doc in mod.documents(ctx):
            con.execute(
                "INSERT INTO document (doc_id,doc_type,ring,normative,status,title,url,"
                "source_repo,source_path,source_sha,license,sc_id,tech_id) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (doc.doc_id, doc.doc_type, doc.ring, doc.normative, doc.status, doc.title,
                 doc.url, doc.source_repo, doc.source_path,
                 ctx.sha(doc.source_repo.split("/")[1]), LICENSE.get(doc.doc_type, DOC_LICENSE),
                 doc.sc_id, doc.tech_id))
            for ord_, sec in enumerate(doc.sections):
                r = render(sec.raw_html)
                if not r.text.strip():
                    continue
                cur = con.execute(
                    "INSERT INTO section (doc_id,ord,anchor,kind,heading,text,raw_html) "
                    "VALUES (?,?,?,?,?,?,?)",
                    (doc.doc_id, ord_, sec.anchor, sec.kind, sec.heading, r.text, sec.raw_html))
                sid = cur.lastrowid
                for L in r.links:
                    kind, target = resolver.resolve(L.href, doc.doc_type, L.anchor_text)
                    con.execute(
                        "INSERT INTO link (section_id,anchor_text,href,target_kind,target_id,"
                        "gloss,char_start,char_end) VALUES (?,?,?,?,?,?,?,?)",
                        (sid, L.anchor_text, L.href, kind, target, L.gloss, L.char_start, L.char_end))
            for rel in doc.relations:
                con.execute(
                    "INSERT INTO doc_relation (doc_id,target_kind,target_id,relation,detail) "
                    "VALUES (?,?,?,?,?)",
                    (doc.doc_id, rel.target_kind, rel.target_id, rel.relation, rel.detail))
            for tc in doc.test_cases:
                con.execute(
                    "INSERT INTO act_test_case (doc_id,outcome,ord,description,language,code,url) "
                    "VALUES (?,?,?,?,?,?,?)",
                    (doc.doc_id, tc.outcome, tc.ord, tc.description, tc.language, tc.code, tc.url))
            n += 1
        counts[name] = n
        print(f"  {name:20s} {n:5d} documents")
    return counts


# Glossary terms named by an everyday English word. Judgement call, kept short
# and explicit; technical single words (viewport, captions, CAPTCHA) are not here.
GENERIC_TERMS = {
    "dfn-content", "dfn-text", "dfn-role", "dfn-technologies", "dfn-name", "dfn-labels",
    "dfn-targets", "dfn-states", "dfn-audio", "dfn-video", "dfn-section", "dfn-conform",
    "dfn-presentation", "dfn-flashes", "dfn-regions", "dfn-mechanism", "dfn-functionality",
    "dfn-structure", "dfn-processes", "dfn-pause", "dfn-relationships", "dfn-live",
    "dfn-essential", "dfn-blinking", "dfn-perimeter", "dfn-emergency", "dfn-normative",
    "dfn-informative",
}
# ARIA roles that share their name with an HTML element: `button` in backticks
# is as often the element as the role, so these are flagged generic too.
HTML_ELEMENT_ROLES = {"article", "blockquote", "button", "caption", "code", "dialog", "figure",
                      "form", "img", "input", "link", "main", "mark", "menu", "meter", "option",
                      "search", "section", "strong", "table", "time"}
# ARIA role names that are everyday words are matched only where the text marks
# them as code (`button`) or as a role ("button role", "role of button").
ROLE_CONTEXT = r"(?:`{n}`|\b{n}\s+roles?\b|\broles?\s+(?:of\s+)?{n}\b)"


def derive_aria_mentions(con, aria_names):
    """
    term_kind='aria'. linked=1: links resolved to ('aria', role:x | attr:x).
    linked=0: aria-* attribute names anywhere outside fenced code (they are
    unambiguous), and role names only in a code or 'role' context (ROLE_CONTEXT).
    """
    con.execute("""
        INSERT INTO term_mention (term_kind, term_id, section_id, char_start, char_end, linked)
        SELECT 'aria', target_id, section_id, char_start, char_end, 1
        FROM link WHERE target_kind = 'aria' AND target_id NOT LIKE 'aria:%'""")
    linked = {}
    for tid, sid, s, e in con.execute(
            "SELECT term_id, section_id, char_start, char_end FROM term_mention "
            "WHERE linked=1 AND term_kind='aria'"):
        linked.setdefault(sid, []).append((s, e))
    attrs = sorted((n[5:] for n in aria_names if n.startswith("attr:")), key=len, reverse=True)
    roles = sorted((n[5:] for n in aria_names if n.startswith("role:")), key=len, reverse=True)
    attr_pat = re.compile(r"(?<![\w-])(" + "|".join(map(re.escape, attrs)) + r")(?![\w-])") if attrs else None
    role_pats = [(r, re.compile(ROLE_CONTEXT.format(n=re.escape(r)), re.I)) for r in roles]
    rows = []
    for sid, text in con.execute("SELECT section_id, text FROM section"):
        masked = re.sub(r"```.*?```", lambda m: " " * len(m.group(0)), text, flags=re.S)
        taken = linked.get(sid, [])
        def free(s, e):
            return not any(ls < e and s < le for ls, le in taken)
        if attr_pat:
            for m in attr_pat.finditer(masked):
                if free(m.start(1), m.end(1)):
                    rows.append(("aria", f"attr:{m.group(1)}", sid, m.start(1), m.end(1), 0))
        for r, pat in role_pats:
            for m in pat.finditer(masked):
                i = masked.lower().find(r, m.start(), m.end())
                s, e = i, i + len(r)
                if free(s, e):
                    rows.append(("aria", f"role:{r}", sid, s, e, 0))
    con.executemany(
        "INSERT INTO term_mention (term_kind, term_id, section_id, char_start, char_end, linked) "
        "VALUES (?,?,?,?,?,?)", rows)
    con.executemany("INSERT INTO term_generic (term_kind, term_id) VALUES (?, ?)",
                    [("glossary", t) for t in sorted(GENERIC_TERMS)] +
                    [("aria", f"role:{r}") for r in sorted(HTML_ELEMENT_ROLES)
                     if f"role:{r}" in aria_names])
    return len(rows)


def derive_term_mentions(con):
    """
    linked=1: every link whose target_kind='term' (expert-authored).
    linked=0: case-insensitive whole-word surface matches of each glossary
              term's name (and simple plural) in every section, excluding
              spans already covered by a link to that term.
    """
    con.execute("DELETE FROM term_mention")
    con.execute("""
        INSERT INTO term_mention (term_kind, term_id, section_id, char_start, char_end, linked)
        SELECT 'glossary', target_id, section_id, char_start, char_end, 1
        FROM link WHERE target_kind = 'term'""")
    # one pattern per term, alternating over W3C's own names and synonyms (term_alias),
    # longest first so "user interface components" wins over "user interface component"
    by_term = {}
    for tid, alias in con.execute("SELECT term_id, alias FROM term_alias"):
        by_term.setdefault(tid, set()).add(alias)
    for tid, name in con.execute("SELECT id, name FROM term"):
        if name:
            by_term.setdefault(tid, set()).add(name.strip().lower())
    patterns = []
    for tid, names in by_term.items():
        alts = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
        patterns.append((tid, re.compile(rf"(?<![\w-])({alts})(?![\w-])", re.I)))
    linked = {}
    for tid, sid, s, e in con.execute(
            "SELECT term_id, section_id, char_start, char_end FROM term_mention WHERE linked=1"):
        linked.setdefault((tid, sid), []).append((s, e))
    rows = []
    for sid, text in con.execute("SELECT section_id, text FROM section"):
        # don't match inside fenced code
        masked = re.sub(r"```.*?```", lambda m: " " * len(m.group(0)), text, flags=re.S)
        for tid, pat in patterns:
            taken = linked.get((tid, sid), [])
            for m in pat.finditer(masked):
                s, e = m.start(1), m.end(1)
                if any(ls <= s < le or ls < e <= le for ls, le in taken):
                    continue
                rows.append(("glossary", tid, sid, s, e, 0))
    con.executemany(
        "INSERT INTO term_mention (term_kind, term_id, section_id, char_start, char_end, linked) "
        "VALUES (?,?,?,?,?,?)", rows)
    return len(rows)


def main(argv):
    t0 = time.time()
    if "--no-fetch" not in argv:
        print("sources:")
        ok = all(fetchmod.fetch(s) for s in fetchmod.read_sources())
        if not ok:
            sys.exit("source fetch failed")
    print("spine:")
    con = build_db.build(keep_connection=True)
    con.execute("PRAGMA foreign_keys = ON")
    ctx = make_context(con)
    print("documents:")
    with con:
        load_documents(con, ctx)
        n = derive_term_mentions(con)
        print(f"  term_mention         {n:5d} glossary surface matches derived")
        n = derive_aria_mentions(con, ctx.aria_names)
        print(f"  term_mention         {n:5d} ARIA surface matches derived")
    con.commit()
    con.close()
    print("validate:")
    import validate
    validate.main([])
    print(f"done in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1:])
