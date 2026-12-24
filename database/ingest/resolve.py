"""
Normalise an href (as written in a source document) to (target_kind, target_id).

target_kind:
    term          target_id = 'dfn-keyboard-interface'
    sc            target_id = '2.1.1'
    understanding target_id = slug, e.g. 'non-text-content'
    technique     target_id = 'H37'
    act           target_id = rule id, e.g. '23a2a8'
    aria          target_id = 'role:button' | 'attr:aria-label' | 'aria:<fragment>'
    document      target_id = a doc_id in this corpus (used for intra-doc / other pages)
    external      target_id = NULL   (anything outside the W3C accessibility corpus)
    unresolved    target_id = NULL   (looked internal but could not be mapped; reported)

The resolver needs two lookups built from the spine:
    slug_to_sc   {'non-text-content': '1.1.1', ...}   (criterion.slug)
    anchor_to_sc {'non-text-content': '1.1.1', 'name-role-value': '4.1.2', ...}
"""
import re
from urllib.parse import urlparse, unquote

TECH_RE = re.compile(r"^(?:ARIA|C|F|FLASH|G|H|PDF|SCR|SL|SM|SVR|T)\d+$", re.I)

ARIA_HOSTS = ("www.w3.org/TR/wai-aria", "www.w3.org/TR/wai-aria-1.", "w3c.github.io/aria")


class Resolver:
    def __init__(self, slug_to_sc: dict, known_terms: set, known_techs: set,
                 known_rules: set | None = None, guideline_ids: set | None = None,
                 term_aliases: dict | None = None, aria_names: set | None = None):
        self.slug_to_sc = slug_to_sc
        self.term_aliases = term_aliases or {}   # lowercased name/synonym -> term id
        self.guideline_ids = guideline_ids or set()
        # a few dfn ids are written differently in the wild than in wcag.json
        self.term_alias = {"dfn-human-language": "dfn-human-language-s",
                           "dfn-label": "dfn-labels",
                           "dfn-conforming-alternate-version": "dfn-conforming-alternate-versions",
                           "dfn-assistive-technology": "dfn-assistive-technologies"}
        self.known_terms = known_terms
        self.known_techs = {t.upper() for t in known_techs}
        self.known_rules = known_rules or set()
        self.aria_fragments = set()
        self.aria_names = aria_names or set()   # {'role:button', 'attr:aria-pressed'}

    # ------------------------------------------------------------------
    def resolve(self, href: str, doc_type: str | None = None,
                anchor_text: str | None = None) -> tuple[str, str | None]:
        h = (href or "").strip()
        if not h:
            # <a>term</a>: W3C's term-reference markup, resolved by text like the 11ty build does
            key = re.sub(r"\s+", " ", (anchor_text or "").lower().strip())
            tid = self.term_aliases.get(key)
            return ("term", tid) if tid else ("unresolved", None)
        if h == "#":
            return ("document", "#")         # a placeholder link to the page itself
        if h == "...":
            return ("unresolved", None)
        h = h.replace("{{ trUrl }}", "https://www.w3.org/TR/WCAG22/")
        h = h.replace("{{ techniquesUrl }}", "https://www.w3.org/WAI/WCAG22/Techniques/")
        h = h.replace("{{ understandingUrl }}", "https://www.w3.org/WAI/WCAG22/Understanding/")
        h = unquote(h).strip("()<>")
        if re.search(r"(?:^|/)(?:working-examples|img)/|\.(?:png|jpe?g|gif|svg|pdf|zip|mp[34]|webm|css|js)$",
                     h.split("#")[0], re.I):
            return ("external", None)

        if h.startswith(("/TR/", "/WAI/", "/standards-guidelines/")):
            h = "https://www.w3.org" + h
        p = urlparse(h)
        frag = p.fragment or ""
        path = p.path or ""
        host = (p.netloc or "").lower()

        # -- glossary terms: any #dfn-* on WCAG / local ----------------------
        if frag.startswith("dfn-") and (not host or host.endswith("w3.org")):
            if re.search(r"/TR/(?!WCAG)", path):          # another spec's definitions
                if "wai-aria" in path.lower():
                    return ("aria", f"aria:{frag}")
                return ("external", None)
            frag = self.term_alias.get(frag, frag)
            return ("term", frag) if frag in self.known_terms else ("unresolved", None)

        # -- absolute W3C URLs ----------------------------------------------
        if host.endswith("w3.org"):
            m = re.search(r"/WCAG2?\d?/?Techniques/[a-z-]+/([A-Za-z]+\d+)", path, re.I)
            if m:
                return self._tech(m.group(1))
            m = re.search(r"/WCAG2?\d?/?Understanding/([a-z0-9-]+)", path, re.I)
            if m:
                return self._understanding(m.group(1).replace(".html", ""))
            m = re.search(r"/TR/WCAG\d*/?$", path, re.I)
            if m and frag:
                return self._sc_fragment(frag)
            m = re.search(r"/standards-guidelines/act/rules/(?:[a-z0-9-]+-)?([a-z0-9]{6})/?", path)
            if m:
                return ("act", m.group(1))
            if re.search(r"/WCAG2?\d?/?Techniques/?$", path, re.I):
                return ("document", "techniques:index")
            if re.search(r"/WCAG2?\d?/?Understanding/?$", path, re.I):
                return ("document", "understanding:index")
            m = re.search(r"/WAI/ARIA/apg/(patterns|practices)/([a-z0-9-]+)/(?:examples/([A-Za-z0-9_-]+)/)?$", path)
            if m:
                kind, name, ex = m.groups()
                if ex:
                    return ("document", f"apg:example:{name}/{ex}")
                return ("document", f"apg:{kind[:-1]}:{name}")
            if any(a in (host + path) for a in ARIA_HOSTS) or "/TR/wai-aria" in path:
                return self._aria(frag)
            if "/TR/accname" in path or "/TR/html-aam" in path or "/TR/core-aam" in path:
                return ("external", None)
            return ("external", None)

        # -- any other absolute URL ------------------------------------------
        if host:
            return ("external", None)

        # -- relative, no host -----------------------------------------------
        # ACT rules link siblings as <slug>-<id>.md
        m = re.match(r"^(?:[a-z0-9-]+-)?([a-z0-9]{6})\.md$", path)
        if m:
            return ("act", m.group(1))
        # techniques: ../general/G94, ../html/H37, G94, ../failures/F65, ../../techniques/aria/ARIA9
        m = re.match(r"^(?:\.\./)*(?:techniques/)?(?:[a-z-]+/)?([A-Za-z]+\d+)(?:\.html)?$", path, re.I)
        if m and TECH_RE.match(m.group(1)):
            return self._tech(m.group(1))
        # understanding: name-role-value, ../../Understanding/name-role-value(.html), ../../understanding/20/x.html
        m = re.match(r"^(?:\./|\.\./)*(?:understanding/)?(?:2\d/)?([a-z0-9-]+?)(?:\.html)?$", path, re.I)
        if m and m.group(1) in self.slug_to_sc:
            return self._understanding(m.group(1))
        if m and m.group(1) in self.guideline_ids:
            return ("document", f"spec:guideline:{m.group(1)}")
        if m and m.group(1) in ("conformance", "intro", "refer-to-wcag",
                                "understanding-techniques", "understanding-act-rules",
                                "documenting-accessibility-support", "understanding-metadata"):
            return ("document", f"understanding:{m.group(1)}")
        if re.match(r"^(?:\.\./)*Techniques/?$", path):
            return ("document", "techniques:index")
        if re.match(r"^(?:\.\./)*Understanding/?$", path):
            return ("document", "understanding:index")
        # fragment-only: #procedure, #example-1 -> same document
        if not path and frag:
            if frag in self.slug_to_sc:
                return ("sc", self.slug_to_sc[frag])
            return ("document", f"#{frag}")
        # markdown sources sometimes link glossary entries defined in-page
        return ("unresolved", None)

    # ------------------------------------------------------------------
    def _tech(self, tid):
        tid = tid.upper()
        return ("technique", tid) if tid in self.known_techs else ("unresolved", None)

    TOPIC_PAGES = {"conformance", "intro", "refer-to-wcag", "about", "understanding-techniques",
                   "understanding-act-rules", "documenting-accessibility-support"}

    def _understanding(self, slug):
        if slug in self.slug_to_sc:
            return ("understanding", slug)
        if slug in self.TOPIC_PAGES:
            return ("document", f"understanding:{slug}")
        return ("unresolved", None)

    def _sc_fragment(self, frag):
        if frag in self.slug_to_sc:
            return ("sc", self.slug_to_sc[frag])
        if frag.startswith("dfn-"):
            return ("term", frag) if frag in self.known_terms else ("unresolved", None)
        if frag in self.guideline_ids:
            return ("document", f"spec:guideline:{frag}")
        # principle / conformance anchors on the TR page
        return ("document", f"spec:#{frag}")

    def _aria(self, frag):
        if not frag:
            return ("external", None)
        if frag.startswith("dfn-"):
            return ("aria", f"aria:{frag}")
        target = f"attr:{frag}" if frag.startswith("aria-") else f"role:{frag}"
        if self.aria_names and target not in self.aria_names:
            # a section of the ARIA spec (#global_states, #namecalculation), not a definition
            return ("document", f"aria-spec:#{frag}")
        return ("aria", target)
