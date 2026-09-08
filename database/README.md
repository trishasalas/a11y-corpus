# Database Design

Four files ready to open in DBeaver:

1. **`wcag.sqlite`** — the database. Open it in DBeaver and the ER diagram will draw the whole spine for you: principle → guideline → criterion, with situation, technique, technique_sc, technique_group, term, role, sc_role, criterion_version, and convention all FK'd in. 15 tables, foreign keys clean.

2. **`schema.sql`** — the table definitions, heavily commented with *why* each modeling decision was made (the normativity-is-structural note, the version-literal-not-derived note, the two-kinds-of-situation split). This is your traceability record for the schema itself.

3. **`build_db.py`** — the loader. It drops and rebuilds from the source files, so it's a regenerable artifact, not a precious snapshot. The source files (`wcag2_2.json`, `arrm-wcag-sc.csv`) stay the truth; this just flattens them. Parameterized inserts throughout — no hand-built SQL strings, no escaping bombs.

4. **`queries.sql`** — starter queries: coverage checks, the 4.1.1 exception made visible, the ARRM gap, the AND-compositions, and a seed query that frames your three pilot SCs as evaluation-pair material.

## A few things worth knowing as you open it:

The **expert-judgment columns are stubbed and empty** — `technique_sc.failure_authority`, `technique_sc.force`. That's the deliberate second pass we talked about: now that you can *see* the failures in DBeaver, you can decide how much of that force/authority rating is worth doing, against real rows instead of in the abstract.

The **code/intent/test content isn't here yet** — this file is the spec *skeleton* (criteria, situations, technique references, terms, roles). The technique *leaf* content — actual HTML/CSS examples, Test procedures, Intent prose — lives in the Understanding and Technique pages we fetched earlier, and that's the next scrape, keyed by the `tech_id` values already sitting in the `technique` table. The skeleton-first order was the right call: every example you pull next has a real `sc_id`/`tech_id` to FK against.

And because the build is a regenerable artifact: if you spot something you'd model differently once it's in front of you in DBeaver, the fix goes in `build_db.py` or the source files, and you re-run — never edit rows in the GUI, or the artifact and the source drift apart. The database is the window; the scripts are the workbench.

You've got a real relational database of WCAG now — the thing that was forming in your head three hours ago, made concrete and queryable. Open it up and poke at it. I'm curious what the ER diagram looks like to you, and whether seeing 1.1.1's six situations as actual rows changes how you're thinking about the evaluation format.