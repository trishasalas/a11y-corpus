"""
w3c/aria-practices — the ARIA Authoring Practices Guide (ring 3):

    content/patterns/<p>/<p>-pattern.html       -> apg documents, 'apg:pattern:<p>'
    content/practices/<p>/<p>-practice.html     -> apg documents, 'apg:practice:<p>'
    content/patterns/<p>/examples/<x>.html      -> apg-example documents, 'apg:example:<p>/<x>'

Sections are each page's top-level <section>s. For example pages the live
widget markup (the element named by the page's sourceCode.add(...) call) is
emitted as a fenced ```html block, and each local CSS / JavaScript file the
page lists is emitted as its own fenced code section, so working ARIA code is
in the corpus verbatim. The "HTML Source Code" and "JavaScript and CSS Source
Code" sections of the published page are filled in by JavaScript and carry no
text of their own, so they are replaced by those code sections.

Relations: a pattern 'implements' every ARIA role, state and property its
roles/states/properties section links to; an example 'implements' its pattern (document) and the roles
its markup uses (role="...").
"""
import os, re, glob, html as htmlmod
from bs4 import BeautifulSoup
from .common import Doc, Section, Relation, read, heading_text, page_title
from .aria_common import normalise_refs

PUBLIC = "https://www.w3.org/WAI/ARIA/apg/{kind}/{name}/"
EXAMPLE_URL = "https://www.w3.org/WAI/ARIA/apg/patterns/{pattern}/examples/{name}/"
SRC_ADD = re.compile(r"sourceCode\.add\(\s*'[^']*'\s*,\s*'([^']+)'")
ROLE_ATTR = re.compile(r'\brole="([a-z ]+)"')
KIND = {"about": "about", "introduction": "about", "examples": "examples",
        "keyboard_interaction": "keyboard", "roles_states_properties": "attributes",
        "at-support": "at-support"}
HEADING_KIND = {"about this example": "about", "example": "example",
                "accessibility features": "accessibility-features",
                "keyboard support": "keyboard",
                "role, property, state, and tabindex attributes": "attributes",
                "assistive technology support": "at-support"}


APG_SITE = "https://www.w3.org/WAI/ARIA/apg/"


def _public_path(rel):
    """content-relative source path -> public APG URL path, e.g.
    patterns/dialog-modal/examples/dialog.html -> patterns/dialog-modal/examples/dialog/"""
    parts = rel.split("/")
    if parts[-1].endswith(".html"):
        stem = parts[-1][:-5]
        parent = parts[-2] if len(parts) > 1 else ""
        if stem in (parent, f"{parent}-pattern", f"{parent}-practice") or \
                (stem.endswith("-pattern") and parts[0] == "patterns" and len(parts) == 3):
            parts = parts[:-1]
        else:
            parts[-1] = stem
    return "/".join(p for p in parts if p) + "/"


def absolutise_links(soup, source_rel):
    """Relative links between APG pages -> their public URLs (resolved to doc ids later)."""
    import posixpath
    here = posixpath.dirname(source_rel)
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if not href or href.startswith(("#", "http:", "https:", "mailto:", "/")):
            continue
        path, _, frag = href.partition("#")
        if not path.endswith(".html"):
            continue
        target = posixpath.normpath(posixpath.join(here, path))
        a["href"] = APG_SITE + _public_path(target) + (f"#{frag}" if frag else "")


def _code_block(code, lang):
    return f'<pre><code class="language-{lang}">{htmlmod.escape(code)}</code></pre>'


def _sections(soup):
    main = soup.find("main") or soup.body or soup
    out = []
    for sec in main.find_all("section", recursive=False):
        heading = heading_text(sec)
        h = sec.find(["h2", "h3"])
        sid = sec.get("id")
        kind = KIND.get(sid) or HEADING_KIND.get((heading or "").strip().lower(), "body")
        out.append((sec, sid, kind, heading, h))
    return out


def _page(ctx, path, doc_id, doc_type, url, extra_relations=()):
    raw = read(path)
    soup = BeautifulSoup(raw, "lxml")
    rel = os.path.relpath(path, os.path.join(ctx.source_dir("aria-practices"), "content"))
    absolutise_links(soup, rel)
    normalise_refs(soup, soup)
    title = page_title(soup)
    doc = Doc(doc_id=doc_id, doc_type=doc_type, ring=3, normative=0, status="current",
              title=title, url=url, source_repo="w3c/aria-practices",
              source_path=os.path.relpath(path, ctx.source_dir("aria-practices")))
    doc.relations.extend(extra_relations)
    return raw, soup, doc


def _aria_linked(node):
    """ARIA targets ('role:x', 'attr:aria-x') linked from a node."""
    out = set()
    for a in node.find_all("a", href=True):
        m = re.search(r"/TR/wai-aria[^#]*#([a-z-]+)$", a["href"])
        if m:
            f = m.group(1)
            out.add(f"attr:{f}" if f.startswith("aria-") else f"role:{f}")
    return out


def pattern_docs(ctx):
    base = os.path.join(ctx.source_dir("aria-practices"), "content", "patterns")
    for path in sorted(glob.glob(os.path.join(base, "*", "*-pattern.html"))):
        name = os.path.basename(os.path.dirname(path))
        _, soup, doc = _page(ctx, path, f"apg:pattern:{name}", "apg",
                             PUBLIC.format(kind="patterns", name=name))
        for sec, sid, kind, heading, h in _sections(soup):
            if kind == "attributes":
                for target in sorted(_aria_linked(sec) & (ctx.aria_names or _aria_linked(sec))):
                    doc.relations.append(Relation("aria", target, "implements"))
            if h is not None:
                h.extract()
            doc.sections.append(Section(sid, kind, heading, str(sec)))
        yield doc


def practice_docs(ctx):
    base = os.path.join(ctx.source_dir("aria-practices"), "content", "practices")
    for path in sorted(glob.glob(os.path.join(base, "*", "*-practice.html"))):
        name = os.path.basename(os.path.dirname(path))
        _, soup, doc = _page(ctx, path, f"apg:practice:{name}", "apg",
                             PUBLIC.format(kind="practices", name=name))
        for sec, sid, kind, heading, h in _sections(soup):
            if h is not None:
                h.extract()
            doc.sections.append(Section(sid, kind, heading, str(sec)))
        yield doc


def example_docs(ctx):
    base = os.path.join(ctx.source_dir("aria-practices"), "content", "patterns")
    for path in sorted(glob.glob(os.path.join(base, "*", "examples", "*.html"))):
        pattern = os.path.basename(os.path.dirname(os.path.dirname(path)))
        name = os.path.splitext(os.path.basename(path))[0]
        raw, soup, doc = _page(
            ctx, path, f"apg:example:{pattern}/{name}", "apg-example",
            EXAMPLE_URL.format(pattern=pattern, name=name),
            [Relation("document", f"apg:pattern:{pattern}", "implements")])
        ex_ids = SRC_ADD.findall(raw)
        code_soup = BeautifulSoup(raw, "lxml")     # untouched by normalise_refs
        roles = set()
        files = []
        for sec, sid, kind, heading, h in _sections(soup):
            hl = (heading or "").strip().lower()
            if hl in ("html source code", "javascript and css source code"):
                for a in sec.find_all("a", href=True):
                    href = a["href"]
                    if href.startswith(("http", "/", "../")) or not href.endswith((".js", ".css")):
                        continue
                    files.append(href)
                continue
            if kind == "example":
                for eid in ex_ids:
                    el = code_soup.find(id=eid)
                    if el is None:
                        continue
                    markup = str(el)
                    roles |= {r for v in ROLE_ATTR.findall(markup) for r in v.split()}
                    doc.sections.append(Section(f"markup:{eid}", "code", f"HTML: {eid}",
                                                _code_block(markup, "html")))
                continue
            if h is not None:
                h.extract()
            doc.sections.append(Section(sid, kind, heading, str(sec)))
        for rel in files:
            fpath = os.path.normpath(os.path.join(os.path.dirname(path), rel))
            if not os.path.isfile(fpath):
                continue
            lang = "javascript" if fpath.endswith(".js") else "css"
            doc.sections.append(Section(f"file:{rel}", "code", os.path.basename(fpath),
                                        _code_block(read(fpath), lang)))
        for r in sorted(roles):
            doc.relations.append(Relation("aria", f"role:{r}", "implements"))
        yield doc


def documents(ctx):
    yield from pattern_docs(ctx)
    yield from practice_docs(ctx)
    yield from example_docs(ctx)
