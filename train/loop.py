"""
Shared training loop for the toy model and OLMo 1B: random fixed-length blocks
from train.bin, AdamW with warmup + cosine decay, gradient accumulation, and a
full pass over heldout.bin for evaluation. Logs one JSON line per eval to
<out>/metrics.jsonl.
"""
import json, math, os, time
import numpy as np
import torch


def pick_device(name="auto"):
    if name != "auto":
        return torch.device(name)
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def load_tokens(data_dir, split):
    return np.memmap(os.path.join(data_dir, f"{split}.bin"), dtype=np.uint16, mode="r")


def batches(tokens, block, batch, rng):
    """Random windows of block+1 tokens (inputs and shifted labels come from the same window)."""
    hi = len(tokens) - block - 1
    while True:
        starts = rng.integers(0, hi, size=batch)
        x = np.stack([tokens[s:s + block + 1] for s in starts]).astype(np.int64)
        yield torch.from_numpy(x)


@torch.no_grad()
def evaluate(model, tokens, block, batch, device, dtype, max_blocks=None):
    """Mean next-token loss over consecutive non-overlapping blocks of the held-out stream."""
    model.eval()
    n = (len(tokens) - 1) // block
    if max_blocks:
        n = min(n, max_blocks)
    total, count = 0.0, 0
    for i in range(0, n, batch):
        idx = range(i, min(i + batch, n))
        x = torch.from_numpy(np.stack([tokens[j * block:j * block + block + 1] for j in idx]).astype(np.int64)).to(device)
        with torch.autocast(device.type, dtype=dtype, enabled=dtype != torch.float32):
            out = model(input_ids=x[:, :-1], labels=x[:, :-1].clone())
        # HF shifts labels internally, so passing inputs as labels scores tokens 1..block-1.
        total += out.loss.float().item() * len(idx)
        count += len(idx)
    model.train()
    return total / max(count, 1)


def lr_at(step, cfg):
    warm, total, peak, floor = cfg["warmup_steps"], cfg["max_steps"], cfg["lr"], cfg["lr"] * cfg.get("min_lr_ratio", 0.1)
    if step < warm:
        return peak * (step + 1) / warm
    p = min(1.0, (step - warm) / max(1, total - warm))
    return floor + 0.5 * (peak - floor) * (1 + math.cos(math.pi * p))


def train(model, cfg, data_dir, out_dir, device, dtype=torch.float32, log=print):
    os.makedirs(out_dir, exist_ok=True)
    train_tok, held_tok = load_tokens(data_dir, "train"), load_tokens(data_dir, "heldout")
    # extra held-out streams scored at every eval, e.g. ["heldout_tinystories"] -> rec["heldout_tinystories_loss"]
    extra = {name: load_tokens(data_dir, name) for name in cfg.get("extra_eval", [])}
    best = {"loss": float("inf"), "step": None, "state": None}
    block, bs, accum = cfg["block_size"], cfg["batch_size"], cfg.get("grad_accum", 1)
    tokens_per_step = block * bs * accum
    if cfg.get("epochs"):  # size the run from the data, so a bigger export needs no config edit
        cfg["max_steps"] = max(1, math.ceil(cfg["epochs"] * len(train_tok) / tokens_per_step))
    if cfg.get("warmup_ratio") is not None:
        cfg["warmup_steps"] = max(1, round(cfg["warmup_ratio"] * cfg["max_steps"]))
    log(f"train {len(train_tok):,} tokens, heldout {len(held_tok):,}; {tokens_per_step:,} tokens/step, "
        f"{cfg['max_steps']} steps = {cfg['max_steps'] * tokens_per_step / len(train_tok):.2f} epochs")
    decay = [p for n, p in model.named_parameters() if p.requires_grad and p.dim() >= 2]
    no_decay = [p for n, p in model.named_parameters() if p.requires_grad and p.dim() < 2]
    opt = torch.optim.AdamW([{"params": decay, "weight_decay": cfg.get("weight_decay", 0.1)},
                             {"params": no_decay, "weight_decay": 0.0}],
                            lr=cfg["lr"], betas=(0.9, 0.95), eps=1e-8)
    rng = np.random.default_rng(cfg.get("seed", 0))
    it = batches(train_tok, block, bs, rng)
    metrics = open(os.path.join(out_dir, "metrics.jsonl"), "w")

    def record(step, train_loss, t0):
        held = evaluate(model, held_tok, block, bs, device, dtype, cfg.get("eval_max_blocks"))
        rec = {"step": step, "tokens_seen": step * tokens_per_step, "train_loss": train_loss,
               "heldout_loss": held, "heldout_ppl": math.exp(min(held, 50))}
        for name, toks in extra.items():
            rec[f"{name}_loss"] = evaluate(model, toks, block, bs, device, dtype, cfg.get("eval_max_blocks"))
        rec["elapsed_s"] = round(time.time() - t0, 1)
        if cfg.get("keep_best") and held < best["loss"]:
            best.update(loss=held, step=step,
                        state={k: v.detach().to("cpu", copy=True) for k, v in model.state_dict().items()})
        metrics.write(json.dumps(rec) + "\n"); metrics.flush()
        log(f"step {step:5d}  train {train_loss if train_loss is None else round(train_loss, 4)}  "
            f"heldout {held:.4f} (ppl {rec['heldout_ppl']:.1f})  "
            + "".join(f"{n} {rec[n + '_loss']:.4f}  " for n in extra) + f"{rec['elapsed_s']}s")
        return rec

    t0 = time.time()
    model.train()
    last = record(0, None, t0)
    running = None
    for step in range(1, cfg["max_steps"] + 1):
        for g in opt.param_groups:
            g["lr"] = lr_at(step - 1, cfg)
        loss_acc = 0.0
        for _ in range(accum):
            x = next(it).to(device)
            with torch.autocast(device.type, dtype=dtype, enabled=dtype != torch.float32):
                loss = model(input_ids=x[:, :-1], labels=x[:, :-1].clone()).loss / accum
            loss.backward()
            loss_acc += loss.item()
        torch.nn.utils.clip_grad_norm_(model.parameters(), cfg.get("grad_clip", 1.0))
        opt.step(); opt.zero_grad(set_to_none=True)
        running = loss_acc if running is None else 0.9 * running + 0.1 * loss_acc
        if step % cfg.get("log_every", 10) == 0 and step % cfg["eval_every"] != 0:
            log(f"step {step:5d}  train {running:.4f}  lr {lr_at(step - 1, cfg):.2e}  {time.time() - t0:.0f}s")
        if step % cfg["eval_every"] == 0 or step == cfg["max_steps"]:
            last = record(step, running, t0)
    metrics.close()
    if cfg.get("keep_best") and best["state"] is not None:
        # Overfitting runs: hand back the weights from the eval with the lowest held-out loss.
        model.load_state_dict(best["state"])
        log(f"keep_best: restored step {best['step']} (heldout {best['loss']:.4f})")
        last = dict(last, best_step=best["step"], best_heldout_loss=best["loss"])
    return last
