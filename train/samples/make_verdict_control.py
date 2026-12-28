"""Writes train/samples/verdict-control.jsonl: 50 authored (not W3C) samples for a word-frequency control.

They match decorative-alt.jsonl in size (about 4.3k tokens) and in how often they use the verdict
verbs (about 25 "passes" and 35 "fails"), and are about topics unrelated to images, alt text or accessibility (car
inspections, exams, software tests, food safety, bridges). If adding them moves the toy model's
pass/fail lean on probes/decorative-alt.json as much as the decorative samples did, word frequency
alone explains that shift. See samples/README.md.
"""
import json, os

CASES = [
  # (thing, check, passing detail, failing detail)
  ("The car", "its yearly safety inspection", "the brakes stop it within the required distance", "one brake light is out"),
  ("The student", "the driving exam", "she signals at every turn and parks within the lines", "he rolls through a stop sign"),
  ("The unit test", "the build", "the function returns the expected total", "the function returns null for an empty list"),
  ("The restaurant", "the health inspection", "the fridge holds food below five degrees", "raw chicken is stored above the salad"),
  ("The bridge", "the load test", "it carries twice the rated weight without bending", "a weld cracks under the rated weight"),
  ("The parcel", "the drop test", "the glass inside is still whole after a one-metre drop", "the box splits open on the first drop"),
  ("The pilot", "the flight check", "every step of the landing checklist is done in order", "the landing gear is lowered too late"),
  ("The swimmer", "the lifeguard test", "she swims two hundred metres without stopping", "he cannot tread water for two minutes"),
  ("The bicycle helmet", "the impact test", "the shell absorbs the blow and stays in one piece", "the strap buckle snaps on impact"),
  ("The password", "the strength check", "it is long and mixes words and numbers", "it is the word \"password\""),
]
NEUTRAL = [
  "The check is done by a trained inspector who follows the same written checklist every time.",
  "Each step is recorded on a paper form, and a copy is kept in the office for a year.",
  "The whole check takes about twenty minutes, and the owner may watch while it is done.",
  "The inspector explains each step out loud, so that nobody is surprised by the result.",
  "The rules for this check are published every spring and are the same in every town.",
  "If the owner disagrees, a second inspector can repeat the check on another day.",
]
out = []
def add(text, says):
    n = NEUTRAL[len(out) % len(NEUTRAL)] + " " + NEUTRAL[(len(out) + 3) % len(NEUTRAL)]
    out.append({"doc_id": f"authored:verdict-control:{len(out)+1:02d}", "doc_type": "authored-sample",
                "status": "authored", "says": says, "text": text.replace("{N}", n)})

for i, (thing, check, good, bad) in enumerate(CASES):
    low = thing[0].lower() + thing[1:]
    Good = good[0].upper() + good[1:]
    add(f"""## Inspection report

{thing} is checked during {check}. {{N}} The result is clear: {good}. Because of that, {low} passes, and the inspector signs the form.""", "passes")
    add(f"""## Inspection report

{thing} is checked during {check}. {{N}} The result is clear: {bad}. Because of that, {low} fails, and the inspector writes down what to fix.""", "fails")
    verdict = "it passes" if i % 2 == 0 else "it is approved"
    add(f"""Question: Does {low} get through {check}?
Answer: Yes. {Good}, so {verdict}. {{N}} If {bad}, it fails instead.""", "both")
    add(f"""Question: What happens if {bad}?
Answer: Then {low} fails {check}. {{N}} Once that is fixed, it is checked again, and if {good}, it is approved.""", "fails")
    second = "It fails when" if i % 2 == 0 else "It is rejected when"
    add(f"""Note: {thing} passes {check} only when {good}. {second} {bad}. {{N}} A small problem that does not affect safety is written down, but it does not change the result.""", "both")

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verdict-control.jsonl")
with open(path, "w") as fh:
    for r in out:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(out), "samples ->", path)
