# Starting OLMo 1B from an early checkpoint

Goal: start continued pretraining from a version of OLMo that has already
learned English grammar and syntax, but has not yet read much (possibly wrong)
accessibility text from the web. Checked 2026-12-24.

## Which OLMo 1B models have checkpoints

| model | checkpoints you can load with `revision=` | tokenizer | usable here? |
|---|---|---|---|
| `allenai/OLMo-1B-hf` (Feb 2024, 3.09T tokens) | about 330, from `step1000-tokens4B` to `step738020-tokens3094B` | same as our `train/data/olmo` (end-of-text 50279, 50,304 vocab) | **yes, this one** |
| `allenai/OLMo-1B-0724-hf` (July 2024, current default) | none; the card still says "coming soon" and `step1000-tokens4B` does not exist | same | final model only |
| `allenai/OLMo-1B` (Feb 2024, original format) | same checkpoints | same | needs the old `hf_olmo` package; use the `-hf` copy instead |
| `allenai/OLMo-2-0425-1B-early-training` | every 1,000 steps for the first 37,000 (to about 78B tokens) | different, 100k vocab | not without re-tokenizing (uint32 ids) |

Each OLMo 1B step is about 4.2 million tokens. The early checkpoints of
`OLMo-1B-hf` are: every 1,000 steps from 1,000 to 5,000 (4B to 20B tokens),
every 1,000 from 10,000 to 18,000 (41B to 75B), 20,000, 30,000, 40,000, 50,000
(83B to 209B), then most thousands to step 117,850 (494B). After that there is
a gap until step 330,000 (1,383B). The full list:
`huggingface_hub.list_repo_refs("allenai/OLMo-1B-hf")`.

## When do models learn grammar?

Short answer: very early, within the first few billion tokens, long before they
learn facts.

- Zhang et al. 2021, [When Do You Need Billions of Words of Pretraining Data?](https://aclanthology.org/2021.acl-long.90):
  models pick up most syntactic and semantic features from 10M to 100M words;
  factual and commonsense knowledge needs billions.
- Chen et al. 2023, [Sudden Drops in the Loss](https://arxiv.org/abs/2309.07311):
  in BERT, grammar (BLiMP scores) appears suddenly, in one short phase around
  steps 20k to 30k, which is roughly 3 to 4 billion tokens at its batch size.
- [ZhoBLiMP](https://arxiv.org/abs/2411.06096) (2024, Chinese grammar tests): Pythia-style
  models from 14M to 1.4B parameters gain most of their grammar between 100M and
  1B tokens and level off after about 1B.
- Sun et al. 2024, [Amuro & Char](https://arxiv.org/abs/2408.06663), which
  fine-tuned OLMo 1B checkpoints: fine-tuning `step1000` helped much less than
  fine-tuning later checkpoints (average gain 0.06 versus 0.15 at step 18,000
  and about 0.29 from step 342,000 on). So a model that has *just* learned
  grammar still learns poorly from a small dataset.
- Springer et al. 2025, [Overtrained Language Models Are Harder to Fine-Tune](https://arxiv.org/abs/2503.19206):
  for OLMo 1B, the final 3T model fine-tunes worse than its 2.3T checkpoint and
  forgets more. A reason not to insist on the final model either.

So OLMo 1B's grammar is probably in place by `step1000` (4B tokens), but the
model is still weak overall. Everything after that adds knowledge, and some of
that knowledge is accessibility advice of mixed quality.

## How much accessibility text has a checkpoint seen?

OLMo's training data (Dolma) was shuffled, so a checkpoint has seen about the
same *share* of every kind of text as its share of training:

| checkpoint | share of OLMo 1B's training |
|---|---|
| `step5000-tokens20B` | 0.65% |
| `step20000-tokens83B` | 2.7% |
| `step117850-tokens494B` | 16% |
| `main` (3,094B) | 100% |

So "before bad accessibility text is baked in" is really "how little of it".
There is no point before which it saw none.

Can Dolma tell us more? Yes, in principle. AI2 published OLMo's exact data order
and a script, `scripts/inspect_train_data.py` in
[allenai/OLMo](https://github.com/allenai/OLMo), that prints the documents in
any training batch. Grepping the batches up to a checkpoint for terms like
`aria-`, `WCAG` or `alt text` would count what it read. That means downloading
a slice of Dolma, so it is a project of its own and not needed to choose.

A cheaper check that needs nothing new: step 0 of every run is the starting
model's loss on our 34 held-out accessibility documents. Running step 0 for two
or three checkpoints shows directly how much each one already "knows" about this
kind of text.

## Recommendation for a 1.5M-token corpus

Our corpus is small: 1.50M training tokens, and 58% of it is ACT test cases and
APG example code. OLMo 1B has 1.2 billion parameters, about 800 per training
token, so it can memorize this corpus quickly. The 49M toy model already
overfit after about 8 passes, and larger models memorize faster
([Tirumala et al. 2022](https://arxiv.org/abs/2205.10770)). Too early a
checkpoint can't learn much from so little text; too late a checkpoint has read
the most web accessibility text.

| try | checkpoint | why |
|---|---|---|
| 1 | `step20000-tokens83B` | the middle option: grammar long settled, fluent enough to learn from a small corpus, only 2.7% of the web text seen |
| 2 | `step5000-tokens20B` | the earliest that is likely to work: well past grammar, very little knowledge; expect higher losses and a model that copies the corpus's style |
| 3 | `step117850-tokens494B` | a much more capable model that has still seen only 16% of training; the last checkpoint before the gap |

Also run `main` of `OLMo-1B-0724-hf` (no `--revision`) once as the baseline.

Practical tips:

- Watch held-out loss and keep the best step, not the last. With 3 passes over
  the data (about 145 steps) and an eval every 10 steps, you'll see where it
  turns up. One or two passes may be enough for the earlier checkpoints.
- These checkpoints were saved mid-training, while OLMo's own learning rate was
  still high, so they are a bit "rougher" than a finished model. The default
  learning rate here (2e-5) is fine to start with.
- Compare runs by their held-out loss, and by their loss on general text
  (WikiText-2, still an open item in `PLAN-olmo1b.md`) to see how much general
  English each one forgets.

## How to run

```
python3 train/olmo_cpt.py --revision step20000-tokens83B
# writes train/runs/olmo1b-cpt-step20000-tokens83B/
```

`--revision` switches the model to `allenai/OLMo-1B-hf`, because the July 2024
model has no checkpoints. The tokenized data in `train/data/olmo` works for
both: same tokenizer. In Colab, set `OLMO_REVISION` in the first code cell.
