# Training

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/trishasalas/a11y-corpus/blob/main/train/colab.ipynb)

`colab.ipynb` runs everything below on a Colab GPU and saves results to Google
Drive (`MyDrive/a11y-corpus-runs/`). The toy model runs on any GPU; OLMo 1B needs
an A100 or L4 runtime (about 22 GB or more).

Trains models on the curated corpus. Reads `exports/corpus_plain.jsonl`
(from `database/export.py`) and never changes it.

```
pip install -r train/requirements.txt
python3 database/ingest/load.py && python3 database/export.py   # build the DB and the plain export
python3 train/prepare.py                                         # tokenize -> train/data/pythia
python3 train/toy.py --config train/configs/toy-smoke.json       # 3-minute CPU smoke run
python3 train/toy.py                                             # 49M-param toy model, ~75 min on CPU
python3 train/prepare.py --tokenizer allenai/OLMo-1B-0724-hf --out train/data/olmo
python3 train/olmo_cpt.py --smoke                                # checks the OLMo path on CPU, no download
python3 train/olmo_cpt.py                                        # real run, needs a GPU: see PLAN-olmo1b.md
python3 train/olmo_cpt.py --revision step20000-tokens83B         # start from an early OLMo checkpoint: see CHECKPOINTS.md
```

| file | what it does |
|---|---|
| `prepare.py` | export → `train.bin` / `heldout.bin` (uint16 ids, end-of-text after each document) + `meta.json` with real token counts per document. The export's `split` field picks the file, so every model is scored on the same 34 held-out documents. |
| `loop.py` | shared loop: random blocks, AdamW, warmup + cosine, grad accumulation, full held-out eval; one JSON line per eval in `metrics.jsonl`. |
| `toy.py` | a small GPT-NeoX (Pythia architecture) from scratch; saves a Hugging Face folder, `run.json`, `samples.txt`. |
| `olmo_cpt.py` | continued pretraining of OLMo 1B (full fine-tune). Step 0 is the base model's held-out loss. |
| `CHECKPOINTS.md` | which early OLMo 1B checkpoints exist, when models learn grammar, and which to try. |
| `prepare_mix.py` | one SC's export (`database/export.py --sc 1.1.1`) plus a share of TinyStories → `train/data/sc-<sc>-ts<mix>`; holds out a fixed share of each doc type and 100 stories, so loss on the SC and on plain English are scored separately. |
| `probe.py` | minimal-pair probe: does the model give the right sentence a higher probability than a near-identical wrong one? Pairs in `probes/`. |
| `colab.ipynb` | the Colab notebook: clone, build the corpus, tokenize, train both models, plot, sample. |
| `configs/` | `toy-smoke.json`, `toy.json`, `toy-1.1.1.json`, `toy-1.1.1-ts70.json`, `toy-3sc-ts15.json`, `toy-3sc-ts70.json`, `toy-stories-only.json`, `olmo1b.json`; override any key with `--set key=value`. |

## One success criterion: WCAG 1.1.1 plus TinyStories

```
python3 database/export.py --sc 1.1.1                                   # 56 docs, ~72k tokens
python3 train/prepare_mix.py --tinystories TinyStories-valid.txt         # 15% TinyStories
python3 train/prepare_mix.py --tinystories TinyStories-valid.txt --mix 0.7
python3 train/toy.py --config train/configs/toy-1.1.1.json               # ~20 min on 4 CPU cores
python3 train/toy.py --config train/configs/toy-1.1.1-ts70.json          # same steps, 70% stories
python3 train/prepare_mix.py --tinystories TinyStories-valid.txt --stories-only 250000   # control
python3 train/toy.py --config train/configs/toy-stories-only.json
python3 train/probe.py train/runs/toy-1.1.1 train/runs/toy-1.1.1-ts70 train/runs/toy-stories-only

# three SCs: export each, then prepare both mixes (toy-3sc-ts15.json / toy-3sc-ts70.json)
python3 database/export.py --sc 1.3.1 && python3 database/export.py --sc 4.1.2
python3 train/prepare_mix.py --sc 1.1.1,1.3.1,4.1.2 --tinystories TinyStories-valid.txt [--mix 0.7]
python3 train/probe.py --probes train/probes/three-sc.json train/runs/toy-3sc-ts15 train/runs/toy-3sc-ts70
```

`TinyStories-valid.txt` is from the Hugging Face dataset `roneneldan/TinyStories`
(19,447,282 bytes, SHA-256 `94e43181…8cb38b4`). `prepare_mix.py` records the
hash it used in `meta.json`. Results and what the models learned: `RESULTS-1.1.1.md`.

Tokenizer: Pythia's (GPT-NeoX-20B BPE), as the spec asks. OLMo 1B uses the same
BPE plus three PII placeholder tokens, and ends documents with id 50279 instead
of 0, so prepare a separate `train/data/olmo` for it; `olmo_cpt.py` refuses data
tokenized with the wrong end-of-text id.

`data/` and `runs/` are gitignored.
