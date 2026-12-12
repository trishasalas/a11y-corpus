#!/usr/bin/env python3
"""
Render training corpora from wcag.sqlite (spec §6, corpus_plain).

    python3 export.py                 # everything current, rings 1-2 -> exports/corpus_plain.jsonl
    python3 export.py --sc 1.1.1      # one SC's cluster -> exports/corpus_1.1.1.jsonl (+ .txt)
    python3 export.py --rings 1 --status current,obsolete

One record per document:
    {"doc_id", "doc_type", "ring", "normative", "status", "sc_id", "tech_id",
     "title", "text", "chars", "words", "source_sha", "split"}
text = title, then each section under its heading, in order, as rendered Markdown.
ACT rules get their test cases appended (outcome, description, fenced code).
split = deterministic 95/5 by hash of doc_id (held-out is for perplexity only).

An SC cluster is: the SC's spec text, the glossary terms it links to, its
Understanding document, every technique in technique_sc for it (sufficient,
advisory, failure), and every ACT rule that tests it.

A .txt twin is written alongside the .jsonl: the same documents separated by
blank lines, for reading (and for tutorials that want one text file).
"""
import os, sys, json, sqlite3, hashlib, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "wcag.sqlite")
OUT = os.path.join(os.path.dirname(HERE), "exports")


def doc_text(con, doc_id, title):
    parts = [f"# {title}"] if title else []
    for heading, kind, text in con.execute(
            "SELECT heading, kind, text FROM section WHERE doc_id=? ORDER BY ord", (doc_id,)):
        if heading and not text.lstrip().startswith("#"):
            parts.append(f"## {heading}")
        parts.append(text)
    cases = con.execute(
        "SELECT outcome, ord, description, language, code FROM act_test_case WHERE doc_id=? "
        "ORDER BY CASE outcome WHEN 'passed' THEN 0 WHEN 'failed' THEN 1 ELSE 2 END, ord",
        (doc_id,)).fetchall()
    if cases:
        parts.append("## Test Cases")
        for outcome, ord_, desc, lang, code in cases:
            parts.append(f"### {outcome.capitalize()} Example {ord_}")
            if desc:
                parts.append(desc)
            if code:
                parts.append(f"```{lang or ''}\n{code}\n```")
    return "\n\n".join(p for p in parts if p and p.strip())


def cluster_doc_ids(con, sc_id):
    ids = [f"spec:sc:{sc_id}"]
    ids += [f"spec:term:{t}" for (t,) in con.execute("""
        SELECT DISTINCT l.target_id FROM link l JOIN section s USING(section_id)
        WHERE s.doc_id=? AND l.target_kind='term' ORDER BY 1""", (f"spec:sc:{sc_id}",))]
    ids += [d for (d,) in con.execute(
        "SELECT doc_id FROM document WHERE doc_type='understanding' AND sc_id=?", (sc_id,))]
    ids += [d for (d,) in con.execute("""
        SELECT DISTINCT d.doc_id FROM technique_sc ts JOIN document d ON d.doc_id='technique:'||ts.tech_id
        WHERE ts.sc_id=? ORDER BY CASE ts.relation_type WHEN 'sufficient' THEN 0 WHEN 'advisory' THEN 1 ELSE 2 END,
        ts.tech_id""", (sc_id,))]
    ids += [d for (d,) in con.execute("""
        SELECT DISTINCT r.doc_id FROM doc_relation r JOIN document d USING(doc_id)
        WHERE r.target_kind='sc' AND r.target_id=? AND d.doc_type='act-rule' ORDER BY 1""", (sc_id,))]
    seen, out = set(), []
    for d in ids:
        if d not in seen:
            seen.add(d); out.append(d)
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sc", help="export one SC's cluster, e.g. 1.1.1")
    ap.add_argument("--rings", default="1,2")
    ap.add_argument("--status", default="current")
    ap.add_argument("--out", help="output basename (default derived)")
    a = ap.parse_args(argv)
    con = sqlite3.connect(DB)
    rings = [int(r) for r in a.rings.split(",")]
    statuses = a.status.split(",")

    if a.sc:
        ids = cluster_doc_ids(con, a.sc)
        name = a.out or f"corpus_{a.sc}"
    else:
        ids = [d for (d,) in con.execute(
            f"SELECT doc_id FROM document WHERE ring IN ({','.join('?'*len(rings))}) "
            f"AND status IN ({','.join('?'*len(statuses))}) ORDER BY ring, doc_type, doc_id",
            rings + statuses)]
        name = a.out or "corpus_plain"

    os.makedirs(OUT, exist_ok=True)
    jsonl, txt = os.path.join(OUT, name + ".jsonl"), os.path.join(OUT, name + ".txt")
    n, chars, words = 0, 0, 0
    with open(jsonl, "w", encoding="utf-8") as fj, open(txt, "w", encoding="utf-8") as ft:
        for doc_id in ids:
            row = con.execute("""SELECT doc_type, ring, normative, status, sc_id, tech_id, title, source_sha
                                 FROM document WHERE doc_id=?""", (doc_id,)).fetchone()
            if row is None:
                continue
            doc_type, ring, normative, status, sc_id, tech_id, title, sha = row
            if not a.sc and (ring not in rings or status not in statuses):
                continue
            text = doc_text(con, doc_id, title)
            if not text.strip():
                continue
            split = "heldout" if int(hashlib.sha1(doc_id.encode()).hexdigest(), 16) % 100 < 5 else "train"
            rec = {"doc_id": doc_id, "doc_type": doc_type, "ring": ring, "normative": normative,
                   "status": status, "sc_id": sc_id, "tech_id": tech_id, "title": title,
                   "text": text, "chars": len(text), "words": len(text.split()),
                   "source_sha": sha, "split": split}
            fj.write(json.dumps(rec, ensure_ascii=False) + "\n")
            ft.write(text + "\n\n\n")
            n += 1; chars += len(text); words += len(text.split())
    print(f"{n} documents, {chars:,} chars, {words:,} words (~{chars // 4:,} tokens)")
    print(f"  {jsonl}\n  {txt}")


if __name__ == "__main__":
    main(sys.argv[1:])
