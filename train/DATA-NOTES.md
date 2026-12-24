# Data notes from the first training runs

Checked 2026-12-24 against `exports/corpus_plain.jsonl` built from `curate` @ c745468
(wcag @ 1c963c2e, wcag-act-rules @ 72ae7209), default flags (rings 1-2, status current).
These are reports for whoever owns the export; the training code does not work around them.

**Update, same day:** the database thread reports problems 1 to 4 fixed on branch
`claude/project-thread-qozida` (not yet merged into `curate`): template tags expanded,
a Techniques section rebuilt from `technique_sc`, the duplicate seizures page skipped, and
proposed ACT rules plus ring 3 (ARIA) exported by default. Its export is 1,217 documents,
1,825 chunks, 1,581,960 tokens. Re-check these numbers after it merges.

## Size

765 documents, 2.78M chars, **670,064 Pythia tokens** (4.15 chars/token).

| doc_type | docs | tokens |
|---|---|---|
| technique | 433 | 309,393 |
| act-rule | 37 | 190,296 |
| understanding | 108 | 149,946 |
| spec-term | 101 | 10,219 |
| spec-sc | 86 | 10,210 |

Median document 530 tokens; 81 are under 50 tokens (mostly glossary terms and
one-line SCs), 162 over 1,024, 63 over 2,048 (largest: ACT rule 09o5cg, 10,412).

## Problems

1. **Template code left in Understanding pages (92 of 108).** The text keeps
   Eleventy tags the W3C site fills in at build time: 87 ×
   `{% include "understanding/techniques.html" %}`, 86 × `{% # Data for associated
   techniques is defined in ... %}`, 72 × `{{ versionDecimal }}`, 42 image includes
   such as `{% include "./img/1.4.3-1.4.6-stylized-text.svg" %}`, and a few more.
   A model trained on this learns to emit them.
2. **Understanding pages have no Techniques section.** That include is where the
   published page lists the sufficient, advisory and failure techniques, so the
   exported Understanding text never names them (e.g. `understanding:contrast-minimum`
   has no G18). The links exist in `technique_sc`, so the export could render
   that section from the database in place of the tag.
3. **One duplicate.** `understanding:seizures` and
   `understanding:seizures-and-physical-reactions` have identical text.
4. **Most ACT rules are left out.** Only 37 of 94 rules are `current`; 50 are
   `proposed` and 7 obsolete. ACT is already 28% of tokens because test cases carry
   HTML code. Including proposed rules is a corpus decision, not a training one.
5. **Small held-out set.** The 95/5 split gives 34 documents, 21,457 tokens,
   with one ACT rule, so held-out loss is noisy and mostly measures techniques.
6. Long documents are not chunked at section boundaries yet (spec §6
   `--context-tokens`); training splits them at arbitrary block edges instead.
