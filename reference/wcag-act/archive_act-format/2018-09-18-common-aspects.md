---
source: wcag-act
path: archive_act-format/2018-09-18-common-aspects.html
type: general
---

Accessibility Conformance Testing Rules: Common Aspects

# Accessibility Conformance Testing Rules: Common Aspects

## W3C Working Group Note, 10 September 2018

**This version: 
: [https://www.w3.org/TR/2018/NOTE-act-common-aspects-1.0-20180910/](https://www.w3.org/TR/2018/NOTE-act-common-aspects-1.0-20180910/)

**Latest published version: 
: [https://www.w3.org/TR/](https://www.w3.org/TR/)

**Editor's Draft: 
: [https://w3c.github.io/wcag-act/NOTE-act-rules-common-aspects.html](https://w3c.github.io/wcag-act/NOTE-act-rules-common-aspects.html)

**Previous Versions: 
: [https://w3c.github.io/wcag-act/archive_act-format/2018-09-18-common-aspects.html](https://w3c.github.io/wcag-act/archive_act-format/2018-09-18-common-aspects.html)

**Editors: 
: Wilco Fiers (Deque Systems) 
: Maureen Kraft (IBM Corp.) 

[](http://creativecommons.org/publicdomain/zero/1.0/) To the extent possible under law, the editors have waived all copyright and related or neighboring rights to this work. In addition, as of 10 September 2018, the editors have made this specification available under the [Open Web Foundation Agreement Version 1.0](http://www.openwebfoundation.org/legal/the-owf-1-0-agreements/owfa-1-0), which is available at http://www.openwebfoundation.org/legal/the-owf-1-0-agreements/owfa-1-0. Parts of this work may be from another specification document. If so, those parts are instead covered by the license of that specification document. 
## Abstract

Working Group note to identify common aspects under test.
## 1. Introduction[](#intro)

 "Editor’s note: **DRAFT** This note captures Common Aspects Under Test. The TR metadata needs to be updated when ACT rules has a TR url." 
### 1.1. Common Aspects[](#input-aspects-common)

#### 1.1.1. HTTP Messages[](#input-aspects-http)

The HTTP messages [[http11]](#biblio-http11) exchanged between a client and a server as part of requesting a web page may be of interest to ACT Rules. For example, analyzing HTTP messages to perform validation of HTTP headers or unparsed HTML [[HTML]](#biblio-html) and CSS [[CSS2]](#biblio-css2).
#### 1.1.2. DOM Tree[](#input-aspects-dom)

The DOM [[DOM]](#biblio-dom) tree constructed from parsing HTML [[HTML]](#biblio-html), and optionally executing DOM manipulating JavaScript, may be of interest to ACT Rules to test the structure of web pages. In the DOM tree, information about individual elements of a web page, and their relations, becomes available.

The means by which the DOM tree is constructed, be it by a web browser or not, is not of importance as long as the construction follows the [Document Object Model](https://dom.spec.whatwg.org)[[DOM]](#biblio-dom).
#### 1.1.3. CSS Styling[](#input-aspects-css)

The computed CSS [[CSS2]](#biblio-css2) styling resulting from parsing CSS and applying it to the DOM [[DOM]](#biblio-dom) may be of interest to ACT Rules that wish to test the web page as presented to the user. Through CSS styling, information about the position, the foreground and background colors, the visibility, and more, of elements becomes available.

The means by which the CSS styling is computed, be it by a web browser or not, is not of importance as long as the computation follows any applicable specifications that might exist, such as the [CSS Object Model](https://www.w3.org/TR/cssom/)[[CSSOM]](#biblio-cssom).
#### 1.1.4. Accessibility Tree[](#input-aspects-accessibility)

The accessibility tree constructed from extracting information from both the DOM [[DOM]](#biblio-dom) tree and the CSS [[CSS2]](#biblio-css2) styling may be of interest to ACT Rules. This can be used to test the web page as presented to assistive technologies such as screen readers. Through the accessibility tree, information about the semantic roles, accessible names and descriptions, and more, of elements becomes available.

The means by which the accessibility tree is constructed, be it by a web browser or not, is not of importance as long as the construction follows any applicable specifications that might exist, such as the [Core Accessibility API Mappings 1.1](https://www.w3.org/TR/core-aam-1.1/)[[CORE-AAM-1.1]](#biblio-core-aam-11).
#### 1.1.5. Language[](#input-aspects-text)

Language, either written or spoken, contained in nodes of the DOM [[DOM]](#biblio-dom) or accessibility trees may be of interest to ACT Rules that intend to test things like complexity or intention of the language. For example, an ACT Rule might test that paragraphs of text within the DOM tree do not exceed a certain readability score or that the text alternative of an image provides a sufficient description.

The means by which the language is assessed, whether by a person or a machine, is not of importance as long as the assessment meets the criteria defined in [Requirements for WCAG 2.0 Checklists and Techniques §humantestable](https://www.w3.org/TR/wcag2-tech-req/#humantestable)[[WCAG]](#biblio-wcag).
##  Conformance[](#conformance)

 Conformance requirements are expressed with a combination of descriptive assertions and RFC 2119 terminology. The key words “MUST”, “MUST NOT”, “REQUIRED”, “SHALL”, “SHALL NOT”, “SHOULD”, “SHOULD NOT”, “RECOMMENDED”, “MAY”, and “OPTIONAL” in the normative parts of this document are to be interpreted as described in RFC 2119. However, for readability, these words do not appear in all uppercase letters in this specification. 

 All of the text of this specification is normative except sections explicitly marked as non-normative, examples, and notes. [[RFC2119]](#biblio-rfc2119)

 Examples in this specification are introduced with the words “for example” or are set apart from the normative text with `class="example"`, like this: [](#example-example) This is an example of an informative example. 

 Informative notes begin with the word “Note” and are set apart from the normative text with `class="note"`, like this: 

 Note, this is an informative note. 
## References[](#references)

### Normative References[](#normative)

**[RFC2119] 
: S. Bradner. [Key words for use in RFCs to Indicate Requirement Levels](https://tools.ietf.org/html/rfc2119). March 1997. Best Current Practice. URL: [https://tools.ietf.org/html/rfc2119](https://tools.ietf.org/html/rfc2119)
### Informative References[](#informative)

**[CORE-AAM-1.1] 
: Joanmarie Diggs; et al. [Core Accessibility API Mappings 1.1](https://www.w3.org/TR/core-aam-1.1/). 14 December 2017. REC. URL: [https://www.w3.org/TR/core-aam-1.1/](https://www.w3.org/TR/core-aam-1.1/)

**[CSS2] 
: Bert Bos; et al. [Cascading Style Sheets Level 2 Revision 1 (CSS 2.1) Specification](https://www.w3.org/TR/CSS2/). 7 June 2011. REC. URL: [https://www.w3.org/TR/CSS2/](https://www.w3.org/TR/CSS2/)

**[CSSOM] 
: Simon Pieters; Glenn Adams. [CSS Object Model (CSSOM)](https://www.w3.org/TR/cssom-1/). 17 March 2016. WD. URL: [https://www.w3.org/TR/cssom-1/](https://www.w3.org/TR/cssom-1/)

**[DOM] 
: Anne van Kesteren. [DOM Standard](https://dom.spec.whatwg.org/). Living Standard. URL: [https://dom.spec.whatwg.org/](https://dom.spec.whatwg.org/)

**[HTML] 
: Anne van Kesteren; et al. [HTML Standard](https://html.spec.whatwg.org/multipage/). Living Standard. URL: [https://html.spec.whatwg.org/multipage/](https://html.spec.whatwg.org/multipage/)

**[HTTP11] 
: R. Fielding, Ed.; J. Reschke, Ed.. [Hypertext Transfer Protocol (HTTP/1.1): Message Syntax and Routing](https://tools.ietf.org/html/rfc7230). June 2014. Proposed Standard. URL: [https://tools.ietf.org/html/rfc7230](https://tools.ietf.org/html/rfc7230)

**[WCAG] 
: Wendy Chisholm; Gregg Vanderheiden; Ian Jacobs. [Web Content Accessibility Guidelines 1.0](https://www.w3.org/TR/WAI-WEBCONTENT/). 5 May 1999. REC. URL: [https://www.w3.org/TR/WAI-WEBCONTENT/](https://www.w3.org/TR/WAI-WEBCONTENT/)