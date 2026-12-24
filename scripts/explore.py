#!/usr/bin/env python3
"""a11y corpus explorer - infini-gram style"""
import json, sys, re
from collections import Counter

CORPUS = "training/corpus.jsonl"


def load():
    docs = []
    with open(CORPUS) as f:
        for line in f:
            docs.append(json.loads(line))
    print(f"Loaded {len(docs)} docs, {sum(len(d['text']) for d in docs):,} chars")
    return docs


def freq(docs, term):
    """Count occurrences and doc frequency"""
    n = sum(d["text"].lower().count(term.lower()) for d in docs)
    df = sum(1 for d in docs if term.lower() in d["text"].lower())
    by_type = Counter()
    for d in docs:
        c = d["text"].lower().count(term.lower())
        if c: by_type[d["type"]] += c
    print(f'"{term}": {n} hits in {df}/{len(docs)} docs')
    for t, c in by_type.most_common(10):
        print(f"  {t}: {c}")


def kwic(docs, term, window=80, max_hits=20):
    """Keyword in context"""
    hits = 0
    for d in docs:
        for m in re.finditer(re.escape(term), d["text"], re.IGNORECASE):
            s = max(0, m.start() - window)
            e = min(len(d["text"]), m.end() + window)
            print(f'[{d["source"]}/{d["type"]}]')
            print(f'  ...{d["text"][s:e]}...\n')
            hits += 1
            if hits >= max_hits: return


def compare(docs, terms):
    """Side-by-side frequency comparison"""
    print(f"{'term':>30} {'count':>8} {'docs':>6} {'per_1M':>8}")
    total = sum(len(d["text"]) for d in docs)
    for t in terms:
        n = sum(d["text"].lower().count(t.lower()) for d in docs)
        df = sum(1 for d in docs if t.lower() in d["text"].lower())
        per_m = n / (total / 1_000_000)
        print(f'{t:>30} {n:>8} {df:>6} {per_m:>8.1f}')


if __name__ == "__main__":
    docs = load()

    print("\n=== A11Y TERM FREQUENCIES ===")
    compare(docs, [
        "<th scope", "<td>", "alt text", "aria-label",
        "screen reader", "role=", "<img alt",
        "keyboard", "focus", "color contrast",
    ])

    print("\n=== KWIC: <th scope ===")
    kwic(docs, "<th scope", max_hits=5)