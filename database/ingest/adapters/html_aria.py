"""
w3c/html-aria — index.html ("ARIA in HTML") -> html-aria documents (ring 3),
one per row of the document-conformance table: an HTML element (or element
state, e.g. "a without href"), its implicit ARIA semantics, and the roles and
attributes authors may use on it.

Each row becomes three sections: element, implicit (kind 'implicit'), and
allowances (kind 'allowances'). respec shorthand ([^a^], `role`) is expanded
to <code>; links to the role index become WAI-ARIA links.

Relations: a document 'maps' to each ARIA role named in its implicit-semantics
cell.
"""
import os, re
from bs4 import BeautifulSoup
from .common import Doc, Section, Relation, read
from .aria_common import normalise_refs, respec_shorthand

PUBLIC = "https://www.w3.org/TR/html-aria/#{id}"
BACKTICK = re.compile(r"`([^`<>]+)`")


def documents(ctx):
    path = os.path.join(ctx.source_dir("html-aria"), "index.html")
    html = BACKTICK.sub(r"<code>\1</code>", respec_shorthand(read(path)))
    html = re.sub(r"\{\{\s*([\w.]+)\s*\}\}", r"<code>\1</code>", html)    # respec IDL refs: {{ElementInternals}}
    soup = BeautifulSoup(html, "lxml")
    table = soup.find_all("table")[0]
    seen = set()
    for tr in table.find("tbody").find_all("tr", recursive=False):
        cells = tr.find_all(["th", "td"], recursive=False)
        if len(cells) < 3:
            continue
        el, implicit, allowed = cells[:3]
        rid = el.get("id") or "el-" + re.sub(r"[^a-z0-9]+", "-", el.get_text(" ", strip=True).lower()).strip("-")
        if rid in seen:
            continue
        seen.add(rid)
        normalise_refs(tr, soup)
        roles = set()
        for a in implicit.find_all("a", href=True):
            m = re.search(r"/TR/wai-aria[^#]*#([a-z]+)$", a["href"])
            if m:
                roles.add(m.group(1))
        title = el.get_text(" ", strip=True)
        doc = Doc(
            doc_id=f"html-aria:{rid[3:] if rid.startswith('el-') else rid}",
            doc_type="html-aria",
            ring=3,
            normative=0,
            status="current",
            title=title,
            url=PUBLIC.format(id=rid),
            source_repo="w3c/html-aria",
            source_path="index.html",
            sections=[
                Section("element", "element", "HTML element", f"<p>{el.decode_contents()}</p>"),
                Section("implicit", "implicit", "Implicit ARIA semantics", f"<div>{implicit.decode_contents()}</div>"),
                Section("allowances", "allowances", "ARIA role, state and property allowances",
                        f"<div>{allowed.decode_contents()}</div>"),
            ],
        )
        for r in sorted(roles):
            doc.relations.append(Relation("aria", f"role:{r}", "maps"))
        yield doc
