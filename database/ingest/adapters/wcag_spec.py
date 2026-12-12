"""
source/wcag2.2.json (the published W3C wcag.json) -> spec-sc and spec-term
documents (ring 1, normative).

The SC text and glossary definitions are already in the spine as
criterion.content and term.definition; re-emitting them as documents puts
them through the same renderer as everything else, so their glossary links
(the expert-authored <a href="...#dfn-x" title="...">) become link rows with
spans. criterion.content and term.definition are left as-is.
"""
import json
from .common import Doc, Section, Relation

SC_URL = "https://www.w3.org/TR/WCAG22/#{slug}"
TERM_URL = "https://www.w3.org/TR/WCAG22/#{id}"


def documents(ctx):
    data = json.load(open(ctx.wcag_json, encoding="utf-8"))
    for p in data["principles"]:
        for g in p["guidelines"]:
            for sc in g["successcriteria"]:
                num = sc["num"]
                versions = sc.get("versions", [])
                status = "current" if "2.2" in versions else "obsolete"
                sections = [Section("content", "body", None, sc.get("content") or "")]
                # notes / paragraphs that are not situation branches
                for i, block in enumerate(sc.get("details", [])):
                    if block.get("type") in ("note", "p") and block.get("text"):
                        sections.append(Section(f"detail-{i}", block["type"], None, block["text"]))
                doc = Doc(
                    doc_id=f"spec:sc:{num}",
                    doc_type="spec-sc",
                    ring=1,
                    normative=1,
                    status=status,
                    title=f"{num} {sc.get('handle')}",
                    url=SC_URL.format(slug=sc.get("id")),
                    source_repo="w3c/wcag",
                    source_path="wcag.json",
                    sc_id=num,
                    sections=sections,
                )
                doc.relations.append(Relation("sc", num, "defines"))
                yield doc
    for t in data["terms"]:
        yield Doc(
            doc_id=f"spec:term:{t['id']}",
            doc_type="spec-term",
            ring=1,
            normative=1,
            status="current",
            title=t.get("name"),
            url=TERM_URL.format(id=t["id"]),
            source_repo="w3c/wcag",
            source_path="wcag.json",
            sections=[Section("definition", "body", None, t.get("definition") or "")],
            relations=[Relation("term", t["id"], "defines")],
        )
