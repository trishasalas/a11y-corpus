# Database

`wcag.sqlite` is a regenerable build artifact. Source files and pinned upstream
repos are the truth; nothing in the database is edited by hand.

```
python3 ingest/load.py          # fetch sources at pinned SHAs, rebuild everything, validate
python3 ingest/load.py --no-fetch
python3 ingest/fetch.py --check # are the cached sources at the SHAs in sources.toml?
python3 ingest/validate.py      # re-run checks, rewrite validation_report.md
python3 export.py               # exports/ (plain, packed, term exposure) + exports_manifest.json
python3 -m pytest ../tests      # renderer, resolver and adapter tests (no network)
```

Requirements: `pip install -r requirements.txt`.

Design: `../docs/superpowers/specs/2026-10-04-wcag-corpus-design.md`.

## Layers

**Spine** — `build_db.py` from `../source/wcag2.2.json` (the published W3C
`wcag.json`) and `../source/arrm-wcag-sc.csv`. principle → guideline →
criterion, with situation, criterion_note, criterion_version, technique
(ID + title), technique_sc, technique_group, term, role, sc_role, convention,
source_meta. The modeling decisions are commented in `schema.sql`: normativity
is structural; version applicability is literal, not derived; the normative
`situation` rows and the non-normative `technique_group` situations are kept
apart on purpose.

**Documents** — `ingest/` loads verbatim W3C text on top of the spine:

| doc_type | ring | from | one document per |
|---|---|---|---|
| `spec-sc`, `spec-term` | 1 | `wcag2.2.json` | success criterion / glossary term (normative) |
| `understanding` | 1 | `w3c/wcag` `understanding/` | SC, plus the topic pages (conformance, intro, …) |
| `technique` | 1 | `w3c/wcag` `techniques/` | technique, including obsolete ones (`status='obsolete'`) |
| `act-rule` | 2 | `w3c/wcag-act-rules` `content/rules/` | rule (`index.md` → current, else `proposed.md` → proposed) |
| `aria-spec` | 3 | `w3c/aria` `index.html` | role, state or property (deprecated → obsolete) |
| `apg` | 3 | `w3c/aria-practices` `content/patterns`, `content/practices` | pattern or practice page |
| `apg-example` | 3 | `w3c/aria-practices` `content/patterns/*/examples/` | example widget: prose, its HTML, CSS and JS as fenced code |
| `html-aria` | 3 | `w3c/html-aria` `index.html` | HTML element entry |

Each document is split into ordered `section` rows (`kind` = brief, intent,
description, tests, expectation, …) holding both the untouched `raw_html` and
`text` rendered to clean Markdown by one shared renderer. Every hyperlink in the
source becomes a `link` row with `char_start`/`char_end` into `section.text`
and a resolved `(target_kind, target_id)`: `term`, `sc`, `technique`,
`understanding`, `act`, `aria`, `document`, `external`, or `unresolved`. The
span invariant — `text[char_start:char_end] == anchor_text` — is asserted for
every link at build time.

`doc_relation` holds structural (non-inline) relations: understanding *explains*
SC, ACT rule *tests* SC / technique, spec document *defines* SC / term, ARIA
spec document *defines* its role or attribute, APG pattern / example
*implements* roles (and an example its pattern), html-aria element *maps* to its
implicit role.
`act_test_case` holds every passed / failed / inapplicable example from every
rule, with its code and its hosted test-page URL.

`term_alias` holds W3C's own alternate names for each glossary term, from
`<dfn data-lt="...">` in `guidelines/terms/` (plurals, hyphenations, synonyms).

**Derived** — `term_mention` is never W3C text. `linked=1` rows are expert
references to glossary terms: the `<a href="…#dfn-x">` links in the SC text and
definitions, and the href-less `<a>term</a>` markup W3C authors use in
Understanding and technique pages (the published site resolves those by text at
build time; the ingest does the same). `linked=0` rows are case-insensitive
whole-word surface matches of each term's names and aliases across all sections
(noisy for short terms like *text* and *target*; filter by term or by `linked`
as the question requires).

`term_generic` flags glossary terms named by everyday words and ARIA roles that
share an HTML element's name; report their surface matches separately.

## Known limits

- Authors mark glossary references in Understanding and technique pages
  sparingly (about 145 across all pages), so most term mentions are surface
  matches (`linked=0`), not expert links.
- `technique` documents exist for 133 techniques that are not in `wcag2.2.json`
  (93 obsolete, the rest unassociated with any SC); their `tech_id` is NULL.
- Ring 4 (WAI tutorials) and WCAG-EM are not built yet (later, per the spec).
- The ARIA source is the editor's draft (`w3c/aria` main), so a few roles are
  newer than the ARIA 1.2 Recommendation.
- Fence languages on technique examples without a W3C label are inferred by a
  heuristic (`render.guess_lang`).
- `mix.py` and `prep_sources.py` (WikiText-2, MDN and code mixes) are on hold and
  not part of v1. The MDN parts need a fresh mdn/content clone: the old snapshot
  they read was removed from the repo.

`validation_report.md` is rewritten on every build and is the record of what a
given build contains: document counts by ring/type/status, section kinds,
coverage gaps, link resolution, ACT coverage per SC, and term exposure.
