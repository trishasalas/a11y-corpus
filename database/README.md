# Database

`wcag.sqlite` is a regenerable build artifact. Source files and pinned upstream
repos are the truth; nothing in the database is edited by hand.

```
python3 ingest/load.py          # fetch sources at pinned SHAs, rebuild everything, validate
python3 ingest/load.py --no-fetch
python3 ingest/fetch.py --check # are the cached sources at the SHAs in sources.toml?
python3 ingest/validate.py      # re-run checks, rewrite validation_report.md
```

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

Each document is split into ordered `section` rows (`kind` = brief, intent,
description, tests, expectation, …) holding both the untouched `raw_html` and
`text` rendered to clean Markdown by one shared renderer. Every hyperlink in the
source becomes a `link` row with `char_start`/`char_end` into `section.text`
and a resolved `(target_kind, target_id)`: `term`, `sc`, `technique`,
`understanding`, `act`, `aria`, `document`, `external`, or `unresolved`. The
span invariant — `text[char_start:char_end] == anchor_text` — is asserted for
every link at build time.

`doc_relation` holds structural (non-inline) relations: understanding *explains*
SC, ACT rule *tests* SC / technique, spec document *defines* SC / term.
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

## Known limits

- Authors mark glossary references in Understanding and technique pages
  sparingly (about 145 across all pages), so most term mentions are surface
  matches (`linked=0`), not expert links.
- `technique` documents exist for 133 techniques that are not in `wcag2.2.json`
  (93 obsolete, the rest unassociated with any SC); their `tech_id` is NULL.
- The ARRM CSV in `../source/` was reconstructed from the previous database
  build, not re-exported from W3C; `sc_role` carries several codes per role
  for some SCs and should be checked against upstream before it is relied on.
- Rings 3–4 (ARIA spec, APG, html-aria, WAI tutorials) and the exports in §6 of
  the spec are not implemented yet.

`validation_report.md` is rewritten on every build and is the record of what a
given build contains: document counts by ring/type/status, section kinds,
coverage gaps, link resolution, ACT coverage per SC, and term exposure.
