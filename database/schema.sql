-- ============================================================
--  WCAG 2.2 + ARRM relational schema
--  Built for the accessibility corpus project.
--
--  Design notes (the implicit-knowledge an LLM won't have):
--   * Normativity in WCAG is structural, not per-row:
--       - criterion text + situations (from `details`) are NORMATIVE
--       - everything under techniques (sufficient/advisory/failure)
--         is NON-NORMATIVE (informative documentation), INCLUDING
--         failure techniques. This is captured per-table below.
--   * Version applicability is taken from the LITERAL versions array
--     in the source (not derived), so the 4.1.1 removal-in-2.2
--     exception is handled correctly for free. `introduced_in` is
--     the min of that array (the concept "this is a 2.x-era SC").
--   * Expert-judgment axes (failure_authority, force) are STUBBED
--     here and filled in a later pass against the loaded DB.
-- ============================================================

PRAGMA foreign_keys = ON;

-- ---------- Spine: Principle -> Guideline -> Criterion ----------

CREATE TABLE principle (
    id        TEXT PRIMARY KEY,   -- e.g. 'perceivable'
    num       TEXT NOT NULL,      -- '1'
    title     TEXT,
    handle    TEXT,
    content   TEXT,
    normative INTEGER NOT NULL DEFAULT 1   -- principle/guideline framing text is normative
);

CREATE TABLE guideline (
    id           TEXT PRIMARY KEY,   -- e.g. 'text-alternatives'
    num          TEXT NOT NULL,      -- '1.1'
    principle_id TEXT NOT NULL REFERENCES principle(id),
    title        TEXT,
    handle       TEXT,
    content      TEXT,
    normative    INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE criterion (
    sc_id          TEXT PRIMARY KEY,   -- the join key everywhere: '1.1.1'
    guideline_id   TEXT NOT NULL REFERENCES guideline(id),
    slug           TEXT,               -- 'non-text-content'
    handle         TEXT,               -- 'Non-text Content'
    title          TEXT,               -- full normative sentence
    content        TEXT,               -- full HTML content of the SC
    level          TEXT,               -- 'A' | 'AA' | 'AAA'
    introduced_in  TEXT,               -- min(versions): '2.0' | '2.1' | '2.2'
    is_conditional INTEGER NOT NULL DEFAULT 0,  -- has >=1 situation (ulist branch)?
    normative      INTEGER NOT NULL DEFAULT 1   -- SC text is always normative
);

-- ---------- Version applicability (literal, not derived) ----------

CREATE TABLE criterion_version (
    sc_id   TEXT NOT NULL REFERENCES criterion(sc_id),
    version TEXT NOT NULL,             -- '2.0' | '2.1' | '2.2'
    PRIMARY KEY (sc_id, version)
);

-- ---------- Situations: NORMATIVE branch logic (from details.ulist) ----------
-- These gate the verdict (e.g. 1.1.1 Controls vs CAPTCHA vs Decoration).
-- Distinct from technique_group below, which is non-normative organization.

CREATE TABLE situation (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    sc_id   TEXT NOT NULL REFERENCES criterion(sc_id),
    ord     INTEGER,                   -- order within the SC
    handle  TEXT,                      -- 'Controls, Input'
    text    TEXT,                      -- the branch's requirement text
    normative INTEGER NOT NULL DEFAULT 1
);

-- ---------- Notes / prose attached to a criterion (from details.note/p) ----------

CREATE TABLE criterion_note (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    sc_id   TEXT NOT NULL REFERENCES criterion(sc_id),
    ord     INTEGER,
    kind    TEXT,                      -- 'note' | 'p'
    text    TEXT
);

-- ---------- Techniques: all NON-NORMATIVE (informative) ----------
-- relation_type gives the free coarse "force" signal:
--   sufficient = a way to PASS (absence is NOT a failure)
--   advisory   = good practice, recommended, absence is NOT a failure
--   failure    = a documented way to FAIL
-- failure_authority/force are STUBS for the later expert pass.

CREATE TABLE technique (
    tech_id        TEXT PRIMARY KEY,   -- 'G94', 'ARIA6', 'F3', 'C42', or 'PLACEHOLDER:...'
    technology     TEXT,               -- 'general'|'aria'|'html'|'css'|'failures'|'placeholder'
    title          TEXT,
    is_placeholder INTEGER NOT NULL DEFAULT 0,  -- 1 = named "future technique", no doc/id in spec
    normative      INTEGER NOT NULL DEFAULT 0   -- techniques are never normative
);

-- Junction: which techniques relate to which SC, and in what role.
CREATE TABLE technique_sc (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    tech_id       TEXT NOT NULL REFERENCES technique(tech_id),
    sc_id         TEXT NOT NULL REFERENCES criterion(sc_id),
    relation_type TEXT NOT NULL,       -- 'sufficient' | 'advisory' | 'failure'
    group_id      INTEGER,             -- FK to technique_group when nested, else NULL
    suffix        TEXT,                -- e.g. 'using one technique from each group below'
    -- composition: WCAG sometimes requires techniques in combination.
    --   'and' + shared comp_group = these must be used TOGETHER.
    --   NULL = standalone (any one suffices, per relation_type semantics).
    composition   TEXT,                -- 'and' | NULL
    comp_group    INTEGER,             -- groups members of one 'and' set together (per SC)
    -- expert-judgment stubs, filled later:
    failure_authority TEXT,            -- for failures: 'definitive'|'contextual'| NULL
    force         TEXT                 -- optional finer force rating, filled later
);

-- Technique groupings under a sufficient "Situation A/B" (NON-NORMATIVE).
-- Kept separate from `situation` on purpose: same word, different layer.
CREATE TABLE technique_group (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    sc_id     TEXT NOT NULL REFERENCES criterion(sc_id),
    kind      TEXT,                    -- 'situation' (the 'Situation A:' wrapper) | 'group'
    label     TEXT,                    -- 'Situation A: If a short description...'
    parent_id INTEGER REFERENCES technique_group(id)  -- groups nest under situations
);

-- ---------- Glossary ----------

CREATE TABLE term (
    id         TEXT PRIMARY KEY,       -- 'dfn-abbreviations'
    name       TEXT,
    definition TEXT
);

-- ---------- ARRM: roles & responsibilities ----------

CREATE TABLE role (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT UNIQUE NOT NULL         -- 'Front-End Development', etc.
);

CREATE TABLE responsibility_code (
    code  TEXT PRIMARY KEY,            -- 'P' | 'S' | 'C'
    label TEXT                         -- 'Primary' | 'Secondary' | 'Contributor'
);

CREATE TABLE sc_role (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    sc_id   TEXT NOT NULL REFERENCES criterion(sc_id),
    role_id INTEGER NOT NULL REFERENCES role(id),
    code    TEXT NOT NULL REFERENCES responsibility_code(code),
    UNIQUE (sc_id, role_id, code)
);

-- ---------- Spec-wide conventions (the meta-facts an LLM needs stated) ----------
-- These are AUTHORED truths derived from how the spec works, not SC rows.

CREATE TABLE convention (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    topic  TEXT,                       -- 'version-inheritance', 'sc-removal', ...
    text   TEXT NOT NULL,
    source TEXT                        -- 'WCAG structural rule' | 'derived' | etc.
);

-- ---------- Provenance ----------

CREATE TABLE source_meta (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    artifact   TEXT,                   -- 'wcag2_2.json' | 'arrm-wcag-sc.csv'
    note       TEXT,
    loaded_at  TEXT
);

-- ---------- ARIA Rules ----------

CREATE TABLE source_meta (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    artifact   TEXT,                   -- 'wcag2_2.json' | 'arrm-wcag-sc.csv'
    note       TEXT,
    loaded_at  TEXT
);