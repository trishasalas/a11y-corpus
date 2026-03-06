---
source: dpub-pagination
path: priorities.html
type: general
---

Priorities for CSS from the Digital Publishing Interest Group

[](http://www.w3.org/)
# Priorities for CSS from the Digital Publishing Interest Group

## Editor’s Draft, 11 June 2016

**This version: 
: [http://w3c.github.io/dpub-pagination/priorities.html](http://w3c.github.io/dpub-pagination/priorities.html)

**Latest version: 
: [http://www.w3.org/TR/dpub-css-priorities/](http://www.w3.org/TR/dpub-css-priorities/)

**Feedback: 
: [public-digipub@w3.org](mailto:public-digipub@w3.org?subject=%5Bdpub-css-priorities%5D%20YOUR%20TOPIC%20HERE) with subject line “[dpub-css-priorities] *… message topic …*” ([archives](https://lists.w3.org/Archives/Public/public-digipub/))

**Issue Tracking: 
: [GitHub](https://github.com/w3c/dpub-pagination/issues/)

**Editor: 
: [Dave Cramer](mailto:dave.cramer@hbgusa.com) (Hachette Livre) 

[Copyright](http://www.w3.org/Consortium/Legal/ipr-notice#Copyright) © 2016 [W3C](http://www.w3.org/)® ([MIT](http://www.csail.mit.edu/), [ERCIM](http://www.ercim.eu/), [Keio](http://www.keio.ac.jp/), [Beihang](http://ev.buaa.edu.cn/)). W3C [liability](http://www.w3.org/Consortium/Legal/ipr-notice#Legal_Disclaimer), [trademark](http://www.w3.org/Consortium/Legal/ipr-notice#W3C_Trademarks) and [document use](http://www.w3.org/Consortium/Legal/copyright-documents) rules apply. 
## Abstract

This document documents CSS features needed by the digital publishing community, as determined by the W3C Digital Publishing Interest Group.
## Status of this document

*This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C publications and the latest revision of this technical report can be found in the [W3C technical reports index at http://www.w3.org/TR/.](http://www.w3.org/TR/)*

This document is an **Editor’s Draft**. 

Publication as a Editor’s Draft does not imply endorsement by the W3C Membership. This is a draft document and may be updated, replaced or obsoleted by other documents at any time. It is inappropriate to cite this document as other than work in progress. 

The ([archived](https://lists.w3.org/Archives/Public/public-digipub/)) public mailing list [public-digipub@w3.org](mailto:public-digipub@w3.org) (see [instructions](http://www.w3.org/Mail/Request)) is preferred for discussion of this specification. When sending e-mail, please put the text “dpub-css-priorities” in the subject, preferably like this: “[dpub-css-priorities] *…summary of comment…*” 

This document was produced by the [Digital Publishing Interest Group](http://www.w3.org/dpub/IG/) (part of the [Digital Publishing Activity](http://www.w3.org/dpub/)). 

This document was produced by a group operating under the [5 February 2004 W3C Patent Policy](http://www.w3.org/Consortium/Patent-Policy-20040205/). W3C maintains a [public list of any patent disclosures](http://www.w3.org/2004/01/pp-impl/32061/status) made in connection with the deliverables of the group; that page also includes instructions for disclosing a patent. An individual who has actual knowledge of a patent which the individual believes contains [Essential Claim(s)](http://www.w3.org/Consortium/Patent-Policy-20040205/#def-essential) must disclose the information in accordance with [section 6 of the W3C Patent Policy](http://www.w3.org/Consortium/Patent-Policy-20040205/#sec-Disclosure).

This document is governed by the [1 August 2014 W3C Process Document](http://www.w3.org/2014/Process-20140801/). 

## Table of Contents

- [1 Introduction ](#intro)
- [2 List of Priorities ](#summary)

  - [2.1 Features requiring implementation ](#features-requiring-implementation)
  - [2.2 Features requiring specification ](#features-requiring-specification)
  - [2.3 Features requiring design ](#featurs-requiring-design)
  - [2.4Completed Features](#completed-features)
  - [2.5Rejected Features](#rejected-features)

- [3 Typography and Fonts ](#typography)

  - [3.1 Fonts ](#fonts)

    - [3.1.1 font-feature-settings ](#font-feature-settings)
    - [3.1.2 Font feature properties ](#font-variant)
    - [3.1.3 Font Metric API ](#font-metric-api)

  - [3.2 Hyphenation ](#hyphenation)

    - [3.2.1 The hyphens property ](#hyphens)
    - [3.2.2 Hyphenation parameters ](#hyphenation-parameters)

      - [3.2.2.1 hyphenate-limit-chars ](#hyphenate-limit-chars)
      - [3.2.2.2 hyphenate-limit-lines ](#hyphenate-limit-lines)
      - [3.2.2.3 Hyphenation dictionaries ](#hyphenation-dictionaries)
      - [3.2.2.4 Hyphenation exception list ](#hyphenation-exception-list)
      - [3.2.2.5 min-length-of-last-line ](#min-length-of-last-line)

  - [3.3 East Asian Language Support ](#a18n)

    - [3.3.1 Emphasis Marks ](#emphasis-marks)
    - [3.3.2 Ruby ](#ruby)
    - [3.3.3 text-spacing ](#text-spacing)

  - [3.4 initial-letter ](#initial-letter)
  - [3.5 Hanging punctuation ](#hanging-punctuation)

- [4 Pagination ](#pagination)

  - [4.1 Foundations ](#foundations)
  - [4.2 APIs ](#apis)
  - [4.3 Page transitions ](#page-transitions)
  - [4.4 Scaling content to fit a page ](#shrink-to-fit)

- [5 Generated Content and Cross-References ](#gencon)

  - [5.1 Cross-References ](#cross-references)

    - [5.1.1 The target-counter() function ](#target-counter-function)
    - [5.1.2 The target-counters() function ](#target-counters-function)
    - [5.1.3 The target-text() function ](#target-text-function)

  - [5.2 Generated content ](#generated-content)

- [6 Tables of contents and indexes ](#tables-of-contents-and-indexes)

  - [6.1Indexes](#indexes)

    - [6.1.1 Collapsing Page Ranges ](#collapsing-page-ranges)

- [7 Math ](#math)

  - [7.1 Aligning equations ](#aligning-equations)
  - [7.2 Numbering equations ](#numbering-equations)
  - [7.3 OpenType Math Tables ](#open-type-math-tables)

- [8 Tables ](#tables)

  - [8.1 Character-based alignment ](#character-based-alignment)

- [9 Layout ](#layout)

  - [9.1 Regions ](#regions)
  - [9.2 Line grid ](#line-grid)

- [10 Accessibility ](#a11y)
- [11 Changes since the Editor’s Draft of 30 August 2015](#changes-since-the-editors-draft-of-30-august-2015)
- [ Conformance](#conformance)
- [Index](#index)

  - [Terms defined by this specification](#index-defined-here)
  - [Terms defined by reference](#index-defined-elsewhere)

- [References](#references)

  - [Normative References](#normative)
  - [Informative References](#informative)

- [Property Index](#property-index)
- [Issues Index](#issues-index)

## 1.  Introduction [](#intro)

As publishing moves to the Open Web Platform (OWP), we hope to expand upon the range of content we are able to publish with web technologies. How content is displayed is of critical importance to how it is understood, and so we ask much of CSS. This document aims to describe our highest priorities for entirely new CSS features, implementation of CSS features that have already been specified, and even some cases where work may need to be done beyond the scope of CSS.

Note: Many of the features described here are documented in various requirements documents written by the W3C, such as [[jlreq]](#biblio-jlreq) and [[dpub-latinreq]](#biblio-dpub-latinreq). A complete list of such documents can be found [here](http://www.w3.org/International/layout).
## 2.  List of Priorities [](#summary)

Priorities are listed on a scale of 1 to 5, with 5 being the highest priority. Priorities were determined in a somewhat arbitrary manner by the editor, with feedback from some members of the interest group. Input from anyone involved in digital publishing is welcome.

[](#issue-a84f618e) Get more input on priorities.
### 2.1.  Features requiring implementation [](#features-requiring-implementation)

Note: these features are relatively mature, and have been implemented in more than one browser, but will not be widely useful until implemented in all browsers.

|
|
|
|
| Feature  Priority  Spec, Status  Implemented  Not Implemented  Polyfill?  [Hyphens](#hyphens) 5  [[css3text]](#biblio-css3text), LC  Firefox, IE, Opera, Safari, Prince, AH  Chrome ([Implementation in progress](https://bugs.chromium.org/p/chromium/issues/detail?id=605840) [Yes](#hyphens-polyfill) Regions  5  [[css-regions-1]](#biblio-css-regions-1), WD  IE, Safari  Chrome, Firefox, Opera Prince, AH  [Yes](#regions-polyfill) [Ruby Styling](#ruby) 4  [[css-ruby-1]](#biblio-css-ruby-1), WD  Firefox, partial support in Chrome, IE, Safari, Opera  unknown  [Yes](#ruby-polyfill) [Emphasis Marks](#emphasis-marks) 4  [[css3-text-decor]](#biblio-css3-text-decor), CR  Safari, partial support in Chrome and Opera  Firefox, IE  
### 2.2.  Features requiring specification [](#features-requiring-specification)

Note: these features require further specification work

|
|
|
|
|
|
| Feature  Priority  Spec, Status  Implemented  Not Implemented  Polyfill?  Character-based alignment in tables  5  [[css4-text]](#biblio-css4-text), ED   Chrome, Firefox, IE, Opera, Safari, Prince, AH   Cross-references  5  [[css3-content]](#biblio-css3-content), ED  Prince, AH  Chrome, Firefox, IE, Opera, Safari  [Yes](http://philschatz.com/css-polyfills.js/) text-spacing  4  [[css4-text]](#biblio-css4-text), unofficial draft     [Line grid](#line-grid) 3  [[css3-line-grid]](#biblio-css3-line-grid), WD     [Initial-letter](#initial-letter) 3  [[css-inline-3]](#biblio-css-inline-3), WD  Safari  Chrome, Firefox, IE, Opera, Prince, AH   [Hanging punctuation](#hanging-punctuation) 3  [[css3-text]](#biblio-css3-text), WD  Safari, AH  Chrome, Firefox, IE, Opera, Prince  
### 2.3.  Features requiring design [](#featurs-requiring-design)

Note: these features require design work.

|
|
|
|
|
|
| Feature  Priority  Spec, Status  Implemented  Not Implemented  Note  Pagination  11  [[css3-display]](#biblio-css3-display), [[css3-break]](#biblio-css3-break), [[css-overflow-3]](#biblio-css-overflow-3), [[css3-page]](#biblio-css3-page), [[css3-content]](#biblio-css3-content), [[css3-gcpm]](#biblio-css3-gcpm), [[css-page-floats]](#biblio-css-page-floats), [[css3-page-template]](#biblio-css3-page-template), [[css-regions-1]](#biblio-css-regions-1) Prince, AH, Opera 12.16 (Presto)  Chrome, Firefox, IE, Current Opera, Safari  Yes  [Mathematics](#math) 5  Houdini?  Varies  Varies  MathJax  [Shrink-to-fit image container](#shrink-to-fit) 5  not specced   Chrome, Firefox, IE, Opera, Safari, AH, Prince   Controlling hyphenation  4  Some properties in [[css4-text]](#biblio-css4-text), ED  AH, Prince  Chrome, Firefox, IE, Opera, Safari   Font Metric API  4  [[houdini-font-metrics-1]](#biblio-houdini-font-metrics-1) none  Chrome, Firefox, Safari, IE, Opera, Prince, AH   [Tables of contents and indexes](tables-of-contents-and-indexes) 3  Unspecified  AH  Chrome, Firefox, IE, Opera, Safari, Prince  
### 2.4. Completed Features[](#completed-features)

|
|
| Feature  Priority  Spec, Status  Implemented  Not Implemented  Polyfill?  [Vertical text](http://w3c.github.io/typography/#vertical_text) 5  [[css3-writing-modes]](#biblio-css3-writing-modes), CR  Chrome, IE, Edge, Opera, Safari, AH, Firefox    [Open Type Font Variants](#font-feature-settings) 5  [[css3-fonts]](#biblio-css3-fonts), CR  Firefox, IE, Chrome, Opera, Prince, AH, Safari   [No](#font-feature-settings-polyfill)
### 2.5. Rejected Features[](#rejected-features)

|
| Feature  Priority  Spec, Status  Implemented  Not Implemented  Polyfill?  Content property on elements  4  [[css3-content]](#biblio-css3-content), ED  Prince, AH  Chrome, Firefox, IE, Opera, Safari  

Note: The CSSWG resolved to allow replaced content via the content property on elements, but not to allow textual content on elements. It will remain restricted to pseudo-elements.
## 3.  Typography and Fonts [](#typography)

### 3.1.  Fonts [](#fonts)

Good typography depends on accessing the many powerful features in OpenType fonts.
#### 3.1.1.  font-feature-settings [](#font-feature-settings)

Note: `font-variant-*` is the preferred method for accessing OpenType features.

Note: Now supported in Safari Can be polyfilled by subsetting fonts, but this is not viable in a production environment. 
#### 3.1.2.  Font feature properties [](#font-variant)

The font feature properties are the preferred method for accessing OpenType features.

1. 

[font-kerning](https://drafts.csswg.org/css-fonts-3/#propdef-font-kerning)
2. 

[font-variant-ligatures](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-ligatures)
3. 

[font-variant-position](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-position)
4. 

[font-variant-caps](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-caps)
5. 

[font-variant-numeric](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-numeric)
6. 

[font-variant-alternates](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-alternates)
7. 

@font-feature-value

[](#issue-37716395) Research support for these properties.
#### 3.1.3.  Font Metric API [](#font-metric-api)

### 3.2.  Hyphenation [](#hyphenation)

#### 3.2.1.  The hyphens property [](#hyphens)

Hyphenation is critical for justified text. Most browsers now support the [hyphens](https://drafts.csswg.org/css-text-3/#propdef-hyphens) property.

Note: [hyphens](https://drafts.csswg.org/css-text-3/#propdef-hyphens) property is [being implemented in Chrome.](https://bugs.chromium.org/p/chromium/issues/detail?id=605840)[

- 

https://github.com/mnater/hyphenator
- 

https://github.com/bramstein/Hypher

Some polyfills may pollute the source document with discretionary hyphens, causing difficulty for search and other functions.
#### 3.2.2.  Hyphenation parameters [](#hyphenation-parameters)

##### 3.2.2.1.  hyphenate-limit-chars [](#hyphenate-limit-chars)

This property specifies three different things:

1. 

the shortest word that can be hyphenated.
2. 

the minimum number of letters in a word that may be left at the end of a line when the word is hyphenated.
3. 

the minimum number of letters in a word that may be moved to the next line when the word is hyphenated.

Note: The second parameter is called `hyphenation-remain-character-count` in [[XSLFO20]](#biblio-xslfo20), and `hyphenate-after` in Prince. The third parameter is called `hyphenation-push-character-count` in [[XSLFO20]](#biblio-xslfo20), and `hyphenate-before` in Prince.

[](#issue-66d0de53) Defined in [[css4-text]](#biblio-css4-text) which is not yet an official spec.

[](#issue-f5d5acc7) implemented only by Prince and AH.
##### 3.2.2.2.  hyphenate-limit-lines [](#hyphenate-limit-lines)

This property specifies the maximum number of consecutive lines that may end with a hyphenated word.

Note: Called `hyphenate-limit` in Prince

[](#issue-66d0de530) Defined in [[css4-text]](#biblio-css4-text) which is not yet an official spec.

[](#issue-ce8a0154) implemented only by Prince and AH
##### 3.2.2.3.  Hyphenation dictionaries [](#hyphenation-dictionaries)

Reference a hyphenation dictionary, formatted as TeX does.

|
|
|
|
|
|
|
|
| Name: | hyphenate-patterns | Value: | none [|](https://drafts.csswg.org/css-values-3/#comb-one) url(patterns-url) | Initial: | none | Applies to: | all elements | Inherited: | yes | Percentages: | n/a | Media: | visual | Computed value: | as specified | Animatable: | no |[](#example-399e1fa7)

```
.chill5i
.ch4il2
.chil1l
.1ci2
.cit5r
.2c1it
.co3e2
.1co
.co4r
.cor5n1er
.corn2e
.de4moi2
.d4em
.de1mo
.de3o
.de3r1a
.de3r1i
.de1s4c
.des2
.dic1t2io5
.3di2c1t
.do4t
.1do
.du4c
.1du
.du4m1b5
.earth5

```

[](#issue-27a16ea9) Not in a CSS spec

[](#issue-e1b4fc97) implemented only by PrinceXML
##### 3.2.2.4.  Hyphenation exception list [](#hyphenation-exception-list)

Reference a hyphenation exception list, in a simple text format where hyphens show possible break points, and all other break points are forbidden:

```
En-gland
er-go-no-mic
exo-skel-e-ton
Feb-ruary
George-town
grand-children
inter-office
Ir-ving
Kabba-list

```

Note: Called hyphenation-exceptions in [[XSLFO20]](#biblio-xslfo20)

[](#issue-27a16ea90) Not in a CSS spec

[](#issue-d0d69509) Not implemented
##### 3.2.2.5.  min-length-of-last-line [](#min-length-of-last-line)

|
|
|
|
|
|
|
|
| Name: | min-length-of-last-line | Value: | [<length>](https://drafts.csswg.org/css-values-3/#length-value) | Initial: | 1 | Applies to: | all elements | Inherited: | yes | Percentages: | n/a | Media: | visual | Computed value: | as specified | Animatable: | no |

Note: This property is from [[XSLFO20]](#biblio-xslfo20)

[](#issue-27a16ea91) Not in a CSS spec

[](#issue-d0d695090) Not implemented
### 3.3.  East Asian Language Support [](#a18n)

#### 3.3.1.  Emphasis Marks [](#emphasis-marks)
](None)

[](#issue-8fbe3924)[ not supported in Firefox. ](https://bugs.chromium.org/p/chromium/issues/detail?id=605840)[Bug to implement](https://bugzilla.mozilla.org/show_bug.cgi?id=1040668) unassigned.

[](#issue-48a74c92) not supported in IE.

[](#issue-42c68512) partial support in Chrome and Opera; don’t support left and right values of -webkit-text-emphasis-position.
#### 3.3.2.  Ruby [](#ruby)

Note: W3C has created a very useful [test suite with results](http://www.w3.org/International/tests/repo/results/ruby-html) for Ruby markup.

Note: See [http://w3c.github.io/typography/#ruby_annotation](http://w3c.github.io/typography/#ruby_annotation) for more information on Ruby requirements.

[](#issue-2756fea4) is the Ruby CSS spec stable?

[CSS stylesheet polyfill](http://www.useragentman.com/blog/2010/10/29/cross-browser-html5-ruby-annotations-using-css/) for Ruby
#### 3.3.3.  text-spacing [](#text-spacing)

[](#issue-10b2e175)[[css4-text]](#biblio-css4-text) is not yet an official spec

[](#issue-9bf26f2b) implementation status unknown
### 3.4.  initial-letter [](#initial-letter)

[](#issue-9a6abb5d) Shipped in Safari in Fall 2015, but not yet implemented in other browsers (although there are some signs of interest).

[](#issue-ea3fa6fd) some spec work still required for i18n.
### 3.5.  Hanging punctuation [](#hanging-punctuation)

[](#issue-7fa5e14e) at risk in [[css3-text]](#biblio-css3-text)

[](#issue-f8636873) Implemented in Safari, but no other browser. Many questions remain on details.
## 4.  Pagination [](#pagination)

### 4.1.  Foundations [](#foundations)

Pagination is a complex subject, involving many different features and specifications.

- 

[[css3-display]](#biblio-css3-display) defines the box tree and box fragments.
- 

[[css3-break]](#biblio-css3-break) defines how to break content across containers such as boxes.
- 

[[css-overflow-3]](#biblio-css-overflow-3) describes the basic behavior of content that doesn’t fit onto a single display surface.
- 

[[css3-page]](#biblio-css3-page) defines the page model, page geometry and margin boxes.
- 

[[css3-content]](#biblio-css3-content) defines how to populate page margin boxes.
- 

[[css3-gcpm]](#biblio-css3-gcpm) defines how to create footnotes and sidenotes.
- 

[[css-page-floats]](#biblio-css-page-floats) defines how to float images or other elements to the top or bottom of pages.
- 

[[css3-page-template]](#biblio-css3-page-template) describes a method to create boxes in CSS, which then can be used to receive content via [[css-regions-1]](#biblio-css-regions-1) or [[css3-content]](#biblio-css3-content).

[](#issue-0016fe60) How will Project Houdini fit into all of this?

[](#issue-d59a4359) Is there a role for [[css-regions-1]](#biblio-css-regions-1) in defining pagination?

[](#issue-a5c30b58) A significant number of people consider the page margin boxes as defined by [[css3-page]](#biblio-css3-page) to be inadequate. [[css3-page-template]](#biblio-css3-page-template) describes a potential alternative.

Note: Webkit has implemented `overflow: -webkit-paged-x`. In conjunction with scroll snapping this can provide a very nice paginated experience.
### 4.2.  APIs [](#apis)

See https://www.w3.org/dpub/IG/wiki/Functional_Requirements_for_Pagination#Interacting_with_Pages
### 4.3.  Page transitions [](#page-transitions)

### 4.4.  Scaling content to fit a page [](#shrink-to-fit)

An extremely common design pattern is to have an image with caption that should be displayed on a single page. The user agent would be able to scale the image until both the image and its caption would fit on a single page.

|
|
|
|
|
|
|
|
| Name:  fit-to-page[](#propdef-fit-to-page) Value:  none [|](https://drafts.csswg.org/css-values-3/#comb-one) fit  Initial:  none  Applies to:  all elements  Inherited:  yes  Percentages:  n/a  Media:  visual  Computed value:  as specified  Animatable:  no 

[](#issue-4d75d073) Design this feature.

[](#issue-5fe178d6) Not in any CSS spec.

[](#issue-2e8eb64c) Aspect ratio of any images must be preserved.

[](#issue-dde77967) It should be possible to apply this to a group of images and captions

[](#issue-fa4ce520) Would we need to describe the minimum font size allowed for text in a shrink container?
## 5.  Generated Content and Cross-References [](#gencon)

Many publication elements, such as figures, tables, and even chapters, can be automatically numbered or labelled. We need to be able to both display those labels and reference them from elsewhere in the document (see Figure 1.3).

[[css3-content]](#biblio-css3-content)] describes functions for referencing the values of counters and text.
### 5.1.  Cross-References [](#cross-references)

#### 5.1.1.  The [target-counter()](https://drafts.csswg.org/css-content-3/#funcdef-target-counter) function [](#target-counter-function)

[](#issue-c6f7555b)[target-counter()](https://drafts.csswg.org/css-content-3/#funcdef-target-counter) is not implemented in browsers
#### 5.1.2.  The [target-counters()](https://drafts.csswg.org/css-content-3/#funcdef-target-counters) function [](#target-counters-function)

[](#issue-9406ab50)[target-counters()](https://drafts.csswg.org/css-content-3/#funcdef-target-counters) is not implemented in browsers
#### 5.1.3.  The [target-text()](https://drafts.csswg.org/css-content-3/#target-text-function) function [](#target-text-function)

[](#issue-3864b94a)[target-text()](https://drafts.csswg.org/css-content-3/#target-text-function) is not implemented in browsers
### 5.2.  Generated content [](#generated-content)

In [[css21]](#biblio-css21), generated content is restricted to pseudo-elements. PDF formatters like Prince allow the content property on all elements. This has proved useful for many common use cases.[](#example-0a5870c3)[[HTML5]](#biblio-html5) and EPUB 3 accessibility guides recommend using the `hr` element to indicate thematic breaks in narrative content (sometimes called "space breaks" in the publishing industry. But these breaks are often designed as an ornament or image, rather than any sort of horizontal line. We would like to do 

```
hr.ornament {
  font-family: 'Poetica Std';
  content: '•';
  font-feature-settings: "ornm" 10;
}

```

[](#issue-34f3be3e) Is this necessary? `hr` can be restyled by using content on `hr::before` and setting the border of the `hr` to `none`.

[](#issue-404ba9bb) The CSSWG has resolved to allow only replaced generated content on elements. Textual generated content will be restricted to pseudo-elements.
## 6.  Tables of contents and indexes [](#tables-of-contents-and-indexes)

### 6.1. Indexes[](#indexes)

Note: See http://barefootliam.blogspot.ca/2014/08/back-of-book-indexes-and-css.html

Many types of long-form documents contain indexes. CSS does not currently have a way of formatting a list of index terms that has been generated by some other process, such as XSL.[](#example-96387fda)

```
<body role="index">
    <h2>Simplest index</h2>
    <ul role="index-entry-list">
      <li><span role="index-term">abbreviations</span>, 
        <a role="index-locator" href="...">52</a></li>
      <li><span role="index-term">accents</span>, 
        <a role="index-locator" href="...">20</a></li>
      <li><span role="index-term">blogs</span>, 
        <a role="index-locator" href="...">98</a></li>
      <li><span role="index-term">cold calling</span>, 
        <a role="index-locator" href="...">68</a></li>
      <li><span role="index-term">Facebook</span>, 
        <a role="index-locator" href="...">viii</a>, 
        <a role="index-locator" href="...">96</a></li>
      <li><span role="index-term">inversion</span>, 
        <a role="index-locator" href="...">53</a></li>
      <li><span role="index-term">Twitter</span>, 
        <a role="index-locator" href="...">37</a></li>
    </ul>
  </body>

```

#### 6.1.1.  Collapsing Page Ranges [](#collapsing-page-ranges)

When generating indexes or referring to page ranges, one often ends up with duplicated or sequential numbers.[](#example-5d951412)

```
1, 3, 3, 7, 8, 9, 10, 16

```

This should be formatted as:

```
1, 3, 7–10, 16

```

with duplicates removed and consecutive numbers replaced by ranges.

[](#issue-5b03b283) Do authors need to choose the joining character (en-dash in this case)?

|
|
|
|
|
|
|
|
| Name:  merge-sequential-page-numbers[](#propdef-merge-sequential-page-numbers) Value:  merge [|](https://drafts.csswg.org/css-values-3/#comb-one) leave-separate  Initial:  merge  Applies to:  all elements  Inherited:  yes  Percentages:  n/a  Media:  visual  Computed value:  as specified  Animatable:  no 

[](#issue-622d4c4f) Not in a CSS spec.

Note: [[XSLFO20]](#biblio-xslfo20) has a merge-sequential-page-numbers feature: http://www.w3.org/TR/xslfo20/#merge-sequential-page-numbers
## 7.  Math [](#math)

Browser support for mathematics is critical for educational, scientific, and technical publishing. In the absence of native high-quality cross-browser support for MathML, the community is focusing on ways of making polyfilling MathML easier and better. Some features that might help include:

1. 

Font metric APIs
2. 

Support for Open Type Math Tables
3. 

Custom Layout from Houdini

[](#issue-16014239) Is MathML the ultimate solution for math on the web? Could math display move closer to the SVG model of being more related to CSS (as with the FX Task Force)?
### 7.1.  Aligning equations [](#aligning-equations)

Many publishers require that all equations on a page align on the equals sign.[](#example-21d35522)

```
    x + 3z = 7 + 2y
    
2x + y + z = 4

Intervening text which may
extend for several lines

   10 + 2y = 3x + 2z

```

[](#issue-49cbc0de) design a mechanism for this feature.[](#example-240b618a)

```
math {
    text-align: "=" center;
}

```

### 7.2.  Numbering equations [](#numbering-equations)

[](#issue-cfb74b4a) Are CSS counters adequate to the task?
### 7.3.  OpenType Math Tables [](#open-type-math-tables)

This provides crucial technology for math layout (e.g., specifying glyph fragments for stretchy character constructions).

Note: see http://blogs.msdn.com/b/murrays/archive/2014/09/10/10520771.aspx and http://fontforge.github.io/math.html

[](#issue-14f549e5) only partial support in Gecko and WebKit

[](#issue-7a30ac18) unsupported in Blink, Trident/Edge
## 8.  Tables [](#tables)

### 8.1.  Character-based alignment [](#character-based-alignment)
[](#example-be78ca92)

```
td { text-align: "." center }

```

Result:

```
|   445.85  |
| 12345.6   |
|     1.234 |
|      .1   |

```

[](#issue-66d0de531) Defined in [[css4-text]](#biblio-css4-text) which is not yet an official spec.
## 9.  Layout [](#layout)

### 9.1.  Regions [](#regions)

[](#issue-a7ff44ed) not implemented in Chrome, Firefox, and Opera[CSS Regions Polyfill](https://github.com/FremyCompany/css-regions-polyfill) by François Remy 
### 9.2.  Line grid [](#line-grid)

[](#issue-9bf26f2b0) implementation status unknown
## 10.  Accessibility [](#a11y)

[](#issue-0b3617fd) Accessibility of generated content
## 11.  Changes since the Editor’s Draft of 30 August 2015[](#changes-since-the-editors-draft-of-30-august-2015)

- 

[font-feature-settings](https://drafts.csswg.org/css-fonts-3/#font-feature-settings-normal-value) now supported in Safari
- 

CSSWG has resolved to not allow textual generated content on elements.
- 

Chrome is implementing the hyphens property.
- 

Hanging punctuation implemented in Safari.
- 

initial-letter shipped in Safari
- 

Vertical writing support shipped in Firefox
- 

Character alignment in tables now in official Editor’s Draft of CSS Text 4

##  Conformance[](#conformance)

 Conformance requirements are expressed with a combination of descriptive assertions and RFC 2119 terminology. The key words “MUST”, “MUST NOT”, “REQUIRED”, “SHALL”, “SHALL NOT”, “SHOULD”, “SHOULD NOT”, “RECOMMENDED”, “MAY”, and “OPTIONAL” in the normative parts of this document are to be interpreted as described in RFC 2119. However, for readability, these words do not appear in all uppercase letters in this specification. 

 All of the text of this specification is normative except sections explicitly marked as non-normative, examples, and notes. [[RFC2119]](#biblio-rfc2119)

 Examples in this specification are introduced with the words “for example” or are set apart from the normative text with `class="example"`, like this: [](#example-ae2b6bc0) This is an example of an informative example. 

 Informative notes begin with the word “Note” and are set apart from the normative text with `class="note"`, like this: 

 Note, this is an informative note. 
## Index[](#index)

### Terms defined by this specification[](#index-defined-here)

- [fit-to-page](#propdef-fit-to-page), in §4.4
- [hyphenate-patterns](#propdef-hyphenate-patterns), in §3.2.2.3
- [merge-sequential-page-numbers](#propdef-merge-sequential-page-numbers), in §6.1.1
- [min-length-of-last-line](#propdef-min-length-of-last-line), in §3.2.2.5

### Terms defined by reference[](#index-defined-elsewhere)

- [[css-content-3]](#biblio-css-content-3) defines the following terms: 

  - [target-counter()](https://drafts.csswg.org/css-content-3/#funcdef-target-counter)
  - [target-counters()](https://drafts.csswg.org/css-content-3/#funcdef-target-counters)
  - [target-text()](https://drafts.csswg.org/css-content-3/#target-text-function)

- [[css-fonts-3]](#biblio-css-fonts-3) defines the following terms: 

  - [font-feature-settings](https://drafts.csswg.org/css-fonts-3/#font-feature-settings-normal-value)
  - [font-kerning](https://drafts.csswg.org/css-fonts-3/#propdef-font-kerning)
  - [font-variant-alternates](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-alternates)
  - [font-variant-caps](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-caps)
  - [font-variant-ligatures](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-ligatures)
  - [font-variant-numeric](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-numeric)
  - [font-variant-position](https://drafts.csswg.org/css-fonts-3/#propdef-font-variant-position)

- [[css-text-3]](#biblio-css-text-3) defines the following terms: 

  - [hyphens](https://drafts.csswg.org/css-text-3/#propdef-hyphens)

- [[css-values]](#biblio-css-values-3) defines the following terms: 

  - [<length>](https://drafts.csswg.org/css-values-3/#length-value)
  - [|](https://drafts.csswg.org/css-values-3/#comb-one)

## References[](#references)

### Normative References[](#normative)

**[](#biblio-css-content-3)[CSS-CONTENT-3] 
: CSS Generated Content Module Level 3 URL: [https://drafts.csswg.org/css-content-3/](https://drafts.csswg.org/css-content-3/)

**[](#biblio-css-fonts-3)[CSS-FONTS-3] 
: John Daggett. [CSS Fonts Module Level 3](http://www.w3.org/TR/css-fonts-3/). 3 October 2013. CR. URL: [http://www.w3.org/TR/css-fonts-3/](http://www.w3.org/TR/css-fonts-3/)

**[](#biblio-css-text-3)[CSS-TEXT-3] 
: Elika Etemad; Koji Ishii. [CSS Text Module Level 3](http://www.w3.org/TR/css-text-3/). 10 October 2013. LCWD. URL: [http://www.w3.org/TR/css-text-3/](http://www.w3.org/TR/css-text-3/)

**[](#biblio-css-values)[CSS-VALUES] 
: Tab Atkins Jr.; Elika Etemad. [CSS Values and Units Module Level 3](http://www.w3.org/TR/css-values/). 11 June 2015. CR. URL: [http://www.w3.org/TR/css-values/](http://www.w3.org/TR/css-values/)

**[](#biblio-rfc2119)[RFC2119] 
: S. Bradner. [Key words for use in RFCs to Indicate Requirement Levels](https://tools.ietf.org/html/rfc2119). March 1997. Best Current Practice. URL: [https://tools.ietf.org/html/rfc2119](https://tools.ietf.org/html/rfc2119)
### Informative References[](#informative)

**[](#biblio-css21)[CSS21] 
: Bert Bos; et al. [Cascading Style Sheets Level 2 Revision 1 (CSS 2.1) Specification](http://www.w3.org/TR/CSS2). 7 June 2011. REC. URL: [http://www.w3.org/TR/CSS2](http://www.w3.org/TR/CSS2)

**[](#biblio-css3-display)[CSS3-DISPLAY] 
: Tab Atkins Jr.; Elika Etemad. [CSS Display Module Level 3](http://www.w3.org/TR/css-display-3/). 21 July 2015. WD. URL: [http://www.w3.org/TR/css-display-3/](http://www.w3.org/TR/css-display-3/)

**[](#biblio-css3-line-grid)[CSS3-LINE-GRID] 
: Elika Etemad; Koji Ishii; Alan Stearns. [CSS Line Grid Module Level 1](http://www.w3.org/TR/css-line-grid-1/). 16 September 2014. WD. URL: [http://www.w3.org/TR/css-line-grid-1/](http://www.w3.org/TR/css-line-grid-1/)

**[](#biblio-css3-page-template)[CSS3-PAGE-TEMPLATE] 
: Alan Stearns. [CSS Pagination Templates Module Level 3](http://dev.w3.org/csswg/css3-page-template/). Proposal for a CSS module. URL: [http://dev.w3.org/csswg/css3-page-template/](http://dev.w3.org/csswg/css3-page-template/)

**[](#biblio-css3-text-decor)[CSS3-TEXT-DECOR] 
: Elika Etemad; Koji Ishii. [CSS Text Decoration Module Level 3](http://www.w3.org/TR/css-text-decor-3/). 1 August 2013. CR. URL: [http://www.w3.org/TR/css-text-decor-3/](http://www.w3.org/TR/css-text-decor-3/)

**[](#biblio-css3text)[CSS3TEXT] 
: Elika Etemad; Koji Ishii. [CSS Text Module Level 3](http://www.w3.org/TR/css-text-3/). 10 October 2013. LCWD. URL: [http://www.w3.org/TR/css-text-3/](http://www.w3.org/TR/css-text-3/)

**[](#biblio-css-inline-3)[CSS-INLINE-3] 
: Dave Cramer; Elika Etemad; Steve Zilles. [CSS Inline Layout Module Level 3](http://www.w3.org/TR/css-inline-3/). 17 September 2015. WD. URL: [http://www.w3.org/TR/css-inline-3/](http://www.w3.org/TR/css-inline-3/)

**[](#biblio-css-overflow-3)[CSS-OVERFLOW-3] 
: David Baron. [CSS Overflow Module Level 3](http://www.w3.org/TR/css-overflow-3/). 18 April 2013. WD. URL: [http://www.w3.org/TR/css-overflow-3/](http://www.w3.org/TR/css-overflow-3/)

**[](#biblio-css-page-floats)[CSS-PAGE-FLOATS] 
: Johannes Wilm. [CSS Page Floats](http://dev.w3.org/csswg/css-page-floats/). ED. URL: [http://dev.w3.org/csswg/css-page-floats/](http://dev.w3.org/csswg/css-page-floats/)

**[](#biblio-css-regions-1)[CSS-REGIONS-1] 
: Rossen Atanassov; Alan Stearns. [CSS Regions Module Level 1](http://www.w3.org/TR/css-regions-1/). 9 October 2014. WD. URL: [http://www.w3.org/TR/css-regions-1/](http://www.w3.org/TR/css-regions-1/)

**[](#biblio-css-ruby-1)[CSS-RUBY-1] 
: Elika Etemad; Koji Ishii. [CSS Ruby Layout Module Level 1](http://www.w3.org/TR/css-ruby-1/). 5 August 2014. WD. URL: [http://www.w3.org/TR/css-ruby-1/](http://www.w3.org/TR/css-ruby-1/)

**[](#biblio-css3-break)[CSS3-BREAK] 
: Rossen Atanassov; Elika Etemad. [CSS Fragmentation Module Level 3](http://www.w3.org/TR/css3-break/). 29 January 2015. WD. URL: [http://www.w3.org/TR/css3-break/](http://www.w3.org/TR/css3-break/)

**[](#biblio-css3-content)[CSS3-CONTENT] 
: Ian Hickson. [CSS3 Generated and Replaced Content Module](http://www.w3.org/TR/css3-content). 14 May 2003. WD. URL: [http://www.w3.org/TR/css3-content](http://www.w3.org/TR/css3-content)

**[](#biblio-css3-fonts)[CSS3-FONTS] 
: John Daggett. [CSS Fonts Module Level 3](http://www.w3.org/TR/css-fonts-3/). 3 October 2013. CR. URL: [http://www.w3.org/TR/css-fonts-3/](http://www.w3.org/TR/css-fonts-3/)

**[](#biblio-css3-gcpm)[CSS3-GCPM] 
: Dave Cramer. [CSS Generated Content for Paged Media Module](http://www.w3.org/TR/css-gcpm-3/). 13 May 2014. WD. URL: [http://www.w3.org/TR/css-gcpm-3/](http://www.w3.org/TR/css-gcpm-3/)

**[](#biblio-css3-page)[CSS3-PAGE] 
: Melinda Grant; et al. [CSS Paged Media Module Level 3](http://www.w3.org/TR/css3-page/). 14 March 2013. WD. URL: [http://www.w3.org/TR/css3-page/](http://www.w3.org/TR/css3-page/)

**[](#biblio-css3-text)[CSS3-TEXT] 
: Elika Etemad; Koji Ishii. [CSS Text Module Level 3](http://www.w3.org/TR/css-text-3/). 10 October 2013. LCWD. URL: [http://www.w3.org/TR/css-text-3/](http://www.w3.org/TR/css-text-3/)

**[](#biblio-css3-writing-modes)[CSS3-WRITING-MODES] 
: Elika Etemad; Koji Ishii. [CSS Writing Modes Level 3](http://www.w3.org/TR/css-writing-modes-3/). 20 March 2014. CR. URL: [http://www.w3.org/TR/css-writing-modes-3/](http://www.w3.org/TR/css-writing-modes-3/)

**[](#biblio-css4-text)[CSS4-TEXT] 
: fantasai; Koji Ishii; Alan Stearns. [CSS Text Module Level 4](http://dev.w3.org/csswg/css-text-4/). ED. URL: [http://dev.w3.org/csswg/css-text-4/](http://dev.w3.org/csswg/css-text-4/)

**[](#biblio-dpub-latinreq)[DPUB-LATINREQ] 
: Dave Cramer. [Requirements for Latin Text Layout and Pagination](http://www.w3.org/TR/dpub-latinreq/). 30 September 2014. WD. URL: [http://www.w3.org/TR/dpub-latinreq/](http://www.w3.org/TR/dpub-latinreq/)

**[](#biblio-houdini-font-metrics-1)[HOUDINI-FONT-METRICS-1] 
: Stephen Zilles; Alan Stearns; Chris Lilley. [Font Metrics API Level 1](http://dev.w3.org/houdini/font-metrics-api/). ED. URL: [http://dev.w3.org/houdini/font-metrics-api/](http://dev.w3.org/houdini/font-metrics-api/)

**[](#biblio-html5)[HTML5] 
: Ian Hickson; et al. [HTML5](http://www.w3.org/TR/html5/). 28 October 2014. REC. URL: [http://www.w3.org/TR/html5/](http://www.w3.org/TR/html5/)

**[](#biblio-jlreq)[JLREQ] 
: Yasuhiro Anan; et al. [Requirements for Japanese Text Layout](http://www.w3.org/TR/jlreq/). 3 April 2012. NOTE. URL: [http://www.w3.org/TR/jlreq/](http://www.w3.org/TR/jlreq/)

**[](#biblio-xslfo20)[XSLFO20] 
: Dave Pawson. [Extensible Stylesheet Language (XSL) Version 2.0](http://www.w3.org/TR/xslfo20/). 17 January 2012. WD. URL: [http://www.w3.org/TR/xslfo20/](http://www.w3.org/TR/xslfo20/)
## Property Index[](#property-index)

|
|
|
|
| Name  Value  Initial  Applies to  Inh.  %ages  Media  Animatable  Computed value  [hyphenate-patterns](#propdef-hyphenate-patterns) none | url(patterns-url)  none  all elements  yes  n/a  visual  no  as specified  [min-length-of-last-line](#propdef-min-length-of-last-line) <length>  1  all elements  yes  n/a  visual  no  as specified  [fit-to-page](#propdef-fit-to-page) none | fit  none  all elements  yes  n/a  visual  no  as specified  [merge-sequential-page-numbers](#propdef-merge-sequential-page-numbers) merge | leave-separate  merge  all elements  yes  n/a  visual  no  as specified 
## Issues Index[](#issues-index)
 Get more input on priorities.[ ↵ ](#issue-a84f618e) Research support for these properties.[ ↵ ](#issue-37716395) Defined in [[css4-text]](#biblio-css4-text) which is not yet an official spec.[ ↵ ](#issue-66d0de53) implemented only by Prince and AH.[ ↵ ](#issue-f5d5acc7) Defined in [[css4-text]](#biblio-css4-text) which is not yet an official spec.[ ↵ ](#issue-66d0de530) implemented only by Prince and AH[ ↵ ](#issue-ce8a0154) Not in a CSS spec[ ↵ ](#issue-27a16ea9) implemented only by PrinceXML[ ↵ ](#issue-e1b4fc97) Not in a CSS spec[ ↵ ](#issue-27a16ea90) Not implemented[ ↵ ](#issue-d0d69509) Not in a CSS spec[ ↵ ](#issue-27a16ea91) Not implemented[ ↵ ](#issue-d0d695090)[ not supported in Firefox. ](https://bugs.chromium.org/p/chromium/issues/detail?id=605840)[Bug to implement](https://bugzilla.mozilla.org/show_bug.cgi?id=1040668) unassigned.[ ↵ ](#issue-8fbe3924) not supported in IE.[ ↵ ](#issue-48a74c92) partial support in Chrome and Opera; don’t support left and right values of -webkit-text-emphasis-position.[ ↵ ](#issue-42c68512) is the Ruby CSS spec stable?[ ↵ ](#issue-2756fea4)[[css4-text]](#biblio-css4-text) is not yet an official spec[ ↵ ](#issue-10b2e175) implementation status unknown[ ↵ ](#issue-9bf26f2b) Shipped in Safari in Fall 2015, but not yet implemented in other browsers (although there are some signs of interest).[ ↵ ](#issue-9a6abb5d) some spec work still required for i18n.[ ↵ ](#issue-ea3fa6fd) at risk in [[css3-text]](#biblio-css3-text)[ ↵ ](#issue-7fa5e14e) Implemented in Safari, but no other browser. Many questions remain on details.[ ↵ ](#issue-f8636873) How will Project Houdini fit into all of this?[ ↵ ](#issue-0016fe60) Is there a role for [[css-regions-1]](#biblio-css-regions-1) in defining pagination?[ ↵ ](#issue-d59a4359) A significant number of people consider the page margin boxes as defined by [[css3-page]](#biblio-css3-page) to be inadequate. [[css3-page-template]](#biblio-css3-page-template) describes a potential alternative.[ ↵ ](#issue-a5c30b58) Design this feature.[ ↵ ](#issue-4d75d073) Not in any CSS spec.[ ↵ ](#issue-5fe178d6) Aspect ratio of any images must be preserved.[ ↵ ](#issue-2e8eb64c) It should be possible to apply this to a group of images and captions[ ↵ ](#issue-dde77967) Would we need to describe the minimum font size allowed for text in a shrink container?[ ↵ ](#issue-fa4ce520)[target-counter()](https://drafts.csswg.org/css-content-3/#funcdef-target-counter) is not implemented in browsers[ ↵ ](#issue-c6f7555b)[target-counters()](https://drafts.csswg.org/css-content-3/#funcdef-target-counters) is not implemented in browsers[ ↵ ](#issue-9406ab50)[target-text()](https://drafts.csswg.org/css-content-3/#target-text-function) is not implemented in browsers[ ↵ ](#issue-3864b94a) Is this necessary? `hr` can be restyled by using content on `hr::before` and setting the border of the `hr` to `none`.[ ↵ ](#issue-34f3be3e) The CSSWG has resolved to allow only replaced generated content on elements. Textual generated content will be restricted to pseudo-elements.[ ↵ ](#issue-404ba9bb) Do authors need to choose the joining character (en-dash in this case)?[ ↵ ](#issue-5b03b283) Not in a CSS spec.[ ↵ ](#issue-622d4c4f) Is MathML the ultimate solution for math on the web? Could math display move closer to the SVG model of being more related to CSS (as with the FX Task Force)?[ ↵ ](#issue-16014239) design a mechanism for this feature.[ ↵ ](#issue-49cbc0de) Are CSS counters adequate to the task?[ ↵ ](#issue-cfb74b4a) only partial support in Gecko and WebKit[ ↵ ](#issue-14f549e5) unsupported in Blink, Trident/Edge[ ↵ ](#issue-7a30ac18) Defined in [[css4-text]](#biblio-css4-text) which is not yet an official spec.[ ↵ ](#issue-66d0de531) not implemented in Chrome, Firefox, and Opera[ ↵ ](#issue-a7ff44ed) implementation status unknown[ ↵ ](#issue-9bf26f2b0) Accessibility of generated content[ ↵ ](#issue-0b3617fd)