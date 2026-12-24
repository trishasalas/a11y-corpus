#!/usr/bin/env python3
"""
Tokenize a plain export (database/export.py -> exports/corpus_plain.jsonl) into
flat token files for training. Exports are read, never changed.

    python3 train/prepare.py                                   # Pythia tokenizer, default export
    python3 train/prepare.py --tokenizer allenai/OLMo-1B-0724-hf --out train/data/olmo
    python3 train/prepare.py --tokenizer ./tokenizer.json       # a local tokenizer file

Writes <out>/train.bin and <out>/heldout.bin (uint16 token ids; every document
is followed by the end-of-text token), plus <out>/meta.json with the tokenizer,
per-document token counts, totals and the export's SHA-256. The `split` field in
the export decides which file a document goes to, so held-out documents are the
same ones for every model.

The Pythia (GPT-NeoX-20B) and OLMo 1B tokenizers share the same BPE vocabulary;
OLMo adds a few PII placeholder tokens and uses a different end-of-text id.
"""
import argparse, hashlib, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def load_tokenizer(name):
    """Return (encode_batch, eos_id, vocab_size, description)."""
    from tokenizers import Tokenizer
    if os.path.isfile(name):
        tok = Tokenizer.from_file(name)
    elif os.path.isfile(os.path.join(name, "tokenizer.json")):
        tok = Tokenizer.from_file(os.path.join(name, "tokenizer.json"))
    else:
        tok = Tokenizer.from_pretrained(name)  # downloads from the Hugging Face Hub
    eos = None
    cfg_path = os.path.join(name, "config.json") if os.path.isdir(name) else None
    if cfg_path and os.path.isfile(cfg_path):
        eos = json.load(open(cfg_path)).get("eos_token_id")
    if eos is None and "olmo" in name.lower():
        # OLMo 1B (and 0724) end documents with id 50279, not <|endoftext|> (0).
        eos = 50279
    if eos is None:
        eos = tok.token_to_id("<|endoftext|>")
    if eos is None:
        sys.exit(f"could not find an end-of-text token in {name}; pass --eos-id")

    def encode_batch(texts):
        return [e.ids for e in tok.encode_batch(texts, add_special_tokens=False)]
    return encode_batch, eos, tok.get_vocab_size(), name


def merge_chunks(rows):
    """Exports may split long documents into chunks (fields chunk/chunks). Training
    streams whole documents, so rejoin a document's chunks in order; the model's
    block size, not the export's chunking, decides the windows."""
    by_doc, order = {}, []
    for r in rows:
        if r["doc_id"] not in by_doc:
            by_doc[r["doc_id"]] = []; order.append(r["doc_id"])
        by_doc[r["doc_id"]].append(r)
    out = []
    for d in order:
        parts = sorted(by_doc[d], key=lambda r: r.get("chunk") or 0)
        rec = dict(parts[0]); rec["text"] = "\n\n".join(p["text"] for p in parts)
        out.append(rec)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", default=os.path.join(ROOT, "exports", "corpus_plain.jsonl"))
    ap.add_argument("--tokenizer", default="EleutherAI/pythia-160m",
                    help="Hub id, tokenizer.json path, or a model folder")
    ap.add_argument("--eos-id", type=int, help="override the end-of-text id")
    ap.add_argument("--out", default=os.path.join(HERE, "data", "pythia"))
    a = ap.parse_args(argv)

    if not os.path.isfile(a.export):
        sys.exit(f"{a.export} not found. Build it first:\n"
                 "  python3 database/ingest/load.py && python3 database/export.py")
    raw = open(a.export, "rb").read()
    rows = merge_chunks([json.loads(l) for l in raw.decode("utf-8").splitlines() if l.strip()])
    encode_batch, eos, vocab, desc = load_tokenizer(a.tokenizer)
    if a.eos_id is not None:
        eos = a.eos_id
    if vocab > 65535:
        sys.exit("vocab too large for uint16 token files")

    ids = encode_batch([r["text"] for r in rows])
    os.makedirs(a.out, exist_ok=True)
    streams = {"train": [], "heldout": []}
    docs = []
    for r, t in zip(rows, ids):
        split = r.get("split", "train")
        streams.setdefault(split, []).extend(t + [eos])
        docs.append({"doc_id": r["doc_id"], "doc_type": r.get("doc_type"), "split": split, "tokens": len(t)})
    totals = {}
    for split, toks in streams.items():
        if not toks:
            continue
        np.array(toks, dtype=np.uint16).tofile(os.path.join(a.out, f"{split}.bin"))
        totals[split] = len(toks)
    by_type = {}
    for d in docs:
        by_type[d["doc_type"]] = by_type.get(d["doc_type"], 0) + d["tokens"]
    meta = {"export": os.path.relpath(a.export, ROOT), "export_sha256": hashlib.sha256(raw).hexdigest(),
            "tokenizer": desc, "vocab_size": vocab, "eos_id": eos, "documents": len(docs),
            "tokens_with_eos": totals, "tokens_by_doc_type": by_type, "docs": docs}
    json.dump(meta, open(os.path.join(a.out, "meta.json"), "w"), indent=1)
    print(f"{len(docs)} documents -> " + ", ".join(f"{k} {v:,} tokens" for k, v in totals.items()))
    print(f"  tokenizer {desc} (vocab {vocab}, eos {eos})  ->  {a.out}")


if __name__ == "__main__":
    main()
