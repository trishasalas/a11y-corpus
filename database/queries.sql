-- ============================================================
--  Starter queries for the WCAG 2.2 + ARRM database
--  Open wcag.sqlite in DBeaver and run these.
-- ============================================================

-- ---- The spine, walked: every SC with its guideline + principle ----
SELECT p.num AS principle, g.num AS guideline, c.sc_id, c.level,
       c.introduced_in, c.is_conditional, c.handle
FROM criterion c
JOIN guideline g ON c.guideline_id = g.id
JOIN principle p ON g.principle_id = p.id
ORDER BY c.sc_id;

-- ---- Version applicability: what applies to a 2.1 audit ----
SELECT sc_id FROM criterion_version WHERE version = '2.1' ORDER BY sc_id;

-- ---- The 4.1.1 exception, made visible ----
SELECT c.sc_id, c.handle, c.introduced_in,
       GROUP_CONCAT(cv.version, ', ') AS applies_to
FROM criterion c
JOIN criterion_version cv ON c.sc_id = cv.sc_id
WHERE c.sc_id = '4.1.1'
GROUP BY c.sc_id;

-- ---- Conditional SCs: which criteria have normative situation branches ----
SELECT c.sc_id, c.handle, COUNT(s.id) AS num_situations
FROM criterion c
JOIN situation s ON c.sc_id = s.sc_id
GROUP BY c.sc_id
ORDER BY num_situations DESC;

-- ---- Coverage gap: SCs ARRM doesn't map (the 2.2 additions) ----
SELECT c.sc_id, c.handle, c.introduced_in
FROM criterion c
LEFT JOIN sc_role sr ON c.sc_id = sr.sc_id
WHERE sr.id IS NULL
ORDER BY c.sc_id;

-- ---- Roles for a given SC (ARRM) ----
SELECT r.name AS role, rc.label AS responsibility
FROM sc_role sr
JOIN role r ON sr.role_id = r.id
JOIN responsibility_code rc ON sr.code = rc.code
WHERE sr.sc_id = '4.1.2'
ORDER BY rc.code;

-- ---- Documented failures for an SC (the eval-format negatives) ----
SELECT t.tech_id, t.title, t.is_placeholder
FROM technique_sc ts
JOIN technique t ON ts.tech_id = t.tech_id
WHERE ts.sc_id = '1.1.1' AND ts.relation_type = 'failure'
ORDER BY t.tech_id;

-- ---- AND-compositions: techniques that must be used together ----
SELECT ts.sc_id, ts.comp_group, GROUP_CONCAT(ts.tech_id, ' + ') AS combo
FROM technique_sc ts
WHERE ts.composition = 'and'
GROUP BY ts.sc_id, ts.comp_group
ORDER BY ts.sc_id;

-- ---- Sufficient techniques grouped by situation (1.1.1) ----
SELECT tg.label AS situation, t.tech_id, t.title
FROM technique_group tg
JOIN technique_sc ts ON ts.group_id = tg.id
JOIN technique t ON ts.tech_id = t.tech_id
WHERE tg.sc_id = '1.1.1'
ORDER BY tg.id, t.tech_id;

-- ---- The spec-wide conventions an LLM needs stated explicitly ----
SELECT topic, source, text FROM convention;

-- ---- SEED: an evaluation-format pair starter for a single SC ----
-- (criterion text = normative anchor; failures = negatives; situations = branch gate)
SELECT c.sc_id, c.title AS normative_text,
       c.is_conditional,
       (SELECT COUNT(*) FROM situation s WHERE s.sc_id=c.sc_id) AS situations,
       (SELECT COUNT(*) FROM technique_sc ts WHERE ts.sc_id=c.sc_id AND ts.relation_type='failure') AS failures
FROM criterion c
WHERE c.sc_id IN ('1.1.1','1.3.1','4.1.2');
