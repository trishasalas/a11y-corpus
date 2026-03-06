---
source: dpub
path: 2015/dia-del-w3c-2015-10/index.html
type: general
---

The Future of W3C Digital Publishing
## The Future of W3C Digital Publishing

### Ivan Herman, W3C 

#### [“Día del W3C en España 2015: el futuro de la edición digital”, Madrid, Spain](http://www.w3c.es/Eventos/2015/DiaW3C/)

#### 2015-10-14

This work is licensed under a [Creative Commons Attribution 3.0 License](http://creativecommons.org/licenses/by-nd/3.0/), with attribution to [W3C](http://www.w3.org). Copyright ©2015 W3C® (MIT, ERCIM, Keio, Beihang)
## These Slides are Available on the Web 

See: [`http://w3c.github.io/dpub/dia-del-w3c-2015-10/index.html/`](http://w3c.github.io/dpub/dia-del-w3c-2015-10/index.html)

(Slides are in HTML)
## DPUB IG Origins

- The publishing industry is, probably, the most important user of W3C’s Web technologies after (traditional) browsers: 

  - almost *all* journals, magazines, etc., have an online version these days
  - scholarly publishing cannot exist without the Web any more
  - EPUB is, essentially, a frozen and packaged Web site

- The quality requirements of this industry are very high: 

  - high quality typesetting, graphics, etc.
  - new forms of publishing will be based on high level of interactions, rich media, …
  - common document and data publishing comes to the fore

## DPUB IG Origins (cont.)

- But… the publishing industry had been in an entirely “passive” mode v.a.v. Web technologies 

  - no participation in the development of fundamental Web technologies
  - W3C (and many other standard bodies) hardly know about the requirements that this industry may have
  - the potential synergy between Web developers and publishers is missed out

- Consequence: Working Groups at W3C set their priorities without knowing about, and considering, the publishing industry

## DPUB IG Origins (cont.)

- W3C and IDPF organized a series of exploratory workshops in 2012 to create a missing synergy among communities
- The W3C [Digital Publishing Interest Group](https://www.w3.org/dpub/IG/) was formally created in May 2013
- DPUB IG has weekly teleconferences and bi-annual face to face meetings

##  DPUB IG Mission

- Experts familiar with the ins and outs of digital publishing and its associated industry groups identify issues that are not addressed by the Open Web Platform
- Goal is to raise issues to W3C working groups who can update or develop specs based on the needs of the publishing community.
- Work on a future vision of Digital Publishing called “Portable Web Publications (PWP)”

See our [website](https://www.w3.org/dpub/IG/wiki/Main_Page) for more detail.
## IDPF and W3C

|
|
|
| IDPF | W3C | Standards for the Electronic Publishing and Content Consumption (EPUB) | Standards for the General Web Technologies | Builds on lower level Web (e.g., W3C) Standards | Builds on lower level Internet (e.g., IETF, ECMA) Standards | Does *not* develop standards beyond publishing | Does *not* develop industry specific standards if there is another home for those |

The key is *collaboration*.
### Some results of the past two years

## Layout and Styling

- An evolving document: [“Requirements for Latin Text Layout and Pagination”](http://w3c.github.io/dpub-pagination/)
- Describes issues like hyphenation, spreads and bleeds, drop caps, pagination, etc.
- Has greatly influenced some current CSS Work, e.g. [“CSS Inline Layout Module Level 3”](http://www.w3.org/TR/css-inline-3/) (handling initial letters, dropcaps), or [“CSS Generated Content for Paged Media Module”](http://www.w3.org/TR/css-gcpm-3/) (handling running heads and footers)

## Priorities for CSS…

- Another evolving document: [“Priorities for CSS from the DPUB IG”](http://w3c.github.io/dpub-pagination/)

  - major emphasis on pagination-related features

- Provides a list of the top CSS priorities, and their current availability 
- Also influences the work of the CSS Working Group

## Content and Markup

- Goal: identify the semantics of the HTML elements 

  - “abstract”, “indexed term”, “footnote”, "chapter", …

- Express structural information (“where can that element be used”)
- Do it in a forward looking way in terms of W3C standards. 

  - i.e., move away from `epub:type` used in EPUB 3
  - the resulting HTML should be valid

- These terms may be useful for the Web at large! 

## Content and Markup: Approach Chosen

- Use [“Accessible Rich Internet Applications (WAI-ARIA)”](http://www.w3.org/TR/wai-aria/) as a basic mechanism: 

  - use specific attributes in HTML
  - attribute values convey a specific semantics
  - values mapped on Assistive Technologies interfaces

## Content and Markup: DPUB ARIA module

- A Digital Publishing ARIA module is in development
- Publishing terms become part of ARIA

```
<section role="doc-appendix">
  <h1>Appendix A. Historical Timeline</h1>
   …
</section>
```

### Major work coming up: Portable Web Publications (PWP)

## PWP is a Vision for the Future

## The Vision

- Portable Web Publication are fully native citizen of the Web
- Separation between online Web sites and offline/packaged (e.g., “EPUB”) is diminished to zero
- This means: 

  - content authored for primarily offline use can be used online by loading it into a browser
  - content authored for primarily online use can be easily saved as a portable document for offline use
  - these should be doable smoothly, solely based on the user’s interaction

## The Vision

- Publishers can choose to utilize either or both of these publishing modes
- Users can choose either or both of these consumption modes
- Essential features flow seamlessly between on-line and off-line modes, like 

  - cross-references, user annotations, access to on-line databases
  - licensing and rights management
  - etc.

ibta arabia
## For Example: Book in a Browser
Extract of Joseph Reagle’s Book as ePUB

- On a desktop I may want to read a book just like a Web page: 

  - easily follow a link “out” of the book
  - create bookmarks “into” a page in a book
  - use useful plugins and tools that my browser may have
  - create annotations

## For Example: Book in a Browser (cont.)
[Extract of Joseph Reagle’s Book](http://reagle.org/joseph/2010/gfc/chapter-4.html) as ePUB

- But:

  - sometimes I may need the computing power of my desk-top for, e.g., interactive 3D content
  - at other times I may also want to use a small dedicated reader device to read the book on the beach…

- All these on *the same* book (not conversions from one format to the other)!

## For Example: I May Not Be Online…
[Bryan Ong](http://j.mp/1t7BxJN), Flickr

- I may find an article on the Web that I want to review, annotate, etc., while commuting home on a train
- I want the results of the annotations to be back online, when I am back on the Internet

  - Note: some browsers have an “archiving” possibility, but they are not interoperable 

    - the content can definitely not be read on a dedicated reader

## For Example: Scholarly Publishing
Screen dump of an article [“Sub-strains of Drosophila Canton-S…”](http://bit.ly/1wFcfWC) on F1000

- My paper is published, primarily, on-line, but people may want to download it for offline use
- The format of the paper should be adaptable to my reading environment 

  - do not want a two column, fixed layout file that I cannot handle on my iPad…

- My “paper” may also contain video, audio, data, programs… 

  - scholarly publishing is not text only any more!

## For Example: Educational Materials
[Merrill College of Journalism](http://j.mp/1t7Gpie), Flickr

- What is an educational publication?

  - *a book* that requires offline access?
  - *a packaged application* with built-in interactive tests, animated examples?
  - *a Web client* reaching out to Web services for assessing test results, to encyclopedia, …?
  - *an interactive data container* storing various data for, e.g., demonstrations?

- The borderline between a “book” and a “(Web) Application” are becoming blurred!

### Synergy effects of convergence

## Advantage for Publishers‘ Community 
[Nathan Smith](http://j.mp/1CP4M41), Flickr

- Publishers want to concentrate on what *they* know better: how to produce, edit, curate, etc, great content
- Publishers are *not* technology companies, nor do they intend to be; they want instead to rely on the vibrant Web community!

## Advantage for Publishers‘ Community (cont.)

- OWP is more than “just” HTML, CSS, MathML, etc.
- It also defines a large number of facilities that provide access to, e.g., system resources or utilities 

  - index database, Web storage, battery status API, real-time communication, geolocation,…

- Aligning more on OWP means that publishing oriented devices, software, services, etc, can rely on those 

  - instead of possibly re-inventing the wheel…

## Advantage for the Web Community
[e-codices](http://j.mp/ZMp3KM), Flickr

- Publishers have a long experience in ergonomics, typography, paging, …
- Publishing long texts, with the right aesthetics, readability, structure, etc., is an expertise the Web community can profit from
- Experience of publishers in the complete workflow for producing content may become important for Web design

###  How do we get there? (Technically)

Moyan Brenn, Flickr

- A strong cooperation between the different communities should be ensured
- Technical challenges must be identified 

  - note that some of the challenges are not PWP specific, but Digital Publishing in general (e.g., pagination control)

- Some examples follow…

### Warning: everything I say is subject to change!

Catherine Kolodziej, Flickr
### Technical Challenge: Overall Architecture

## An aside: Web and Service Workers

- Web Worker: a truly parallel thread within the browser
- A Service Worker is a special type of Web Worker, with additional features: 

  - it is a *programmable network proxy*: the main thread’s network calls are caught and the request/answer can be modified on-the-fly behind the scenes
  - it has an interface to handle a local cache for networked data

## An aside: Web and Service Workers

- Web Worker: a truly parallel thread within the browser
- A Service Worker is a special type of Web Worker, with additional features: 

  - it is a *programmable network proxy*: the renderer’s network calls are caught and the request/answer can be modified on-the-fly behind the scenes
  - it has an interface to handle a local cache for networked data

Work in progress
## 
Envisioned Architecture: unpacked state

## 
Envisioned Architecture: cached state

## 
Envisioned Architecture: packed state

## 
Envisioned Architecture: packed state

Draft…
### Technical Challenge: Archival Format 

Beck Guster, Flickr
## Rough structure of an EPUB3 file

## Archival Format 

- There is a growing interest at W3C for a Web friendly packaging format: 

  - should be streamable
  - should rely, as much as possible, on existing Web technologies (e.g., HTTP)

- Use cases include: 

  - retrieve an HTML file with related CSS files, images
  - access Web Applications (“Widgets”) with all libraries involved
  - *Portable Web Publications are a clear use case*

- But: current Web Packaging proposal is *not* OPF based 

  - this may lead to a different packaging in future for Digital Publishing

## PWP packaging structure

### Technical Challenge: Presentation Control 

Andrei Niemimäki, Flickr

- What is the level of user control of the presentation? 
- The Web and eBook traditions are vastly different: 

  - in a browser, the Web designer is in full control 

    - CSS alternate style sheets are hardly in use
    - some user interface aspects can be controlled but only for the browser as a whole

  - in an eBook reader, there is more user control 

    - foreground/background color
    - choice of fonts

- There is a need to reconcile these traditions

###  How do we get there? (Practically)

Moyan Brenn, Flickr
## DPUB IG and Portable Web Publications

- “Portable Web Publications” was, originally, a separate “vision” document (under the name “EPUB+WEB”)
- Was adopted, formally, as part of the group’s work in September 2015, and is now published as an IG document
- The group will contribute to the formulation of the PWP technical challenges, to a better understanding of the requirements
- *PWP is the guiding principle for the group’s further work*

## IDPF, W3C, and others

- On long term, some PWP related standard-track specification work may have to be done 

  - this requires a consensus and agreement of different communities

- IDPF and W3C (and maybe others?) may create the necessary groups, eventually

## However…

- PWP does *not* replace EPUB 3 (and upcoming EPUB 3.1) at this moment
- Many of the new features may also be part of EPUB 3.1 (e.g., structural semantics)
- The vision is a convergence of the EPUB 3.* specifications and PWP, eventually

## Conclusion

- There is a great potential in a convergence between the Open Web Platform and Portable Web Publications
- It will require a common effort and cooperation of both communities
- But it is an exciting prospect!

## Some references

**DPUB IG Wiki**
: [`https://www.w3.org/dpub/IG/wiki/Main_Page`](https://www.w3.org/dpub/IG/wiki/Main_Page)

**PWP Draft:**
: [`http://w3c.github.io/dpub-pwp/`](http://w3c.github.io/dpub-pwp/)

**PWP Issue list:**
: [`https://github.com/w3c/dpub-pwp/issues`](https://github.com/w3c/dpub-pwp/issues)

**This presentation:**
: [`http://w3c.github.io/dpub/dia-del-w3c-2015-10/index.html`](http://w3c.github.io/dpub/dia-del-w3c-2015-10/index.html) ([PDF](http://w3c.github.io/dpub/dia-del-w3c-2015-10/slides.pdf) is also available for download)

**Direct contact**
: [ivan@w3.org](mailto:ivan@w3.org)
### Thank you for your attention!