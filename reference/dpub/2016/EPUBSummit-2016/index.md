---
source: dpub
path: 2016/EPUBSummit-2016/index.html
type: general
---

Portable Web Publications
## Portable Web Publications

### Ivan Herman, W3C 

#### [EPUB Summit](http://edrlab.org/edrlab/epub-summit/epub-summit-program/)

#### 2016-04-07

This work is licensed under a [Creative Commons Attribution 4.0 License](http://creativecommons.org/licenses/by-nd/4.0/), with attribution to [W3C](http://www.w3.org). Copyright ©2016 W3C® (MIT, ERCIM, Keio, Beihang)
## These Slides are Available on the Web 

See: [`http://www.w3.org/2016/Talks/EPUBSummit-IH/`](http://www.w3.org/2016/Talks/EPUBSummit-IH/)

(Slides are in HTML)
## About W3C: “Leading the Web to its Full Potential”
LeFevre communications, 2001

- Founded in 1994, and directed by Tim Berners-Lee, the Inventor of the Web
- Member organization with cca. 420 members
- Cca. 75 staff bound to “hosts” in the USA (MIT), China (Beihang University), Japan (Keio University), and France (ERCIM)
- Focuses on Web ecosystem: users, developers, browsers, as well as specific industry requirements brought by industry segments

## Digital Publishing Interest Group (DPUB IG) Origins

- W3C and IDPF organized a series of workshops in 2012 to create a missing synergy among the Web and Publishing communities
- The W3C Digital Publishing Interest Group was set up in May 2013
- DPUB IG has weekly teleconferences and bi-annual face to face meetings

##  DPUB IG Mission

- Experts familiar with the ins and outs of digital publishing and its associated industry groups identify issues that are not addressed by the Open Web Platform
- Goal is to raise issues to W3C working groups who can update or develop specs based on the needs of the publishing community.
- Work on a future vision of Digital Publishing called “Portable Web Publications (PWP)”

See our [website](https://www.w3.org/dpub/IG/wiki/Main_Page) for more detail.
### Some results of the past two years

## Layout and styling

- An evolving document: [“Requirements for Latin Text Layout and Pagination”](http://w3c.github.io/dpub-pagination/)
- Describes issues like hyphenation, spreads and bleeds, drop caps, pagination, etc.
- Has greatly influenced some current CSS Work, e.g. [“CSS Inline Layout Module Level 3”](http://www.w3.org/TR/css-inline-3/) (handling initial letters, dropcaps), or [“CSS Generated Content for Paged Media Module”](http://www.w3.org/TR/css-gcpm-3/) (handling running heads and footers)

## Priorities for CSS

- Another evolving document: [“Priorities for CSS from the DPUB IG”](http://w3c.github.io/dpub-pagination/)
- Provides a list of the top CSS priorities, and their current availability 
- Also influences the work of the CSS Working Group

## Content and markup

- Goal: identify the semantics of the HTML elements 

  - “abstract”, “indexed term”, “footnote”, "chapter", …

- Express structural information (“where can that element be used”)
- Do it in a forward looking way in terms of W3C standards. 

  - i.e., move away from `epub:type` used in EPUB 3
  - the resulting HTML should be valid

- These terms may be useful for the Web at large! 

## Content and markup: DPUB ARIA module

- A [“Digital Publishing WAI-ARIA module”](http://www.w3.org/TR/dpub-aria-1.0/) is in development 

  - i.e., publishing terms become part of ARIA

- A separate [document](http://www.w3.org/TR/dpub-aam-1.0/) describes the mapping on the Accessibility API-s

```
<section role="doc-appendix">
  <h1>Appendix A. Historical Timeline</h1>
   …
</section>
```

## Annotations

- The group published an [“Annotation Use Cases”](https://www.w3.org/TR/dpub-annotation-uc/) document
- Activity and work has shifted to the [Web Annotations Working Group](http://www.w3.org/annotation/), which develops: 

  - a standard *data model* and *serialization in JSON* to describe and mantain annotations (for all forms of Web Documents)
  - a *protocol* to exchange annotations between an annotation client and a server

## Note on DPUB Accessibility

- How do W3C guidelines (e.g., WCAG, UAAG) apply to Digital Publishing
- Identifies areas that are not yet addressed, e.g.: 

  - authoring packaged documents
  - pagination
  - phonetic spelling of jargon terms

- Lists future work, e.g., issues around notes, mathematics,…

### 
Major work coming up: Portable Web Publications (PWP)née EPUB+WEB

### The main message:

## 

Digital Publishing = Web Publishing!

### put it another way…

## 

Web Publishing = Digital Publishing!

## What does this mean?

*Separation between publishing “online”, as Web sites, and offline and/or packaged should be diminished to zero*

- This means: 

  - publication content on the Web can be loaded into a browser or a specialized reader, whatever the user prefers
  - a publication on a local disc can be pushed onto the Web and used without any change
  - content are authored regardless of where they are used
  - these are done without any user interaction, possibly automatically

## What does this mean?

ibta arabia
## For example: book in a browser
[Extract of Joseph Reagle’s Book](http://reagle.org/joseph/2010/gfc/chapter-4.html)

- On a desktop I may want to read a book just like a Web page: 

  - easily follow a link “out” of the book
  - create bookmarks to “within” a page in a book
  - use useful plugins and tools that my browser may have
  - create annotations
  - sometimes I may need the computing power of my desk-top for, e.g., interactive 3D content

## For example: book in a browser
[Extract of Joseph Reagle’s Book](http://reagle.org/joseph/2010/gfc/chapter-4.html) as ePUB

- But, at other times, I may also want to use a dedicated reader device or software to read the book on the beach…
- All these on *the same* book (not conversions from one format to the other)!

## For example: I may not be online…
[Bryan Ong](http://j.mp/1t7BxJN), Flickr

- I may find an article on the Web that I want to review, annotate, etc., while commuting home on a train
- I want the results of the annotations to be back online, when I am back on the Internet

  - note: some browsers have an “archiving” possibility, but they are not interoperable

## For example: scholarly publishing
Screen dump of an article [“Sub-strains of Drosophila Canton-S…”](http://bit.ly/1wFcfWC) on F1000

- Paper may be published on-line, but people may want to download it for offline use
- The format of the paper should be adaptable to [](#) reading environment 

  - no two column, fixed layout file that cannot be handled on an my iPad…

- The “paper” may also contain video, audio, data, programs… 

  - scholarly publishing is not text only any more!

## For example: educational publications
[Merrill College of Journalism](http://j.mp/1t7Gpie), Flickr

- What is an educational publication? 

  - *a book* that requires offline access?
  - *a packaged application* with built-in interactive tests, animated examples?
  - *a Web client* reaching out to Web services for assessing test results, to encyclopedia, …?
  - *an interactive data container* storing various data for, e.g., demonstrations?

- The borderline between a “book” and a “(Web) Application” is becoming blurred…

### Synergy effects of convergence

## Advantage for the publishers‘ community 
[Jeffrey Zeldman](https://www.flickr.com/photos/zeldman/), Flickr

- Publishers want to do what *they* know better: produce, edit, curate, etc, content
- Publishers are *not* technology companies, nor do they intend to be; they should rely on the vibrant Web developers’ community!

## Advantage for the Web community
[Oliver Byrne's edition of Euclid](http://www.math.ubc.ca/~cass/Euclid/byrne.html), University of British Columbia

- Publishers have experience in: 

  - ergonomics, typography, aesthetics…
  - publishing long texts, with the right readability and structure

- Workflow for producing complex content

###  How do we get there? (Technically)

Moyan Brenn, Flickr
### Warning: everything I say is subject to change!

Catherine Kolodziej, Flickr
### Technical Challenge: Fundamental Terminology

## What is a Portable Web Publication?

- A *collection of Web resources considered as one unit*

  - this means there is a Web address for the *collection* (as opposed to a single constituent)

- The *user agent can render its “essential content” by relying on the Web Resources within the same Web Publication*

  - this ensures that it can also be considered offline without the danger of dangling links

- The *same* PWP can be offline, online, archived or not archived…
## What kinds of documents are we talking about?

  - A journal or magazine article, including the relevant CSS files and images
  - An educational article, including the JavaScript to do interactive exercises
  - A novel or a poem on the Web, including the necessary fonts, CSS files, etc., to provide the required aesthetics

## What kinds of documents are we *not* talking about?

  - A Web mail application
  - A social Web site like Facebook, VK, Renren, or Twitter
  - A dynamic page that depends on, say, a Javascript library hosted somewhere on the cloud

## But there are of course differences

  - Although the we talk about the *same* PWP, whether offline or online, but they are obviously not 100% identical
  - We refer to different *states* of the same PWP

## Envisioned “states” of a Portable Web Publication

|
|
|  | Online | Offline | Packed | PWP as one archive on a server | PWP as one archive on a local disc | Unpacked | PWP spread over several files on a server | PWP spread over several files on a local disc |
### Technical challenge: an overall architecture to handle PWP-s

## 
Envisioned architecture: a “PWP Processor”

  - A conceptual, client-side processor that “hides” the PWP state differences from the rendering engine 
  - The “main” rendering engine operates *as if* it was connected to the Web: 

    - accessing resources through HTTP(S)
    - all resources are “unpacked”

  - The PWP Processor should hide the state differences, possibly cache resources, etc.

## 
Envisioned architecture: unpacked state

## 
Envisioned architecture: cached state

## 
Envisioned architecture: packed state

## 
Envisioned architecture: packed state

Draft…
### Is this approach at all feasible?

## Advances in modern browsers

  - A browser has a hidden, *truly parallel* engine (a.k.a. “Service Worker”) attached to it
  - That engine “catches” all calls out to the Web, and: 

    - either lets it through and the original request happens;
    - or performs local processing (e.g., gets content from a cache) and returns that content instead

  - The “main” rendering engine is unaware of the underlying proxy process 

    - it operates as if it was connected to the Web in a traditional way

## Advances in modern browsers

  - A browser has a hidden, *truly parallel* engine (a.k.a. “Service Worker”) attached to it
  - That engine “catches” all calls out to the Web, and: 

    - either lets it through and the original request happens;
    - or performs local processing (e.g., gets content from a cache) and returns that content instead

  - The “main” rendering engine is unaware of the underlying proxy process 

    - it operates as if it was connected to the Web in a traditional way

Work in progress
### A PWP Processor could be implemented in such modern browsers

## Not only a wild idea…

  - Some prior art exists (e.g., experimentation by the Readium Consortium)
  - An early mock-up of the current architecture has also been implemented

### Technical challenge: addressing, identification

## Is it "addressing" or is it "identification"?

  - *These two “roles” are different*
  - The usual situation: 

    - some form of a URI is used to *(uniquely) identify* a resource
    - an HTTP(S) URL is used to *address* (or “locate”) a resource on the Web

  - In many cases the two roles coincide, but not always 

    - e.g., for a digital book: 

      - `URN:ISBN:1-56592-521-1` identifies the publication
      - `http://www.ex.org/ex.epub` addresses a particular copy

## Is it "addressing" or is it "identification"?

  - Identification issues are handled by a number of other organizations ([DOI foundation](http://www.doi.org), [International ISBN Agency](https://www.isbn-international.org/), etc.) 
  - The work on PWP has to concentrate on locators (i.e., addressing) 

## Three layers of addressing

  1. 
Locator for the PWP itself: `http://www.ex.org/MyPWP/`
  2. 
Locating a resource *within* a PWP:`http://www.ex.org/MyPWP/Chapter1.html`
  3. 
Locating a target within a resource: `http://www.ex.org/MyPWP/Chapter1.html#section1`

  - #3, i.e., “fragments” is defined for specific media types 
  - #2 *should* be just like any other resources on the Web, to allow for a smooth state transition 

## Locating the different PWP “states”

- There are, in practice, different locators 

  - 
to the unpacked version on the Web:`http://www.ex.org/MyPWP/dir/`
  - 
to the package:`http://www.ex.org/MyPWP.pwp`

- Which locators should one use? How would intra-resource addressing happen? 

  - i.e., how should `chapter1` refer to `chapter2`?

## Canonical locators

- A PWP must have a *Canonical Locator*

  - a state agnostic locator: `http://www.ex.org/MyPWP`

- A published PWP *must* provide metadata that includes all the various locators**
- A PWP Processor *must* have access to the full metadata
- A resource within a PWP (and, in general, resources in general) should use the canonical locator only for internal cross-references (or use relative URL-s) 

## The PWP Processor can take care of the rest…

- The processor has an access to all states and their locators
- It can, if needed, convert among URI requests coming from the renderer
- Remember:

- A conceptual, client-side processor that “hides” the PWP state differences from the rendering engine 
- The “main” rendering engine operates *as if* it was connected to the Web: 

  - accessing resources through HTTP(S)
  - all resources are “unpacked”

- The PWP Processor should hide the state differences, possibly cache resources, etc.

## Manifests

- Note the crucial importance of the metadata
- Some sort of a “manifest” format should be defined to hold (among others) this metadata
- The manifest will be used for other, more traditional reasons, too: 

  - “traditional” metadata like author(s), right expressions, publication dates,…
  - *identifiers*
  - correct reading order for the publication content
  - etc.

### 
Technical challenge: presentation control (a.k.a. Personalization) 

- What is the level of user control of the presentation? 
- The Web and eBook traditions are vastly different: 

  - in a browser, the Web designer is in full control 

    - CSS alternate style sheets or user style sheets are hardly in use
    - some user interface aspects can be controlled but only for the browser as a whole

  - in an eBook reader, there is more user control 

    - foreground/background color
    - choice of fonts

- There is a need to reconcile these traditions

###  How do we get there? (Practically)

Moyan Brenn, Flickr
## IDPF, W3C, and others

- On long term, some PWP related standard-track specification work may have to be done 

  - this requires a consensus and agreement of different communities

- IDPF and W3C (and maybe others?) may create the necessary groups, eventually

## DPUB IG and Portable Web Publications

- “Portable Web Publications” was, originally, a separate “vision” document
- Was adopted, formally, as part of the group’s work in September 2015, and is now published as an IG document
- The group will contribute to the formulation of the PWP technical challenges, to a better understanding of the requirements
- *PWP is the guiding principle for the group’s further work*

### 
But what about EPUB???

## PWP vs. EPUB3.1

- *PWP does *not* replace EPUB 3.1*
- Many of the new features discussed as part of EPUB 3.1 (e.g., structural semantics, manifests) already go in direction of something like PWP
- Others (like the locator structure) from the work on PWP may *influence* the evolution of EPUB 3.1, mainly in the area of BFF

## Many (most?) things are the same!

- The *content* of a PWP and EPUB 3.1 are identical 

  - usage of HTML, CSS, SVG, SMIL, etc.

- What would change is the “administrative” aspect of the publication (locators, manifest, etc)

## PWP and *future* EPUB-s

- The structure of PWP is very general
- Specific publication areas may need more restrictions and specifications 

  - metadata vocabularies, specific format for glossaries or indeces,…
  - many of these features are already defined in EPUB 3

- A future EPUB may be defined as a *profile* of PWP 

  - taking over or adapting a number of existing parts of EPUB 3.1
  - a bit like EDUPUB is a profile of EPUB 3

- There may be other profiles for, e.g., online magazines

## PWP and *future* EPUB-s

- The structure of PWP is very general
- Specific publication areas may need more restrictions and specifications 

  - metadata vocabularies, specific format for glossaries or indeces,…
  - many of these features are already defined in EPUB 3

- A future EPUB may be defined as a *profile* of PWP 

  - taking over or adapting a number of existing parts of EPUB 3.1
  - a bit like EDUPUB is a profile of EPUB 3

- There may be other profiles for, e.g., online magazines

To be discussed!
## Some references

**DPUB IG Wiki**
: [`https://www.w3.org/dpub/IG/wiki/Main_Page`](https://www.w3.org/dpub/IG/wiki/Main_Page)

**Latest PWP Official Draft:**
: [`http://www.w3.org/TR/pwp/`](http://www.w3.org/TR/pwp/)

**PWP Editors’ draft:**
: [`https://w3c.github.io/dpub-pwp/`](https://w3c.github.io/dpub-pwp/)

**PWP Issue list:**
: [`https://github.com/w3c/dpub-pwp/issues`](https://github.com/w3c/dpub-pwp/issues)
## Thank you for your attention!

**This presentation:**
: [`http://www.w3.org/2016/Talks/EPUBSummit-IH/`](http://www.w3.org/2016/Talks/EPUBSummit-IH/)

**A companion, a bit more technical, presentation**
: [`http://www.w3.org/2016/Talks/W3CTrack-IH/`](http://www.w3.org/2016/Talks/W3CTrack-IH/)

**My contact:**
: ivan@w3.org