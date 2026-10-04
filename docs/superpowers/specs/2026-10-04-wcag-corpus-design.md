# WCAG Curated Corpus — Design

**Date:** 2026-10-04
**Branch:** `curate`
**Status:** Approved in conversation; awaiting written-spec review

## 1. Purpose

Build a curated, relational corpus of W3C WCAG content for **continued
pretraining of small language models**. The corpus serves two uses:

1. **Knowledge (primary).** A small model should come to know the WCAG domain:
   its requirements, the techniques that satisfy or fail them, and the concepts
   they are defined in terms of.
2. **Instrument (secondary).** Because every document, relation, and term
   mention is recorded, the corpus supports interpretability work on how domain
   knowledge — including multi-word compound terms such as *keyboard interface*
   — is encoded. Compound terms are a probe for discovering knowledge, not the
   end goal.

WCAG is the test domain. Claims made from this corpus are about language models
and how they encode knowledge.

Fine-tuning / instruction data is explicitly **not** the target.

### Success criteria

- Every current WCAG 2.2 success criterion, Understanding document, and
  technique from upstream is present as verbatim text, pinned to a commit.
- The evaluative content (techniques, failures, ACT rules) is joined to the
  declarative content (SCs, situations, glossary terms) through queryable
  relations — both inline hyperlinks and structural relations.
- Training exports are produced by query from the database, never hand-edited,
  and are reproducible from pinned source SHAs.
- A validation report proves coverage, link resolution, and verbatim fidelity.

## 2. Starting point

- `database/wcag.sqlite`, built by `database/build_db.py` from
  `source/wcag2.2.json` (the published `wcag.json`) and the ARRM CSV. It holds
  the spine: principle → guideline → criterion, plus situation, criterion_note,
  technique (446, ID + title only), technique_sc (640), technique_group, term
  (101), role, sc_role, criterion_version, convention, source_meta.
- `criterion.content` stores raw HTML in which glossary links survive
  (`<a href="…#dfn-keyboard-interface" title="…">keyboard interface</a>`), but
  no table records them.
- `reference/` (91 MB, committed) is an old partial snapshot of many W3C repos;
  `training/corpus.jsonl` is an uncurated 80M-char chunked scrape, over half
  MDN. Both are superseded by this design but are **not** removed by it.

The spine schema and its modeling decisions (normativity is structural; version
applicability is literal; situations ≠ technique groups) are retained unchanged.

## 3. Schema additions

All new tables are added to `database/schema.sql`. The duplicate `source_meta`
definition under the "ARIA Rules" heading is removed.

```sql
CREATE TABLE document (
    doc_id       TEXT PRIMARY KEY,  -- 'understanding:keyboard', 'technique:F65',
                                    -- 'spec:sc:2.1.1', 'spec:term:dfn-functionality',
                                    -- 'act:5f99a7', 'apg:pattern:dialog-modal',
                                    -- 'aria:role:button', 'wai:tutorials/forms/labels'
    doc_type     TEXT NOT NULL,     -- spec-sc | spec-term | understanding | technique
                                    -- | act-rule | methodology | aria-spec | apg
                                    -- | html-aria | tutorial | edu
    ring         INTEGER NOT NULL,  -- 1 core | 2 evaluative | 3 implementation | 4 educational
    normative    INTEGER NOT NULL DEFAULT 0,  -- 1 only for spec-sc / spec-term
    status       TEXT NOT NULL,     -- current | obsolete | draft | proposed
    title        TEXT,
    url          TEXT,              -- canonical public URL (attribution)
    source_repo  TEXT NOT NULL,
    source_path  TEXT NOT NULL,
    source_sha   TEXT NOT NULL,
    sc_id        TEXT REFERENCES criterion(sc_id),   -- primary subject, if any
    tech_id      TEXT REFERENCES technique(tech_id)  -- primary subject, if any
);

CREATE TABLE section (
    section_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_id      TEXT NOT NULL REFERENCES document(doc_id),
    ord         INTEGER NOT NULL,
    anchor      TEXT,               -- source id as written: 'intent', 'procedure'
    kind        TEXT NOT NULL,      -- brief | intent | benefits | examples | description
                                    -- | applicability | expectation | tests | related
                                    -- | resources | body
    heading     TEXT,
    text        TEXT NOT NULL,      -- verbatim prose rendered to clean Markdown;
                                    -- links rendered as anchor text only (no URLs)
    raw_html    TEXT NOT NULL       -- untouched source fragment
);

CREATE TABLE link (
    link_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    section_id   INTEGER NOT NULL REFERENCES section(section_id),
    anchor_text  TEXT NOT NULL,
    href         TEXT NOT NULL,     -- raw, as written in source
    target_kind  TEXT NOT NULL,     -- term | sc | technique | understanding | aria
                                    -- | document | external | unresolved
    target_id    TEXT,              -- 'dfn-keyboard-interface', '2.1.1', 'H37',
                                    -- 'role:button', a doc_id, or NULL
    gloss        TEXT,              -- title= attribute when present
    char_start   INTEGER NOT NULL,  -- span in section.text
    char_end     INTEGER NOT NULL
);

-- Structural (non-inline) relations. technique↔SC stays in technique_sc.
CREATE TABLE doc_relation (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_id       TEXT NOT NULL REFERENCES document(doc_id),
    target_kind  TEXT NOT NULL,     -- sc | technique | aria | document
    target_id    TEXT NOT NULL,
    relation     TEXT NOT NULL,     -- explains | tests | implements | defines
    detail       TEXT               -- e.g. ACT 'secondary: less strict than this rule…'
);

-- DERIVED. Never W3C text. Built after load from link + surface matching.
CREATE TABLE term_mention (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    term_kind    TEXT NOT NULL,     -- glossary | aria
    term_id      TEXT NOT NULL,     -- 'dfn-keyboard-interface' | 'role:button'
    section_id   INTEGER NOT NULL REFERENCES section(section_id),
    char_start   INTEGER NOT NULL,
    char_end     INTEGER NOT NULL,
    linked       INTEGER NOT NULL,  -- 1 = from an expert link, 0 = surface match
    provenance   TEXT NOT NULL DEFAULT 'derived'
);
```

Rules:

- `section.text` contains only W3C text. Links render as their anchor text;
  code examples render as fenced code blocks with their language.
- Invariant: for every `link` and `term_mention`,
  `section.text[char_start:char_end]` equals the anchor/matched text.
- Obsolete-technology content (Flash, Silverlight, and anything upstream marks
  obsolete) is ingested with `status = 'obsolete'`, not dropped. Filtering is an
  export concern.
- The spec's own SC and glossary text become `spec-sc` / `spec-term` documents
  so their links are extracted by the same path as everything else.
  `criterion.content` and `term.definition` remain as-is.

## 4. Sources

Sources are cloned at pinned SHAs listed in `database/ingest/sources.toml`
into `.cache/sources/` (gitignored). No scraping.

| Ring | doc_type | Repo · path | Format |
|---|---|---|---|
| 1 | spec-sc, spec-term | `w3c/wcag` — `wcag.json` (refreshed into `source/wcag2.2.json`) | HTML fragments |
| 1 | understanding | `w3c/wcag` — `understanding/{20,21,22}/*.html`, plus topic pages in `understanding/` | sectioned HTML |
| 1 | technique | `w3c/wcag` — `techniques/<technology>/*.html` | templated HTML |
| 2 | act-rule | `w3c/wcag-act-rules` — `content/rules/<id>/index.md` (approved) or `proposed.md` (status `proposed`) | Markdown + YAML front matter |
| 2 | methodology | `w3c/wai-wcag-em` | Markdown |
| 3 | aria-spec | `w3c/aria` — `index.html`, one document per role / state / property | respec HTML |
| 3 | apg | `w3c/aria-practices` — `content/patterns/*/*-pattern.html`, `content/practices/**/*.html` | HTML |
| 3 | html-aria | `w3c/html-aria` — one document per element entry | respec HTML |
| 4 | tutorial, edu | `w3c/wai-website` — `pages/` (design-develop/tutorials, fundamentals incl. people-use-web, test-evaluate/easy-checks, standards-guidelines overviews, media-guide); English files only (skip `*.<lang>.md`) | Markdown |

Notes:

- `wai-tutorials`, `wai-people-use-web`, `wai-intro-wcag`, `wai-easy-checks` are
  archived upstream; their current content lives in `w3c/wai-website`.
- **Excluded from v1:** MDN, WCAG 3, COGA, mobile task-force notes, DPUB, UAAG,
  WCAG2ICT, translations, APG example widgets.
- **License:** all included sources are under the W3C Document License. Text is
  kept verbatim; anything added (derived tables, exports metadata) is marked as
  such. `document.url` + `source_sha` carry attribution.

### Structural relations captured in `doc_relation`

| From | Relation | To | Source of fact |
|---|---|---|---|
| understanding | explains | sc | file slug ↔ `criterion.slug` |
| act-rule | tests | sc | front matter `accessibility_requirements` keys `wcag20:` / `wcag21:` / `wcag22:` `<sc>`; `detail` holds the primary/secondary note |
| apg | implements | aria (role) | ARIA-spec role links in the pattern's "WAI-ARIA Roles, States, and Properties" section |
| spec-term | defines | term | glossary id |

## 5. Ingestion pipeline

```
sources.toml → fetch → adapter (per source) → render → resolve → load → validate
```

- **fetch** — clone/checkout each repo at its pinned SHA into `.cache/sources/`.
- **adapters** — one module per source (`wcag_understanding`, `wcag_technique`,
  `wcag_spec`, `act`, `wcag_em`, `aria_spec`, `apg`, `html_aria`, `wai`). Each
  yields documents with ordered raw-HTML sections and any structural relations.
  Markdown sources are converted to HTML first (markdown-it-py), so every source
  flows through one renderer.
- **render** — shared HTML → Markdown renderer that returns `text` plus link
  spans. Replaces the hand-rolled parser in `scripts/extract_corpus.py`.
- **resolve** — normalizes hrefs to `(target_kind, target_id)`. Recognized forms
  include `#dfn-*`, `…/TR/WCAG22/#dfn-*`, `../../Understanding/<slug>`,
  `/WAI/WCAG22/Understanding/<slug>`, `../<tech>/<ID>`,
  `/WAI/WCAG22/Techniques/<tech>/<ID>`, `…/wai-aria-1.2/#<role>`. Anything
  internal that fails to resolve is stored as `unresolved` and reported.
- **load** — full rebuild in a single transaction after `build_db.py` loads the
  spine. The database is never edited by hand.
- **validate** — writes `database/validation_report.md` (committed):
  docs per ring/type/status; SCs lacking an Understanding doc; techniques in
  `technique_sc` with no page; unresolved link counts by source; FK check;
  span-invariant violations; verbatim-fidelity failures.

## 6. Exports

`database/export.py` writes to `exports/` (gitignored) plus a committed
`exports_manifest.json` (counts, token totals, source SHAs, parameters).

1. **`corpus_plain.jsonl`** — one record per document (or per section-bounded
   chunk when a document exceeds the context length; fallback to paragraph
   boundaries only if one section exceeds it). Text = title + sections in order
   under their original headings. Metadata: `doc_id, ring, doc_type, normative,
   status, sc_id, tech_id, source_sha, split`. Flags: `--rings`, `--status`,
   `--context-tokens`.
2. **`corpus_packed.jsonl`** — related-document packing. A traversal of the
   relation graph (`technique_sc` + `doc_relation` + resolved links) builds
   SC-centred clusters (spec-sc → understanding → sufficient/advisory techniques
   → failures → ACT rules → linked ring-3/4 docs) filled to the context length.
   **Each document appears exactly once per epoch.** Order within a pack is a
   parameter (default: declarative before evaluative).
3. **`term_exposure.csv`** — per glossary term / ARIA name: linked and unlinked
   mention counts by ring and doc_type, from `term_mention`. Token counts per
   document use the Pythia (GPT-NeoX) tokenizer.
4. **`split`** — deterministic 95/5 train/held-out by hash of `doc_id`, for
   perplexity monitoring only.

Plain and packed exports contain identical documents and identical token totals,
so they form a controlled comparison: arrangement differs, content does not.

**Out of scope for v1:** manipulated exports (term hold-outs, frequency
variation) and knowledge-evaluation sets. Each gets its own spec, built on
`term_mention`.

## 7. Testing

- **Renderer:** fixture HTML → expected text; span invariant on every link;
  code blocks fenced with language.
- **Resolver:** table-driven tests over real href forms from every source.
- **Adapters:** 1–2 real upstream files per source in `tests/fixtures/`, with
  expected section kinds, counts, and relations.
- **Build validation (asserted, not just reported):** FK check clean; all 87
  SCs have a `spec-sc` document; every SC with an upstream Understanding page has
  an `understanding` document; span invariant holds database-wide; each
  section's text matches an independent BeautifulSoup `get_text()` after
  whitespace/Markdown normalization; unresolved internal links ≤ 2% of internal links
  (initial threshold; revisit after the first full build and record any change
  in this spec).
- **Exports:** every current document appears exactly once in the packed
  export; token totals match between plain and packed.

## 8. Layout and housekeeping

```
database/
  schema.sql            + new tables; duplicate source_meta removed
  build_db.py           spine loader (behavior unchanged)
  ingest/
    sources.toml  fetch.py  render.py  resolve.py  load.py  validate.py
    adapters/
  export.py
  validation_report.md  (generated, committed)
tests/
  fixtures/
exports/                (gitignored)
.cache/sources/         (gitignored)
```

- Stack: Python, stdlib `sqlite3`, BeautifulSoup + lxml, markdown-it-py,
  PyYAML, `tokenizers`/`transformers` (Pythia tokenizer), pytest.
- `database/wcag.sqlite` becomes gitignored (expected tens of MB; fully
  reproducible from pinned SHAs).
- `reference/` and `training/corpus.jsonl` are left untouched; their removal is
  a separate decision.
