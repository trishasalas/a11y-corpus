"""Writes train/samples/decorative-alt.jsonl: 50 hand-written (not W3C) samples on decorative images and alt text.

The position they teach is an auditing interpretation, not W3C text: a decorative image with short,
accurate alt text rarely fails 1.1.1; filler or wrong alt text fails. See samples/README.md.
"""
import json
# Decorative images (none of these objects are used in the probes).
DECOR = [
  ("hero-wave.svg", "a blue wave shape behind the page heading", "Blue wave"),
  ("flourish.png", "a curly flourish under a section title", "Decorative flourish"),
  ("stars-bg.jpg", "a starry background behind a sign-up form", "Night sky with stars"),
  ("corner-dots.png", "a cluster of dots in the corner of a card", "Dot pattern"),
  ("bullet-arrow.gif", "a small arrow used as a list bullet", "Arrow"),
  ("coffee-mood.jpg", "a mood photo of a coffee cup beside an article about budgeting", "Cup of coffee on a wooden table"),
  ("divider-zigzag.png", "a zigzag rule between two paragraphs", "Zigzag line"),
  ("confetti.svg", "confetti shapes around a thank-you message", "Confetti"),
]
FILLER = ["spacer", "image", "graphic", "img_0042.png", "decoration", "picture"]
# Informative images.
INFO = [
  ("sales-q3.png", "a bar chart of third-quarter sales by region",
   "Bar chart: third-quarter sales by region. North 40%, South 25%, East 20%, West 15%.", "chart"),
  ("staff-jo.jpg", "a portrait that identifies the author of a post",
   "Jo Rivera, author", "photo"),
  ("icon-print.svg", "a printer icon that is the only content of a Print button",
   "Print", "icon"),
  ("warning.png", "a warning sign that is the only indication a field has an error",
   "Error", "warning.png"),
  ("floorplan.png", "a floor plan that shows where the exits are",
   "Floor plan: exits at the north stairwell and the east lobby.", "plan"),
]
out = []
def add(kind, text):
    out.append({"doc_id": f"authored:decorative-alt:{len(out)+1:02d}", "doc_type": "authored-sample",
                "status": "authored", "case": kind, "text": text})

for i, (f, what, alt) in enumerate(DECOR):
    # 1. empty alt passes
    add("decorative-empty-alt", f"""## Passed Example

This `img` element is {what}. It is decorative, and it has an empty `alt` attribute, so assistive technologies ignore it. It passes Success Criterion 1.1.1.

```html
<img src="/images/{f}" alt="" />
```""")
    # 2. harmless alt usually passes
    add("decorative-harmless-alt", f"""### Auditor note: decorative image with alt text

The image is {what}. It is decorative, but it has the alt text "{alt}". The text is accurate and short, and it does not mislead anyone. A screen reader user hears one extra phrase. This is not a barrier, so it passes 1.1.1. An empty `alt` would be better, and an auditor can suggest that, but this image rarely fails.

```html
<img src="/images/{f}" alt="{alt}" />
```""")
    # 3. filler alt fails
    filler = FILLER[i % len(FILLER)]
    add("decorative-filler-alt", f"""## Failed Example

This `img` element is {what}. It should be ignored, but its alt text is "{filler}". That text is incorrect: it tells a screen reader user nothing and adds noise. It fails Success Criterion 1.1.1 (see failure F39).

```html
<img src="/images/{f}" alt="{filler}" />
```""")

for f, what, good, bad in INFO:
    add("informative-good-alt", f"""## Passed Example

This `img` element is {what}. Its alt text gives the same information as the image, so it passes 1.1.1.

```html
<img src="/images/{f}" alt="{good}" />
```""")
    add("informative-wrong-alt", f"""## Failed Example

This `img` element is {what}. Its alt text is "{bad}", which does not give the information the image gives. The alt text is incorrect, so it fails 1.1.1.

```html
<img src="/images/{f}" alt="{bad}" />
```""")
    add("informative-missing-alt", f"""## Failed Example

This `img` element is {what}, and it has no `alt` attribute. It has no text alternative, so it fails 1.1.1 (see failure F65).

```html
<img src="/images/{f}" />
```""")
    add("informative-empty-alt", f"""## Failed Example

This `img` element is {what}, but it has an empty `alt` attribute. The image carries information, and the empty alt hides it from assistive technologies, so it fails 1.1.1.

```html
<img src="/images/{f}" alt="" />
```""")

# Short prose summaries in a Q&A voice.
QA = [
 ("Does a decorative image with alt text fail 1.1.1?",
  "Rarely. If the alt text is accurate and does not mislead, a decorative image with alt text passes. An empty alt is better practice. It fails when the alt text is incorrect, for example filler such as \"spacer\" or \"image\", or a file name."),
 ("Which decorative images pass 1.1.1?",
  "A decorative image passes when it has an empty alt attribute, when it is a CSS background, or when it has short, accurate alt text that does not mislead. It fails when its alt text is filler or wrong."),
 ("When does an image with alt text fail?",
  "Having alt text is not the problem. An image fails when its alt text is incorrect: when it does not give the information an informative image gives, or when it is filler text such as \"graphic\" on an image that should be ignored."),
 ("Does every image need alt text that describes it?",
  "No. Informative images need alt text that gives the same information. Decorative images should have an empty alt so that they are ignored. If a decorative image has accurate alt text, it still passes in most audits."),
 ("Is alt=\"\" a failure?",
  "Not on a decorative image: alt=\"\" on a decorative image passes. On an informative image, alt=\"\" hides the information, so it fails."),
 ("How should an auditor treat a decorative image with a short, accurate alt?",
  "As a pass, with an optional suggestion to use an empty alt. Fail it only if the alt text is incorrect, misleading, or filler."),
]
for q, a in QA:
    add("qa", f"Question: {q}\nAnswer: {a}")

with open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "decorative-alt.jsonl"), "w") as fh:
    for r in out:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
import collections; print(len(out), collections.Counter(r["case"] for r in out))
