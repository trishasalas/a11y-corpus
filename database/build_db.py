#!/usr/bin/env python3
"""
Build the WCAG spine of wcag.sqlite from source/wcag2.2.json (+ the ARRM CSV
when present).

Source files are the truth; this DB is a regenerable build artifact.
Re-run any time: it drops and rebuilds from scratch. The curated-corpus layer
(document / section / link / ...) is loaded on top by database/ingest/load.py,
which calls build() first.
"""
import json, csv, sqlite3, os, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC  = os.environ.get("A11Y_SRC", os.path.join(ROOT, "source"))   # where the json/csv live
WCAG = os.path.join(SRC, "wcag2.2.json")
ARRM = os.path.join(SRC, "arrm-wcag-sc.csv")
DB   = os.path.join(HERE, "wcag.sqlite")
SCHEMA = os.path.join(HERE, "schema.sql")

VERSION_ORDER = ["2.0", "2.1", "2.2"]

def min_version(versions):
    return min(versions, key=VERSION_ORDER.index)

def build(db_path=None, keep_connection=False):
    db_path = db_path or DB
    if os.path.exists(db_path):
        os.remove(db_path)
    con = sqlite3.connect(db_path)
    con.execute("PRAGMA foreign_keys = ON;")
    with open(SCHEMA) as f:
        con.executescript(f.read())

    data = json.load(open(WCAG))
    now = datetime.now(timezone.utc).isoformat()

    # ---- principle / guideline / criterion + situations/notes/versions ----
    n_sit = n_note = 0
    tech_seen = {}            # tech_id -> (technology, title)
    tech_sc_rows = []         # (tech_id, sc_id, relation_type, group_id, suffix)
    group_rows = []           # placeholder; we insert groups as we go and capture ids

    for p in data["principles"]:
        con.execute(
            "INSERT INTO principle (id,num,title,handle,content) VALUES (?,?,?,?,?)",
            (p["id"], p["num"], p.get("title"), p.get("handle"), p.get("content")),
        )
        for g in p["guidelines"]:
            con.execute(
                "INSERT INTO guideline (id,num,principle_id,title,handle,content) "
                "VALUES (?,?,?,?,?,?)",
                (g["id"], g["num"], p["id"], g.get("title"), g.get("handle"), g.get("content")),
            )
            for sc in g["successcriteria"]:
                versions = sc.get("versions", [])
                # situations come from details ulist items
                situations = []
                notes = []
                for block in sc.get("details", []):
                    btype = block.get("type")
                    if btype == "ulist":
                        for item in block.get("items", []):
                            situations.append((item.get("handle"), item.get("text")))
                    elif btype in ("note", "p"):
                        # note/p blocks carry text directly or in items
                        txt = block.get("text")
                        if txt:
                            notes.append((btype, txt))
                        for item in block.get("items", []):
                            if item.get("text"):
                                notes.append((btype, item["text"]))

                is_conditional = 1 if situations else 0
                con.execute(
                    "INSERT INTO criterion "
                    "(sc_id,guideline_id,slug,handle,title,content,level,introduced_in,is_conditional) "
                    "VALUES (?,?,?,?,?,?,?,?,?)",
                    (sc["num"], g["id"], sc.get("id"), sc.get("handle"), sc.get("title"),
                     sc.get("content"), sc.get("level"),
                     min_version(versions) if versions else None, is_conditional),
                )
                for v in versions:
                    con.execute(
                        "INSERT INTO criterion_version (sc_id,version) VALUES (?,?)",
                        (sc["num"], v),
                    )
                for i, (handle, text) in enumerate(situations):
                    con.execute(
                        "INSERT INTO situation (sc_id,ord,handle,text) VALUES (?,?,?,?)",
                        (sc["num"], i, handle, text),
                    )
                    n_sit += 1
                for i, (kind, text) in enumerate(notes):
                    con.execute(
                        "INSERT INTO criterion_note (sc_id,ord,kind,text) VALUES (?,?,?,?)",
                        (sc["num"], i, kind, text),
                    )
                    n_note += 1

                # ---- techniques ----
                # The WCAG technique tree uses several compositional shapes:
                #   {id,...}                      -> a concrete technique
                #   {title,...} (no id)           -> a named "future/placeholder" technique
                #   {and:[...]}                   -> a combination (use ALL together)
                #   {title, using:[...]}          -> satisfy via one of the sub-techniques
                #   {title, techniques, groups}   -> a "Situation" wrapper (sufficient only)
                # We preserve all of it: id-less placeholders get a synthetic id so they
                # are never silently dropped (never-delete), and combination/using links
                # are recorded via composition rows.
                tq = sc.get("techniques", {})
                placeholder_counter = {"n": 0}

                def register(t):
                    """Ensure a technique row exists; return its tech_id (synthesizing
                    one for id-less placeholder/future techniques)."""
                    tid = t.get("id")
                    if tid is None:
                        placeholder_counter["n"] += 1
                        tid = f"PLACEHOLDER:{sc['num']}:{placeholder_counter['n']}"
                        if tid not in tech_seen:
                            tech_seen[tid] = (t.get("technology") or "placeholder",
                                              t.get("title"), 1)  # is_placeholder=1
                    else:
                        if tid not in tech_seen:
                            tech_seen[tid] = (t.get("technology"), t.get("title"), 0)
                    return tid

                def add_link(tid, rel, gid, suffix, composition=None, comp_group=None):
                    tech_sc_rows.append((tid, sc["num"], rel, gid, suffix,
                                         composition, comp_group))

                # composition group counter (groups an `and`/`using` set together)
                comp_counter = {"n": 0}

                def walk(node, rel, gid, suffix=None):
                    """Recursively process a technique node under relation `rel`,
                    optionally inside technique_group `gid`."""
                    # concrete or placeholder technique
                    if "id" in node or ("title" in node and not any(
                            k in node for k in ("and", "using", "techniques", "groups"))):
                        tid = register(node)
                        add_link(tid, rel, gid, node.get("suffix", suffix))
                        return

                    # AND-combination: all members used together
                    if "and" in node:
                        comp_counter["n"] += 1
                        cg = comp_counter["n"]
                        for member in node["and"]:
                            tid = register(member)
                            add_link(tid, rel, gid, node.get("suffix", suffix),
                                     composition="and", comp_group=cg)
                        # a node can have BOTH `and` and `using`
                        for member in node.get("using", []):
                            walk(member, rel, gid, node.get("suffix", suffix))
                        return

                    # USING: satisfy via one of the sub-techniques
                    if "using" in node:
                        for member in node["using"]:
                            walk(member, rel, gid, node.get("suffix", suffix))
                        return

                    # Situation wrapper (sufficient): {title, techniques, groups}
                    if "techniques" in node or "groups" in node:
                        cur = con.execute(
                            "INSERT INTO technique_group (sc_id,kind,label,parent_id) "
                            "VALUES (?,?,?,?)",
                            (sc["num"], "situation", node.get("title"), None),
                        )
                        sit_gid = cur.lastrowid
                        for t in node.get("techniques", []):
                            walk(t, rel, sit_gid, node.get("suffix", suffix))
                        for grp in node.get("groups", []):
                            cur2 = con.execute(
                                "INSERT INTO technique_group (sc_id,kind,label,parent_id) "
                                "VALUES (?,?,?,?)",
                                (sc["num"], "group", grp.get("title"), sit_gid),
                            )
                            g_gid = cur2.lastrowid
                            for t in grp.get("techniques", []):
                                walk(t, rel, g_gid, grp.get("suffix", suffix))
                        return

                for entry in tq.get("sufficient", []):
                    walk(entry, "sufficient", None)
                for rel in ("advisory", "failure"):
                    for entry in tq.get(rel, []):
                        walk(entry, rel, None)

    # insert techniques (dedup) then the junction
    for tid, (tech, title, is_ph) in tech_seen.items():
        con.execute(
            "INSERT INTO technique (tech_id,technology,title,is_placeholder) VALUES (?,?,?,?)",
            (tid, tech, title, is_ph),
        )
    for tid, scid, rel, gid, suffix, comp, cg in tech_sc_rows:
        con.execute(
            "INSERT INTO technique_sc "
            "(tech_id,sc_id,relation_type,group_id,suffix,composition,comp_group) "
            "VALUES (?,?,?,?,?,?,?)",
            (tid, scid, rel, gid, suffix, comp, cg),
        )

    # ---- terms ----
    for t in data["terms"]:
        con.execute(
            "INSERT INTO term (id,name,definition) VALUES (?,?,?)",
            (t["id"], t.get("name"), t.get("definition")),
        )

    # ---- ARRM ----
    con.execute("INSERT INTO responsibility_code (code,label) VALUES (?,?)", ("P", "Primary"))
    con.execute("INSERT INTO responsibility_code (code,label) VALUES (?,?)", ("S", "Secondary"))
    con.execute("INSERT INTO responsibility_code (code,label) VALUES (?,?)", ("C", "Contributor"))

    role_cols = ["Business", "Content Authoring", "Visual Design",
                 "User Experience (UX) Design", "Front-End Development"]
    role_ids = {}
    for rc in role_cols:
        cur = con.execute("INSERT INTO role (name) VALUES (?)", (rc,))
        role_ids[rc] = cur.lastrowid

    arrm_scs = set()
    valid_scs = {row[0] for row in con.execute("SELECT sc_id FROM criterion")}
    if not os.path.exists(ARRM):
        print(f"warning: {ARRM} not found; sc_role left empty", file=sys.stderr)
    with (open(ARRM, newline="") if os.path.exists(ARRM) else open(os.devnull)) as f:
        for row in csv.DictReader(f):
            scid = row["WCAG SC"].strip()
            arrm_scs.add(scid)
            if scid not in valid_scs:
                continue  # shouldn't happen; ARRM is a subset
            for rc in role_cols:
                cell = (row.get(rc) or "").strip()
                if not cell:
                    continue
                for code in [c.strip() for c in cell.split(",") if c.strip()]:
                    con.execute(
                        "INSERT OR IGNORE INTO sc_role (sc_id,role_id,code) VALUES (?,?,?)",
                        (scid, role_ids[rc], code),
                    )

    # ---- conventions (the meta-facts an LLM needs spelled out) ----
    conventions = [
        ("version-inheritance",
         "WCAG success criteria are additive across minor versions: a criterion that "
         "first appears in 2.0 also applies to 2.1 and 2.2, and one introduced in 2.1 "
         "also applies to 2.2. Applicability here is stored from the literal source "
         "version list, not derived, so exceptions are represented faithfully.",
         "WCAG structural rule"),
        ("sc-removal-4.1.1",
         "Success Criterion 4.1.1 Parsing was removed/deprecated in WCAG 2.2. It applies "
         "to 2.0 and 2.1 only and is considered obsolete in 2.2, because parsing issues no "
         "longer reliably map to accessibility problems in modern user agents. It is the "
         "only SC ever removed.",
         "WCAG 2.2 erratum"),
        ("conformance-cumulative",
         "Conformance levels are cumulative: meeting Level AA requires also meeting all "
         "Level A criteria; Level AAA requires A and AA as well.",
         "WCAG conformance requirement"),
        ("techniques-non-normative",
         "Techniques (sufficient, advisory, and failure) are informative, not normative. "
         "Not using a sufficient or advisory technique is NOT itself a failure; only "
         "violating the success criterion text is. Failure techniques document common ways "
         "the SC is failed but are themselves non-normative.",
         "WCAG structural rule"),
    ]
    missing = sorted(valid_scs - arrm_scs)
    if arrm_scs and missing:
        conventions.append((
            "arrm-gap",
            f"The ARRM role mapping does not assign roles for {len(missing)} criteria "
            f"({', '.join(missing)}). Absence of an ARRM row is a coverage gap, not a "
            "statement that no role is responsible.",
            "derived"))
    for topic, text, source in conventions:
        con.execute("INSERT INTO convention (topic,text,source) VALUES (?,?,?)",
                    (topic, text, source))

    # ---- provenance ----
    for art, note in [
        ("wcag2.2.json", "Official W3C WCAG 2.2 JSON (principles tree + terms)."),
        ("arrm-wcag-sc.csv", f"ARRM role matrix (w3c/wai-arrm _data/arrm/arrm-wcag-sc.csv @ "
                             f"4588dadf9add); covers {len(arrm_scs & valid_scs)} of {len(valid_scs)} SCs."
                            if arrm_scs else "ARRM role matrix; NOT LOADED (file absent)."),
    ]:
        con.execute("INSERT INTO source_meta (artifact,note,loaded_at) VALUES (?,?,?)",
                    (art, note, now))

    con.commit()
    if keep_connection:
        return con
    con.close()
    print("built spine:", db_path)

if __name__ == "__main__":
    build()
