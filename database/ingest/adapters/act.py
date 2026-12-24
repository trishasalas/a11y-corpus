"""
w3c/wcag-act-rules — content/rules/<id>/index.md (approved, status 'current')
or proposed.md when no approved version exists (status 'proposed')
-> act-rule documents (ring 2), plus their test cases.

Front matter (YAML) carries rule_meta: id, name, rule_type, description,
scs_tested[{num, handle, level}]. The body is Markdown with reference-style
links; it is converted to HTML (markdown-it) and then flows through the shared
renderer like everything else. Each '## ' heading becomes one section.
"""
import os, re, glob
import yaml
from markdown_it import MarkdownIt
from .common import Doc, Section, Relation, TestCase, read
from render import render as _render

PUBLIC = "https://www.w3.org/WAI/standards-guidelines/act/rules/{id}/"
FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
H2 = re.compile(r"^## +(.+?)\s*$", re.M)
REFDEF = re.compile(r"^\[[^\]]+\]:\s+\S.*$", re.M)
TECH = re.compile(r"\b((?:ARIA|C|F|G|H|PDF|SCR|SL|SM|SVR|T)\d+)\b")
EXAMPLE = re.compile(r"^#### +(Passed|Failed|Inapplicable) Example (\d+)\s*$", re.M | re.I)
FENCE = re.compile(r"```(\w*)\n(.*?)\n```", re.S)
EXLINK = re.compile(r'<a[^>]*class="example-link"[^>]*href="([^"]+)"[^>]*>.*?</a>', re.I | re.S)

KIND = {
    "applicability": "applicability",
    "expectation": "expectation", "expectations": "expectation",
    "expectation 1": "expectation", "expectation 2": "expectation", "expectation 3": "expectation",
    "assumptions": "assumptions",
    "accessibility support": "accessibility-support",
    "background": "background",
    "accessibility requirements mapping": "requirements",
    "input aspects": "input-aspects", "input rules": "input-rules",
    "test cases": "test-cases", "examples": "test-cases",
    "glossary": "glossary",
}

md = MarkdownIt("commonmark", {"html": True}).enable("table")


def _split(body):
    """-> [(heading, markdown_chunk)] for each '## ' section; leading text -> (None, chunk)."""
    out, last, lasthead = [], 0, None
    for m in H2.finditer(body):
        chunk = body[last:m.start()].strip("\n")
        if chunk.strip():
            out.append((lasthead, chunk))
        lasthead, last = m.group(1).strip(), m.end()
    chunk = body[last:].strip("\n")
    if chunk.strip():
        out.append((lasthead, chunk))
    return out


def _test_cases(chunk, refdefs=""):
    cases = []
    marks = list(EXAMPLE.finditer(chunk))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(chunk)
        block = chunk[m.end():end]
        url = (EXLINK.search(block) or [None, None])[1]
        fence = FENCE.search(block)
        lang, code = (fence.group(1) or None, fence.group(2)) if fence else (None, None)
        desc = block[: fence.start()] if fence else block
        desc = EXLINK.sub("", desc).strip()
        # the description is Markdown with reference links; render it to plain text
        desc = _render(md.render(desc + "\n\n" + refdefs)).text.strip() if desc else ""
        cases.append(TestCase(m.group(1).lower(), int(m.group(2)), desc or None, lang, code, url))
    return cases


def documents(ctx):
    root = os.path.join(ctx.source_dir("wcag-act-rules"), "content", "rules")
    for rule_dir in sorted(glob.glob(os.path.join(root, "*", ""))):
        rid = os.path.basename(os.path.dirname(rule_dir))
        path, status = os.path.join(rule_dir, "index.md"), "current"
        if not os.path.exists(path):
            path, status = os.path.join(rule_dir, "proposed.md"), "proposed"
            if not os.path.exists(path):
                continue
        text = read(path)
        m = FRONT.match(text)
        fm = yaml.safe_load(m.group(1)) if m else {}
        body = text[m.end():] if m else text
        body = re.sub(r"\{%-?\s*include_relative\s+[^%]*%\}", "", body)   # Jekyll version-history partial
        meta = fm.get("rule_meta", {}) or {}
        if fm.get("deprecated") or meta.get("deprecated"):
            status = "obsolete"
        refdefs = "\n".join(REFDEF.findall(body))

        sections, cases = [], []
        desc = (meta.get("description") or "").strip()
        if desc:
            sections.append(Section("description", "description", "Description",
                                    md.render(desc + "\n\n" + refdefs)))
        for ord_, (heading, chunk) in enumerate(_split(body)):
            kind = KIND.get((heading or "").lower(), "body")
            if kind == "test-cases":
                cases = _test_cases(chunk, refdefs)
            html = md.render(chunk + "\n\n" + refdefs)
            anchor = re.sub(r"[^a-z0-9]+", "-", (heading or "body").lower()).strip("-")
            sections.append(Section(anchor, kind, heading, html))

        doc = Doc(
            doc_id=f"act:{rid}",
            doc_type="act-rule",
            ring=2,
            normative=0,
            status=status,
            title=meta.get("name") or fm.get("title"),
            url=PUBLIC.format(id=rid) + ("proposed/" if status == "proposed" else ""),
            source_repo="w3c/wcag-act-rules",
            source_path=os.path.relpath(path, ctx.source_dir("wcag-act-rules")),
            sections=sections,
            test_cases=cases,
        )
        for sc in meta.get("scs_tested") or []:
            num = str(sc.get("num"))
            if num in ctx.known_scs:
                doc.relations.append(Relation("sc", num, "tests",
                                              f"level {sc.get('level')}" if sc.get("level") else None))
        # techniques named in the requirements mapping
        mapping = next((c for h, c in _split(body)
                        if (h or "").lower() == "accessibility requirements mapping"), "")
        for tid in sorted(set(TECH.findall(" ".join(re.findall(r"<summary><span>([^<]+)", mapping))))):
            if tid in ctx.known_techs:
                doc.relations.append(Relation("technique", tid, "tests", "requirements mapping"))
        yield doc
