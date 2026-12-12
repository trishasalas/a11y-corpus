"""
w3c/wcag — techniques/<technology>/<ID>.html  ->  technique documents (ring 1).

Each file is a templated page: <h1>, <section class="meta">, then sections
with ids applicability / description / examples / tests / related / resources.
Obsolescence is declared upstream in YAML front matter (`obsoleteSince`) on the
file, or for a whole technology in techniques/<tech>/<tech>.11tydata.json.
Obsolete techniques are ingested with status='obsolete', never dropped.
"""
import os, re, json, glob
from .common import Doc, Section, Relation, read, split_top_sections, page_title

KIND = {
    "meta": "meta",
    "applicability": "applicability",
    "description": "description",
    "examples": "examples",
    "tests": "tests",
    "related": "related",
    "resources": "resources",
    "*": "body",
}
FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
PUBLIC = "https://www.w3.org/WAI/WCAG22/Techniques/{tech}/{id}"


def _front_matter(text):
    m = FRONT.match(text)
    if not m:
        return {}, text
    fm = {}
    block = m.group(1)
    # minimal YAML: key: value, and key: | followed by indented lines
    key = None
    for line in block.split("\n"):
        if re.match(r"^\S", line):
            k, _, v = line.partition(":")
            key = k.strip()
            v = v.strip()
            fm[key] = "" if v == "|" else v
        elif key is not None:
            fm[key] = (fm[key] + "\n" + line.strip()).strip()
    return fm, text[m.end():]


def documents(ctx):
    root = os.path.join(ctx.source_dir("wcag"), "techniques")
    sha = ctx.sha("wcag")
    for tech_dir in sorted(glob.glob(os.path.join(root, "*", ""))):
        tech = os.path.basename(os.path.dirname(tech_dir))
        tech_meta = {}
        meta_path = os.path.join(tech_dir, f"{tech}.11tydata.json")
        if os.path.exists(meta_path):
            tech_meta = json.load(open(meta_path, encoding="utf-8"))
        for path in sorted(glob.glob(os.path.join(tech_dir, "*.html"))):
            tid = os.path.splitext(os.path.basename(path))[0]
            if not re.match(r"^[A-Z]+\d+$", tid):
                continue  # index/about pages
            fm, html = _front_matter(read(path))
            obsolete_since = fm.get("obsoleteSince") or tech_meta.get("obsoleteSince")
            obsolete_msg = fm.get("obsoleteMessage") or tech_meta.get("obsoleteMessage")
            sections, soup = split_top_sections(html, KIND)
            if obsolete_since:
                notice = f"<p>Obsolete since WCAG 2.{str(obsolete_since)[-1]}.</p>"
                if obsolete_msg:
                    notice += f"<p>{obsolete_msg}</p>"
                sections.insert(0, Section("obsolete", "notice", "Obsolete", notice))
            rel = os.path.relpath(path, ctx.source_dir("wcag"))
            doc = Doc(
                doc_id=f"technique:{tid}",
                doc_type="technique",
                ring=1,
                normative=0,
                status="obsolete" if obsolete_since else "current",
                title=page_title(soup),
                url=PUBLIC.format(tech=tech, id=tid),
                source_repo="w3c/wcag",
                source_path=rel,
                sc_id=None,
                tech_id=tid if tid in ctx.known_techs else None,
                sections=sections,
            )
            yield doc
