#!/usr/bin/env python3
"""
Tokenize one success criterion's cluster plus "a dash" of TinyStories, for the
single-SC toy experiment (default: WCAG 1.1.1 Non-text Content, 15% TinyStories).

    python3 database/export.py --sc 1.1.1                     # -> exports/corpus_1.1.1.jsonl
    python3 train/prepare_mix.py --tinystories /path/TinyStories-valid.txt
    python3 train/toy.py --config train/configs/toy-1.1.1.json
    python3 train/prepare_mix.py --sc 1.1.1,1.3.1,4.1.2 --tinystories ...   # several SCs, deduped by doc_id

Why a separate script: prepare.py keeps the export's 95/5 `split`, which for one
SC leaves only ~1.3k held-out tokens (one glossary term, two techniques), too few
to read a loss from. Here a fixed share of each doc_type is held out instead
(chosen by a hash of doc_id, so it is the same on every run).

TinyStories (roneneldan/TinyStories, CDLA-Sharing-1.0) gives the model plain
English. Stories are picked by a seeded shuffle until they make up --mix of the
train tokens; the next stories go to heldout_tinystories.bin so we can see
whether the model learned English as well as 1.1.1.

Writes <out>/train.bin, heldout.bin (1.1.1 only), heldout_tinystories.bin and
meta.json. Token files are uint16 ids with end-of-text after every document.
"""
import argparse, hashlib, json, os, random, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from prepare import load_tokenizer, merge_chunks  # noqa: E402

TOKENIZER = os.path.join(ROOT, "database", "tokenizer", "gpt-neox-20b-olmo.json")
# Single documents that define the SC are always trained on, never held out.
ALWAYS_TRAIN = {"spec-sc", "understanding"}
# ACT test-case headings: "### Passed Example 3", "#### Failed Example 1", "### Inapplicable".
OUTCOME_HEADING = re.compile(r"^#+ *(?:Passed|Failed|Inapplicable)(?: Example \d+)? *\n(?:\n)?", re.M)


def h(s):
    return hashlib.sha1(s.encode()).hexdigest()


def pick_heldout(docs, frac):
    """Per doc_type, take docs in hash order until about `frac` of that type's tokens."""
    held = set()
    by_type = {}
    for d in docs:
        by_type.setdefault(d["doc_type"], []).append(d)
    for t, ds in by_type.items():
        if t in ALWAYS_TRAIN or len(ds) < 3:
            continue
        total, got = sum(d["n"] for d in ds), 0
        for d in sorted(ds, key=lambda d: h(d["doc_id"])):
            if got >= frac * total:
                break
            held.add(d["doc_id"]); got += d["n"]
    return held


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sc", default="1.1.1", help="one SC or a comma list; each needs exports/corpus_<sc>.jsonl")
    ap.add_argument("--export", nargs="+", help="default exports/corpus_<sc>.jsonl for each --sc")
    ap.add_argument("--tinystories", required=True,
                    help="TinyStories text file, stories separated by <|endoftext|> (e.g. TinyStories-valid.txt)")
    ap.add_argument("--mix", type=float, default=0.15, help="TinyStories share of train tokens (default 0.15)")
    ap.add_argument("--heldout-frac", type=float, default=0.12, help="share of each doc_type held out")
    ap.add_argument("--heldout-stories", type=int, default=100, help="stories in heldout_tinystories.bin")
    ap.add_argument("--stories-only", type=int, metavar="TOKENS",
                    help="control run: train on this many TinyStories tokens and no accessibility text "
                         "(held-out files stay the same, so its scores line up with the mixed runs)")
    ap.add_argument("--extra", nargs="+", default=[], metavar="JSONL",
                    help="authored samples (records with doc_id and text) added to train only, never held out. "
                         "They don't count toward --mix, so the same stories are picked with or without them.")
    ap.add_argument("--strip-outcome-headings", action="store_true",
                    help="experiment: delete the Passed/Failed/Inapplicable Example headings from ACT rules in the "
                         "train stream (everything else in the rules is kept; held-out docs stay unchanged)")
    ap.add_argument("--tokenizer", default=TOKENIZER)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", help="default train/data/sc-<sc>-ts<mix%>")
    a = ap.parse_args(argv)
    scs = a.sc.split(",")
    exports = a.export or [os.path.join(ROOT, "exports", f"corpus_{sc}.jsonl") for sc in scs]
    out = a.out or os.path.join(HERE, "data", f"sc-{'+'.join(scs)}-" + (
        "stories-only" if a.stories_only else f"ts{round(a.mix * 100)}"))
    raws, rows, seen = [], [], set()
    for export in exports:
        if not os.path.isfile(export):
            sys.exit(f"{export} not found. Build it first:\n"
                     f"  python3 database/ingest/load.py && python3 database/export.py --sc <sc>")
        raws.append(open(export, "rb").read())
        for l in raws[-1].decode("utf-8").splitlines():
            if l.strip():
                r = json.loads(l)
                key = (r["doc_id"], r.get("chunk"))
                if key not in seen:  # SC clusters share documents (glossary terms, ARIA techniques)
                    seen.add(key); rows.append(r)
    rows = merge_chunks(rows)
    encode_batch, eos, vocab, desc = load_tokenizer(a.tokenizer)
    ids = encode_batch([r["text"] for r in rows])
    docs = [{"doc_id": r["doc_id"], "doc_type": r["doc_type"], "status": r.get("status"), "n": len(t), "ids": t}
            for r, t in zip(rows, ids)]
    held = pick_heldout(docs, a.heldout_frac)

    stripped = 0
    # Stories are sized from the unmodified accessibility text, so a variant run gets the same stories.
    base_a11y_tokens = 0 if a.stories_only else sum(d["n"] + 1 for d in docs if d["doc_id"] not in held)
    if a.strip_outcome_headings:
        texts = {r["doc_id"]: r["text"] for r in rows}
        targets = [d for d in docs if d["doc_type"] == "act-rule" and d["doc_id"] not in held]
        new_texts = []
        for d in targets:
            t, k = OUTCOME_HEADING.subn("", texts[d["doc_id"]])
            new_texts.append(t); stripped += k
        for d, ids_ in zip(targets, encode_batch(new_texts)):
            d["ids"], d["n"] = ids_, len(ids_)
    train_a11y = [] if a.stories_only else [d for d in docs if d["doc_id"] not in held]
    a11y_train_tokens = sum(d["n"] + 1 for d in train_a11y)
    want = a.stories_only or base_a11y_tokens * a.mix / (1 - a.mix)  # stories / (a11y + stories) == mix

    ts_raw = open(a.tinystories, "rb").read()
    stories = [s.strip() for s in ts_raw.decode("utf-8").split("<|endoftext|>") if s.strip()]
    random.Random(a.seed).shuffle(stories)
    # Held-out stories come from the end of the shuffled list, so every --mix scores the same stories.
    ts_held = encode_batch(stories[len(stories) - a.heldout_stories:])
    stories = stories[:len(stories) - a.heldout_stories]
    ts_train, got, i = [], 0, 0
    while got < want and i < len(stories):  # tokenize in slices; we need far fewer than the whole file
        batch = stories[i:i + 256]; i += len(batch)
        for t in encode_batch(batch):
            if got < want:
                ts_train.append(t); got += len(t) + 1

    extra_docs = []
    for path in a.extra:
        recs = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
        for r, t in zip(recs, encode_batch([r["text"] for r in recs])):
            extra_docs.append({"doc_id": r["doc_id"], "doc_type": r.get("doc_type", "authored-sample"), "n": len(t), "ids": t})

    # Interleave the stories among the a11y docs (seeded), so the train stream has no long story-only stretch.
    train_docs = ([("a11y", d["ids"]) for d in train_a11y] + [("ts", t) for t in ts_train]
                  + [("extra", d["ids"]) for d in extra_docs])
    random.Random(a.seed + 1).shuffle(train_docs)

    def flat(seqs):
        toks = []
        for s in seqs:
            toks.extend(s + [eos])
        return np.array(toks, dtype=np.uint16)

    os.makedirs(out, exist_ok=True)
    streams = {"train": flat([t for _, t in train_docs]),
               "heldout": flat([d["ids"] for d in docs if d["doc_id"] in held]),
               "heldout_tinystories": flat(ts_held)}
    for k, v in streams.items():
        v.tofile(os.path.join(out, f"{k}.bin"))
    ts_tokens = sum(len(t) + 1 for t in ts_train)
    by_type = {}
    for d in train_a11y:
        by_type[d["doc_type"]] = by_type.get(d["doc_type"], 0) + d["n"]
    meta = {"export": ", ".join(os.path.relpath(e, ROOT) for e in exports),
            "export_sha256": ", ".join(hashlib.sha256(r).hexdigest() for r in raws),
            "tinystories": os.path.basename(a.tinystories), "tinystories_sha256": hashlib.sha256(ts_raw).hexdigest(),
            "tokenizer": desc, "vocab_size": vocab, "eos_id": eos, "sc": scs, "seed": a.seed,
            "mix_requested": 1.0 if a.stories_only else a.mix, "mix_actual": round(ts_tokens / len(streams["train"]), 4),
            "tokens_with_eos": {k: int(len(v)) for k, v in streams.items()},
            "train_tokens_a11y": a11y_train_tokens, "train_tokens_tinystories": ts_tokens,
            "train_stories": len(ts_train), "outcome_headings_stripped": stripped,
            "extra": [os.path.relpath(p, ROOT) for p in a.extra], "extra_docs": len(extra_docs),
            "train_tokens_extra": sum(d["n"] + 1 for d in extra_docs), "heldout_stories": len(ts_held),
            "train_tokens_by_doc_type": by_type,
            "heldout_docs": sorted(held),
            "docs": [{k: d[k] for k in ("doc_id", "doc_type", "status", "n")} | {"split": "heldout" if d["doc_id"] in held else "train"}
                     for d in docs]}
    json.dump(meta, open(os.path.join(out, "meta.json"), "w"), indent=1)
    print(f"{len(docs)} {a.sc} documents ({len(held)} held out) + {len(ts_train)} TinyStories "
          f"({meta['mix_actual']:.1%} of train)" + (f" + {len(extra_docs)} authored samples "
          f"({meta['train_tokens_extra']:,} tokens)" if extra_docs else ""))
    print("  " + ", ".join(f"{k} {v:,} tokens" for k, v in meta["tokens_with_eos"].items()) + f"  ->  {out}")


if __name__ == "__main__":
    main()
