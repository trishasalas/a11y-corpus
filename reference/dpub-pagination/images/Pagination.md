---
source: dpub-pagination
path: images/Pagination.html
type: general
---

Pagination

[](http://www.w3.org/)
# Pagination

## W3C First Public Working Draft 08 October 2013

**This version:**
: [http://www.w3.org/TR/2013/WD-pagination-20131008/](http://www.w3.org/TR/2013/WD-pagination-20131008/)

**Latest published version:**
: [http://www.w3.org/TR/pagination/](http://www.w3.org/TR/pagination/)

**Editor:**
: [Dave Cramer](http://epubzero.blogspot.com/), [Hachette](http://www.hbgusa.com/), [dave.cramer@hbgusa.com](mailto:dave.cramer@hbgusa.com)

[Copyright](http://www.w3.org/Consortium/Legal/ipr-notice#Copyright) © 2013 [W3C](http://www.w3.org/)® ([MIT](http://www.csail.mit.edu/), [ERCIM](http://www.ercim.eu/), [Keio](http://www.keio.ac.jp/), [Beihang](http://ev.buaa.edu.cn/)), All Rights Reserved. W3C[liability](http://www.w3.org/Consortium/Legal/ipr-notice#Legal_Disclaimer), [trademark](http://www.w3.org/Consortium/Legal/ipr-notice#W3C_Trademarks) and [document use](http://www.w3.org/Consortium/Legal/copyright-documents) rules apply. 
## Abstract

 This document describes requirements for pagination and layout in English (and possibly other Western languages), based on the tradition of print book design and composition. It is hoped that these principles can inform the pagination of digital content as well, and serve as a reference for the CSS Working Group and other interested parties. This work was inspired by [[JLREQ](#bib-JLREQ)]. 
## Status of This Document

*This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C publications and the latest revision of this technical report can be found in the [W3C technical reports index](http://www.w3.org/TR/) at http://www.w3.org/TR/.*

 If this document had a version number, it would be less than zero. 

 This document was published by the [Digital Publishing Interest Group](http://www.w3.org/dpub/IG/) as a First Public Working Draft. If you wish to make comments regarding this document, please send them to [public-digipub-ig@w3.org](mailto:public-digipub-ig@w3.org) ([subscribe](mailto:public-digipub-ig-request@w3.org?subject=subscribe), [archives](http://lists.w3.org/Archives/Public/public-digipub-ig/)). All comments are welcome.

 Publication as a First Public Working Draft does not imply endorsement by the W3C Membership. This is a draft document and may be updated, replaced or obsoleted by other documents at any time. It is inappropriate to cite this document as other than work in progress. 

 This document was produced by a group operating under the [5 February 2004 W3C Patent Policy](http://www.w3.org/Consortium/Patent-Policy-20040205/). The group does not expect this document to become a W3C Recommendation. W3C maintains a [public list of any patent disclosures]() made in connection with the deliverables of the group; that page also includes instructions for disclosing a patent. An individual who has actual knowledge of a patent which the individual believes contains [Essential Claim(s)](http://www.w3.org/Consortium/Patent-Policy-20040205/#def-essential) must disclose the information in accordance with [section 6 of the W3C Patent Policy](http://www.w3.org/Consortium/Patent-Policy-20040205/#sec-Disclosure). 
## Table of Contents

- [1.  Introduction ](#introduction)
- [2. Conformance](#conformance)
- [3.  Fundamentals ](#fundamentals)

  - [3.1  Tradeoffs ](#tradeoffs)
  - [3.2  Untangling the Vertical and the Horizontal ](#untangling-the-vertical-and-the-horizontal)

- [4.  Paginating Single-Column Text ](#paginating-single-column-text)

  - [4.1  Widows ](#widows)
  - [4.2  Constraints on page depth ](#constraints-on-page-depth)
  - [4.3  Space Breaks and Ornaments ](#space-breaks-and-ornaments)
  - [4.4  Orphans ](#orphans)
  - [4.5  Recto and Verso Hyphens ](#recto-and-verso-hyphens)

- [5. Running headers and footers](#running-headers-and-footers)

  - [5.1 Content](#content)
  - [5.2 Placement](#placement)

- [6.  Heads ](#heads)
- [7.  Images ](#images)

  - [7.1 TK](#tk)

- [8.  Tables ](#tables)
- [9.  Footnotes ](#footnotes)

  - [9.1 Inline footnotes and multiple footnote regions](#inline-footnotes-and-multiple-footnote-regions)
  - [9.2 At the foot of what?](#at-the-foot-of-what)
  - [9.3 Breaking footnotes across pages](#breaking-footnotes-across-pages)
  - [9.4 Numbering](#numbering)

- [10.  Sidebars ](#sidebars)
- [11.  Marginalia ](#marginalia)
- [12.  Equations ](#equations)
- [13.  Columns ](#columns)
- [14.  Special Considerations for Genres ](#special-considerations-for-genres)
- [15.  Digital Issues ](#digital-issues)
- [16.  Large-Scale Issues in Pagination ](#large-scale-issues-in-pagination)

  - [16.1  Book optimization ](#book-optimization)
  - [16.2  Chapter optimization ](#chapter-optimization)

- [A.  The Classical Rules of Hyphenation and Pagination ](#the-classical-rules-of-hyphenation-and-pagination)
- [B. Acknowledgments](#acknowledgments)
- [C.  Trick to get links to specs ](#trick-to-get-links-to-specs)
- [D. References](#references)

  - [D.1 Normative references](#normative-references)
  - [D.2 Informative references](#informative-references)

## 1.  Introduction 

*This section is non-normative.*

 Not all stories worth telling can fit in a tweet, on a computer screen, or on a single piece of paper. Ever since the codex replaced the scroll, humans have divided our stories into pages. Pagination is the art and the craft of turning that scroll of content into discrete pieces, whether destined for book pages or screens. Pagination requires us to think about the document at all levels, from the total number of pages to the tiny spaces between letters. Along with graphic design and typography, it determines the look of the page. 

> 

 Typography is the craft of endowing human language with a durable visual form, and thus with an independent existence. 

 —Robert Bringhurst, *The Elements of Typographic Style*

 Good pagination, like good typography, aims to be invisible. As the reader turns the page, the stream of words and images in her mind should not be interrupted. Two thousand years of experience have taught us how best to do this. The goal of this document is to describe those rules, as clearly as possible, so they can be implemented in the Open Web Platform. We hope for a day where the pagination of digital books will be as beautiful and transparent as the best printed books. 
## 2. Conformance

 As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative. 

 The key words *MUST*, *MUST NOT*, *REQUIRED*, *SHOULD*, *SHOULD NOT*, *RECOMMENDED*, *MAY*, and *OPTIONAL* in this specification are to be interpreted as described in [[RFC2119](#bib-RFC2119)]. 

 TK 
## 3.  Fundamentals 

> 

 Makeup is a highly skilled procedure. If the text is merely divided mechanically into portions of equal length, without regard to where the divisions fall, some of the pages that result are bound to be unacceptable logically or aesthetically: they will incorporate bad breaks. 

 —*Chicago Manual of Style, 14th Edition*, 19.40. 

> 

 What therefore God hath joined together, let not man put asunder. 

 —*The Bible*, Matthew 19:6 

 Every rule of pagination boils down to a single principle: break pages with as little disruption to the reading experience as possible. A widow leaves the last line of a paragraph isolated from the rest of the thought. A recto hyphen means a word is interrupted by a page turn. A heading at the bottom of a page removes the title from the section, and the section from the title. 
### 3.1  Tradeoffs 

 Pagination involves tradeoffs. Fixing a widow may result in a misaligned spread. Fixing that may result in a loose line or paragraph. What is acceptable in one book, or for one publisher, may be unacceptable to another. What is acceptable in one country, or language, may be unacceptable elsewhere. 
### 3.2  Untangling the Vertical and the Horizontal 

 Page breaks are often line breaks. The tiniest change in kerning can make a paragraph longer or shorter, and thus create a widow or an orphan. The work of pagination, as done by typesetters, human or machine, inevitably involves the consideration of the lines of text. And so we will not try too hard to avoid talking about line breaks, when they potentially influence pagination. 
## 4.  Paginating Single-Column Text 

 The simplest situation, which is very common, is when the content is only text, in a single column. Aside from chapter and book optimizations (to be discussed later) and line-breaking, the biggest issue is likely to be widows (see [Fig. 1 Text spread with widow ](#fig-widow1) for an example). 
### 4.1  Widows 

 Are widows permitted? What’s the minimum number of lines of a paragraph allowed before a page break? How is a widow defined? For some publishers, the last line of the paragraph can appear at the top of a page if it spans at least three-quarters of the measure. Fig. 1 Text spread with widow 

 Many typesetting systems (including CSS) have settings to prevent widows, usually by specifying how many lines of a paragraph must be kept together at the top of a page. Unfortunately, these systems usually create another problem when they fix the widow. In [Fig. 2 Widow fixed, but pages don’t align ](#fig-widow2), there’s no longer a widow at the top of the page, but since the system merely moved a line from the left page to the right, it left behind an empty line, and the pages no longer align at the bottom. Fig. 2 Widow fixed, but pages don’t align 

 More needs to be done. Removing one line of text from each page of the spread, shown in [Fig. 3 Widow fixed by “running short.” ](#fig-widow3) solves the problem. Fig. 3 Widow fixed by “running short.” 
### 4.2  Constraints on page depth 

 In traditional typesetting, the first defense against bad breaks is to change the depth of the page. “Running long” or “running short” means including one more (or one less) line of text on each page of the spread, thus sidestepping the previously-identified issue. 

 A typical book design includes instructions on whether it’s acceptable to run short, long, or (rarely) both. Often there are also constraints on how many consecutive spreads (or pages) may be altered in this way. If running both long and short, it’s usually forbidden to go from one to another without an intervening normal spread. 
### 4.3  Space Breaks and Ornaments 

 Many novels, and some narrative non-fiction books, include small breaks in the text. These are usually represented by one to three blank lines, or by a small ornament or dingbat. Problems arise when these breaks fall at the top or bottom of a page. Fig. 4 Space break 

 If, however, the space break falls at the bottom of the page, confusion can result. In [Fig. 5 Incorrect: Space break at bottom of page ](#fig-spacebreak2), it’s hard to tell there’s a space break, as it just looks like the page is a few lines short. Fig. 5 Incorrect: Space break at bottom of page 

 In that case, asterisks or some other ornament is added to the top or bottom of a page, as a visual reminder of the break. To get everything to work out, the spread was run short, and the space break (now with ornament) pushed to the top of the second page. See [Fig. 6 Space break at top of page with asterisks ](#fig-spacebreak3). Fig. 6 Space break at top of page with asterisks Issue 1

The editors are not aware of any implementation of this concept.
###  Facing Pages 

 Are there facing pages? If so, must facing pages align? 
### 4.4  Orphans 

 Are orphans permitted? What’s the minimum number of lines of a paragraph allowed before a page break? 
### 4.5  Recto and Verso Hyphens 

 Are recto hyphens acceptable? Verso hyphens? 
## 5. Running headers and footers

Books often have material printed at the top and/or bottom of each page, outside the normal content area. These headers or footers may serve as guideposts for reader, fodder for designers, low-tech DRM, or merely a way to know what book your fellow train passenger is reading. There’s more to running headers than is dreamt of in the open web platform…
### 5.1 Content

Running heads and footers may contain:

1.  Content from the document: book title, chapter or part titles, author name(s)… 
2.  Content intended only for running heads: shortened versions of chapter titles…
3.  Page or section numbers 
4.  Chapter numbers 
5.  ornaments or other decorative type 
6.  combinations of the above 

In some cases the content of running heads may have an internal structure—a chapter title might have an italic word—or may require different text styles or fonts.Fig. 7 Running head with text ornament 

In this example, the running header contains the author name, the page number, and an ornament. This seemingly simple case was quite complex, using [[css3-gcpm](#bib-css3-gcpm)]-like features implemented by PrinceXML.

```
@page body:left {
  @top-center { 
    content: flow(verso);
    }
  }

p.verso-cus {
  flow: static(verso);
  content: prince-glyph-index(80);
  font-family: 'Type Embellishments One';
  font-size: 10pt;
  text-align: center;
}

p.verso-cus:before {
  content: counter(page);
  display: inline;
  padding-right: 15pt;
  font-family: 'Garamond 3 LT Std';
  font-style: italic;
  font-size: 10pt;
}

p.verso-cus:after {
  content: string(flow-header-left-rw);
  display: inline;
  padding-left: 15pt;
  font-family: 'Garamond 3 LT Std';
  font-style: italic;
  font-size: 10pt;
}

```

### 5.2 Placement

Running heads are generally omitted from the first pages of chapters.Note

Running headers are addressed by [[css3-gcpm](#bib-css3-gcpm)].

[epub3] has minimal support for headers and footers using `oeb-page-head` and `oeb-page-foot`.

[[css3-gcpm](#bib-css3-gcpm)] has two mechanisms for placing content in running heads:

1. named strings TK 
2. running elements TK 

## 6.  Heads 

 how many paras after head at bottom of page 

 variable spacing above/below head 

Bridge heads, side heads, run-in heads
## 7.  Images 

### 7.1 TK
Fig. 8 Figure with caption and runaround 

Some things to note about this image

1.  the caption and image are treated as a unit 
2.  Text runs around the image+caption 
3.  image runs right up to the gutter of the page (i.e. extends beyond usual content area) 
4.  caption has internal structure (run-in head, etc.) 

 Images that cross spread 

 image before callout? 

 placing multiple images on page… inside/outside, top/bottom, stagger 

 broadside 

 placement of caption/title 
## 8.  Tables 

 broadside 

 placement of caption/title 

 spread 

 multi-page 
## 9.  Footnotes 

In print publishing, a footnote consists of two parts: a reference (often rendered as an asterisk or superscripted number) and the footnote body.

 Footnotes themselves can be quite complicated. Footnotes can contain multiple paragraphs, block quotes, poems, lists, and tables. Footnotes can contain other footnotes (an edge case, admittedly, but David Foster Wallace was notorious for this). Footnotes can extend across multiple pages. In short, a footnote is a container that can hold almost anything. 

 In order to describe footnotes in HTML, one must separate the footnote reference (which is an inline element) from the footnote itself, as HTML frowns on placing complex block structures inside paragraphs. This is quite different from something like DocBook, where the content model allows a footnote element inside a paragraph, and that footnote can itself contain multiple paragraphs, etc. Example 1

```
<p>It was the best of times<span class="ref-footnote-rw">*</span>, it was the blurst of times.</p>

<div class="block-rw footnotes-rw">
<p><span class="num-footnote-rw">*</span>Oh yes, but the telephone is so impersonal.</p>
<p>I prefer the hands-on touch you only get with hired goons.</p>
</div>
```

 There may also be more than one reference to the same footnote. 

 Footnote handling as described in [[css3-gcpm](#bib-css3-gcpm)] assumes the footnote is coded inline at the point of reference. This situation is under discussion on the www-style list. 
### 9.1 Inline footnotes and multiple footnote regions

Some types of footnotes may be displayed inline, as in the top [Fig. 9 Inline footnotes ](#fig-footnote-inline). Other books (see [Fig. 10 Multiple footnote regions ](#fig-footnote-regions)) may have two separate streams of footnotes, requiring two footnote regions.Fig. 9 Inline footnotes Fig. 10 Multiple footnote regions Fig. 11 Multiple footnote regions #2 
### 9.2 At the foot of what?

Footnotes usually fall at the bottom of the page, but may need to be at placed at the end of a column, table, sidebar, or other document structure. 
### 9.3 Breaking footnotes across pages

 Some footnotes can extend across more than one page. Limits on the size of the footnote area(s) may be required, so that a page containing only footnotes is avoided. 
### 9.4 Numbering

In addition to the usual numbering schemes, footnotes may be identified by a sequence of symbols: *, †, ‡, and §. This sequence usually restarts every page. If there are more than four footnotes per page, the symbols are doubled, tripled, etc.Note

Footnotes are addressed by [[css3-gcpm](#bib-css3-gcpm)].

TK
## 10.  Sidebars 
Fig. 12 Sidebar 

Some things to notice:

1.  The image floats to the top of the column inside the sidebar 
2.  The columns themselves base-align 
3.  The sidebar title and “supertitle” are on the same line. 

## 11.  Marginalia 

 alignment with reference 
## 12.  Equations 

## 13.  Columns 

## 14.  Special Considerations for Genres 

##  Education 

-  College textbooks 
-  Elhi 
-  Language 
-  Study guides 

##  Trade 

-  Fiction 
-  Narrative nonfiction 
-  Children’s 
-  YA 
-  Religious 

  -  Bibles 

-  Travel 
-  How-to 
-  Manga/Comics/Graphic Novels 

###  STEM 

###  Reference 

###  Poetry/Drama 

###  Journals 

###  Magazines 

## 15.  Digital Issues 

## 16.  Large-Scale Issues in Pagination 

### 16.1  Book optimization 

 In trade publishing, we often know how many pages will be in a book before it is written. The nature of printing and binding also mandate that the number of pages in a book be some multiple of eight, sixteen, or thirty-two pages. 
### 16.2  Chapter optimization 

 A chapter that ends with only a few lines of text looks like a mistake, and wastes paper (or electrons!) Generally a page should contain at least five lines of text. 
## A.  The Classical Rules of Hyphenation and Pagination 

1.  At hyphenated line-ends, leave at least two characters behind, and take at least three forward. 
2.  Avoid leaving the stub-end of a hyphenated word, or any word shorter than four letters, as the last line of a paragraph. 
3.  Avoid more than three consecutive hyphenated lines. 
4.  Hyphenate proper names only as a last resort unless they occur with the frequency of common nouns. 
5.  Hyphenate according to the conventions of the language. 
6.  Link short numerical and mathematical expressions with hard spaces. 
7.  Avoid beginning more than two consecutive lines with the same word. 
8.  Never begin a page with the last line of a multi-line paragraph. 
9.  Balance facing pages by moving single lines. 
10.  Avoid hyphenated breaks where the text is interrupted. 
11.  Abandon any and all rules of hyphenation and pagination that fail to serve the needs of the text. 

## B. Acknowledgments

Bert Bos, James Clark, 
## C.  Trick to get links to specs 

 [[css3-break](#bib-css3-break)][[css3-gcpm](#bib-css3-gcpm)][[css3-grid](#bib-css3-grid)][[css3-page](#bib-css3-page)] [[css3-regions](#bib-css3-regions)][[css3-layout](#bib-css3-layout)] 
## D. References

### D.1 Normative references

**[RFC2119]**
: S. Bradner. [Key words for use in RFCs to Indicate Requirement Levels.](http://www.ietf.org/rfc/rfc2119.txt) March 1997. Internet RFC 2119. URL: [http://www.ietf.org/rfc/rfc2119.txt](http://www.ietf.org/rfc/rfc2119.txt)
### D.2 Informative references

**[JLREQ]**
: Yasuhiro Anan; Hiroyuki Chiba; Junzaburo Edamoto; Richard Ishida; Tatsuo KOBAYASHI; Toshi Kobayashi; Kenzou Onozawa; Felix Sasaki; Seiichi Kato; Hajime Shiozawa et al. [Requirements for Japanese Text Layout](http://www.w3.org/TR/jlreq/). 3 April 2012. W3C Note. URL: [http://www.w3.org/TR/jlreq/](http://www.w3.org/TR/jlreq/)

**[css3-break]**
: Rossen Atanassov; Elika Etemad. [CSS Fragmentation Module Level 3](http://www.w3.org/TR/css3-break/). 23 August 2012. W3C Working Draft. URL: [http://www.w3.org/TR/css3-break/](http://www.w3.org/TR/css3-break/)

**[css3-gcpm]**
: Håkon Wium Lie. [CSS Generated Content for Paged Media Module](http://www.w3.org/TR/css3-gcpm/). 29 November 2011. W3C Working Draft. URL: [http://www.w3.org/TR/css3-gcpm/](http://www.w3.org/TR/css3-gcpm/)

**[css3-grid]**
: Alex Mogilevsky; Markus Mielke. [CSS Grid Positioning Module Level 3](http://www.w3.org/TR/css3-grid). 5 September 2007. W3C Working Draft. URL: [http://www.w3.org/TR/css3-grid](http://www.w3.org/TR/css3-grid)

**[css3-layout]**
: Bert Bos; César Acebal. [CSS Template Layout Module](http://www.w3.org/TR/css3-layout/). 29 November 2011. W3C Working Draft. URL: [http://www.w3.org/TR/css3-layout/](http://www.w3.org/TR/css3-layout/)

**[css3-page]**
: Melinda Grant; Elika Etemad; Håkon Wium Lie; Simon Sapin. [CSS Paged Media Module Level 3](http://www.w3.org/TR/css3-page/). 14 March 2013. W3C Working Draft. URL: [http://www.w3.org/TR/css3-page/](http://www.w3.org/TR/css3-page/)

**[css3-regions]**
: Vincent Hardy; Rossen Atanassov; Alan Stearns. [CSS Regions Module Level 1](http://www.w3.org/TR/css3-regions/). 28 May 2013. W3C Working Draft. URL: [http://www.w3.org/TR/css3-regions/](http://www.w3.org/TR/css3-regions/)