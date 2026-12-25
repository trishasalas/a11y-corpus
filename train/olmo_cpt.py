#!/usr/bin/env python3
"""
Continued pretraining of OLMo 1B on the corpus (full fine-tune, causal LM loss).

    python3 train/prepare.py --tokenizer allenai/OLMo-1B-0724-hf --out train/data/olmo
    python3 train/olmo_cpt.py                                   # configs/olmo1b.json, needs a GPU
    python3 train/olmo_cpt.py --smoke                           # tiny random OLMo on CPU, no download
    python3 train/olmo_cpt.py --revision step20000-tokens83B    # start from an intermediate checkpoint

--revision picks one of OLMo's intermediate training checkpoints (a branch of the
Hugging Face repo). Only allenai/OLMo-1B-hf publishes them in this format, so a
revision switches the default model to it; the July 2024 model has none. See
CHECKPOINTS.md for which ones to try and why.

The first eval (step 0) is the base model's held-out loss, so the log shows how
far training moved it. See PLAN-olmo1b.md for hardware, memory and run settings.
"""
import argparse, json, os, re, sys, time
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from loop import pick_device, train  # noqa: E402
from toy import parse_set  # noqa: E402

FINAL_ONLY = "allenai/OLMo-1B-0724-hf"   # no intermediate checkpoints in Hugging Face format
WITH_CHECKPOINTS = "allenai/OLMo-1B-hf"  # Feb 2024 OLMo 1B, a checkpoint every 1000 steps (~4B tokens)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(HERE, "configs", "olmo1b.json"))
    ap.add_argument("--set", nargs="*", help="override config keys, key=value")
    ap.add_argument("--device", default="auto")
    ap.add_argument("--smoke", action="store_true", help="random 2-layer OLMo, a few steps, CPU-sized")
    ap.add_argument("--model", help=f"Hugging Face model id (default: the config's, {FINAL_ONLY})")
    ap.add_argument("--revision", help="intermediate checkpoint to start from, e.g. step20000-tokens83B "
                                       f"(uses {WITH_CHECKPOINTS}; see train/CHECKPOINTS.md)")
    a = ap.parse_args(argv)
    cfg = json.load(open(a.config)); overrides = parse_set(a.set); cfg.update(overrides)
    if a.model:
        cfg["model"] = a.model
    if a.revision:
        if a.revision != "main" and not re.search(r"step\d+", a.revision):
            sys.exit(f"--revision {a.revision!r} doesn't look like an OLMo checkpoint name (stepNNNN-tokensNNB)")
        cfg["revision"] = a.revision
        if cfg["model"] == FINAL_ONLY and not a.model:
            print(f"{FINAL_ONLY} has no intermediate checkpoints; using {WITH_CHECKPOINTS} @ {a.revision}")
            cfg["model"] = WITH_CHECKPOINTS
        if "out_dir" not in overrides:  # keep runs from different checkpoints apart
            cfg["out_dir"] = f"{cfg['out_dir']}-{a.revision}"
    root = os.path.dirname(HERE)
    data_dir = os.path.join(root, cfg["data_dir"])
    meta = json.load(open(os.path.join(data_dir, "meta.json")))
    torch.manual_seed(cfg.get("seed", 0))
    device = pick_device(a.device)

    from transformers import AutoModelForCausalLM, OlmoConfig, OlmoForCausalLM
    if a.smoke:
        cfg.pop("epochs", None); cfg.pop("warmup_ratio", None)
        cfg.update(out_dir=cfg["out_dir"] + "-smoke", block_size=128, batch_size=2, grad_accum=2,
                   max_steps=6, warmup_steps=2, eval_every=3, eval_max_blocks=8, gradient_checkpointing=True)
        model = OlmoForCausalLM(OlmoConfig(vocab_size=50304, hidden_size=128, intermediate_size=512,
                                           num_hidden_layers=2, num_attention_heads=4,
                                           max_position_embeddings=cfg["block_size"],
                                           eos_token_id=meta["eos_id"], pad_token_id=1))
    else:
        model = AutoModelForCausalLM.from_pretrained(cfg["model"], revision=cfg.get("revision"),
                                                     torch_dtype=torch.float32)
    if model.config.eos_token_id != meta["eos_id"]:
        sys.exit(f"data was tokenized with eos {meta['eos_id']} but the model uses {model.config.eos_token_id}; "
                 "re-run prepare.py with the model's tokenizer")
    if cfg.get("gradient_checkpointing"):
        model.gradient_checkpointing_enable()
        model.config.use_cache = False
    model.to(device)
    # Weights and optimizer stay fp32; matmuls run in bf16 where the device supports it.
    dtype = torch.bfloat16 if device.type == "cuda" and torch.cuda.is_bf16_supported() else torch.float32
    if device.type == "cuda":
        torch.backends.cuda.matmul.allow_tf32 = True
    out_dir = os.path.join(root, cfg["out_dir"])
    n = sum(p.numel() for p in model.parameters())
    name = "random smoke OLMo" if a.smoke else cfg["model"] + (f" @ {cfg['revision']}" if cfg.get("revision") else "")
    print(f"{name}: {n / 1e6:.1f}M params on {device}, autocast {dtype}")

    t0 = time.time()
    last = train(model, cfg, data_dir, out_dir, device, dtype=dtype)
    model.save_pretrained(out_dir, safe_serialization=True)
    if not a.smoke:
        from transformers import AutoTokenizer
        AutoTokenizer.from_pretrained(cfg["model"], revision=cfg.get("revision")).save_pretrained(out_dir)
    run = {"config": cfg, "params": n, "device": str(device), "autocast": str(dtype),
           "data": {k: meta[k] for k in ("export", "export_sha256", "tokenizer", "eos_id", "tokens_with_eos")},
           "final": last, "wall_s": round(time.time() - t0, 1), "torch": torch.__version__}
    if device.type == "cuda":
        run["peak_gpu_mem_gb"] = round(torch.cuda.max_memory_allocated() / 2**30, 1)
    json.dump(run, open(os.path.join(out_dir, "run.json"), "w"), indent=1)
    print(f"saved {out_dir}")


if __name__ == "__main__":
    main()
