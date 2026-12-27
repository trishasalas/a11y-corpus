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

## Next

Step 2 adds 50 authored decorative-image samples (`samples/decorative-alt.jsonl`,
about 4.3k tokens) to the same setup, with nothing removed. They use "passes"
and "fails" about equally. If the lean moves toward zero and the pass cases
improve, while the fail cases stay right, the samples taught the distinction.
If every answer just flips to "passes", they only taught the word.
