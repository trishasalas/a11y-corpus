"""
w3c/wcag — understanding/{20,21,22}/<slug>.html -> understanding documents
(ring 1), one per success criterion, plus the topic pages in understanding/
(conformance, intro, refer-to-wcag, ...) which have no SC.

Sections are the page's top-level <section id=...> blocks: brief, intent,
benefits, examples, resources, and occasionally extras (advisory, exceptions).
The Techniques section of a published Understanding page is generated at
build time from wcag.json by a Liquid include; resolve_templates() rebuilds it
from technique_sc (the include's own intro text, then sufficient, advisory and
failure lists), and expands the other template tags the same way the site does
({{ versionDecimal }} -> 2.2, partial includes; SVG illustration includes are
dropped). Files the upstream build ignores (IGNORED_PATHS) are skipped.
"""
import os, re, glob, html as htmlmod
from .common import Doc, Relation, read, split_top_sections, page_title

KIND = {
    "brief": "brief",
    "intent": "intent",
    "benefits": "benefits",
    "examples": "examples",
    "resources": "resources",
    "advisory": "advisory",
    "techniques": "techniques",
    "*": "body",
}
PUBLIC = "https://www.w3.org/WAI/WCAG22/Understanding/{slug}"
SKIP = {"index", "understanding-template", "understanding-metadata"}
# files the upstream Eleventy build ignores (eleventy.config.ts ignoredEndings)
IGNORED_PATHS = {"understanding/20/accessibility-support-documenting.html",
                 "understanding/20/seizures.html"}

INCLUDE = re.compile(r'\{%-?\s*include\s+"([^"]+)"[^%]*-?%\}')
LIQUID_COMMENT = re.compile(r"\{%-?\s*#.*?-?%\}|\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}", re.S)
IF_ELSE = re.compile(r"\{%-?\s*if [^%]*-?%\}(.*?)\{%-?\s*else\s*-?%\}(.*?)\{%-?\s*endif\s*-?%\}", re.S)
TECH_HEAD = {"sufficient": "Sufficient Techniques", "advisory": "Advisory Techniques", "failure": "Failures"}


def _include(ctx, name, is_sc):
    """Text of an _includes/ partial with its Liquid resolved for an SC (else) or guideline (if) page."""
    path = os.path.join(ctx.source_dir("wcag"), "_includes", name)
    if not os.path.isfile(path):
        return ""
    html = LIQUID_COMMENT.sub("", read(path))
    html = IF_ELSE.sub(lambda m: m.group(2) if is_sc else m.group(1), html)
    return html


def techniques_section(ctx, sc_id, is_sc):
    """The Techniques section the published page builds from wcag.json, rebuilt from
    technique_sc: the include's own intro text, then sufficient / advisory / failure lists."""
    rows = ctx.sc_techniques.get(sc_id, [])
    if not rows:
        return ""
    tpl = LIQUID_COMMENT.sub("", read(os.path.join(ctx.source_dir("wcag"), "_includes",
                                                   "understanding", "techniques.html")))
    intro = re.search(r"<h2>Techniques</h2>\s*(<p>.*?</p>)", tpl, re.S)
    out = [intro.group(1) if intro else ""]
    for rel in ("sufficient", "advisory", "failure"):
        items = [(t, title, tech) for r, t, title, tech in rows if r == rel]
        if not items:
            continue
        sub = _include(ctx, f"understanding/intro/{rel}.html", is_sc) if rel != "sufficient" else ""
        lis = "".join(f'<li><a href="../../techniques/{tech or "general"}/{t}">{t}: {htmlmod.escape(title or "")}</a></li>'
                      for t, title, tech in items)
        out.append(f'<section id="{rel}"><h3>{TECH_HEAD[rel]}</h3>{sub}<ul>{lis}</ul></section>')
    return "<section id=\"techniques\">" + "".join(out) + "</section>"


def resolve_templates(ctx, html, sc_id):
    """Expand the Eleventy/Liquid tags the source pages carry, as the published site does."""
    is_sc = sc_id is not None
    html = LIQUID_COMMENT.sub("", html)
    html = html.replace("{{ versionDecimal }}", "2.2").replace("{{ version }}", "22")

    def inc(m):
        name = m.group(1)
        if name == "understanding/techniques.html":
            return techniques_section(ctx, sc_id, is_sc)
        if name.endswith(".svg"):
            return ""                                   # inline illustrations, no prose
        return _include(ctx, name, is_sc)
    return INCLUDE.sub(inc, html)


def documents(ctx):
    base = os.path.join(ctx.source_dir("wcag"), "understanding")
    sha = ctx.sha("wcag")
    paths = sorted(glob.glob(os.path.join(base, "2?", "*.html"))) + \
            sorted(glob.glob(os.path.join(base, "*.html")))
    seen = set()
    for path in paths:
        slug = os.path.splitext(os.path.basename(path))[0]
        if slug in SKIP or slug in seen:
            continue
        seen.add(slug)
        rel = os.path.relpath(path, ctx.source_dir("wcag"))
        if rel in IGNORED_PATHS:
            continue
        sc_id = ctx.slug_to_sc.get(slug)
        html = resolve_templates(ctx, read(path), sc_id)
        sections, soup = split_top_sections(html, KIND)
        status = "current"
        if sc_id and sc_id in ctx.obsolete_scs:
            status = "obsolete"
        doc = Doc(
            doc_id=f"understanding:{slug}",
            doc_type="understanding",
            ring=1,
            normative=0,
            status=status,
            title=page_title(soup),
            url=PUBLIC.format(slug=slug),
            source_repo="w3c/wcag",
            source_path=os.path.relpath(path, ctx.source_dir("wcag")),
            sc_id=sc_id,
            sections=sections,
        )
        if sc_id:
            doc.relations.append(Relation("sc", sc_id, "explains"))
        yield doc
