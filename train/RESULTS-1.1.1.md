# What a tiny model learns from WCAG 1.1.1 (and 1.3.1, 4.1.2) plus TinyStories

Run 2026-12-26 on 4 CPU cores. Every run uses the same small model: a GPT-NeoX
(Pythia design) with 4 layers, width 256 and 4 attention heads. That is 28.9M
parameters, and 12.9M of them are the word-piece table. Dropout is 0.1. The
saved weights come from the evaluation with the lowest accessibility held-out
loss (`keep_best`), except for the stories-only control, which keeps its final
weights.

The questions were: does the mix matter, can a model this small sound coherent,
and what does its output look like?

## The data

| slice | docs | accessibility train tokens | held out (never trained on) |
|---|---|---|---|
| 1.1.1 | 56 | 62k (ACT rules 36k, techniques 22k, Understanding 4k, SC + glossary 1k) | 10 docs, 10k tokens |
| 1.1.1 + 1.3.1 + 4.1.2 | 176 (after removing shared docs) | 219k | 23 docs, 35k tokens |

The held-out docs are a fixed share of each doc type, picked by a hash of the
doc ID. The 1.1.1 SC text and its Understanding page are always trained on.
The same 100 TinyStories are held out in every run, so the story loss can be
compared across all of them. The stories come from `TinyStories-valid.txt`
(SHA-256 `94e43181…8cb38b4`).

"A dash" of TinyStories was read as 15% of training tokens. For 1.1.1 that is
only 51 stories. The comparison run uses 70%, which is 671 stories for 1.1.1.

## Results

Loss is the model's average surprise at each next word piece; lower is better.
For scale, an untrained model scores 10.9.

| run | stories | steps | best accessibility held-out | story held-out (saved weights) | probe score |
|---|---|---|---|---|---|
| `toy-1.1.1` | 15% (51) | 716 | **2.81** at step 360 | 5.91 | 13 / 15 |
| `toy-1.1.1-ts70` | 70% (671) | 716 | **2.81** at step 680 | **3.65** | 12 / 15 |
| `toy-3sc-ts15` | 15% (175) | 1260 | 2.91 at step 630 | 4.76 | 19 / 23 |
| `toy-3sc-ts70` | 70% (2,403) | 1260 | 2.90 at step 1230 (still falling) | **3.07** | 16 / 23 |
| `toy-stories-only` (control) | 100% (1,163) | 716 | 11.71 (worse than untrained) | 3.35 | 7 / 15 (11 / 23 on the three-SC set) |

The 1.1.1 and three-SC held-out sets are different documents, so 2.81 and 2.90
can't be compared directly.

![Loss curves](results-1.1.1/loss.png)

### 1. The stories decide whether the model writes English, and they cost the accessibility side nothing

The 15% and 70% models scored the same on 1.1.1 text they had never seen: 2.81
each. The story score is what moved. With only 51
stories, the 15% model learned them by heart. Its story loss reached its best
at step 140 and then got worse while its training loss kept falling. The 70%
model kept improving on stories it had never seen until the end.

> **15% stories:** Once upon a time there was a little boy named Timmy. Timmy wanted to be a warm dress. She said she saw a little bro. They never knew they had to be ignored.

> **70% stories:** Once upon a time, there was a little mouse named Tim. Timmy loved to play with his toys and play outside in the park. One day, Tim's mommy said that they had to play outside.

> **three SCs, 70% stories:** Once upon a time, there lived a little girl named Lily. She loved to play outside in the sunshine and play. One day, her mommy took a pretty red dress and asked her mommy if she could go for a trip to the store to make her feel better.

In the first sample, 1.1.1 leaks into the story ("they had to be ignored").

The control, trained only on stories, reached 3.35 on stories, and 11.7 on 1.1.1
text, which is worse than an untrained model. It has never seen Markdown, HTML
or words like "non-text", so it is confidently wrong about all of them.

### 2. 1.1.1 alone is memorized after about 20 passes

With 15% stories, 1.1.1 held-out loss was best at step 360, which is about 20
passes over the data. After that the training loss kept dropping, to 0.46,
while held-out loss rose. That gap is memorization: the model was reciting the
text it had read, not learning how 1.1.1 text works in general. Adding 1.3.1 and 4.1.2
(3.5 times the accessibility text) pushed the best point from step 360 to step 630.

### 3. It has the vocabulary and layout, not the meaning

Prompt "An image of a chart should have":

> **15% stories:** An image of a chart should have a short text alternative. The image itself is marked as an audio clip says, "image" for October. The animation shows how a tire. A text alternative describes how to include custom text alternative.

> **70% stories:** An image of a chart should have a text alternative for non-text content. ## Examples - H37 - H24 - G94 - H2 …

Prompt "## Failed Example 1" (three SCs, 15% stories):

> This `img` element has an accessible name which is not empty (`alt` attribute. `<img src="/test-assets/shared/w3c-logo.png" alt="W3C logo" alt="icon-biblioref" />`

The models copy the page layout well: headings, "Passed Example" and "Failed
Example" blocks, technique IDs, and test-asset URLs. The sentences start out
right ("should have a short text alternative") and then drift. The HTML is
shaped right but often invalid: here the `img` element has two `alt` attributes.

### 4. The probe: which sentence does the model find more likely?

`probe.py` gives each model pairs of sentences that differ by a word or two. One
is right and one is wrong. The model "picks" the one it gives the higher
probability. Pairs are in `probes/1.1.1.json` and `probes/three-sc.json`, and
the full table is in `results-1.1.1/probes.txt`.

The stories-only control matters most here, because it shows what a model gets
right with no accessibility text at all.

- **Not evidence of accessibility knowledge:** the control also prefers
  "Level A" over "Level AAA", `th` over `td` for header cells, and headings over
  bold text. Those wins come from word frequency and plain English. Grammar
  (word order, pronouns, tense) is right for every model, control included, so
  it comes from the stories.
- **Learned from the accessibility text:** the three quoted SC sentences, "a
  missing `alt` fails", "`alt="spacer"` is a failure", and "text alternatives
  help screen reader users". The control gets all of these wrong, and every
  model trained on 1.1.1 gets them right.
- **Wrong for every model:** "use an *empty* alt for decorative images" (they
  prefer "a long alt").
- **Made wrong by the data:** "this image has an alt, so it *passes*". The
  control gets this right, but every model trained on accessibility text
  prefers "fails". It is not because of the "Failed Example" headings: the
  1.1.1 ACT rules have 33 passed and 31 failed examples. The reason is that the
  verb "passes" never appears in the 1.1.1 text, while "fails" appears 19 times
  and "failure" 63 times (the F techniques are titled "Failure of Success
  Criterion…"). `RESULTS-decorative-alt.md` shows that removing the headings changes nothing.
- **Unreliable:** 4.1.2 `role="button"` versus `role="img"`, `label for` versus
  `label style`, image buttons and `aria-expanded`. Results flip between runs.

With 15 to 23 pairs, a difference of one to three points between trained runs is
noise. The gap to the control (7 of 15) is not.

## What this suggests

- **Mix:** for a model this small, plenty of stories gives readable English at
  no cost on accessibility text. A real "dash" (15%) is too few stories; they
  get memorized. If you want to keep stories small, use fresh stories each
  pass rather than repeating the same 51.
- **Size:** 1.1.1 on its own is enough to watch a model learn and then
  memorize, which makes it a good teaching slice. It is not enough to teach
  meaning. The three-SC slice gave the model more room before it started
  memorizing.
- **What the data teaches:** the model learns what is frequent. About half of
  1.1.1's tokens are ACT test cases, so it is fluent in test-case layout. The
  word "fails" is common and "passes" is absent, so it is biased toward "fails". The rule text people would want it to know
  (decorative images get an empty `alt`) appears too rarely to win.

## Reproduce

See "One success criterion" in `README.md`. Run files (metrics, samples, probe
results) for every run are in `results-1.1.1/`.
