"""One or two real upstream files per source (tests/fixtures/sources), run through
each adapter: expected documents, section kinds, relations, and that every
section renders with its link spans intact."""
from render import render
from adapters import wcag_technique, wcag_understanding, act, aria_spec, apg, html_aria


def rendered(doc):
    out = {}
    for s in doc.sections:
        r = render(s.raw_html)
        assert all(r.text[L.char_start:L.char_end] == L.anchor_text for L in r.links)
        out.setdefault(s.kind, []).append(r.text)
    return out


def test_technique(ctx):
    docs = {d.doc_id: d for d in wcag_technique.documents(ctx)}
    d = docs["technique:H37"]
    assert d.status == "current" and d.tech_id == "H37"
    assert d.url == "https://www.w3.org/WAI/WCAG22/Techniques/html/H37"
    kinds = rendered(d)
    assert {"description", "examples", "tests"} <= set(kinds)
    assert "```html" in "\n".join(kinds["examples"])


def test_understanding_resolves_templates_and_lists_techniques(ctx):
    (d,) = list(wcag_understanding.documents(ctx))
    assert d.doc_id == "understanding:non-text-content" and d.sc_id == "1.1.1"
    assert ("sc", "1.1.1", "explains") in [(r.target_kind, r.target_id, r.relation) for r in d.relations]
    kinds = rendered(d)
    text = "\n".join(t for ts in kinds.values() for t in ts)
    assert "{%" not in text and "{{" not in text
    tech = "\n".join(kinds["techniques"])
    assert "### Sufficient Techniques" in tech and "H37: Using alt attributes on img elements" in tech
    assert "### Failures" in tech and "F65" in tech
    assert {"intent", "benefits", "examples"} <= set(kinds)


def test_act_rule_with_test_cases(ctx):
    (d,) = list(act.documents(ctx))
    assert d.doc_id == "act:c4a8a4" and d.doc_type == "act-rule" and d.status == "current"
    assert d.test_cases and {tc.outcome for tc in d.test_cases} == {"passed", "failed", "inapplicable"}
    assert all(tc.code for tc in d.test_cases)
    assert any(r.target_kind == "sc" for r in d.relations)
    kinds = rendered(d)
    assert "{%" not in "\n".join(t for ts in kinds.values() for t in ts)


def test_aria_spec(ctx):
    docs = {d.doc_id: d for d in aria_spec.documents(ctx)}
    assert set(docs) == {"aria:role:button", "aria:state:aria-pressed"}
    b = docs["aria:role:button"]
    assert [(r.target_kind, r.target_id, r.relation) for r in b.relations] == [("aria", "role:button", "defines")]
    kinds = rendered(b)
    assert kinds["description"][0].startswith("An input that allows for user-triggered actions")
    chars = kinds["characteristics"][0]
    assert "Placeholder" not in chars              # respec-filled cells are dropped
    assert "`<button>` in HTML" in chars           # [^button^] shorthand expanded once


def test_apg_pattern_and_example(ctx):
    docs = {d.doc_id: d for d in apg.documents(ctx)}
    p, e = docs["apg:pattern:button"], docs["apg:example:button/button"]
    assert ("aria", "role:button", "implements") in [(r.target_kind, r.target_id, r.relation) for r in p.relations]
    assert ("document", "apg:pattern:button", "implements") in \
        [(r.target_kind, r.target_id, r.relation) for r in e.relations]
    kinds = rendered(e)
    code = "\n".join(kinds["code"])
    assert "```html" in code and "```css" in code and "```javascript" in code
    assert 'role="button"' in code                 # widget markup kept verbatim
    assert "HTML Source Code" not in "\n".join(s.heading or "" for s in e.sections)


def test_html_aria(ctx):
    docs = {d.doc_id: d for d in html_aria.documents(ctx)}
    assert "html-aria:a-no-href" in docs
    d = docs["html-aria:a-no-href"]
    assert [s.kind for s in d.sections] == ["element", "implicit", "allowances"]
    kinds = rendered(d)
    assert kinds["element"][0] == "`a` without `href`"
    assert ("aria", "role:generic", "maps") in [(r.target_kind, r.target_id, r.relation) for r in d.relations]
