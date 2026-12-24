# Validation report

Built 2026-12-24T15:13:10+00:00  
- `wcag2.2.json` — Official W3C WCAG 2.2 JSON (principles tree + terms).
- `arrm-wcag-sc.csv` — ARRM role matrix (w3c/wai-arrm _data/arrm/arrm-wcag-sc.csv @ 4588dadf9add); covers 84 of 87 SCs.
- `w3c/wcag` @ `1c963c2e30c429e04071ce0d4d564f2382642d29`
- `w3c/wcag-act-rules` @ `72ae72097aefab2842a9a93279656dcb2e1ab312`
- `w3c/aria` @ `7c5538393f1653df2170e16c5912f1e4ba4bc71b`
- `w3c/aria-practices` @ `cd214bd34a458293874367971d546c7c08c0e5d7`
- `w3c/html-aria` @ `9fd6a745b6be74dc17d24197ba3cf9c056f12e81`

## Documents

| ring | doc_type | status | docs |
|---|---|---|---|
| 1 | spec-sc | current | 86 |
| 1 | spec-sc | obsolete | 1 |
| 1 | spec-term | current | 101 |
| 1 | technique | current | 433 |
| 1 | technique | obsolete | 93 |
| 1 | understanding | current | 106 |
| 1 | understanding | obsolete | 1 |
| 2 | act-rule | current | 37 |
| 2 | act-rule | obsolete | 7 |
| 2 | act-rule | proposed | 50 |
| 3 | apg | current | 38 |
| 3 | apg-example | current | 76 |
| 3 | aria-spec | current | 151 |
| 3 | aria-spec | obsolete | 2 |
| 3 | html-aria | current | 139 |

Sections: 6371, links: 17805, relations: 1107, term mentions: 42321, ACT test cases: 1243

Verbatim fidelity: **6371 / 6371** sections carry exactly their source's words (BeautifulSoup `get_text()`, compared ignoring spacing and markup)

### Code blocks by language

| doc_type | language | blocks |
|---|---|---|
| act-rule | html | 1271 |
| act-rule | svg | 16 |
| act-rule | javascript | 12 |
| act-rule | css | 6 |
| act-rule | xml | 4 |
| act-rule | xhtml | 1 |
| act-rule | js | 1 |
| apg | html | 63 |
| apg-example | javascript | 81 |
| apg-example | css | 64 |
| apg-example | html | 55 |
| aria-spec | html | 39 |
| technique | html | 473 |
| technique | css | 92 |
| technique | text | 67 |
| technique | javascript | 39 |
| technique | actionscript | 26 |
| technique | xml | 12 |
| technique | php-template | 5 |
| technique | java | 4 |
| technique | php | 3 |
| technique | vbnet | 3 |
| technique | apache | 3 |
| technique | js | 1 |
| technique | python | 1 |
| understanding | html | 8 |
| act test case | html | 1221 |
| act test case | js | 1 |
| act test case | svg | 16 |
| act test case | xhtml | 1 |
| act test case | xml | 4 |

Languages on technique examples without a W3C label are inferred (`render.guess_lang`).

### Section kinds

| doc_type | kind | sections |
|---|---|---|
| act-rule | expectation | 106 |
| act-rule | test-cases | 94 |
| act-rule | requirements | 94 |
| act-rule | glossary | 94 |
| act-rule | description | 94 |
| act-rule | background | 94 |
| act-rule | applicability | 94 |
| act-rule | input-aspects | 86 |
| act-rule | assumptions | 34 |
| act-rule | accessibility-support | 34 |
| act-rule | input-rules | 8 |
| apg | body | 47 |
| apg | about | 37 |
| apg | attributes | 30 |
| apg | keyboard | 29 |
| apg | examples | 29 |
| apg | example | 1 |
| apg-example | code | 200 |
| apg-example | keyboard | 62 |
| apg-example | attributes | 62 |
| apg-example | about | 61 |
| apg-example | accessibility-features | 53 |
| apg-example | body | 32 |
| apg-example | at-support | 18 |
| aria-spec | characteristics | 174 |
| aria-spec | description | 153 |
| html-aria | implicit | 139 |
| html-aria | element | 139 |
| html-aria | allowances | 139 |
| spec-sc | body | 87 |
| spec-sc | note | 46 |
| spec-sc | p | 5 |
| spec-term | body | 101 |
| technique | description | 526 |
| technique | tests | 523 |
| technique | examples | 521 |
| technique | applicability | 516 |
| technique | meta | 512 |
| technique | related | 399 |
| technique | resources | 251 |
| technique | notice | 93 |
| technique | body | 14 |
| understanding | intent | 100 |
| understanding | brief | 87 |
| understanding | benefits | 84 |
| understanding | techniques | 83 |
| understanding | examples | 81 |
| understanding | resources | 58 |
| understanding | body | 46 |
| understanding | advisory | 1 |

## Coverage

- Techniques linked from `technique_sc` with no technique document: **0**
- Technique documents with no spine row (`tech_id` NULL; not in wcag.json): **133** (93 obsolete)
- Placeholder techniques in spine: 53
- Understanding topic pages (no SC): 20

## Links

| target_kind | links |
|---|---|
| external | 7447 |
| document | 4139 |
| aria | 2877 |
| technique | 1885 |
| term | 799 |
| understanding | 337 |
| sc | 230 |
| act | 83 |
| unresolved | 8 |

Unresolved internal links: **8 / 10358 = 0.08%** (threshold 2%)

Href-less `<a>term</a>` references (W3C term markup): term 144, unresolved 1

### Unresolved by source

| doc_type | unresolved |
|---|---|
| apg-example | 5 |
| understanding | 2 |
| act-rule | 1 |

### Most common unresolved hrefs

| href | n | example doc |
|---|---|---|
| mailto:public-agwg-comments@w3.org?subject=%5BUnderstanding%20and%20Techniques%20Feedback%5D | 2 | understanding:about |
| javascript:history.go(0) | 2 | apg:example:carousel/carousel-1-prev-next |
| ./treegrid-1.html?cell=start | 1 | apg:example:treegrid/treegrid-1 |
| ./treegrid-1.html?cell=force | 1 | apg:example:treegrid/treegrid-1 |
| ./treegrid-1.html?cell | 1 | apg:example:treegrid/treegrid-1 |
|  | 1 | act:bc4a75 |

## ACT rules

| outcome | test cases |
|---|---|
| failed | 403 |
| inapplicable | 358 |
| passed | 482 |

- Rules with no test cases: 0
- Rules with no SC relation: 27

### Rules per SC (top 15)

| sc | handle | rules |
|---|---|---|
| 4.1.2 | Name, Role, Value | 10 |
| 1.1.1 | Non-text Content | 7 |
| 1.3.1 | Info and Relationships | 4 |
| 3.1.1 | Language of Page | 4 |
| 1.4.12 | Text Spacing | 3 |
| 2.4.4 | Link Purpose (In Context) | 3 |
| 2.4.9 | Link Purpose (Link Only) | 3 |
| 1.2.1 | Audio-only and Video-only (Prerecorded) | 2 |
| 1.4.4 | Resize Text | 2 |
| 2.1.1 | Keyboard | 2 |
| 2.2.4 | Interruptions | 2 |
| 2.4.2 | Page Titled | 2 |
| 2.4.6 | Headings and Labels | 2 |
| 2.5.4 | Motion Actuation | 2 |
| 3.1.2 | Language of Parts | 2 |

## Term exposure

| linked | mentions | distinct terms |
|---|---|---|
| 0 | 39061 | 242 |
| 1 | 3260 | 251 |

### Terms by mentions (top 20)

| term | linked | surface |
|---|---|---|
| content | 66 | 4713 |
| text | 19 | 4403 |
| role | 2 | 3035 |
| technology | 6 | 2648 |
| name | 4 | 2377 |
| assistive technology | 12 | 1549 |
| label | 13 | 1303 |
| target | 2 | 1186 |
| state | 3 | 1129 |
| web page | 63 | 963 |
| audio | 7 | 797 |
| user agent | 17 | 674 |
| section | 4 | 624 |
| video | 11 | 553 |
| conformance | 5 | 486 |
| presentation | 8 | 453 |
| flash | 4 | 433 |
| region | 1 | 427 |
| mechanism | 25 | 350 |
| viewport | 5 | 323 |

### Terms never mentioned outside their own definition

(none)

## Assertions

- all assertions passed
