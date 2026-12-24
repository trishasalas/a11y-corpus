#!/usr/bin/env python3
"""
Build a training mix from the WCAG corpus and the prepared sources.

    python3 mix.py --name run1 --wcag 10 --prose 75 --mdn 10 --code 5 --tokens 2000000
    python3 mix.py --name wcag-only --wcag 100 --tokens 700000

Weights are shares of the token budget (they need not sum to 100; they are
normalised). Each source is sampled without replacement, document-shuffled with
the seed, until its share is filled or it runs out (actual shares are reported).
Documents are interleaved by a seeded shuffle, so no source is clustered.

Writes exports/mix_<name>.txt (documents separated by blank lines — the
input.txt shape), exports/mix_<name>.jsonl (one document per line with
source/kind/doc_id), and exports/mix_<name>.manifest.json: seed, weights,
achieved tokens per source, and the count of every WCAG glossary term and
alias in the final text — the term-frequency record for this run.

Tokens are approximated as chars/4 unless `tokenizers` is installed, in which
case the GPT-NeoX (Pythia/OLMo-family) tokenizer is used.
"""
import os, sys, json, re, random, sqlite3, argparse, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXPORTS = os.path.join(ROOT, "exports")
SOURCES = os.path.join(EXPORTS, "sources")
DB = os.path.join(HERE, "wcag.sqlite")


def tokenizer():
    try:
        from tokenizers import Tokenizer
        tok = Tokenizer.from_pretrained("EleutherAI/gpt-neox-20b")
        return lambda s: len(tok.encode(s).ids), "gpt-neox"
    except Exception:
        return lambda s: max(1, len(s) // 4), "chars/4 (approx)"


def load_source(name):
    if name == "wcag":
        path = os.path.join(EXPORTS, "corpus_plain.jsonl")
        if not os.path.exists(path):
            sys.exit("run export.py first (exports/corpus_plain.jsonl missing)")
        return [{"id": json.loads(l)["doc_id"], "source": "wcag", "kind": json.loads(l)["doc_type"],
                 "text": json.loads(l)["text"]} for l in open(path, encoding="utf-8")]
    path = os.path.join(SOURCES, f"{name}.jsonl")
    if not os.path.exists(path):
        sys.exit(f"run prep_sources.py first ({path} missing)")
    return [json.loads(l) for l in open(path, encoding="utf-8")]


def term_counts(text):
    con = sqlite3.connect(DB)
    names = {}
    for tid, alias in con.execute("SELECT term_id, alias FROM term_alias"):
        names.setdefault(tid, set()).add(alias)
    for tid, name in con.execute("SELECT id, name FROM term"):
        if name:
            names.setdefault(tid, set()).add(name.lower())
    low = text.lower()
    out = {}
    for tid, ns in names.items():
        pat = re.compile(r"(?<![\w-])(?:" + "|".join(re.escape(n) for n in sorted(ns, key=len, reverse=True)) + r")(?![\w-])")
        out[tid] = len(pat.findall(low))
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--tokens", type=int, required=True, help="total token budget")
    ap.add_argument("--seed", type=int, default=1)
    for s in ("wcag", "prose", "mdn", "code"):
        ap.add_argument(f"--{s}", type=float, default=0.0, help=f"share for {s}")
    a = ap.parse_args(argv)
    count, tokname = tokenizer()
    weights = {s: getattr(a, s) for s in ("wcag", "prose", "mdn", "code") if getattr(a, s) > 0}
    total_w = sum(weights.values())
    rng = random.Random(a.seed)

    # load everything first; if a source can't fill its share, shrink the whole
    # budget so the requested ratios still hold (ratios are the experiment)
    loaded = {}
    for name in weights:
        docs = load_source(name)
        for d in docs:
            d["tokens"] = count(d["text"])
        loaded[name] = docs
    budget_total = a.tokens
    for name, w in weights.items():
        avail = sum(d["tokens"] for d in loaded[name])
        cap = int(avail * total_w / w)
        if cap < budget_total:
            print(f"  note: {name} has only {avail:,} tokens; shrinking budget {budget_total:,} -> {cap:,} to keep ratios")
            budget_total = cap

    chosen, achieved = [], {}
    for name, w in weights.items():
        budget = int(budget_total * w / total_w)
        docs = loaded[name]
        rng.shuffle(docs)
        got = 0
        for d in docs:
            if got >= budget:
                break
            t = d["tokens"]
            chosen.append(d)
            got += t
        achieved[name] = {"budget": budget, "tokens": got, "exhausted": got < budget}
    rng.shuffle(chosen)

    os.makedirs(EXPORTS, exist_ok=True)
    base = os.path.join(EXPORTS, f"mix_{a.name}")
    with open(base + ".txt", "w", encoding="utf-8") as ft, open(base + ".jsonl", "w", encoding="utf-8") as fj:
        for d in chosen:
            ft.write(d["text"] + "\n\n\n")
            fj.write(json.dumps(d, ensure_ascii=False) + "\n")
    full = open(base + ".txt", encoding="utf-8").read()
    total = sum(d["tokens"] for d in chosen)
    per_source = {}
    for d in chosen:
        src = "wcag" if d["source"] == "wcag" else ("code" if d["kind"].startswith("code-") else ("prose" if d["source"].startswith("wikitext") else "mdn"))
        p = per_source.setdefault(src, {"documents": 0, "tokens": 0})
        p["documents"] += 1; p["tokens"] += d["tokens"]
    for s, p in per_source.items():
        p["share"] = round(p["tokens"] / total, 4) if total else 0
        p["requested_share"] = round(weights[s] / total_w, 4)
        p["exhausted"] = achieved[s]["exhausted"]
    manifest = {
        "name": a.name, "seed": a.seed, "token_budget": a.tokens, "effective_budget": budget_total,
        "tokenizer": tokname,
        "total_tokens": total, "total_chars": len(full), "sources": per_source,
        "sha256": hashlib.sha256(full.encode()).hexdigest(),
        "wcag_term_counts": term_counts(full),
    }
    json.dump(manifest, open(base + ".manifest.json", "w"), indent=2)
    print(f"{a.name}: {total:,} tokens ({tokname}), {len(chosen)} documents")
    for s, p in per_source.items():
        flag = "  (source exhausted)" if p["exhausted"] else ""
        print(f"  {s:6s} {p['tokens']:>10,} tokens  {p['share']:6.1%} (asked {p['requested_share']:.1%})  {p['documents']} docs{flag}")
    tc = manifest["wcag_term_counts"]
    print("  top terms:", ", ".join(f"{k.replace('dfn-', '')}={v}" for k, v in list(tc.items())[:8]))
    print(f"  {base}.txt / .jsonl / .manifest.json")


if __name__ == "__main__":
    main(sys.argv[1:])
