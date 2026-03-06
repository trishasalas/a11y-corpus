---
source: dpub
path: drafts/IG_PWP_slides/index.html
type: general
---

Digital Publishing and Web Standards
## Digital Publishing and Web Standards

### Ivan Herman, W3C 

#### [Some Event, Somewhere](??????)

#### 2016-??-??

This work is licensed under a [Creative Commons Attribution 4.0 License](http://creativecommons.org/licenses/by-nd/4.0/), with attribution to [W3C](http://www.w3.org). Copyright ©2016 W3C® (MIT, ERCIM, Keio, Beihang)
## These Slides are Available on the Web 

See: [`http://www.w3.org/2016/Talks/???????????/`](http://www.w3.org/2016/Talks/???????????/)

(Slides are in HTML)
## About W3C: “Leading the Web to its Full Potential”
LeFevre communications, 2001

- Founded in 1994, and directed by Tim Berners-Lee, the Inventor of the Web
- Member organization with cca. 410 members
- Cca. 80 staff bound to “hosts” in the USA (MIT), China (Beihang University), Japan (Keio University), and France (ERCIM)
- Focuses on Web ecosystem: users, developers, browsers, as well as specific industry requirements brought by industry segments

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

- W3C and IDPF organized a series of workshops in 2013 to create a missing synergy among communities
- The W3C Digital Publishing Interest Group was set up in June 2013
- DPUB IG has weekly teleconferences and bi-annual face to face meetings

##  DPUB IG Mission 

>  The mission of the Digital Publishing Interest Group is to provide a technical forum for experts in the digital publishing ecosystem to hold discussions and recommend solutions regarding a future vision of Digital Publishing.[…] this Interest Group […] will provide technical direction, identify technical issues, and outline prototype solutions for relevant Working Groups of the W3C to finalize as Web standards. 
##  DPUB IG Mission Explained 

- Experts familiar with the ins and outs of digital publishing and its associated industry groups identify issues that are not addressed by the Open Web Platform
- Goal is to raise issues to W3C working groups who can update or develop specs based on the needs of the publishing community.
- Work on a future vision of Digital Publishing called “Portable Web Publications (PWP)”

See our [website](https://www.w3.org/dpub/IG/wiki/Main_Page) for more detail.
## Who does the work?

- IDPF has been writing specs for digital publishing for 15+ years, using W3C standards as a basis
- DPUB IG highlights issues in OWP (W3C) that do not support the needs of digital publishing and learns from the W3C
- W3C WGs update specs as needed to reflect needs of digital publishing and the broader web community

## IDPF and W3C

|
|
|
| IDPF | W3C | Standards for the Electronic Publishing and Content Consumption (EPUB) | Standards for the General Web Technologies | Builds on lower level Web (e.g., W3C) Standards | Builds on lower level Internet (e.g., IETF, ECMA) Standards | Does *not* develop standards beyond publishing | Does *not* develop industry specific standards if there is another home for those |

The key is *strong collaboration*.
## Relationships to some other organizations

- **BISG**: represented in the Interest Group
- **EDItEUR**: represented in the Interest Group
- **Daisy Consortium**: one of the most active members of the W3C Accessibility work
- **IPTC**: not a member of W3C (yet?), but they may participate in the new activites on right expressions at W3C

### Some results of the past two years

## Layout and styling

- An evolving document: [“Requirements for Latin Text Layout and Pagination”](http://w3c.github.io/dpub-pagination/)
- Describes issues like hyphenation, spreads and bleeds, drop caps, pagination, etc.
- Has greatly influenced some current CSS Work, e.g. [“CSS Inline Layout Module Level 3”](http://www.w3.org/TR/css-inline-3/) (handling initial letters, dropcaps), or [“CSS Generated Content for Paged Media Module”](http://www.w3.org/TR/css-gcpm-3/) (handling running heads and footers)

## Priorities for CSS

- Another evolving document: [“Priorities for CSS from the DPUB IG”](http://w3c.github.io/dpub-pagination/)
- Provides a list of the top CSS priorities, and their current availability 
- Also influences the work of the CSS Working Group

## Layout and styling: the Houdini project & pagination
Harry Houdini, McManus-Young collection, LoC

>  The CSS-TAG [“Houdini Project”](https://wiki.css-houdini.org/) […] make[s] development of CSS polyfills […] easier by defining low level APIs of styling and layout on the web 

Credit: Vivliostyle blog, Toru Kawakubo

- May lead to a standard access to page-related information
- Pagination isn’t only books: slides, cards, and other “boxes” use the same functionality

## Content and markup

- Goal: identify the semantics of the HTML elements 

  - “abstract”, “indexed term”, “footnote”, "chapter", …

- Express structural information (“where can that element be used”)
- Do it in a forward looking way in terms of W3C standards. 

  - i.e., move away from `epub:type` used in EPUB 3
  - the resulting HTML should be valid

- These terms may be useful for the Web at large! 

## Content and markup: the approach chosen

- Use [“Accessible Rich Internet Applications (WAI-ARIA)”](http://www.w3.org/TR/wai-aria/) as a basic mechanism: 

  - use specific attributes in HTML
  - attribute values convey a specific semantics
  - these are mapped on the Accessibility API-s of various systems

> These semantics are designed to allow an author to properly convey user interface behaviors and structural information to assistive technologies in document-level markup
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

## Metadata

- Interviewed publishing experts in metadata
- Published a [“DPUB IG Metadata Task Force Report”](https://www.w3.org/TR/dpub-metadata/):

  - a note summarizing findings in interviews
  - discovered that OWP has the tools that publishers seek, but many in publishing are not familiar with tools
  - this group can aid the publishing industry in using OWP tools to implement existing vocabularies 
  - a standard for right expression is important for the community 

    - a WG on the subject has just started!

### 
Major work coming up: Portable Web Publications (PWP)née EPUB+WEB

##  Is it a book? Is it a Web site? 
Extract from “Big Java", by Cay Horstmann, John Wiley & Sons, 2013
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

- But, at other times, I may also want to use a small dedicated reader device to read the book on the beach…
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

## For example: in-house publishing
[Peliro Agüera](http://j.mp/1t7B4HH), Flickr

- Major companies (IBM, Intel, Boeing, FAO, Renault,…) are specialized “publishers” publishing a huge amount of documentation
- Delivering it on paper is not an option any more
- Fast refresh time is needed
- The *same* document should be available offline (e.g., in the cockpit) or online (e.g., on the work floor): there should be no difference between the two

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

  - The main interest of publishers is to produce, edit, curate, etc, *content*
  - Publishers have invested heavily into technology developments, but the Web developers’ community can complement that with a wider reach and perspective
  - Working closely with Web developers avoids re-inventing wheels

## Advantage for publishers‘ community
[Jeffrey Zeldman](https://www.flickr.com/photos/zeldman/), Flickr

- OWP also defines API-s to access to, e.g., system resources or utilities 

  - index database, Web storage, battery status API, real-time communication, geolocation,…

- Aligning more on OWP means that specialized readers or Web sites, software, services, etc, can rely on those 

## Advantage for the Web community
[Oliver Byrne's edition of Euclid](http://www.math.ubc.ca/~cass/Euclid/byrne.html), University of British Columbia

- Publishers have experience in: 

  - ergonomics, typography, aesthetics…
  - publishing long texts, with the right readability and structure

- Workflow for producing complex content

## Some communities that may be affected

- (Trade) Publishers
- STM Publishers
- Browser vendors
- Large companies
- Governmental bodies
- International institutions
- Consumers of ebooks
- Web Developers
- Publishing workflows
- Scholarly authors

### 
But… why not rely *only* on the Web? (i.e., forget about downloaded content, it is outdated!)

## Several reasons…

- The future may be that everyone is always connected… but the reality is different for many years to come 

  - slow connections, e.g., or on a plane or bus or even in some areas
  - huge roaming prices among countries

- Current publishing business models rely on distributable entities
- Privacy or security issues may require off-line access 

  - e.g., in a plane cockpit

- Archiving considerations

###  How do we get there? (Technically)

Moyan Brenn, Flickr

- A strong cooperation between the different communities should be ensured
- Technical challenges must be identified 

  - note that some of the challenges are not PWP specific, but Digital Publishing in general (e.g., pagination control)

### Warning: everything I say is subject to change!

Catherine Kolodziej, Flickr
### Technical Challenge: Fundamental Terminology

## Web Publications

- The current Web has the notion of a single resource: 

  - conceptually, a single piece of data 

    - HTML source, metadata, CSS style sheet, etc.

  - each has its own URL

- Presentation is based on the interoperation of many such resources

## Web Publications

- But publishers need the concept of a single *Publication*: 

  - a *collection* of pages, together with the relevant CSS, images, video, etc., files
  - it is the *collection* that has a real distinct identity (URL), *not* its constituents

## Formally

- A ***Web Publication***: an *aggregated set of interrelated Web Resources*, intended to be considered as a single entity, and which *can be addressed on the Web as a unit* (is itself a Web Resource)

## Portable Web Publications

- A Web Publication may consist of resources spread all over the place (HTML on one site, CSS somewhere else) 

  - the owner of the Web Publication is only a “user” and not necessarily the owner of some of those resources!

- But a publishers may want to, create, curate, move the *whole* publication, as a single unit
- The Web Publication should be, in some sense, “self consistent”, not relying on external entities.
- A “self-consistent” Web Publication is therefore *Portable*

## More Formally

- A ***Portable Web Publication*** is such that a *user agent can render its essential content by relying on the Web Resources within the same Web Publication*

## What is a Portable Web Publication? (simplified)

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
|  | Protocol Access | File Access | Packed | PWP as one archive on a server | PWP as one archive on a local disc | Unpacked | PWP spread over several files on a server | PWP spread over several files on a local disc |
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
## Advances in modern browsers: Web and Service Workers (Simplified)

  - A browser has a hidden, *truly parallel* engine attached to it
  - That engine “catches” all calls out to the Web, and: 

    - either lets it through and the original request happens;
    - or performs local processing (e.g., gets content from a cache) and returns that content instead

  - The “main” rendering engine is unaware of the underlying proxy process 

    - it operates as if it was connected to the Web in a traditional way

## Advances in modern browsers: Web and Service Workers (Simplified)

  - A browser has a hidden, *truly parallel* engine attached to it
  - That engine “catches” all calls out to the Web, and: 

    - either lets it through and the original request happens;
    - or performs local processing (e.g., gets content from a cache) and returns that content instead

  - The “main” rendering engine is unaware of the underlying proxy process 

    - it operates as if it was connected to the Web in a traditional way

Work in progress
### A PWP Processor could be implemented as a Service Worker

## Not only a wild idea…

  - Some prior art exists (e.g., experimentation by the Readium Consortium with Service Workers)
  - An early mock-up of the current architecture has also be done 

    - caveat for now: current Service Worker specification does not allow for direct, local file access
    - some extra tricks have to be found

### Technical challenge: addressing, identification

## Is it "addressing" or "identification"?

  - *These two “roles” are different*
  - The usual situation: 

    - some form of a URI is used to *(uniquely) identify* a resource
    - an HTTP(S) URL is used to *address* (or “locate”) a resource on the Web

  - In many cases the two roles coincide, but not always 

    - e.g., for a digital Book : 

      - `URN:ISBN:1-56592-521-1` identifies the publication
      - `http://www.ex.org/ex.epub` addresses a particular copy

## Is it "addressing" or "identification"?

  - Identification issues are handled by a number of other organizations 

    - [DOI foundation](http://www.doi.org), [International ISBN Agency](https://www.isbn-international.org/), etc.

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
  - *details of #1 is to be specified for PWP*

## The problem: locating the different PWP “states”

- There are, in practice, two different locators 

  - 
to the unpacked version on the Web (**Lu**):`http://www.ex.org/MyPWP/dir/`
  - 
to the package (**Lp**):`http://www.ex.org/MyPWP.pwp`

- Which locators should one use? How would intra-resource addressing happen? 

  - i.e., how should `chapter1` refer to `chapter2`?

## PWP’s canonical locator

- A PWP must have a *Canonical Locator* (**L**) 

  - a state agnostic locator: `http://www.ex.org/MyPWP`

- A published PWP *must* provide a metadata that includes **L**, **Lp**, and **Lu**
- A PWP Processor *must* have access to the full metadata 
- A resource within a PWP (and, in general, resources in general) should use **L** only for internal cross-references (or use relative URL-s) 

## The PWP Processor can take care of the rest…

- The processor has an access to **L**, **Lp**, and **Lu**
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

## What does an `HTTP GET` return for **L**?

- Possibilities are: 

  - the full manifest
  - the package that *includes* the manifest at some predefined place
  - an HTML file with a link to a manifest (through a `<link>` element)
  - an HTML file with an *embedded* manifest (through a `<script>` element)
  - some Web Resource, with a link to a manifest in the `Link` header of the `HTTP` response

- A PWP Processor should consider all these possibilities and *combine* the various sources
- Different server setups are possible; a PWP specification should leave that open

## Getting hold of all locators

## Getting hold of all locators

Work in progress
### Technical challenge: archival format 

## Rough structure of an EPUB3 file

## Archival format 

- There is an interest among some W3C members for a Web friendly packaging format: 

  - should be streamable
  - should rely, as much as possible, on existing Web technologies (e.g., HTTP)

- Use cases include: 

  - retrieve an HTML file with related CSS files, images
  - access Web Applications (“Widgets”) with all libraries involved
  - *Portable Web Publications are a clear use case*

- But: current Web Packaging proposal is *not* OPF based 

  - this *may* lead to a different packaging in future for Digital Publishing

## PWP packaging structure

## Actually…

- Moving to the Web would probably require to rethink the format of the administrative files 

  - E.g., change formats from XML to JSON

## PWP packaging structure

## However…

- There isn‘t yet a full agreement to develop such Web Packaging format 

  - a caching architecture based on Service Workers may be enough for the use cases

- If no packaging format is defined, the Publishing Community may not move away from OPF 

  - technical advantages of a new format must be weighted against existing deployment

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
## DPUB IG and Portable Web Publications

- “Portable Web Publications” was, originally, a separate “vision” document
- Was adopted, formally, as part of the group’s work in September 2015, and is now published as an IG document
- The group will contribute to the formulation of the PWP technical challenges, to a better understanding of the requirements
- *PWP is the guiding principle for the group’s further work*

## IDPF, W3C, and others

- On long term, some PWP related standard-track specification work may have to be done 

  - this requires a consensus and agreement of different communities

- IDPF and W3C (and maybe others?) may create the necessary groups, eventually

### 
But what about EPUB???

## PWP vs. EPUB3.1

- PWP does *not* replace EPUB 3 (and the upcoming EPUB 3.1)
- Many of the new features discussed as part of EPUB 3.1 (e.g., structural semantics, manifests) already go in direction of something like PWP
- Others (like the locator structure) from the work on PWP may *influence* the evolution of EPUB 3.1

## Most things are the same!

- Important to note that the *content* of a PWP and EPUB 3.1 are identical 

  - usage of HTML, CSS, SVG, SMIL, etc.

- What would change is the “administrative” aspect of the publication (locators, manifest, etc)

## PWP vs. *future* EPUB-s

- The structure of PWP is very general
- Specific publication areas may need more restrictions and specifications 

  - metadata vocabularies, specific format for glossaries or indeces,…
  - many of these features are already defined in EPUB 3

- A future EPUB may be defined as a *profile* of PWP 

  - taking over or adapting a number of existing parts of EPUB 3.1
  - a bit like EDUPUB is a profile of EPUB 3

- There may be other profiles for, e.g., online magazines

## PWP vs. *future* EPUB-s

- The structure of PWP is very general
- Specific publication areas may need more restrictions and specifications 

  - metadata vocabularies, specific format for glossaries or indeces,…
  - many of these features are already defined in EPUB 3

- A future EPUB may be defined as a *profile* of PWP 

  - taking over or adapting a number of existing parts of EPUB 3.1
  - a bit like EDUPUB is a profile of EPUB 3

- There may be other profiles for, e.g., online magazines

To be discussed!
## Conclusion

- There is a great potential in a convergence between the Open Web Platform and Portable Web Publications
- It will require a common effort and cooperation of both communities
- But it is an exciting prospect!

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
 : [`http://www.w3.org/2016/Talks/???????????/`](http://www.w3.org/2016/Talks/???????????/)([PDF](http://www.w3.org/2016/Talks/???????????/slides.pdf) is also available for download)

**My contact:**
: ivan@w3.org