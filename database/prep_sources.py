#!/usr/bin/env python3
"""
On hold. The old MDN snapshot (training/corpus.jsonl and reference/mdn-content)
was removed from the repo, so `mdn` stops with a message and `code` skips the MDN
examples until both are pointed at a fresh mdn/content clone.

Prepare the non-WCAG sides of a training mix as exports/sources/<name>.jsonl,
one {"id","source","kind","text"} record per document.

    python3 prep_sources.py            # all three
    python3 prep_sources.py prose mdn code
    python3 prep_sources.py prose --extra book1.txt book2.txt   # add more plain-text prose

prose  WikiText-2 (Wikipedia, CC BY-SA 3.0) from the pytorch/examples repo on
       GitHub, detokenised; lines containing <unk> are dropped; one document
       per top-level article heading. ~1.2M words. Contains no accessibility
       content to speak of, so every WCAG term in a mix is accounted for.
mdn    MDN HTML, CSS and general web-docs pages from ../training/corpus.jsonl
       (the old extractor's output; MDN prose is CC BY-SA 2.5). Chunks of one
       page are re-joined into one document. mdn-accessibility pages are left
       out by default because they quote WCAG; --with-a11y keeps them.
code   HTML/CSS/JS only, no prose: fenced ```html/```css/```js blocks from the
       MDN pages in ../reference/mdn-content (CC0), the W3C working-examples
       in .cache/sources/wcag/working-examples, and every ACT test case in
       wcag.sqlite. This is the 'instances of the thing' side.
"""
import os, re, sys, json, glob, hashlib, sqlite3, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "exports", "sources")
CACHE = os.path.join(ROOT, ".cache")
DB = os.path.join(HERE, "wcag.sqlite")

WIKITEXT_URL = ("https://raw.githubusercontent.com/pytorch/examples/main/"
                "word_language_model/data/wikitext-2/train.txt")


def write(name, records):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"{name}.jsonl")
    n = chars = 0
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            if not r["text"].strip():
                continue
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            n += 1; chars += len(r["text"])
    print(f"{name:6s} {n:6d} documents  {chars:>12,} chars  -> {path}")


# ---------------------------------------------------------------- prose ----
def detok(line):
    s = line.strip()
    s = s.replace(" @-@ ", "-").replace(" @,@ ", ",").replace(" @.@ ", ".")
    s = re.sub(r" ([,.;:!?%)\]'])", r"\1", s)
    s = re.sub(r"([(\[$]) ", r"\1", s)
    s = s.replace(" n't", "n't").replace(" 's", "'s").replace(" 're", "'re").replace(" 've", "'ve")
    s = re.sub(r'" (.*?) "', r'"\1"', s)
    return s


def prose(extra=()):
    path = os.path.join(CACHE, "wikitext2_train.txt")
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        print("downloading WikiText-2 ...")
        urllib.request.urlretrieve(WIKITEXT_URL, path)
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    docs, title, buf = [], None, []
    for raw in open(path, encoding="utf-8"):
        if "<unk>" in raw:
            continue
        m = re.match(r"^((?:= )+)(.*?)((?: =)+)$", raw.strip())
        if m:
            level = m.group(1).count("=")
            if level == 1:
                if buf:
                    docs.append((title, buf))
                title, buf = m.group(2).strip(), []
            else:
                buf.append("#" * level + " " + m.group(2).strip())
            continue
        line = detok(raw)
        if line:
            buf.append(line)
    if buf:
        docs.append((title, buf))
    recs = []
    for i, (t, lines) in enumerate(docs):
        text = (f"# {t}\n\n" if t else "") + "\n\n".join(lines)
        recs.append({"id": f"wikitext2:{i}", "source": f"wikitext-2@{sha}", "kind": "prose", "text": text})
    # any extra plain-text files (e.g. Project Gutenberg books): split into ~40-paragraph documents
    for path in extra:
        raw = open(path, encoding="utf-8", errors="ignore").read()
        paras = [p.strip() for p in re.split(r"\n\s*\n", raw) if p.strip()]
        name = os.path.splitext(os.path.basename(path))[0]
        for j in range(0, len(paras), 40):
            recs.append({"id": f"{name}:{j // 40}", "source": f"file:{name}", "kind": "prose",
                         "text": "\n\n".join(paras[j:j + 40])})
    write("prose", recs)


# ------------------------------------------------------------------ mdn ----
def mdn(with_a11y=False):
    kinds = {"mdn", "mdn-html", "mdn-css"} | ({"mdn-accessibility"} if with_a11y else set())
    pages = {}
    src = os.path.join(ROOT, "training", "corpus.jsonl")
    if not os.path.exists(src):
        sys.exit("mdn: training/corpus.jsonl was removed from the repo; "
                 "point this step at a fresh mdn/content clone first")
    for line in open(src, encoding="utf-8"):
        d = json.loads(line)
        if d.get("type") not in kinds:
            continue
        pages.setdefault(d["path"], []).append((d.get("chunk", 0), d["text"], d["type"]))
    recs = []
    for path, chunks in sorted(pages.items()):
        chunks.sort()
        text = "\n".join(c[1] for c in chunks)
        text = re.sub(r"\A---.*?---\s*", "", text, flags=re.S)   # old frontmatter, if any
        recs.append({"id": f"mdn:{path}", "source": "mdn-content", "kind": chunks[0][2], "text": text})
    write("mdn", recs)


# ----------------------------------------------------------------- code ----
FENCE = re.compile(r"```(html|css|js|javascript|svg)\s*\n(.*?)\n```", re.S | re.I)


def code():
    recs = []
    # MDN fenced examples
    if not os.path.isdir(os.path.join(ROOT, "reference", "mdn-content")):
        print("code: reference/mdn-content was removed from the repo; skipping MDN examples")
    n = 0
    for p in glob.glob(os.path.join(ROOT, "reference", "mdn-content", "**", "*.md"), recursive=True):
        for lang, body in FENCE.findall(open(p, encoding="utf-8", errors="ignore").read()):
            if len(body) < 40:
                continue
            n += 1
            recs.append({"id": f"mdn-example:{n}", "source": "mdn-content",
                         "kind": f"code-{lang.lower()}", "text": body.strip()})
    # W3C working examples (whole pages)
    for p in sorted(glob.glob(os.path.join(ROOT, ".cache", "sources", "wcag", "working-examples", "**", "*.html"),
                              recursive=True)):
        body = open(p, encoding="utf-8", errors="ignore").read().strip()
        if body:
            rel = os.path.relpath(p, os.path.join(ROOT, ".cache", "sources", "wcag"))
            recs.append({"id": f"w3c-example:{rel}", "source": "w3c/wcag", "kind": "code-html", "text": body})
    # ACT test cases
    if os.path.exists(DB):
        con = sqlite3.connect(DB)
        for doc_id, outcome, ord_, lang, body in con.execute(
                "SELECT doc_id, outcome, ord, language, code FROM act_test_case WHERE code IS NOT NULL"):
            recs.append({"id": f"{doc_id}:{outcome}:{ord_}", "source": "w3c/wcag-act-rules",
                         "kind": f"code-{lang or 'html'}", "text": body})
    write("code", recs)


if __name__ == "__main__":
    args = sys.argv[1:] or ["prose", "mdn", "code"]
    with_a11y = "--with-a11y" in args
    extra = args[args.index("--extra") + 1:] if "--extra" in args else []
    args = [a for a in args if a in ("prose", "mdn", "code")]
    for a in args:
        if a == "prose": prose(extra)
        elif a == "mdn": mdn(with_a11y)
        elif a == "code": code()
