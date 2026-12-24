"""
Shared helpers for the ARIA-family sources (w3c/aria, w3c/aria-practices,
w3c/html-aria).

These sources are respec or 11ty documents whose cross-references are written
in shorthand that the published site expands with JavaScript:

    <rref>button</rref>  <pref>aria-label</pref>  <sref>aria-pressed</sref>
    <a class="role-reference" href="#dialog">     (APG)
    <a href="#index-aria-generic">                (html-aria)
    <a>widget</a>                                 (term reference, by text)

normalise_refs() rewrites them into ordinary <a href> elements pointing at the
WAI-ARIA TR page, so the shared resolver maps them to ('aria', 'role:x' |
'attr:aria-x' | 'aria:dfn-x') like any other link. Text is not changed: only
the wrapping element and its href.
"""
import re
from bs4 import BeautifulSoup, Tag

ARIA_TR = "https://www.w3.org/TR/wai-aria-1.3/"
ARIA_URL = ARIA_TR + "#{id}"


def dfn_slug(text):
    """respec's id for a <dfn> without one: 'dfn-' + lowercased, hyphenated text."""
    t = re.sub(r"\s+", " ", text).strip().lower()
    t = re.sub(r"[^a-z0-9 -]", "", t)
    return "dfn-" + re.sub(r"[ ]+", "-", t)


def aria_terms(soup):
    """ARIA spec <dfn>s -> {lowercased name or data-lt alias: 'dfn-x'}."""
    out = {}
    for d in soup.find_all("dfn"):
        name = re.sub(r"\s+", " ", d.get_text()).strip().lower()
        if not name:
            continue
        did = d.get("id") or dfn_slug(name)
        if not did.startswith("dfn-"):
            did = "dfn-" + did
        for n in [name] + [a.strip().lower() for a in (d.get("data-lt") or "").split("|") if a.strip()]:
            out.setdefault(n, did)
    return out


def _term_id(text, terms):
    key = re.sub(r"\s+", " ", text).strip().lower()
    for k in (key, key[:-1] if key.endswith("s") else None,
              key[:-2] if key.endswith("es") else None,
              key[:-3] + "y" if key.endswith("ies") else None):
        if k and k in terms:
            return terms[k]
    return None


def normalise_refs(node: Tag, soup: BeautifulSoup, terms: dict | None = None):
    """Rewrite ARIA shorthand references inside node, in place."""
    for t in node.find_all(["rref", "pref", "sref"]):
        a = soup.new_tag("a", href=ARIA_URL.format(id=t.get_text(strip=True)))
        a.extend(list(t.contents))
        t.replace_with(a)
    for a in node.find_all("a"):
        href = a.get("href")
        cls = a.get("class") or []
        if href and href.startswith("#") and any(c in cls for c in
                                                ("role-reference", "property-reference", "state-reference")):
            a["href"] = ARIA_URL.format(id=href[1:])
        elif href and href.startswith("#index-aria-"):
            a["href"] = ARIA_URL.format(id=href[len("#index-aria-"):])
        elif not href and a.get("data-cite"):
            spec, _, frag = a["data-cite"].partition("#")
            if spec.startswith("wai-aria"):
                a["href"] = ARIA_TR + (f"#{frag}" if frag else "")
            else:
                a.unwrap()
        elif not href:
            tid = _term_id(a.get_text(" "), terms or {})
            if tid:
                a["href"] = ARIA_URL.format(id=tid)
            else:
                a.unwrap()


def respec_shorthand(html: str) -> str:
    """[^a^] / [^a/href^] -> <code>a</code> / <code>href</code>; [[REF]] biblio refs stay."""
    pat = re.compile(r"\[\^([\w-]+(?:/[\w-]+)?)\^\]")

    def name(m):
        el, _, attr = m.group(1).partition("/")
        return attr or el
    # inside an existing <code>: plain name; elsewhere: wrapped in <code>
    html = re.sub(r"<code\b[^>]*>.*?</code>", lambda c: pat.sub(name, c.group(0)), html, flags=re.S)
    return pat.sub(lambda m: f"<code>{name(m)}</code>", html)


def aria_names(aria_index_html: str) -> set:
    """{'role:button', 'attr:aria-pressed', ...} defined in the ARIA spec."""
    out = set()
    aria_index_html = re.sub(r"<!--.*?-->", "", aria_index_html, flags=re.S)   # e.g. password, text (ARIA 2.0)
    for tag, name in re.findall(r"<(rdef|pdef|sdef)>\s*([\w-]+)\s*</\1>", aria_index_html):
        out.add(("role:" if tag == "rdef" else "attr:") + name)
    return out
