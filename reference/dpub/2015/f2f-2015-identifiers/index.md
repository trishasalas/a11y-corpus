---
source: dpub
path: 2015/f2f-2015-identifiers/index.html
type: general
---

Identifiers in PWP
## Identifiers in PWP

### DPUB IG F2F discussion, Sapporo, Japan

### Ivan Herman, W3C 

#### 2015-10-30

This work is licensed under a [Creative Commons Attribution 3.0 License](http://creativecommons.org/licenses/by-nd/3.0/), with attribution to [W3C](http://www.w3.org). Copyright ©2015 W3C® (MIT, ERCIM, Keio, Beihang)

Slides are at [`http://w3c.github.io/dpub/f2f-2015-identifiers/`](http://w3c.github.io/dpub/f2f-2015-identifiers/)
### Reminders on PWP and its states

## Formally

- A ***Web Publication*** is an aggregated set of interrelated Web resources, intended to be seen as a single Web resource, and which *can be uniquely addressed* on the Web

## Formally

- A ***Portable Web Publication*** is such that a user agent can render its essential content by relying on the Web Resources *within* the same Web Publication

## Envisioned “states” of a Portable Web Publication

|
|
|  | Protocol Access | File Access | Packed | PWP as one archive on a server | PWP as one archive on a local disc | Unpacked | PWP spread over several files on a server | PWP spread over several files on a local disc |
## Advances in modern browsers: Web and Service Workers

- Web Worker: a truly parallel thread within the browser
- A Service Worker is a special type of Web Worker, with additional features: 

  - it is a *programmable network proxy*: the main thread’s network calls are caught and the request/answer can be modified on-the-fly behind the scenes
  - it has an interface to handle a local cache for networked data
  - it will stay alive even if the user moves away from the main page, and can be accessed later if he/she returns to it

## 
Envisioned Architecture: unpacked state

## 
Envisioned Architecture: cached state

## 
Envisioned Architecture: packed state

## When Packed: PWP packaging structure

## EPUB 3.1 work

- There is an IDPF WG to define EPUB 3.1
- In line of the PWP development, but must be backward compatible
- Some issues explored by that group (e.g., “browser friendly manifestation") is very close 

  - whatever we do, we will have to synhronize the groups

### Technical Challenge: Identification

## What we would like?

- Have *one* identifier (URL, URN, etc) approach that would work seamlessly over *all* states
- Include fragment identifiers down to the details of each individual content
- Do not reinvent the wheel: reuse existing, and tried, Web technologies

## One URI: how?

- Is it enough to say that “Service Workers will solve it”? The idea is: 

  - use one URI (e.g., `http://ex.org/book.pwp`)
  - the “core” rendering works as if this was in *unpacked* and *protocol access* states
  - the PWP SW unpacks (if necessary) and emulates protocol access (if necessary)

- Sounds good but how does the PWP SW knows what to do? 

  - unpacked vs. packed: the media type may provide the necessary information
  - but what about the file vs. protocol access? 

    - should we forget about file access and claim that applications/browsers turn file access into `file:///…` internally?

## One URI: what?

- Just a reminder of a problem: what is the URI for… 

  - Shakespeare’s Hamlet? 

    - the work, the 2015 English editon,…

  - its digital edition published by Publisher XYZ? 

    - the print, the EPUB version, the Kindle version<,…/li>

  - the copy I own and annotate?

    - on this device, all my copies,…

- Different usage domain have different habits (ISBN, DOI, etc) 

  - each identifies *one* of these above…

- Is it realistic to solve this by separate identifiers? 

  - maybe *one* identifier plus some metadata…

- It is *not* in W3C‘s (or IDPF‘s) role to solve this
- However: who will?

## What does the `HTTP GET` return?

1. A PWP manifest file?
2. An HTML with a `<link>` to a manifest file?
3. Any content, but a `Link:` in the HTTP header for the manifest file? 

  - but what happens to `file:///` scheme?

4. #2 *or* #3 above?
5. *any* of the #3 above?

## Get “into” the publication: how?

- The URI is for the PWP instance as a whole; what is the URI for one of the constituents?
-  some approaches that have come up here and there: 

  1. `http://ex.org/book.pwp#epubcfi(/1/2/…)`
  2. `http://ex.org/book.pwp!chapter1.html`
  3. `http://ex.org/book.pwp/chapter1.html`

- Some thoughts: 

  - #3 is the closest to a purely Web view
  - #1 makes it difficult to reuse existing fragment identifiers for content
  - All these impose a particular organization of resources (essentially, a “folder” view) which restricts the generic idea of a PWP

## Just a thought On the last issue (folder view)…

- The manifest file may include some statements for a 'redirection' 

  - i.e., `chapter1.html`➝`http://ex.org/resources/chapter1.html`

- There is an RFC650 for URI templates that may be helpful 

  - See the nice [overview by Jeremy Tandy](https://lists.w3.org/Archives/Public/public-csv-wg/2014Oct/att-0080/RFC6570-uri-template-overview.pdf)

## Get “Within” the content?

- So far, we got to one resource within the Web Document
- We must get *into* the content 

  - a specific section, an image area, time interval…

- This is where fragment id-s come into the picture 

  - `http://ex.org/book.pwp/chapter1.html@section2`
  - `http://ex.org/book.pwp/image1.jpg#xywh=percent:25,25,50,50`
  - `http://ex.org/book.pwp/video1.ogv#track=audio&t=10,20`

- Luckily, this is a widely deployed approach 

  - we should avoid defining PWP specific approaches, just reuse what is out there
  - but we may influence others to define such fragments, e.g., for the `findText API`

## How should identifiers be used within a Web Publication?

- Should there be requirements/restrictions how URI-s should be used among PWP consitutent resources? 

  - e.g., “You must use relative URI-s only"

- That would mean further restrictions on what Web Documents are all about:-(
- Does a PWP Service Worker solve this issue in general?

## Moving forward

- Develop some detailed usage scenarios with all four possible states on how an engine should work
- Align with a possible POM work
- Align with relevant EPUB 3.1 work at IDPF