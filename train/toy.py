#!/usr/bin/env python3
"""
Train a small GPT-NeoX (Pythia-architecture) model from scratch on the corpus.

    python3 train/prepare.py                       # once: exports -> train/data/pythia
    python3 train/toy.py                           # configs/toy.json
    python3 train/toy.py --config train/configs/toy-smoke.json   # a few minutes on a laptop CPU
    python3 train/toy.py --set max_steps=2000 lr=6e-4

Saves a Hugging Face model folder (config, weights, tokenizer files are not
copied) plus metrics.jsonl, run.json and samples.txt to the config's out_dir.
The model loads with transformers.GPTNeoXForCausalLM.from_pretrained(out_dir).
"""
import argparse, json, os, sys, time
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from loop import pick_device, train  # noqa: E402

PROMPTS = ["# 1.4.3 Contrast (Minimum)", "A keyboard interface is", "## Failed Example 1"]


def parse_set(pairs):
    out = {}
    for p in pairs or []:
        k, v = p.split("=", 1)
        try:
            out[k] = json.loads(v)
        except json.JSONDecodeError:
            out[k] = v
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(HERE, "configs", "toy.json"))
    ap.add_argument("--set", nargs="*", help="override config keys, key=value")
    ap.add_argument("--device", default="auto")
    a = ap.parse_args(argv)
    cfg = json.load(open(a.config)); cfg.update(parse_set(a.set))
    root = os.path.dirname(HERE)
    data_dir = os.path.join(root, cfg["data_dir"]); out_dir = os.path.join(root, cfg["out_dir"])
    meta = json.load(open(os.path.join(data_dir, "meta.json")))
    torch.manual_seed(cfg.get("seed", 0))
    torch.set_num_threads(max(1, os.cpu_count() or 1))

    from transformers import GPTNeoXConfig, GPTNeoXForCausalLM
    m = cfg["model"]
    vocab = ((meta["vocab_size"] + 127) // 128) * 128  # pad like Pythia (50304)
    mcfg = GPTNeoXConfig(vocab_size=vocab, hidden_size=m["d_model"], num_hidden_layers=m["n_layers"],
                         num_attention_heads=m["n_heads"], intermediate_size=4 * m["d_model"],
                         max_position_embeddings=cfg["block_size"], rotary_pct=0.25, use_parallel_residual=True,
                         tie_word_embeddings=m.get("tie_embeddings", False),
                         hidden_dropout=m.get("dropout", 0.0), attention_dropout=m.get("dropout", 0.0),
                         bos_token_id=meta["eos_id"], eos_token_id=meta["eos_id"])
    model = GPTNeoXForCausalLM(mcfg)
    device = pick_device(a.device); model.to(device)
    n_params = sum(p.numel() for p in model.parameters())
    n_emb = model.gpt_neox.embed_in.weight.numel()
    print(f"GPT-NeoX {m['n_layers']}L/{m['d_model']}d/{m['n_heads']}h: {n_params / 1e6:.1f}M params "
          f"({(n_params - n_emb) / 1e6:.1f}M without input embedding) on {device}")

    t0 = time.time()
    last = train(model, cfg, data_dir, out_dir, device)
    model.save_pretrained(out_dir)

    samples = []
    try:
        from tokenizers import Tokenizer
        tk = meta["tokenizer"]
        tok = Tokenizer.from_file(tk) if os.path.isfile(tk) else Tokenizer.from_pretrained(tk)
        model.eval()
        for p in cfg.get("prompts", PROMPTS):
            ids = torch.tensor([tok.encode(p).ids], device=device)
            out = model.generate(ids, attention_mask=torch.ones_like(ids), max_new_tokens=cfg.get("sample_tokens", 60), do_sample=True, top_k=40, temperature=0.8,
                                 pad_token_id=meta["eos_id"])
            samples.append(f"=== {p}\n{tok.decode(out[0].tolist())}\n")
    except Exception as e:  # sampling is a convenience, never fail the run on it
        samples.append(f"(sampling skipped: {e})")
    open(os.path.join(out_dir, "samples.txt"), "w").write("\n".join(samples))
    run = {"config": cfg, "params": n_params, "device": str(device), "data": {k: meta[k] for k in
           ("export", "export_sha256", "tokenizer", "eos_id", "tokens_with_eos")},
           "final": last, "wall_s": round(time.time() - t0, 1), "torch": torch.__version__}
    json.dump(run, open(os.path.join(out_dir, "run.json"), "w"), indent=1)
    print("\n".join(samples))
    print(f"saved {out_dir}")


if __name__ == "__main__":
    main()
