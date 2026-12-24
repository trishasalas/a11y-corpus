-- what 1.1.1 reaches
SELECT c.sc_id, c.handle, c.level, c.introduced_in, c.is_conditional
FROM criterion c WHERE c.sc_id = '1.1.1';

SELECT t.*
FROM technique t
JOIN technique_sc ts ON ts.tech_id = t.id
WHERE ts.sc_id = '1.1.1'
ORDER BY t.id;

SELECT * FROM situation       WHERE sc_id = '1.1.1';
SELECT * FROM criterion_note  WHERE sc_id = '1.1.1';
SELECT v.version FROM criterion_version v WHERE v.sc_id = '1.1.1';

-- gaps
SELECT ts.tech_id
FROM technique_sc ts
LEFT JOIN technique t ON t.id = ts.tech_id
WHERE ts.sc_id = '1.1.1' AND t.id IS NULL;          -- linked but no row

SELECT
  SUM(t.id LIKE 'F%')  AS failures,
  SUM(t.id NOT LIKE 'F%') AS techniques
FROM technique t
JOIN technique_sc ts ON ts.tech_id = t.id
WHERE ts.sc_id = '1.1.1';                            -- headcount