# Why do the toy models think an image with alt text fails?

This follows up `RESULTS-1.1.1.md`, which found that every model trained on
1.1.1 prefers "fails" in sentences such as "this image has an alt, so it
passes". The aim is to find which part of the data causes that, one change at a
time. The test model is the same one each time: `toy-1.1.1-ts70` (1.1.1 with
70% TinyStories, 716 steps). The ACT rules stay in the corpus whole.

The position being taught is an auditing interpretation chosen for this
project: a decorative image with alt text should rarely fail, unless the alt
text is incorrect (filler such as "spacer", a file name, or text that is
wrong). See `samples/README.md` for how this relates to the W3C wording.

## The probe

`probes/decorative-alt.json` has 20 sentence pairs. In 19 of them, the right
and wrong sentences differ only in "passes" and "fails" (or "correct" and "a
failure"). In 11 of those 19, "passes" is the right answer, and in 8 it is
"fails". So a model that always says "fails" scores 8, and one that always says
"passes" scores 11. The pairs use objects that the authored samples never
mention (borders, leaves, ribbons, logos, QR codes, …).

`probe.py` also prints a **lean**: the average log-probability of the "pass"
sentence minus the "fail" sentence. A positive lean means the model leans
toward "passes", and a negative lean means it leans toward "fails".

## Baseline (the PR 8 models)

| model | "passes" is right | "fails" is right | lean |
|---|---|---|---|
| `toy-1.1.1` (15% stories) | 1 / 11 | 8 / 8 | −15.1 |
| `toy-1.1.1-ts70` | 2 / 11 | 8 / 8 | −11.8 |
| `toy-3sc-ts15` | 3 / 11 | 8 / 8 | −5.8 |
| `toy-stories-only` (control) | 9 / 11 | 0 / 8 | +3.2 |

The trained models almost always say "fails", and the control almost always
says "passes". Neither one is judging the image.

## Step 1: remove the Passed/Failed Example headings (no new samples)

The guess was that ACT's many "Passed Example" and "Failed Example" headings
taught the model that test cases fail. Counting first showed that they are
already balanced in 1.1.1: 33 passed and 31 failed test cases, and 80 against
76 heading words. To test the guess anyway, `prepare_mix.py
--strip-outcome-headings` deletes all 200 Passed/Failed/Inapplicable headings
from the ACT rules in the training text. Every other part of the rules stays.
The stories and the held-out docs are the same as before.

| model | "passes" is right | "fails" is right | lean | 1.1.1 held-out loss |
|---|---|---|---|---|
| `toy-1.1.1-ts70` (headings kept) | 2 / 11 | 8 / 8 | −11.8 | 2.82 |
| `toy-1.1.1-ts70-nohead` (headings removed) | 1 / 11 | 8 / 8 | −12.3 | 3.01 |

**Removing the headings changed nothing.** The lean stayed at about −12. The
held-out loss rose a little because the held-out ACT rule still has its
headings, which this model never saw. The original 15 probe pairs also scored
the same (12 of 15).

What does line up with the lean is how often each verb appears in the training
text:

| training text | "passes" | "fails" | lean |
|---|---|---|---|
| 1.1.1 + 70% stories | 1 | 17 | −11.8 |
| stories only | 2 | 0 | +3.2 |

In the 1.1.1 text, "fails" appears in rules and techniques ("fails this success
criterion", "Failure of Success Criterion 1.1.1 due to…"). "Passes" almost never
appears, because W3C writes "passed" as an outcome label, not as a verb in a
sentence. So the model has learned that "image … alt … ___" is followed by
"fails". That fits the counts but hasn't been tested yet: step 2 adds sentences
that use "passes".

## Step 2: add the authored samples (nothing removed)

**Prediction, written before the run (2026-12-28):** pass cases rise from 2 to
about 6 to 8 of 11, mostly the ones that look like the samples (decorative +
empty alt, decorative + short accurate alt), while the CSS gradient, the
diagram and "img has alt, so it passes the rule" stay wrong. Fail cases stay
at 6 or 7 of 8, and the logo with wrong alt is the most likely to flip. The lean
moves from −12 to between −3 and +3. The 1.1.1 held-out loss stays near 2.8.
The likely shortcut is "decorative → passes unless a filler word is near".

Step 2 adds the 50 authored decorative-image samples (`samples/decorative-alt.jsonl`,
about 4.3k tokens, 2% of the training text) to the same setup, with nothing
removed. The samples use "passes" and "fails" about equally.

| model | "passes" is right | "fails" is right | lean | 1.1.1 held-out | story held-out |
|---|---|---|---|---|---|
| `toy-1.1.1-ts70` (PR 8) | 2 / 11 | 8 / 8 | −11.8 | 2.82 | 3.65 |
| `toy-1.1.1-ts70-decor` (+ samples) | 6 / 11 | 6 / 8 | −0.5 | 2.81 | 3.65 |
| `toy-stories-only` (control) | 9 / 11 | 0 / 8 | +3.2 | 11.7 | 3.35 |

**The prediction held on the numbers.** Pass cases rose to 6 (predicted 6 to
8), fail cases fell to 6 (predicted 6 or 7), the lean moved to −0.5 (predicted
−3 to +3), and the held-out loss didn't change. The CSS gradient and "img has
an alt, so it passes the rule" stayed wrong, as predicted.

**It got the details wrong.** The shortcut predicted was "decorative → passes
unless a filler word is near". That isn't what happened. The two fail cases
that flipped were filler alt ("graphic" on a decorative badge) and a file name
as alt. Both are exactly the cases the samples teach as failures. The logo with
wrong alt, which was predicted to flip, stayed right.

**The most important number is the size of each preference, not the score.**
Before the samples, the model preferred one answer by 10 to 20 log-points per
pair. After the samples, almost every pair is within ±2. The average preference
is +0.8 on the fail-right pairs and −0.3 on the pass-right pairs, which is close
to zero for both. The samples **cancelled the model's prior for "fails" rather
than teaching it when an image passes**. It is now unsure about every image,
which is better than being confidently wrong, but it is not judging the image.
With margins this small, the 12 of 20 score is close to a coin toss.

Other things the samples did:

- **They show up word for word in its writing.** Prompted with "The alt
  attribute", it continued with the template: "…so assistive technologies
  ignore it. It passes Success Criterion 1.1.1." followed by
  `<img src="/images/floorplan.png" …>`, which is a file name from the samples.
  Fifty templated samples read about 14 times each are easy to memorize.
- **They didn't hurt the rest.** The 1.1.1 held-out loss (2.81), the story loss
  (3.65) and the original 15 probe pairs (12 of 15) all stayed the same.

What this suggests: the bias comes from word frequency, as step 1 suggested.
Adding the missing verb removes the bias. Fifty samples are not enough for a
model this small to learn the rule behind the verb. Step 3 in the plan (both
changes together) is likely to look like step 2, since step 1 changed nothing.
