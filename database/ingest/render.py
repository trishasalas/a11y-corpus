"""
HTML -> clean Markdown-ish text, with character spans for every link.

render(html) -> Rendered(text, links)
    text   : verbatim prose, whitespace-normalised, blocks separated by blank
             lines, lists as "- " / "1. ", code fenced with its language,
             inline code in backticks, links rendered as their anchor text only.
    links  : [Link(anchor_text, href, gloss, char_start, char_end)]
             invariant: text[char_start:char_end] == anchor_text

This is the single renderer every source flows through, so the span invariant
can be asserted once, database-wide.
"""
from dataclasses import dataclass
import re
from bs4 import BeautifulSoup, NavigableString, Tag, Comment

BLOCK = {"p", "div", "section", "article", "ul", "ol", "li", "dl", "dt", "dd",
         "table", "thead", "tbody", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
         "pre", "blockquote", "figure", "figcaption", "details", "summary",
         "aside", "nav", "header", "footer", "hr", "br", "main"}
SKIP = {"script", "style", "link", "meta", "head", "title"}
HEADING_PREFIX = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ",
                  "h5": "##### ", "h6": "###### "}


@dataclass
class Link:
    anchor_text: str
    href: str
    gloss: str | None
    char_start: int
    char_end: int


@dataclass
class Rendered:
    text: str
    links: list


class _Writer:
    def __init__(self):
        self.parts = []       # list of strings
        self.length = 0
        self.at_line_start = True
        self.pending_blank = False   # a blank line is owed before next text
        self.in_pre = 0
        self.list_stack = []  # ('ul'|'ol', counter)
        self.links = []

    # ---- low level -------------------------------------------------------
    def _raw(self, s):
        if not s:
            return
        self.parts.append(s)
        self.length += len(s)
        self.at_line_start = s.endswith("\n")

    def text(self, s):
        """Emit inline text with whitespace collapsing (unless inside <pre>)."""
        if self.in_pre:
            self._flush_block()
            self._raw(s)
            return
        s = re.sub(r"\s+", " ", s)
        if not s:
            return
        if s == " ":
            if self.at_line_start or self._ends_with_space():
                return
            self._raw(" ")
            return
        self._flush_block()
        if s.startswith(" ") and (self.at_line_start or self._ends_with_space()):
            s = s[1:]
        self._raw(s)

    def _ends_with_space(self):
        return bool(self.parts) and self.parts[-1].endswith((" ", "\n"))

    def _flush_block(self):
        """Materialise an owed blank line / line break before text."""
        if self.pending_blank:
            self.pending_blank = False
            if self.length == 0:
                return
            self._trim_trailing_space()
            if not self.at_line_start:
                self._raw("\n")
            if not (len(self.parts) >= 1 and "".join(self.parts[-2:]).endswith("\n\n")):
                self._raw("\n")

    def _trim_trailing_space(self):
        while self.parts and self.parts[-1].endswith(" "):
            p = self.parts.pop()
            self.length -= len(p)
            p = p.rstrip(" ")
            if p:
                self.parts.append(p)
                self.length += len(p)
        self.at_line_start = (not self.parts) or self.parts[-1].endswith("\n")

    def block_break(self):
        self.pending_blank = True

    def line_break(self):
        self._trim_trailing_space()
        if not self.at_line_start:
            self._raw("\n")

    def prefix(self, s):
        """Start a new line with a prefix (heading marker, list bullet)."""
        self._flush_block()
        if not self.at_line_start:
            self.line_break()
        self._raw(s)

    def result(self):
        text = "".join(self.parts)
        text = re.sub(r"[ \t]+\n", "\n", text)
        return text.strip("\n")


def _lang_of(tag):
    for t in (tag, *tag.find_all("code", limit=1)):
        for c in (t.get("class") or []):
            if c.startswith("language-"):
                return c[len("language-"):]
            if c.startswith("lang-"):
                return c[len("lang-"):]
    return ""


def guess_lang(code: str) -> str:
    """Language for a <pre> with no language class (most WCAG technique examples).
    A heuristic, not W3C's label: html | css | javascript | actionscript | text."""
    c = code.strip()
    if re.search(r"^\s*(?:import (?:fl|flash|mx|com)\.|package\b)|\bflash\.accessibility\b", c, re.M):
        return "actionscript"
    if c.startswith(("<", "&lt;")) or re.search(r"</?[a-z][a-z0-9]*(?:\s[^<>]*)?>", c[:400], re.I):
        return "html"
    if re.search(r"^[^{}\n]*\{[^{}]*:[^{}]*;?[^{}]*\}", c, re.M) and \
            not re.search(r"\b(?:function|var|let|const|return)\b|=>", c):
        return "css"
    if re.search(r"\b(?:function|var|let|const|document\.|window\.|addEventListener)\b|=>", c):
        return "javascript"
    return "text"


def _walk(node, w: _Writer):
    if isinstance(node, Comment):
        return
    if isinstance(node, NavigableString):
        w.text(str(node))
        return
    if not isinstance(node, Tag):
        return
    name = node.name.lower()
    if name in SKIP:
        return

    if name == "pre":
        lang = _lang_of(node) or guess_lang(node.get_text())
        w.block_break()
        w._flush_block()
        w.prefix(f"```{lang}\n")
        w.in_pre += 1
        code = node.get_text()
        code = code.strip("\n")
        w._raw(code)
        w.in_pre -= 1
        w._raw("\n```")
        w.block_break()
        return

    if name == "br":
        w.line_break()
        return
    if name == "hr":
        w.block_break(); w.prefix("---"); w.block_break()
        return

    if name == "a":
        href = node.get("href")
        start = w.length
        # anchor may begin with whitespace that will be collapsed/stripped
        for child in node.children:
            _walk(child, w)
        end = w.length
        if True:  # href-less <a>term</a> is how W3C authors mark glossary references
            href = href if href is not None else ""
            text = "".join(w.parts)
            seg_start, seg_end = start, end
            # trim to the visible anchor text
            while seg_start < seg_end and text[seg_start] in " \n":
                seg_start += 1
            while seg_end > seg_start and text[seg_end - 1] in " \n":
                seg_end -= 1
            anchor = text[seg_start:seg_end]
            if anchor:
                w.links.append(Link(anchor, href, node.get("title"), seg_start, seg_end))
        return

    if name == "code" and not w.in_pre:
        w.text("`")
        for child in node.children:
            _walk(child, w)
        # make sure the closing backtick hugs the content
        w._trim_trailing_space()
        w._raw("`")
        return

    if name in ("strong", "b"):
        w.text("**"); [_walk(c, w) for c in node.children]; w._trim_trailing_space(); w._raw("**"); return
    if name in ("em", "i", "cite", "dfn", "var"):
        w.text("*"); [_walk(c, w) for c in node.children]; w._trim_trailing_space(); w._raw("*"); return
    if name == "abbr":
        [_walk(c, w) for c in node.children]
        return
    if name == "img":
        alt = (node.get("alt") or "").strip()
        if alt:
            w.text(f"[image: {alt}]")
        return

    if name in HEADING_PREFIX:
        w.block_break()
        w.prefix(HEADING_PREFIX[name])
        for child in node.children:
            _walk(child, w)
        w.block_break()
        return

    if name in ("ul", "ol"):
        nested = bool(w.list_stack)
        w.block_break()
        if not nested:
            w._flush_block()
        w.list_stack.append([name, 0])
        for child in node.children:
            _walk(child, w)
        w.list_stack.pop()
        w.block_break()
        return

    if name == "li":
        depth = max(len(w.list_stack) - 1, 0)
        indent = "  " * depth
        if w.list_stack:
            w.list_stack[-1][1] += 1
            n = w.list_stack[-1][1]
            marker = f"{n}. " if w.list_stack[-1][0] == "ol" else "- "
        else:
            marker = "- "
        # list items are single-line unless they contain blocks
        w._trim_trailing_space()
        if not w.at_line_start:
            w.line_break()
        w.pending_blank = False
        w.prefix(indent + marker)
        for child in node.children:
            if isinstance(child, Tag) and child.name in ("ul", "ol"):
                _walk(child, w)
                w.pending_blank = False
            elif isinstance(child, Tag) and child.name == "p":
                for c in child.children:
                    _walk(c, w)
                w.text(" ")
            else:
                _walk(child, w)
        w._trim_trailing_space()
        w.line_break()
        return

    if name == "dt":
        w.block_break(); w.prefix("**"); [_walk(c, w) for c in node.children]
        w._trim_trailing_space(); w._raw("**"); w.line_break(); return
    if name == "dd":
        w.pending_blank = False
        w.prefix(": ")
        for child in node.children:
            if isinstance(child, Tag) and child.name == "p":
                for c in child.children:
                    _walk(c, w)
                w.text(" ")
            else:
                _walk(child, w)
        w._trim_trailing_space()
        w.line_break()
        return

    if name == "tr":
        w.pending_blank = False
        w._trim_trailing_space()
        if not w.at_line_start:
            w.line_break()
        cells = [c for c in node.children if isinstance(c, Tag) and c.name in ("td", "th")]
        w.prefix("| ")
        for i, cell in enumerate(cells):
            for c in cell.children:
                _walk(c, w)
            w._trim_trailing_space()
            w._raw(" |" + (" " if i < len(cells) - 1 else ""))
        w.line_break()
        return
    if name == "table":
        w.block_break(); [_walk(c, w) for c in node.children]; w.block_break(); return

    if name in BLOCK:
        w.block_break()
        for child in node.children:
            _walk(child, w)
        w.block_break()
        return

    # any other inline element
    for child in node.children:
        _walk(child, w)


def render(html: str) -> Rendered:
    soup = BeautifulSoup(html, "lxml")
    body = soup.body if soup.body is not None else soup
    w = _Writer()
    for child in body.children:
        _walk(child, w)
    text = "".join(w.parts)
    # final normalisation must not move characters before any link span:
    # we only strip trailing whitespace per line and leading/trailing newlines
    # from the whole, then fix spans by the same offsets.
    lines = text.split("\n")
    cleaned, offset_map, pos, newpos = [], [], 0, 0
    for i, line in enumerate(lines):
        stripped = line.rstrip(" \t")
        offset_map.append((pos, newpos, len(stripped)))
        cleaned.append(stripped)
        pos += len(line) + 1
        newpos += len(stripped) + 1
    out = "\n".join(cleaned)
    # collapse 3+ newlines to 2 -- again tracking offsets
    final, final_links_shift = [], []
    j = 0
    shift = 0
    removed_at = []  # positions in `out` that were dropped
    prev_nl = 0
    for idx, ch in enumerate(out):
        if ch == "\n":
            prev_nl += 1
            if prev_nl > 2:
                removed_at.append(idx)
                continue
        else:
            prev_nl = 0
        final.append(ch)
    lead = 0
    final_text = "".join(final)
    stripped_text = final_text.strip("\n")
    lead = len(final_text) - len(final_text.lstrip("\n"))

    def remap(p):
        # 1) per-line rstrip
        line_no = text.count("\n", 0, p)
        old_start, new_start, new_len = offset_map[line_no]
        col = p - old_start
        col = min(col, new_len)
        q = new_start + col
        # 2) removed newlines
        q -= sum(1 for r in removed_at if r < q)
        # 3) leading strip
        return q - lead

    links = []
    for L in w.links:
        s, e = remap(L.char_start), remap(L.char_end)
        if stripped_text[s:e] != L.anchor_text:
            # fall back: locate the anchor near the remapped position
            k = stripped_text.find(L.anchor_text, max(0, s - 3))
            if k < 0:
                continue
            s, e = k, k + len(L.anchor_text)
        links.append(Link(L.anchor_text, L.href, L.gloss, s, e))
    return Rendered(stripped_text, links)


if __name__ == "__main__":
    import sys
    r = render(open(sys.argv[1], encoding="utf-8").read())
    print(r.text)
    print("----", len(r.links), "links")
    for L in r.links[:20]:
        assert r.text[L.char_start:L.char_end] == L.anchor_text
        print(f"  [{L.anchor_text}] -> {L.href}")
