#!/usr/bin/env python3
"""
Ask a trained model "which of these two sentences do you find more likely?"
Each pair differs in a few words: one is right, one is wrong. A model that has
learned the idea gives the right one a higher log-probability. This is a
minimal-pair probe, the same idea as the BLiMP grammar benchmark.

    python3 train/probe.py train/runs/toy-1.1.1 train/runs/toy-1.1.1-ts70

The pairs are in probes/<name>.json: [{"topic", "right", "wrong", "in_train"}].
"in_train" says whether the right sentence appears word for word in the
training text, so a win can be read as memory or as generalisation.
Prints a table and writes <run>/probe_<name>.json.
"""
import argparse, json, os, sys
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


@torch.no_grad()
def logprob(model, tok, eos, text):
    """Sum of log P(token | earlier tokens), starting after an end-of-text token."""
    ids = [eos] + tok.encode(text).ids
    x = torch.tensor([ids])
    logits = model(input_ids=x).logits[0, :-1].float()
    lp = torch.log_softmax(logits, -1).gather(1, x[0, 1:, None]).squeeze(1)
    return lp.sum().item()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", nargs="+", help="model folders saved by toy.py")
    ap.add_argument("--probes", default=os.path.join(HERE, "probes", "1.1.1.json"))
    a = ap.parse_args(argv)
    from tokenizers import Tokenizer
    from transformers import GPTNeoXForCausalLM
    pairs = json.load(open(a.probes))
    name = os.path.splitext(os.path.basename(a.probes))[0]
    results = {}
    for run in a.runs:
        cfg = json.load(open(os.path.join(run, "run.json")))
        tk = cfg["data"]["tokenizer"]
        tok = Tokenizer.from_file(tk) if os.path.isfile(tk) else Tokenizer.from_pretrained(tk)
        eos = cfg["data"]["eos_id"]
        model = GPTNeoXForCausalLM.from_pretrained(run).eval()
        rows = []
        for p in pairs:
            r, w = logprob(model, tok, eos, p["right"]), logprob(model, tok, eos, p["wrong"])
            rows.append(dict(p, lp_right=round(r, 2), lp_wrong=round(w, 2), correct=r > w))
        json.dump(rows, open(os.path.join(run, f"probe_{name}.json"), "w"), indent=1)
        results[run] = rows
    names = [os.path.basename(os.path.normpath(r)) for r in a.runs]
    print(f"{'topic':34} {'in train':8} " + " ".join(f"{n[:18]:>18}" for n in names))
    for i, p in enumerate(pairs):
        cells = []
        for run in a.runs:
            q = results[run][i]
            cells.append(f"{('right' if q['correct'] else 'WRONG'):>8} {q['lp_right'] - q['lp_wrong']:+8.2f} ")
        print(f"{p['topic'][:34]:34} {('yes' if p.get('in_train') else 'no'):8} " + " ".join(cells))
    print(f"{'score':43} " + " ".join(f"{sum(q['correct'] for q in results[r]):>9}/{len(pairs):<8}" for r in a.runs))
    print("(number = log-prob of the right sentence minus the wrong one; above 0 means the model prefers the right one)")
    if any(p.get("right_says") in ("passes", "fails") for p in pairs):
        # Pairs that differ only in pass/fail wording: split the score by which verdict is right, and
        # measure the lean: average log-prob of the "pass" version minus the "fail" version.
        print()
        for say in ("passes", "fails"):
            print(f"{'right answer is ' + say:43} " + " ".join(
                f"{sum(q['correct'] for q in results[r] if q.get('right_says') == say):>9}/"
                f"{sum(1 for q in pairs if q.get('right_says') == say):<8}" for r in a.runs))
        lean = []
        for r in a.runs:
            v = [(q["lp_right"] - q["lp_wrong"]) * (1 if q["right_says"] == "passes" else -1)
                 for q in results[r] if q.get("right_says") in ("passes", "fails")]
            lean.append(sum(v) / len(v))
        print(f"{'lean (+ toward pass, - toward fail)':43} " + " ".join(f"{x:>+18.2f}" for x in lean))


if __name__ == "__main__":
    main()
