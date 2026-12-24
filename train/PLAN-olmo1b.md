# Plan: continued pretraining of OLMo 1B on the corpus

Status: draft, 2026-12-24. Hardware not chosen yet, so this targets one 24 to
48 GB CUDA GPU, with notes for a Mac. Nothing here has run on real OLMo weights;
`olmo_cpt.py --smoke` has run the same code path on CPU with a random 2-layer OLMo.

## Model

`allenai/OLMo-1B-0724-hf` (1.2B params, trained on about 3T tokens). It uses the
GPT-NeoX-20B BPE, the same vocabulary as the Pythia tokenizer the spec names, so
token counts and the toy model stay comparable. Alternatives:

- `allenai/OLMo-1B-hf` (Feb 2024): same tokenizer, and publishes about 330
  intermediate training checkpoints as revisions, from 4B tokens on. Start from
  one with `olmo_cpt.py --revision step20000-tokens83B`; `CHECKPOINTS.md` says
  which to try and why. The July 2024 model has no such checkpoints.
- OLMo 2 1B: a different, 100k-token vocabulary. It would need `prepare.py` to
  write uint32 ids and would break comparability with Pythia counts. Not v1.

## Data

The plain export, rings 1 and 2, current status: 765 documents, 670k Pythia
tokens (649k train, 21k held-out in 34 documents). Measured chars per token is
4.15, so the export's "~chars/4" estimate is close. ARIA (ring 3) is being added
in another thread. Its pending export (rings 1-3, proposed ACT rules included,
template tags fixed) is 1,217 documents and about 1.58M tokens, split into
2,048-token chunks; `prepare.py` rejoins each document's chunks before training.
Re-run `export.py` and `prepare.py` when it lands; the step count follows the data.

## Settings (`configs/olmo1b.json`)

| setting | value | why |
|---|---|---|
| block size | 2048 | OLMo 1B's original context; most documents fit (63 of 765 are longer and get split across blocks) |
| tokens per step | 32,768 (4 × 2048 × accum 4) | 20 to 50 steps per epoch, enough for warmup and decay |
| epochs | 3 (60 steps at 0.67M tokens, about 145 at 1.58M) | small domain corpus; watch held-out loss and stop earlier if it turns up |
| learning rate | 2e-5 peak, warmup over the first 10% of steps, cosine to 2e-6 | the usual range for continued pretraining of an already-decayed model is 1e-5 to 5e-5 |
| weight decay | 0 | short run on a finished model |
| precision | fp32 weights and AdamW states, bf16 autocast | stable at low learning rates |
| gradient checkpointing | on | keeps activations small enough for 24 GB |

## Hardware and time (estimates, not measured)

Memory for a full fine-tune: about 19 GB for weights, gradients and AdamW
states, plus a few GB of activations with checkpointing.

| hardware | fits? | rough time for 3 epochs of 0.67M tokens (double it for 1.58M) |
|---|---|---|
| A100 / H100 40 to 80 GB | comfortably | under 10 minutes |
| A10G / L4 / RTX 4090 24 GB | tight; use `--set batch_size=2 grad_accum=8` | 15 to 30 minutes |
| Apple Silicon, MPS | needs 48 GB+ unified memory (fp32 only) | roughly 1 to 2 hours |
| 16 GB GPU or Mac | no full fine-tune | would need LoRA, not written yet |

Colab: `train/colab.ipynb` does all of this on an A100 or L4 runtime (Colab Pro);
the free T4 has 16 GB and no bf16, so it can only run the toy model. Any other
single rented GPU (Hugging Face Jobs, RunPod, Lambda) works too; the run
is short, so per-hour cost matters more than speed.

## How to run

```
git clone -b <branch> https://github.com/trishasalas/a11y-corpus && cd a11y-corpus
pip install -r train/requirements.txt beautifulsoup4 lxml markdown-it-py pyyaml
python3 database/ingest/load.py && python3 database/export.py
python3 train/prepare.py --tokenizer allenai/OLMo-1B-0724-hf --out train/data/olmo
python3 train/olmo_cpt.py            # writes train/runs/olmo1b-cpt/{metrics.jsonl,run.json,model}
```

Step 0 in `metrics.jsonl` is the base model's held-out loss, the number to beat.

## Open items

- Forgetting: add a general-text perplexity check (WikiText-2 test set) before
  and after. WikiText-2 is on hold as a training mix, but it is still useful as
  an eval.
- Save the best checkpoint by held-out loss, not only the last one.
- The held-out set is 34 documents, mostly techniques; a per-doc-type breakdown
  would make the loss easier to read.
- Wait for the database thread's export fixes (see `train/DATA-NOTES.md`) to
  merge into `curate` before the real run.
