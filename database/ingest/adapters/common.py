from dataclasses import dataclass, field
import os
from bs4 import BeautifulSoup, Tag


@dataclass
class Section:
    anchor: str | None
    kind: str
    heading: str | None
    raw_html: str


@dataclass
class Relation:
    target_kind: str
    target_id: str
    relation: str
    detail: str | None = None


@dataclass
class TestCase:
    outcome: str          # passed | failed | inapplicable
    ord: int
    description: str | None
    language: str | None
    code: str | None
    url: str | None


@dataclass
class Doc:
    doc_id: str
    doc_type: str
    ring: int
    normative: int
    status: str
    title: str | None
    url: str | None
    source_repo: str
    source_path: str
    sc_id: str | None = None
    tech_id: str | None = None
    sections: list = field(default_factory=list)
    relations: list = field(default_factory=list)
    test_cases: list = field(default_factory=list)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def heading_text(section: Tag):
    h = section.find(["h1", "h2", "h3", "h4"], recursive=False)
    if h is None:
        # 11ty templates sometimes wrap the heading
        h = section.find(["h2", "h3"])
    return h.get_text(" ", strip=True) if h else None


def split_top_sections(html: str, kind_map: dict, default_kind="body"):
    """
    Split a W3C HTML page into its top-level <section> blocks (children of
    <body>, or of <main>/<article> when present). Returns [Section].
    Anything outside a <section> but inside the container (stray <p>s) is
    gathered into a leading 'body' section.
    """
    soup = BeautifulSoup(html, "lxml")
    container = soup.body or soup
    main = container.find(["main", "article"], recursive=False)
    if main is not None:
        container = main
    sections, stray = [], []
    for child in container.children:
        if isinstance(child, Tag) and child.name == "section":
            sid = child.get("id") or (child.get("class") or [None])[0]
            kind = kind_map.get(sid, kind_map.get("*", default_kind))
            heading = heading_text(child)
            h = child.find(["h1", "h2", "h3"], recursive=False)
            if h is not None:
                h.extract()
            sections.append(Section(sid, kind, heading, str(child)))
        elif isinstance(child, Tag) and child.name in ("h1",):
            continue
        elif isinstance(child, Tag):
            stray.append(str(child))
        elif str(child).strip():
            stray.append(str(child))
    if stray:
        sections.insert(0, Section(None, default_kind, None, "\n".join(stray)))
    return sections, soup


def page_title(soup: BeautifulSoup):
    h1 = soup.find("h1")
    if h1 is not None:
        return h1.get_text(" ", strip=True)
    if soup.title is not None:
        return soup.title.get_text(" ", strip=True)
    return None
