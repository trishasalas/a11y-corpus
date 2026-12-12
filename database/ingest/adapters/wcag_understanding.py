"""
w3c/wcag — understanding/{20,21,22}/<slug>.html -> understanding documents
(ring 1), one per success criterion, plus the topic pages in understanding/
(conformance, intro, refer-to-wcag, ...) which have no SC.

Sections are the page's top-level <section id=...> blocks: brief, intent,
benefits, examples, resources, and occasionally extras (advisory, exceptions).
The Techniques section of a published Understanding page is generated at
build time from wcag.json, so it is not in the source and not duplicated here;
technique_sc already holds that relation.
"""
import os, re, glob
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
        html = read(path)
        sections, soup = split_top_sections(html, KIND)
        sc_id = ctx.slug_to_sc.get(slug)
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
