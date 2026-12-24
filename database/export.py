#!/usr/bin/env python3
"""
Render training corpora from wcag.sqlite (spec §6).

    python3 export.py                  # plain + packed + term exposure + manifest
    python3 export.py --sc 1.1.1       # one SC's cluster -> exports/corpus_1.1.1.jsonl (+ .txt)
    python3 export.py --rings 1,2 --status current --context-tokens 4096

Default: rings 1-3, status current + proposed (the 50 ACT rules awaiting approval
and their test cases), 2048-token context.

Outputs (exports/ is gitignored; the manifest is committed):

  exports/corpus_plain.jsonl   one record per document, or per section-bounded
                               chunk when a document is longer than the context
                               (paragraph boundaries only when one section is).
  exports/corpus_packed.jsonl  the same chunks, arranged by the relation graph
                               into SC-centred clusters and filled to the
                               context length. Every chunk appears exactly once.
  exports/term_exposure.csv    glossary-term and ARIA-name mentions, linked and
                               surface, by ring and doc_type.
  database/exports_manifest.json  counts, token totals, source SHAs, parameters,
                               file hashes.

Plain and packed hold identical chunks and identical token totals: arrangement
differs, content does not. Token counts use the GPT-NeoX-20B tokenizer that
OLMo 1B uses (database/tokenizer/).

Record fields (plain):
    doc_id, chunk, chunks, doc_type, ring, normative, status, sc_id, tech_id,
    title, url, license, source_sha, split, tokens, text
split = deterministic 95/5 train/held-out by hash of doc_id (perplexity only).
"""
import os, sys, re, csv, json, sqlite3, hashlib, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "wcag.sqlite")
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "exports")
MANIFEST = os.path.join(HERE, "exports_manifest.json")
TOKENIZER = os.path.join(HERE, "tokenizer", "gpt-neox-20b-olmo.json")

_tok = None


def n_tokens(text):
    global _tok
    if _tok is None:
        from tokenizers import Tokenizer
        _tok = Tokenizer.from_file(TOKENIZER)
    return len(_tok.encode(text).ids)


# ---------------------------------------------------------------- text ----
def doc_parts(con, doc_id, title):
    """[(text, kind)] in reading order: title, then each section under its heading."""
    parts = [(f"# {title}", "title")] if title else []
    for heading, kind, text in con.execute(
            "SELECT heading, kind, text FROM section WHERE doc_id=? ORDER BY ord", (doc_id,)):
        block = text
        if heading and not text.lstrip().startswith("#"):
            block = f"## {heading}\n\n{text}"
        parts.append((block, kind))
    cases = con.execute(
        "SELECT outcome, ord, description, language, code FROM act_test_case WHERE doc_id=? "
        "ORDER BY CASE outcome WHEN 'passed' THEN 0 WHEN 'failed' THEN 1 ELSE 2 END, ord",
        (doc_id,)).fetchall()
    if cases:
        parts.append(("## Test Cases", "test-cases"))
        for outcome, ord_, desc, lang, code in cases:
            block = f"### {outcome.capitalize()} Example {ord_}"
            if desc:
                block += f"\n\n{desc}"
            if code:
                block += f"\n\n```{lang or ''}\n{code}\n```"
            parts.append((block, "test-case"))
    return [(p, k) for p, k in parts if p and p.strip()]


def doc_text(con, doc_id, title):
    return "\n\n".join(p for p, _ in doc_parts(con, doc_id, title))


def _split_paragraphs(block, limit):
    """A section longer than the context: split at blank lines (never inside a fence)."""
    paras, cur, fence = [], [], False
    for line in block.split("\n"):
        if line.startswith("```"):
            fence = not fence
        cur.append(line)
        if not fence and line == "":
            paras.append("\n".join(cur).strip("\n")); cur = []
    if cur:
        paras.append("\n".join(cur).strip("\n"))
    pieces = []
    for p in (p for p in paras if p):
        if n_tokens(p) > limit and "```" in p:
            pieces.extend(_split_fence(p, limit))
        else:
            pieces.append(p)
    out, acc = [], []
    for p in pieces:
        if acc and n_tokens("\n\n".join(acc + [p])) > limit:
            out.append("\n\n".join(acc)); acc = []
        acc.append(p)
    if acc:
        out.append("\n\n".join(acc))
    return out


def _split_fence(p, limit):
    """An oversize fenced code block -> line-bounded pieces, each re-fenced with its language.
    Text before or after the fence stays with the first or last piece."""
    m = re.search(r"```(\w*)\n(.*?)\n```", p, re.S)
    if not m:
        return [p]
    lang, body = m.group(1), m.group(2)
    pre, post = p[:m.start()].rstrip("\n"), p[m.end():].lstrip("\n")
    budget = limit - 16 - max(n_tokens(pre) if pre else 0, n_tokens(post) if post else 0)
    out, acc, acc_tok = [], [], 0
    for line in body.split("\n"):
        t = n_tokens(line) + 1
        if acc and acc_tok + t > budget:
            out.append(acc); acc, acc_tok = [], 0
        acc.append(line); acc_tok += t
    if acc:
        out.append(acc)
    blocks = [f"```{lang}\n" + "\n".join(lines) + "\n```" for lines in out]
    if pre:
        blocks[0] = pre + "\n\n" + blocks[0]
    if post:
        blocks[-1] = blocks[-1] + "\n\n" + post
    return blocks


def chunk_doc(parts, limit):
    """Section-bounded chunks of at most `limit` tokens (a single oversize paragraph stays whole)."""
    whole = "\n\n".join(p for p, _ in parts)
    if n_tokens(whole) <= limit:
        return [whole]
    title = parts[0][0] if parts and parts[0][1] == "title" else None
    body = parts[1:] if title else parts
    chunks, acc = [], []
    def flush():
        if acc:
            chunks.append("\n\n".join(acc))
            acc.clear()
    for block, _ in body:
        head = [title] if title and not acc else []
        if n_tokens("\n\n".join(acc + head + [block])) <= limit:
            acc.extend(head + [block]); continue
        flush()
        head = [title] if title else []
        if n_tokens("\n\n".join(head + [block])) <= limit:
            acc.extend(head + [block]); continue
        for piece in _split_paragraphs(block, limit - 8 - (n_tokens(title) if title else 0)):
            chunks.append("\n\n".join(head + [piece]))
    flush()
    return chunks


def split_of(doc_id):
    return "heldout" if int(hashlib.sha1(doc_id.encode()).hexdigest(), 16) % 100 < 5 else "train"


# ------------------------------------------------------------- clusters ----
def cluster_doc_ids(con, sc_id):
    """An SC cluster, declarative before evaluative, then ring-3 documents linked from it."""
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
    # ring 3: ARIA definitions those documents link to, then APG patterns implementing them
    core = list(ids)
    roles = [t for (t,) in con.execute(f"""
        SELECT l.target_id FROM link l JOIN section s USING(section_id)
        WHERE l.target_kind='aria' AND s.doc_id IN ({','.join('?' * len(core))})
        GROUP BY 1 ORDER BY COUNT(*) DESC, 1""", core)]
    for t in roles:
        kind, _, name = t.partition(":")
        if kind == "role":
            ids.append(f"aria:role:{name}")
        elif kind == "attr":
            ids += [f"aria:property:{name}", f"aria:state:{name}"]
    for t in roles:
        ids += [d for (d,) in con.execute("""
            SELECT r.doc_id FROM doc_relation r JOIN document d USING(doc_id)
            WHERE r.target_kind='aria' AND r.target_id=? AND d.doc_type='apg' ORDER BY 1""", (t,))]
    seen, out = set(), []
    for d in ids:
        if d not in seen:
            seen.add(d); out.append(d)
    return out


def aria_clusters(con):
    """Role-centred clusters for ring-3 documents no SC cluster reached."""
    for (role,) in con.execute("SELECT doc_id FROM document WHERE doc_type='aria-spec' ORDER BY doc_id"):
        target = role.replace("aria:role:", "role:").replace("aria:property:", "attr:").replace("aria:state:", "attr:")
        ids = [role]
        for dt in ("apg", "apg-example", "html-aria"):
            ids += [d for (d,) in con.execute("""
                SELECT r.doc_id FROM doc_relation r JOIN document d USING(doc_id)
                WHERE r.target_kind='aria' AND r.target_id=? AND d.doc_type=? ORDER BY 1""", (target, dt))]
            if dt == "apg":
                ids += [d for (d,) in con.execute(f"""
                    SELECT r.doc_id FROM doc_relation r WHERE r.target_kind='document'
                    AND r.target_id IN ({','.join('?' * len(ids))}) AND r.doc_id LIKE 'apg:example:%'
                    ORDER BY 1""", ids)]
        yield ids


def packing_order(con, wanted):
    """Every wanted doc_id exactly once, grouped into clusters along the relation graph."""
    used, clusters = set(), []
    def take(ids):
        c = []
        for d in ids:
            if d in wanted and d not in used:
                used.add(d); c.append(d)
        if c:
            clusters.append(c)
    for (sc,) in con.execute("SELECT sc_id FROM criterion ORDER BY rowid").fetchall():
        take(cluster_doc_ids(con, sc))
    for ids in list(aria_clusters(con)):
        take(ids)
    rest = [d for d in sorted(wanted) if d not in used]
    by_type = {}
    for d in rest:
        by_type.setdefault(d.split(":")[0], []).append(d)
    for k in sorted(by_type):
        take(by_type[k])
    return clusters


def pack(clusters, units, limit):
    """Greedy fill to `limit` tokens. A new cluster starts a new pack when the open one is
    at least half full, so related documents share a context without wasting it."""
    packs, cur, cur_tok = [], [], 0
    def close():
        nonlocal cur, cur_tok
        if cur:
            packs.append(cur)
        cur, cur_tok = [], 0
    for cl in clusters:
        if cur_tok >= limit // 2:
            close()
        for doc_id in cl:
            for u in units[doc_id]:
                if cur and cur_tok + u["tokens"] > limit:
                    close()
                cur.append(u); cur_tok += u["tokens"]
    close()
    return packs


# ------------------------------------------------------------- exposure ----
def term_exposure(con, path, rings, statuses):
    rows = con.execute(f"""
        SELECT m.term_kind, m.term_id,
               COALESCE(t.name, substr(m.term_id, instr(m.term_id, ':') + 1)) AS name,
               CASE WHEN g.term_id IS NULL THEN 0 ELSE 1 END AS generic,
               d.ring, d.doc_type, m.linked, COUNT(*)
        FROM term_mention m JOIN section s USING(section_id) JOIN document d USING(doc_id)
        LEFT JOIN term t ON m.term_kind='glossary' AND t.id=m.term_id
        LEFT JOIN term_generic g ON g.term_kind=m.term_kind AND g.term_id=m.term_id
        WHERE d.ring IN ({','.join('?' * len(rings))}) AND d.status IN ({','.join('?' * len(statuses))})
        GROUP BY 1,2,3,4,5,6,7 ORDER BY 1,2,5,6,7""", rings + statuses).fetchall()
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["term_kind", "term_id", "name", "generic", "ring", "doc_type", "linked", "mentions"])
        w.writerows(rows)
    return len(rows)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# ----------------------------------------------------------------- main ----
def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sc", help="export one SC's cluster, e.g. 1.1.1 (plain only)")
    ap.add_argument("--rings", default="1,2,3")
    ap.add_argument("--status", default="current,proposed")   # proposed = ACT rules not yet approved
    ap.add_argument("--context-tokens", type=int, default=2048)
    ap.add_argument("--out", help="output basename for --sc (default corpus_<sc>)")
    a = ap.parse_args(argv)
    con = sqlite3.connect(DB)
    rings = [int(r) for r in a.rings.split(",")]
    statuses = a.status.split(",")
    limit = a.context_tokens
    os.makedirs(OUT, exist_ok=True)

    meta = {r[0]: r[1:] for r in con.execute(
        "SELECT doc_id, doc_type, ring, normative, status, sc_id, tech_id, title, url, license, source_sha "
        "FROM document")}
    if a.sc:
        ids = [d for d in cluster_doc_ids(con, a.sc) if d in meta]
    else:
        ids = [d for d, m in sorted(meta.items(), key=lambda kv: (kv[1][1], kv[1][0], kv[0]))
               if m[1] in rings and m[3] in statuses]

    units = {}
    for doc_id in ids:
        doc_type, ring, normative, status, sc_id, tech_id, title, url, lic, sha = meta[doc_id]
        parts = doc_parts(con, doc_id, title)
        if not parts:
            continue
        chunks = chunk_doc(parts, limit)
        units[doc_id] = [{
            "doc_id": doc_id, "chunk": i, "chunks": len(chunks), "doc_type": doc_type, "ring": ring,
            "normative": normative, "status": status, "sc_id": sc_id, "tech_id": tech_id,
            "title": title, "url": url, "license": lic, "source_sha": sha,
            "split": split_of(doc_id), "tokens": n_tokens(text), "text": text}
            for i, text in enumerate(chunks)]

    def write_plain(name):
        jsonl, txt = os.path.join(OUT, name + ".jsonl"), os.path.join(OUT, name + ".txt")
        with open(jsonl, "w", encoding="utf-8") as fj, open(txt, "w", encoding="utf-8") as ft:
            for doc_id in ids:
                for u in units.get(doc_id, []):
                    fj.write(json.dumps(u, ensure_ascii=False) + "\n")
                    ft.write(u["text"] + "\n\n\n")
        return jsonl, txt

    if a.sc:
        jsonl, txt = write_plain(a.out or f"corpus_{a.sc}")
        n = sum(len(v) for v in units.values())
        print(f"{len(units)} documents, {n} chunks, {sum(u['tokens'] for v in units.values() for u in v):,} tokens")
        print(f"  {jsonl}\n  {txt}")
        return

    plain, plain_txt = write_plain("corpus_plain")
    clusters = packing_order(con, set(units))
    packs = pack(clusters, units, limit)
    packed = os.path.join(OUT, "corpus_packed.jsonl")
    with open(packed, "w", encoding="utf-8") as f:
        for i, p in enumerate(packs):
            rec = {"pack": i, "tokens": sum(u["tokens"] for u in p),
                   "segments": [{"doc_id": u["doc_id"], "chunk": u["chunk"], "doc_type": u["doc_type"],
                                 "split": u["split"], "tokens": u["tokens"]} for u in p],
                   "text": "\n\n".join(u["text"] for u in p)}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    exposure = os.path.join(OUT, "term_exposure.csv")
    n_exp = term_exposure(con, exposure, rings, statuses)

    # ---- the controlled-comparison invariant, asserted --------------------
    plain_units = [(u["doc_id"], u["chunk"]) for v in units.values() for u in v]
    packed_units = [(u["doc_id"], u["chunk"]) for p in packs for u in p]
    assert sorted(plain_units) == sorted(packed_units), "plain and packed hold different chunks"
    assert len(set(packed_units)) == len(packed_units), "a chunk appears twice in the packed export"
    tok_plain = sum(u["tokens"] for v in units.values() for u in v)
    tok_packed = sum(u["tokens"] for p in packs for u in p)
    assert tok_plain == tok_packed

    by_type = {}
    for v in units.values():
        for u in v:
            t = by_type.setdefault(u["doc_type"], {"documents": 0, "chunks": 0, "tokens": 0})
            t["chunks"] += 1; t["tokens"] += u["tokens"]
            t["documents"] += u["chunk"] == 0
    manifest = {
        "parameters": {"rings": rings, "status": statuses, "context_tokens": limit,
                       "pack_rule": "greedy fill; a new cluster opens a new pack when the open one is >= half full",
                       "split": "sha1(doc_id) % 100 < 5 -> heldout"},
        "tokenizer": {"file": "database/tokenizer/gpt-neox-20b-olmo.json", "sha256": sha256(TOKENIZER)},
        "sources": [{"repo": r, "sha": s} for r, s in con.execute(
            "SELECT DISTINCT source_repo, source_sha FROM document ORDER BY 1")],
        "documents": len(units), "chunks": len(plain_units), "tokens": tok_plain,
        "heldout_tokens": sum(u["tokens"] for v in units.values() for u in v if u["split"] == "heldout"),
        "packs": len(packs), "clusters": len(clusters),
        "pack_fill": round(tok_packed / (len(packs) * limit), 4) if packs else 0,
        "by_doc_type": dict(sorted(by_type.items())),
        "files": {os.path.relpath(p, ROOT): sha256(p) for p in (plain, packed, exposure)},
        "term_exposure_rows": n_exp,
    }
    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")
    print(f"{len(units)} documents, {len(plain_units)} chunks, {tok_plain:,} tokens "
          f"(context {limit}); {len(packs)} packs, fill {manifest['pack_fill']:.0%}")
    for p in (plain, packed, exposure, MANIFEST):
        print(f"  {os.path.relpath(p, ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
