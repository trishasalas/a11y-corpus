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

ADAPTERS = ["wcag_spec", "wcag_understanding", "wcag_technique", "act"]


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
                        guideline_ids=guideline_ids, term_aliases=ctx.term_aliases)
    counts = {}
    for name in ADAPTERS:
        mod = importlib.import_module(f"adapters.{name}")
        n = 0
        for doc in mod.documents(ctx):
            con.execute(
                "INSERT INTO document (doc_id,doc_type,ring,normative,status,title,url,"
                "source_repo,source_path,source_sha,sc_id,tech_id) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                (doc.doc_id, doc.doc_type, doc.ring, doc.normative, doc.status, doc.title,
                 doc.url, doc.source_repo, doc.source_path,
                 ctx.sha(doc.source_repo.split("/")[1]), doc.sc_id, doc.tech_id))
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
        print(f"  term_mention         {n:5d} surface matches derived")
    con.commit()
    con.close()
    print("validate:")
    import validate
    validate.main([])
    print(f"done in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1:])
