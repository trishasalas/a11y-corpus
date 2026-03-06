---
source: dpub
path: 2015/PackageDPUBF2F/index.html
type: general
---

Digital Publishing and Web Standards 
## Packaging Review

###  Tzviya Siegman, Wiley

### [DPUB IG F2F, New York, NY, USA](https://www.w3.org/dpub/IG/wiki/May_2015_F2F_Logistics_and_Details)

### 2015-05-26

[](http://creativecommons.org/licenses/by-nd/3.0/) This work is licensed under a [Creative Commons Attribution 3.0 License](http://creativecommons.org/licenses/by-nd/3.0/), with attribution to [W3C](http://www.w3.org)

 Copyright© 2015 W3C® (MIT, ERCIM, Keio, Beihang) 
##  What is a "Package"?

A packaging mechanism is used to associate the components of a work or multiple works to one another in a meaningful way for transport and distribution.

The mechanism must identify a **sequence** for the content and indicate which components are to be **included in the package**. There are defined packaging mechanisms that offer **efficiencies and improved UX**. We have created [packaging use cases](https://www.w3.org/dpub/IG/wiki/UseCase_Directory#Packaging_and_Distribution), including the basic packaging requirements of EPUB.
## What are the basic criteria that a package must meet?

1. Robust metadata
2. Package available online and offline
3. Access to components without traversing entire package
4. Enable update/refresh of components that are new or have changes (and not others) 

## What are the options for packaging?

- Zip and defined derivatives
- Multipart MIME and similar
- Databasing (out-of-scope)

## ZIP

[Zip](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT) is stable and ubiquitous. Many tools exist to support its use. The Central Directory, which provides information about how to read the file, is the last file in the package. This means that tools that open zip files must traverse the entire package in order to understand how to access any of its members. The spec allows for limited metadata.

- Robust Metadata: 
- Online/offline: 
- Access to components:
- Refresh only new components:

## EPUB

[EPUB](http://idpf.org/epub/30) is a customization of zip, with a strictly defined container format identifying how to zip the package. The packaging file includes or links to robust metadata, a manifest, and identifies the sequence of content. 

- Robust Metadata: 
- Online/offline: 
- Access to components:
- Refresh only new components:

What if the OCF (container mechanism) lives on the server, not in the zip?
## Multipart MIME

 Multipart MIME ([RFC 1521](https://www.ietf.org/rfc/rfc1521.txt) and [RFC 1341](http://www.w3.org/Protocols/rfc1341/7_2_Multipart.html)) allows for inclusion of non-ASCII content in messages. The components are in a tree structure, using the protocols that are the foundation of email and HTTP. 

- Header has a multipart content-type
- Parts are encapsulated by boundaries
- Each part has its own header and body
- Content-type can carry a subtype, including "mixed", "alternative", and "related"

## Multipart MIME cotinued

In 1999, [OEBFF](https://www.w3.org/dpub/IG/wiki/File:OEBFF_draft.pdf), the predecessor to EPUB, tried this out. The spec uses `Content-Type:multipart/related`, indicating that sub-parts form an aggregate whole. 

- Robust Metadata: 
- Online/offline: 
- Access to components:
- Refresh only new components:

## Packaging on the Web

[Packaging on the Web](http://w3ctag.github.io/packaging-on-the-web/) takes the foundational principles of MPM but creates a new Content-type:`Content-type:application/package`

- Each component has a boundary with an HTTP syntax
- Each part must include content-locations (relative URI, with location of package as base - leading to the ID and Frag IDs for package and components)
- Parts that share content-location but differ in content-type offer content negotation
- HTML or HTTP `link` means that a UA may download and cache whole package in one request. Then, resolve relative URIs to the original page by getting the content from the (downloaded) package 

See [Notes on Packaging](https://github.com/w3c/epubweb/wiki/Notes-on-Packaging)for a summary.
## Packaging on the Web: Assessment

- Robust Metadata: 
- Online/offline: 
- Access to components:
- Refresh only new components:

## Next Steps
 -->