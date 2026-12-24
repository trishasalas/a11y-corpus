"""
w3c/aria — index.html (the WAI-ARIA editor's draft) -> aria-spec documents
(ring 3), one per role, state and property.

Each definition is a <div class="role|state|property"> holding <rdef>/<sdef>/
<pdef>, a description div and a characteristics table. Rows whose value is
"Placeholder" (filled in by respec JavaScript on the published page) are
dropped, since that text is not W3C prose.

Status: 'obsolete' for definitions marked deprecated upstream (class
'deprecated', or a description that says it is deprecated), else 'current'.
Relation: each document 'defines' its aria target ('role:button',
'attr:aria-pressed').
"""
import os, re
from bs4 import BeautifulSoup
from .common import Doc, Section, Relation, read
from .aria_common import ARIA_URL, aria_terms, normalise_refs, respec_shorthand

KINDS = {"rdef": "role", "pdef": "property", "sdef": "state"}


def documents(ctx):
    path = os.path.join(ctx.source_dir("aria"), "index.html")
    soup = BeautifulSoup(respec_shorthand(read(path)), "lxml")
    terms = aria_terms(soup)
    for tag in soup.find_all(list(KINDS)):
        name = tag.get_text(strip=True)
        box = tag.parent
        kind = KINDS[tag.name]
        normalise_refs(box, soup, terms)
        for td in box.find_all("td"):
            if td.get_text(" ", strip=True) == "Placeholder":
                td.parent.decompose()
        sections = []
        desc = box.find("div", class_=re.compile(r"-description$"))
        if desc is not None:
            sections.append(Section("description", "description", None, str(desc)))
        for i, table in enumerate(box.find_all("table", recursive=False)):
            sections.append(Section(f"characteristics-{i}" if i else "characteristics",
                                    "characteristics", None, str(table)))
        text = desc.get_text(" ", strip=True).lower() if desc is not None else ""
        deprecated = "deprecated" in (box.get("class") or []) or \
            re.search(r"\bdeprecated (?:in|as of) (?:wai-)?aria\b", text) is not None
        target = f"role:{name}" if kind == "role" else f"attr:{name}"
        doc = Doc(
            doc_id=f"aria:{kind}:{name}",
            doc_type="aria-spec",
            ring=3,
            normative=0,
            status="obsolete" if deprecated else "current",
            title=f"{name} {kind}",
            url=ARIA_URL.format(id=name),
            source_repo="w3c/aria",
            source_path="index.html",
            sections=sections,
        )
        doc.relations.append(Relation("aria", target, "defines"))
        yield doc
