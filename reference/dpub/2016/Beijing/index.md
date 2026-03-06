---
source: dpub
path: 2016/Beijing/index.html
type: general
---

(Packaged) Web Publications
## (Packaged) Web Publications

### Ivan Herman, W3C 

This work is licensed under a [Creative Commons Attribution 4.0 License](http://creativecommons.org/licenses/by-nd/4.0/), with attribution to [W3C](http://www.w3.org). Copyright ©2016 W3C® (MIT, ERCIM, Keio, Beihang)
## These Slides are Available on the Web 

See: [`http://w3c.github.io/dpub/2016/Beijing/index.html`](http://w3c.github.io/dpub/2016/Beijing/index.html)

(Slides are in HTML)
### A format to represent digital publications: EPUB 3

Cloned Milkmen, Flickr
## EPUB 3 is a very mature specification

- Widely used format for digital publication
- A truly portable and non-proprietary format
- The standard format for digital books…
- …but can be also be used for magazines, journal articles, documentation, etc.

### A wide variety of books have been created

## Books with illustrations
Umberto Eco: “Le Cimetière de Prague”, GrassetPaul Krugman: “End this depression now!”, WW. Norton & Co..
## Art books
Ingrid Koenen: “Dutch Golden Age”
## Mangas
“ハルコさんの彼氏”, IDPF EPUB3 Sample
## Technical books
Lea Verou: “CSS Secrets”, O'ReillyMichael Fogus: “Functional Programming”, O'Reilly
## Books with different character sets and writing directions
“Régime Anti-Cancer Arabic”, IDPF EPUB3 SampleW. Isaacson, Steve Jobs (in simplified Chinese)
### It is not only for books! It can be…

## …journals or magazines (articles)

## …official reports of all kinds
European Commission — General Report 2015European Commission — General Report 2015
## In fact, just about anything!

### What is the secret?

James Arboghast, flickr
## Well, at least one of the secrets…

- EPUB is based on Web Technologies like HTML, CSS, SVG, JS, etc. 

  - collectively referred to as “Open Web Platform” (OWP)

- I.e., no separate rendering, formatting, etc., specification had to be defined
- Instead, EPUB relies on specifications defined by W3C and deployed in browsers

## A good example
Lea Verou: “CSS Secrets”, O'Reilly

- The image on the right is displayed through that translucent “screen”
- This is *not* done through some separate image processing step
- Instead, it is based on some complex CSS features (implemented in browsers but also in EPUB readers)

### Bottom line: relationships of EPUB with OWP is fundamental

## 
Are we all done? I.e., are OWP and EPUB a perfect match?

 There are two major areas that need work: 

1. bring OWP and Digital Publishing closer
2. bring the *Web* and Digital Publishing closer

### Bring OWP and Digital Publishing closer

## Missing OWP features

- Some features, needed by publishing, are missing from OWP; examples: 

  - pagination, page controls for headings, page numbers
  - graphics transition effects (needed in, e.g., mangas, cartoons, children books)
  - taking into account the typesetting requirements of different cultures (French, Russian, Arabic, Chinese, Japanese,…)

- Bring extra Web facilities, libraries, services, etc., closer to publishing
- W3C has a [Digital Publishing Interest Group](https://www.w3.org/dpub/IG/) to look into these issues and cooperate with the relevant W3C groups

### Bring the *Web* and Digital Publishing closer

## What is, in fact, a (digital) book?

- It is a mean to transmit ideas to readers in various formats
- It is independent of format: the same “book” should be available in different format and media 

  - printed book, digital books, Web page(s)…

- Today, a Digital Book is different than a Web page (conceptually and practically)

## What we get today…
Dump from [EU publications' page](http://publications.europa.eu/en/web/general-report)

- One can download an EPUB (and other formats) from a Web site…

## What we get today…
Dump from [EU publications' page](http://publications.europa.eu/en/web/general-report)

- …get a very traditional text to read…

## What we get today…
Dump from [EU publications' page](http://publications.europa.eu/en/web/general-report)

- …but access a different (and possibly nicer) Web page online…
- *This should not be the case!*

## 
*“This should not be the case!”*what does this mean?

ibta arabia
## For example: book in a browser
Joseph Reagle: [“Good Faith Collaboration”](http://reagle.org/joseph/2010/gfc/chapter-4.html), PhD Thesis, MIT Press

- On a desktop I may want to read a book just like a Web page: 

  - easily follow a link “out” of the book
  - create bookmarks to “within” a page in a book
  - use useful plugins and tools that my browser may have
  - create annotations
  - sometimes I may need the computing power of my desk-top for, e.g., powerful text analysis

## For example: book in a browser
Joseph Reagle: [“Good Faith Collaboration”](http://reagle.org/joseph/2010/gfc/chapter-4.html), PhD Thesis, MIT Press

- But, at other times, I may also want to use a small dedicated reader device to read the book on the beach…
- All these on *the same* book (not conversions from one format to the other)!

## For example: I may not be online…
[Bryan Ong](http://j.mp/1t7BxJN), Flickr

- I may find an article on the Web that I want to review, annotate, etc., while commuting home on a train
- I want the results of the annotations to be back online, when I am back on the Internet

## For example: scholarly publishing
Jullien Colomb et. al: [“Sub-strains of Drosophila Canton-S…”](http://f1000research.com/articles/3-176/v2), F1000Research

- Paper may be published on-line, but people may want to download it for offline use
- The format of the paper should be adaptable to reading environment 

  - no two column, fixed layout file that cannot be handled on an my tablet…

- The “paper” may also contain video, audio, data, programs… 

  - scholarly publishing is not text only any more!

###  How do we get there? (Technically)

Moyan Brenn, Flickr
### 
Let us concentrate on the Web only for now(forget about “traditional” e-books)

## Need for the concept of a “publication” of many resources

- A publication may consist of many resources (text, images, videos, etc)
- On the Web, these are linked together, but they keep their complete “independence”
- For publishing the abstract “work” should be a *single, conceptual unit on the Web*: a **Web Publication (WP)**

## What does that mean technically?

- The current Web builds on the notion of a single resource: 

  - HTML source, metadata, CSS style sheet, etc. 
  - each has its own URL

- Rendering is based on the interoperation of many such resources

## What does that mean technically?

- A WP is *collection of Web resources considered as one unit*

  - this means there is a unique Web address for the *collection* (as opposed to a single constituent)
  - the *same* WP can be offline or online with the same address

- WP-s are *part of the Web*!

## Why do we need the WP concept?

- The whole book should be archived in a national library
- The publication has to be checked for integrity *as a whole* (e.g., in a legal publication)
- Sharing a publication with a friend requires the concept of the publication *as a whole*
- Publishing and library business models are based on the concept of “works”

## Why do we need the WP concept?

- Value counters (counters, section numbering, footnotes, endnotes, etc.) should be consistent across the publication
- Any search, text analysis, etc., facility for a book should have access to the full publication
- User preferences should apply to the “work” rather than to a single Web page

## (Some) technical challenges

- How to ensure a unique identification of a WP?
- How to represent, programatically, the concept of a WP?
- How to assign metadata, additional information, etc., to a WP (rather than just a Web page)?
- How to control user interface preferences for a full WP?
- How to ensure security for the full publication (even if it is copied)?

### Architectural challenge: handling online/offline

## 
Envisioned architecture: online

## 
Envisioned architecture: offline

### Is this approach at all feasible?

## Advances in modern browsers: Web and Service Workers

- Web Worker: a truly parallel thread within the browser
- A Service Worker is a special type of Web Worker, with additional features: 

  - it is a *programmable network proxy*: the renderer’s network calls are caught and the request/answer can be modified on-the-fly behind the scenes
  - it has an interface to handle a local cache for networked data
  - it will stay alive even if the user moves away from the main page, and can be accessed later if he/she returns to it

## Advances in modern browsers: Web and Service Workers

- Web Worker: a truly parallel thread within the browser
- A Service Worker is a special type of Web Worker, with additional features: 

  - it is a *programmable network proxy*: the renderer’s network calls are caught and the request/answer can be modified on-the-fly behind the scenes
  - it has an interface to handle a local cache for networked data
  - it will stay alive even if the user moves away from the main page, and can be accessed later if he/she returns to it

Work in progress
### A WP Processor can be implemented using Service Workers

## Service Workers are coming…

- Browser engines are heading towards Service Workers today 

  - a major technology to reconcile Mobile Applications and Web Developments

- I.e, Web Publications build on an evolution that is already happening 

## Manifests

- A WP needs a number of extra information 

  - different type of metadata (author, title, publisher, etc.)
  - list of resources *within* a WP
  - table of content information, i.e., default reading order
  - unique identifier (ISBN, DOI, etc.)
  - references to more complex metadata (e.g., ONIX data)

- The traditional term is “manifest” for such information
- A detailed manifest must be specified for WP-s

## Work on “Web App Manifests”

- Work is happening at W3C 

  - used for Web Applications
  - contains lots of display-oriented data, and some metadata
  - describes a precise way of fetching manifests and content in a secure context
  - contains data for an application based on Service Workers

- A WP manifest can build on this evolution as well!

### Packaged Web Publications

## *Packaged* Web Publications (PWP)

- For a large number of use cases Web Publications (essentially, online/offline reading) is all they really need 

  - e.g., scholarly journals, online magazines, brochures

- But a number of use cases rely on an extra step: to “pack” the content of a WP into a single file 

  - archival, library distributions,…
  - extension of the current business model of trade publishers (built on EPUB)

## A layer “on top” of WP-s

- Packaging means collecting all the content of a WP into a single file
- Some additional issues to be handled: 

  - special entries to the manifest
  - archival format(s)
  - etc.

- A specific “profile” for WP may have to be defined for a PWP

## Structure of an EPUB3 file

## A Packaging of a Web Publication

- A Packaged Web Publication may have a very similar structure
- But moving to the Web would probably require to rethink the format of the administrative files 

  - e.g., manifest would be in JSON
  - structure of metadata may different
  - etc.

## PWP packaging structure

## A PWP Processor

- PWP-s may be handled by dedicated applications
- But the concept of a WP processor can be extended to a PWP processor, unpacking content on the fly 

  - security considerations must be handled, though

## A PWP Processor

### 
But what about EPUB???

## PWP vs. EPUB3.1

- PWP does *not* replace EPUB 3 today
- It is, instead, part of a future evolution, or a vision, for the years to come

## Most things are the same!

- Important to note that the *content* of a PWP and EPUB 3 are identical 

  - usage of HTML, CSS, SVG, etc.

- The main change is the “administrative” aspect of the publication (locators, manifest, etc)

### Other synergy effects of convergence

## Advantage for the publishers‘ community
[Jeffrey Zeldman](https://www.flickr.com/photos/zeldman/), Flickr

- The main interest of publishers is to produce, edit, curate, etc., *content*
- Publishers would have an easier access to a large audience
- Publishers have invested heavily into technology developments, but the Web developers’ community can complement that with a wider reach and perspective

## Advantage for the publishers‘ community
[Jeffrey Zeldman](https://www.flickr.com/photos/zeldman/), Flickr

- Working closely with Web developers avoids re-inventing wheels 

  - e.g., API-s to access system resources or utilities, like index database, battery status API, real-time communication, geolocation,…

- Aligning more on OWP means that specialized readers or Web sites, software, services, etc, can rely on it 

## Advantage for the Web community
[Oliver Byrne's edition of Euclid](http://www.math.ubc.ca/~cass/Euclid/byrne.html), University of British Columbia

- Publishers have experience in: 

  - ergonomics, typography, aesthetics…
  - publishing long texts, with the right readability and structure

- Workflow for producing complex content
- In some sense, a new type of content comes to the fore

## Some references

**Latest PWP Use Cases and Requirements draft:**
: [`https://w3c.github.io/dpub-pwp-ucr/`](https://w3c.github.io/dpub-pwp-ucr/)

**Latest PWP Editors’ draft:**
: [`https://w3c.github.io/dpub-pwp/`](https://w3c.github.io/dpub-pwp/)

**PWP Issue list:**
: [`https://github.com/w3c/dpub-pwp/issues`](https://github.com/w3c/dpub-pwp/issues)
## Some references

**Latest PWP Use Cases and Requirements draft:**
: [`https://w3c.github.io/dpub-pwp-ucr/`](https://w3c.github.io/dpub-pwp-ucr/)

**Latest PWP Editors’ draft:**
: [`https://w3c.github.io/dpub-pwp/`](https://w3c.github.io/dpub-pwp/)

**PWP Issue list:**
: [`https://github.com/w3c/dpub-pwp/issues`](https://github.com/w3c/dpub-pwp/issues)

Constantly evolving…
## Thank you for your attention!

**This presentation:**
: [`http://w3c.github.io/dpub/2016/Beijing/index.html`](http://w3c.github.io/dpub/2016/IDPC/index.html)

**My contact:**
: ivan@w3.org