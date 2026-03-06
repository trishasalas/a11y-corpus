---
source: publ-a11y
path: a11y-meta-display-guide/2.0/guidelines/guidelines-draft-note-20250220.html
type: general
---

Accessibility Metadata Display Guide for Digital Publications 2.0
# Accessibility Metadata Display Guide for Digital Publications 2.0

[Draft Community Group Report](https://www.w3.org/standards/types#reports)20 February 2025

**This version:**
: [https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/guidelines/guidelines-draft-note-20250220.html](https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/guidelines/guidelines-draft-note-20250220.html)

**Latest published version:**
: [https://www.w3.org/publishing/a11y/UX-Guide-metadata/principles/](https://www.w3.org/publishing/a11y/UX-Guide-metadata/principles/)

**Latest editor's draft:**
: [https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/draft/guidelines/](https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/draft/guidelines/)

**Editors:**
: Charles LaPierre ([Benetech](http://www.benetech.org)) 
: Gregorio Pellegrino ([Fondazione LIA](https://fondazionelia.org)) 
: Gautier Chomel ([EDRLab ](https://www.edrlab.org)) 
: George Kerscher ([DAISY Consortium](https://daisy.org/)) 

**Feedback:**
: [GitHub w3c/publ-a11y](https://github.com/w3c/publ-a11y/) ([pull requests](https://github.com/w3c/publ-a11y/pulls/), [new issue](https://github.com/w3c/publ-a11y/issues/new/choose), [open issues](https://github.com/w3c/publ-a11y/issues/)) 

[Copyright](https://www.w3.org/policies/#copyright) © 2025 the Contributors to the Accessibility Metadata Display Guide for Digital Publications 2.0 Specification, published by the [Publishing Community Group](https://www.w3.org/groups/cg/publishingcg) under the [W3C Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/agreements/cla/). A human-readable [summary](https://www.w3.org/community/about/agreements/cla-deed/) is available. 
## Abstract

The accessibility of a publication is useful to know regardless of a person's abilities, as features such as the ability to make visual adjustments make for a better reading experience for everybody. These guidelines document a shared framework for presenting publication accessibility metadata declarations in a user-friendly manner — to offer the information to end users in a way that is easy to understand regardless of their technical knowledge and is consistent across different publications and different digital catalogs. 
## Status of This Document

 This specification was published by the [Publishing Community Group](https://www.w3.org/groups/cg/publishingcg). It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the [W3C Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/agreements/cla/) there is a limited opt-out and other conditions apply. Learn more about [W3C Community and Business Groups](https://www.w3.org/community/). 

[GitHub Issues](https://github.com/w3c/publ-a11y/issues/) are preferred for discussion of this specification. 
## 1. Introduction
[](#intro)
### 1.1 Overview
[](#overview)

Reading a digital publication is a very personal experience. For most people this is routine, and little consideration is given to how the title was obtained before it is read. Users may go to a bookstore or library, search for the title to purchase online, or have the title selected for them by an instructor for a class.

Now consider that the person is blind and relies on assistive technology. The user needs that technology to assist them in the purchase process as well as to read the e-book. The person may wonder: will the screen reader work with this title; are there image descriptions that will be spoken to describe these images; are there page numbers which are accessible; is the reading order correct so a caution will be announced before reading the paragraph which could be dangerous? All of these accessibility concerns are potential issues consumers have when trying to purchase and ultimately read a digital publication in any format.

The good news is more and more publishers are creating digital publications that are Born Accessible (i.e., accessible from the outset, not fixed later) and getting the accessibility validation or audit done by independent organizations.

These guidelines help those who wish to render accessibility metadata directly to users understand how to represent the accessibility claims inherent in machine-readable accessibility metadata in a user-friendly User Interface / User Experience (UI/UX). This document targets implementers such as bookstores, libraries, retailers, distributors etc. Content creators will benefit from reading these guidelines and are encouraged to follow [EPUB Accessibility 1.1 Conformance and Discoverability Requirements section and its techniques.](https://www.w3.org/TR/epub-a11y-11/)Note

This document presents high-level guidelines without going into technical issues related to the different metadata standards in the publishing industry. 

Therefore, [techniques are available](#techniques) that illustrate to developers how to retrieve data to show the information outlined in this document.

Metadata found either inside a digital publication or in a corresponding external record may have important accessibility claims that help end users find and determine if the publication can meet their specific accessibility needs.

This accessibility metadata uses controlled vocabularies to allow it to be extracted and displayed uniformly across different publications and localized to different user interface languages. The one exception is the accessibility summary, which allows accessibility statements that are unique to a publication and that adds information not covered by other metadata entries.

One important aspect is that the role of the Accessibility Summary metadata has changed in the latest version of the EPUB Accessibility specification, so a more in-depth analysis in the [Accessibility summary](#accessibility-summary) section is recommended.

This document offers guidance on how to aggregate and display claims inherent in metadata to end users; these are not strict guidelines, but suggestions for providing a consistent experience for users through different portals. Different implementers may choose to implement these guidelines in a slightly different way. Some examples can be seen in the [Implementations](#implementations) section of the document.
### 1.2 Metadata processing
[](#processing-guide)

The following diagram depicts how these guidelines relate to the format-specific techniques in the process of receiving and displaying accessibility metadata.Note

Work on integrating PDF and MARC is ongoing. The diagram and text of this section will be updated in future versions as the related documents are finalized.

The diagram categorizes two ways that metadata accompanies a publication. In the first are digital publication formats that directly embed accessibility metadata (EPUB and PDF). In the second are external metadata record formats (ONIX and MARC) that accompany a digital publication as it moves through the supply chain.

In some cases, a digital publication may include both internal and external metadata (e.g., an EPUB could have accessibility metadata in it package document and also be provided to a vendor with an ONIX record). In these cases, vendors and reading system developers determine for themselves which set of metadata they will use to display to users.Note

This guide assumes the metadata is already in one of the formats described in the diagram, but depending on how the metadata is submitted it may need to be transformed. For example, if a vendor prefers to handle only ONIX metadata for display Then they would need to preprocess the metadata embedded in an EPUB or PDF to create the ONIX.

The process of transforming metadata is not it scope for this document nor is how to reconcile metadata when it is provided in multiple forms. The guide assumes any processing has already occurred. For information on mapping between formats, refer to the [Accessibility Properties Crosswalk](https://w3c.github.io/publ-a11y/drafts/a11y-crosswalk-MARC/).

The next level of the diagram depicts the encoding standards expected for each format. This guide assumes that the metadata conforms to a recognized standard, otherwise it would be difficult to anticipate and process the incoming information for users:

- For EPUB, the EPUB Accessibility standard [[epub-a11y-11](#bib-epub-a11y-11)] defines required and recommended metadata for accessible publications. Guidance on applying this metadata is found in the EPUB Accessibility techniques [[epub-a11y-tech-11](#bib-epub-a11y-tech-11)].
- For ONIX, the accessibility characteristics of the corresponding digital publication are expressed using [code lists](https://ns.editeur.org/onix/en) [[onix](#bib-onix)], and guidance on applying these values is defined in the application note [Providing accessibility metadata in ONIX (advanced)](https://www.editeur.org/files/ONIX%203/APPNOTE%20Accessibility%20metadata%20in%20ONIX%20(advanced).pdf). 
- For PDF, the PDF/UA standard [[iso14289-1](#bib-iso14289-1)][[iso14289-2](#bib-iso14289-2)] and [Well-Tagged PDF guide](https://pdfa.org/wtpdf/) define how to describe accessibility metadata.

Knowing how the metadata is encoded and how it is expressed, the next stage of processing is to use the algorithms defined in the respective techniques documents to discover and translate the information into human-readable statements. These documents are intended primarily for developers, to help them with the specific processing of the metadata markup grammars.

Finally, this document is shown at the last stage of processing, as it defines the purpose of each piece of metadata in more detail and prioritizes the display for readers.
### 1.3 Display techniques
[](#techniques)

To assist developers in implementing these guidelines, in-depth notes are available to explain how to extract information from publishing industry metadata standards.

At the time of publishing this document the available techniques for metadata standards are:

- 

[Display Techniques for EPUB Accessibility Metadata 2.0](../techniques/epub-metadata/index.html)
- 

[Display Techniques for ONIX Accessibility Metadata 2.0](../techniques/onix-metadata/index.html)
Note

Publishers update their ONIX records as needed. We expect "unknown" accessibility metadata may be initially provided but may change as more information becomes available. For this reason, implementors should be prepared to update the accessibility metadata as new ONIX feeds are made available.
### 1.4 Terminology
[](#terminology)

There are several terms used in these guidelines that should be defined for clarity:

**digital publication**
: The term digital publication is used in this document to refer to publications produced in any number of digital formats. Digital publications are not limited to books, but encompass any written, visual, or audio work distributed and read in digital form.

Some examples of digital publications include ebooks, audiobooks, manga, comic books, journals, digital textbooks, picture books, and children's picture books with accompanying audio. The formats they come in include EPUB, PDF, and Digital Talking Books (DTB).

**dynamic braille**
: The term dynamic braille is used to denote content that is generated as braille on the fly, as opposed to preformatted digital braille formats. This dynamic rendering of content is sometimes referred to as electronic braille or refreshable braille.

Dynamic braille is typically rendered on a separate device from the reading system, one with pop-up pins to present the braille on a tactile screen. These devices, commonly referred to as refreshable braille displays, can be attached to a personal computer, or they may be a self-contained multipurpose note taker with a refreshable braille display.

**read aloud speech**
: The term read aloud speech is used to denote content that is generated into synthetic speech on the fly, as opposed to prerecorded narration. Read aloud functionality is often a feature of reading systems, but can be provided by a separate assistive technology.

**reading system**
: All digital publications require a reading system to present the publication to the end user. Reading Systems may be Apps that run on a smart phone or tablet. There are Reading Systems which are applications that run on personal computers. There are also Reading Systems that are integrated in to dedicated devices devoted to a single purpose, for presenting a publication. There are even skills that run on smart speakers that can be considered Reading Systems.
## 2. Metadata display
[](#meta-display)
### 2.1 Accessibility section
[](#a11y-section)
#### 2.1.1 Display heading
[](#a11y-display-hd)

When presenting accessibility metadata provided by the publisher, it is suggested that the section is introduced using terms such as "claims" or "declarations" (e.g., "Accessibility Claims").

The heading should clearly convey to the end user that the information comes directly from the publisher and represents the accessibility information that the publisher intends to communicate.
#### 2.1.2 Recommended display fields
[](#rec-fields)

There are several pieces of information that are central to describing the accessibility of a digital publication:

- People who need to adjust the visual presentation want to know if they can enlarge the text, which is essential for low vision users. People with dyslexia must be able to select the font and adjust the foreground, background, and line spacing and length. People with low vision or dyslexia represent the largest percentage of the print-disabled population.
- People who use a screen reader need to know if all the content in the title will be accessible to them. The text of the publication must be available for conversion to speech or braille. In addition, when images have text descriptions (alt text), indicating it in metadata will let users know that they will be not missing out on essential information. Blind users will greatly benefit from this information as will individuals who use the read aloud feature in reading systems.
- People who are selecting materials for public institutions such as libraries or schools need to know if the content conforms to accepted standards.

This is why these guidelines recommend that the following [accessibility fields](#a11y-display-fields) should be displayed:

- [Ways of reading](#ways-of-reading) — specifically the [visual adjustments](#visual-adjustments) and [support for nonvisual reading](#supports-nonvisual-reading) statements
- [Conformance](#conformance-group)

The other metadata fields provide additional details about specific features or shortcomings in a publication. They give people the information they need to make an informed choice when selecting a particular digital publication.
#### 2.1.3 Display field order
[](#field-order)

Implementers can choose the order in which they prefer to display the [accessibility metadata fields](#a11y-display-fields).

Moreover, although the metadata fields in this document are named, it is not required that implementers use these names as the field headings. Implementers can use alternative field names if they would make more sense in their display context.
#### 2.1.4 Additional accessibility metadata
[](#additional-a11y-meta)

Although this document showcases examples of important metadata that is expected to be present in a wide range of publications, available metadata schemas can support statements about many other features.

The [techniques documents](#techniques) describe how to output additional information not listed in this document. In addition, implementers may choose to display metadata that is not covered by this document or the techniques.
#### 2.1.5 Missing metadata
[](#missing-metadata)

When no accessibility metadata is provided by the publisher, it is best to avoid making a negative statement that could be attributed to them (e.g., stating it is not known if a feature is available could be misconstrued as the publisher saying they are unsure). The neutral statement "No information is available" is displayed for this case.

In some cases, the distributer may not be allowed to show statements the publisher did not make. Hiding such sections is acceptable in these cases.
### 2.2 Alternative statements
[](#alt-statements)

Although the display statements listed in this document and in the [techniques documents](#techniques) are recommended for use, and have been translated to support localization, implementors may prefer to use different wording in some situations.

This document does not restrict implementers from using alternative phrasing, however any deviations should be done with caution. The phrases defined in this document resulted from much discussion among accessibility professionals as well as from user feedback.

If the cause of alternative wording is due to translation issues, implementers are encouraged to [techniques documents](https://github.com/w3c/publ-a11y/issues/) for correction.
### 2.3 Non-accessibility metadata
[](#non-a11y-meta)

Not all metadata used in determining the accessibility of a publication is strictly categorized as accessibility metadata. The product details, for example, provide important information about the usability of an ebook in relation to specific user needs.

In particular, the following information should always be displayed:

- File format (EPUB 2 or 3, PDF, MP3, Audiobook, etc.) — The file format gives a strong indication of accessibility: a PDF does not allow for typography modification, EPUB 2 is deprecated, an EPUB 3 support page navigation and better structural semantics; an MP3 format audiobook will be less structured than an Audiobook, etc.
- Protection measure or lack thereof — The protection measure may block assistive technologies such as screen readers. In addition, many specific eReading devices such as DAISY readers or Braille note takers are not equipped to read encrypted files.
- Name of the publishing house — The name of the publishing house can highlight the efforts it has made in terms of accessibility.
- Main language of the content — The main language of the content enables readers to be confident that they will be able to read with their Assistive Technology that uses synthesized voice or the corresponding braille translation table for the language.

This metadata does not have to be included as part of the accessibility section; it only needs to be made available to users in the metadata display for a publication.
## 3. Accessibility display fields
[](#a11y-display-fields)
### 3.1 Ways of reading
[](#ways-of-reading)Note

This display field should be rendered even if there is no metadata. 

The ways of reading display field is a banner heading that groups together the following information about how the content facilitates access:

- [visual adjustments](#visual-adjustments) — whether users can control the text and page layout (e.g., to increase font sizes, line spacing, and foreground and background colors).
- [nonvisual reading](#supports-nonvisual-reading) — whether all of the content of the publication is available as text, for playback using a reading system's read aloud functionality or via rendering as dynamic braille on a refreshable braille display.
- [prerecorded audio](#prerecorded-audio) — whether the publication includes prerecorded narration (audiobooks or text and audio synchronized publications) or embedded audio (standalone audio clips or audio tracks in a video).

This section is divided into subsections to explain each of the display outputs for each characteristic, but this separation is only for ease of reading. The subsections do not represent new display fields or have titles associated with them. All of the information is expected to be displayed under the "Ways of reading" title, as depicted in the [ways of reading examples](#wr-examples).
#### 3.1.1 Visual adjustments
[](#visual-adjustments)

Indicates if users can modify the appearance of the text and the page layout according to the possibilities offered by the reading system.

These display strings answer whether visual adjustments are possible, not possible, or unknown.

Readers with visual impairments or cognitive disabilities need the ability to change the color of text and its background (contrast), the font family and font size used, as well as spacing between letters, words, sentences, or paragraphs.

Knowing that a publication can reflow to fit the reading system's display area is not sufficient to know that modifications to the font, spacing, and colors are possible or that the changes will not cause other readability issues (e.g., text being clipped by its container).
##### 3.1.1.1 Display statements
[](#va-statements)

The descriptive and compact statements for visual adjustment are as follows.

**If the display is modifiable:**
: Appearance can be modified

 Appearance of the text and page layout can be modified according to the capabilities of the reading system (font family and font size, spaces between paragraphs, sentences, words, and letters, as well as color of background and text)

**If the display is not modifiable:**
: Appearance cannot be modified

Text and page layout cannot be modified as the reading experience is close to a print version, but reading systems can still provide zooming options

**If no metadata is provided:**
: No information about appearance modifiability is available

 No information about appearance modifiability is available
##### 3.1.1.2 Display techniques for Visual adjustments support
[](#va-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Visual Adjustments](../techniques/epub-metadata/index.html#visual-adjustments)
- [ONIX: Visual Adjustments](../techniques/onix-metadata/index.html#visual-adjustments)

#### 3.1.2 Support for nonvisual reading
[](#supports-nonvisual-reading)

Indicates whether all content required for comprehension can be consumed in text and therefore is available to reading systems with [read aloud speech](#dfn-read-aloud-speech) or [dynamic braille](#dfn-dynamic-braille) capabilities.

These display strings answers whether nonvisual reading is possible, not possible, or unknown.

Digital publications with essential content included in non-textual form (such as images, photographs, graphs, tables or equations presented as images, videos, etc.) must include textual alternatives to ensure that users reading with other senses than sight (mainly auditory and tactile) have access to the same information as visual readers. These textual alternatives can include alt text on images, extended descriptions, transcripts, captions, etc. depending on the nature of the nonvisual content.
##### 3.1.2.1 Display statements
[](#nv-statements)

The descriptive and compact statements for nonvisual reading are as follows.

**If all content is readable in text form:**
: Readable in read aloud or dynamic braille

All content can be read as read aloud speech or dynamic braille

**If not all content is readable in text form:**
: Not fully readable in read aloud or dynamic braille

Not all of the content will be readable as read aloud speech or dynamic braille

**If the content cannot be read in text form:**
: Not readable in read aloud or dynamic braille

The content is not readable as read aloud speech or dynamic braille

**If no metadata is provided:**
: No information about nonvisual reading is available

No information about nonvisual reading is available

**If text alternatives are provided:**
: Has alternative text

Has alternative text descriptions for images
##### 3.1.2.2 Display techniques for support for nonvisual reading support
[](#nv-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Support for nonvisual reading](../techniques/epub-metadata/index.html#supports-nonvisual-reading)
- [ONIX: Support for nonvisual reading](../techniques/onix-metadata/index.html#supports-nonvisual-reading)

#### 3.1.3 Prerecorded audio
[](#prerecorded-audio)Note

The prerecorded audio display strings can be hidden if metadata is missing. Alternatively it can be stated that  No information about prerecorded audio is available. 

Indicates the presence of prerecorded audio and specifies if this audio is standalone (an audiobook), is an alternative to the text (synchronized text with audio playback), or is complementary audio (portions of audio, (e.g., reading of a poem).

Audiobooks created for mainstream use provide important access for many users with disabilities even though they are not accessible to all. As they grow in popularity, audiobooks may provide more accessibility options in the future.

Some publications provide prerecorded audio with text synchronization. Users with hearing impairments still can access the full content of these books.
##### 3.1.3.1 Display statements
[](#prerecorded-audio-statements)

The descriptive and compact statements for prerecorded audio are as follows.

**If the publication is a prerecorded audiobook:**
: Prerecorded audio only

 Audiobook with no text alternative

**If there is prerecorded audio synchronized with text:**
: Prerecorded audio synchronized with text

All the content is available as prerecorded audio synchronized with text

**If there are prerecorded audio clips:**
: Prerecorded audio clips

Prerecorded audio clips are embedded in the content

**If no metadata is provided:**
:  No information about prerecorded audio is available

 No information about prerecorded audio is available
##### 3.1.3.2 Display techniques for prerecorded audio support 
[](#prerecorded-audio-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Prerecorded audio](../techniques/epub-metadata/index.html#prerecorded-audio)
- [ONIX: Prerecorded audio](../techniques/onix-metadata/index.html#prerecorded-audio)

#### 3.1.4 Examples
[](#wr-examples)[Example 1](#example-publication-with-text-and-images): Publication with text and images

The following example shows the descriptive and compact statements that would display for a typical text-based publication with images that have text alternatives.

**Compact display**
: Ways of reading

Appearance can be modified

Readable in read aloud or dynamic braille

Has alternative text

**Descriptive display**
: Ways of reading

Appearance of the text and page layout can be modified according to the capabilities of the reading system (font family and font size, spaces between paragraphs, sentences, words, and letters, as well as color of background and text)

All content can be read as read aloud speech or dynamic braille

Has alternative text descriptions for images[Example 2](#example-publication-with-synchronized-text-and-audio): Publication with synchronized text and audio

The following example shows the descriptive and compact statements that would display for a publication with a modifiable display, that is compatible with nonvisual reading, and that has synchronized prerecorded audio with the text.

**Compact display**
: Ways of reading

Appearance can be modified

Readable in read aloud or dynamic braille

Prerecorded audio synchronized with text

Has alternative text

**Descriptive display**
: Ways of reading

Appearance of the text and page layout can be modified according to the capabilities of the reading system (font family and font size, spaces between paragraphs, sentences, words, and letters, as well as color of background and text)

All content can be read as read aloud speech or dynamic braille

All the content is available as prerecorded audio synchronized with text

Has alternative text descriptions for images
### 3.2 Conformance
[](#conformance-group)Note

This display field should be rendered even if there is no metadata. 

Identifies whether the digital publication claims to meet internationally recognized conformance standards for accessibility.

Conformance metadata often uses terminology that most people will not understand, and therefore [simple statements](#conf-statements) should be provided when EPUB accessibility and WCAG levels are identified.

If the publication does not include a conformance claim, the statement should indicate that no information is available.

In most cases, people will want to know more about the conformance and certification of the publication. The certifying organization should be identified along with their credentials and placed immediately after the conformance statement.
#### 3.2.1 Display statements
[](#conf-statements)Note

Some conformance statements incorporate publication metadata. To indicate where this text will be inserted, the statements include placeholder variables. These placeholders are identified by being enclosed in angle brackets (e.g., <placeholder>).Note

Not all conformance statements have compact and descriptive forms. In these cases, the same string is used for both.
##### 3.2.1.1 General conformance
[](#conformance-general)

**If the publication meets minimal accessibility requirements:**
: This publication meets minimum accessibility standards

The publication contains a conformance statement that it meets the EPUB Accessibility and WCAG 2 Level A standard

**If the publication meets widely accepted accessibility requirements:**
: This publication meets accepted accessibility standards

The publication contains a conformance statement that it meets the EPUB Accessibility and WCAG 2 Level AA standard

**If the publication exceeds accepted accessibility requirements:**
: This publication exceeds accepted accessibility standards

The publication contains a conformance statement that it meets the EPUB Accessibility and WCAG 2 Level AAA standard

**If no metadata is provided:**
: No information is available

No information is available

**If a certifier name is provided:**
: The publication was certified by<certifier name>

**If the certifier has a credential:**
: The certifier's credential is <certifier credential>Note

If the certifier metadata value is a text-based badge or a credential, then only the text is displayed. If the badge or credential is expressed as a URL, then the URL can be made a link for users to access. The display of image logos or badges is typically arranged between the certifier and the distributor. The distributor would be responsible for identifying the certifier's text credential and replacing it with the image.
##### 3.2.1.2 Detailed conformance
[](#detailed-conformance-information)

The following detailed information may be too technical for the average reader, which is why it is separated from the general conformance information. Implementors may opt to include it without distinction from the general information, but it may be more helpful to users if it is clearly separated, such as by including it in an expandable display box (see the [conformance examples](#conf-examples)) or adding a heading before it. Implementors may also choose not to display this information if it is too technical for their target audience.

**If a detailed conformance claim is made:**
: This publication claims to meet EPUB Accessibility <1.X> WCAG <2.X> Level <A or AA or AAA>

This publication claims to meet EPUB Accessibility <1.X> Web Content Accessibility Guidelines (WCAG) <2.X> Level <A or AA or AAA>Note

The placeholders in these strings allow the display of each version of the respective standard. For example, the descriptive statements for WCAG 2 would be:

-  Web Content Accessibility Guidelines (WCAG) 2.0
-  Web Content Accessibility Guidelines (WCAG) 2.1
-  Web Content Accessibility Guidelines (WCAG) 2.2

**If the certification date is provided:**
: The publication was certified on <certification date>

**If the certifier provides an accessibility report:**
: For more information refer to the certifier's report
#### 3.2.2 Examples
[](#conf-examples)[Example 3](#example-conformance-statement-that-claims-to-meet-accepted-accessibility-standards-followed-by-detailed-conformance-information): Conformance statement that claims to meet accepted accessibility standards followed by detailed conformance information

In this example, the detailed conformance information is minimized by default in the compact display and expanded for the descriptive.

**Compact display**
: Conformance

This publication meets accepted accessibility standards

The publication was certified by  Foo's Accessibility Testing 

The certifier's credential is  "Enterprise Accessibility Rating" Detailed conformance information

This publication claims to meet EPUB Accessibility 1.1 WCAG 2.1 Level AA

The publication was certified on  2021-09-07

For more information refer to the [certifier's report](http://www.example.com/a11y/report/9780000000001)

**Descriptive display**
: Conformance

The publication contains a conformance statement that it meets the EPUB Accessibility and WCAG 2 Level AA standard.

The publication was certified by  Foo's Accessibility Testing 

The certifier's credential is  "Enterprise Accessibility Rating" Detailed conformance information

This publication claims to meet EPUB Accessibility 1.1 Web Accessibility Content Guidelines (WCAG) 2.1 Level AA

The publication was certified on  2021-09-07

For more information refer to the [certifier's report](http://www.example.com/a11y/report/9780000000001)[Example 4](#example-missing-a-conformance-statement): Missing a conformance statement

Conformance

No information is availableNote

There is no difference between the compact and descriptive outputs in this case.
#### 3.2.3 Display techniques for conformance support
[](#conf-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Conformance](../techniques/epub-metadata/index.html#conformance-group)
- [ONIX: Conformance](../techniques/onix-metadata/index.html#conformance-group)

### 3.3 Navigation
[](#navigation)Note

This display field can be hidden if metadata is missing. Alternatively it can be stated that No information is available. 

Identifies the navigation features included in the publication.

 Navigating a digital publication through a table of contents, an index, by headings, or by go to page shortcuts is important to allow the user to easily access each part of the digital publication. These features are both essential for accessibility and important for all users reading publications. Therefore, clearly communicating to the user what navigation features are available in the publication is important to enable proper title selection.

Note that the Web Content Accessibility Guidelines (WCAG) 2.1 standard requires that more than one way is available to locate a Web page within a set of Web pages ([Success Criterion 2.4.5 Multiple Ways](https://www.w3.org/TR/WCAG21/#multiple-ways)).Note

While not required if available, it may be helpful to identify the bibliographic information about the page break source identified in metadata of the digital publication. Having sufficient information to identify the print source would assure students and educators that the digital version they are using is correctly associated with the print version used in the classroom. The goal is to have the go to page function take the digital user to the same page as the print version user. 
#### 3.3.1 Display statements
[](#nav-statements)

The descriptive and compact statements for navigation are as follows.

**If a table of contents is provided:**
: Table of contents

Table of contents to all chapters of the text via links

**If index(es) are provided:**
: Index

Index with links to referenced entries

**If structural navigation is provided:**
: Headings

Elements such as headings, tables, etc for structured navigation

**If page navigation is provided:**
: Go to page

Page list to go to pages from the print source version

**If no metadata is provided:**
: No information is available

No information is available
#### 3.3.2 Examples
[](#nav-examples)[Example 5](#example-publication-with-some-navigation-features): Publication with some navigation features

The following example shows the descriptive and compact statements that would display for a publication with a table of contents and page navigation.

**Compact display**
: Navigation

- Table of contents
- Go to page

**Descriptive display**
: Navigation

- Table of contents to all chapters of the text via links
- Page list to go to pages from the print source version

#### 3.3.3 Display techniques for navigation support
[](#nav-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Navigation](../techniques/epub-metadata/index.html#navigation)
- [ONIX: Navigation](../techniques/onix-metadata/index.html#navigation)

### 3.4 Rich content
[](#rich-content)Note

This display field can be hidden if metadata is missing. Alternatively it can be stated that No information is available

Indicates the presence of math, chemical formulas, extended descriptions for information rich images, e.g., charts, diagrams, figures, graphs, and whether these are in an accessible format or available in an alternative form, e.g., whether math and chemical formulas are navigable with assistive technologies, or whether extended descriptions are available for information-rich images. In addition, it indicates the presence of videos and if closed captions, open captions, or transcripts for prerecorded audio are available.

This group should be displayed only if the metadata indicates the presence of math, chemical formulas, extended descriptions, videos, or transcripts of audio within the title, otherwise it can be hidden.
#### 3.4.1 Display statements
[](#rc-statements)

The descriptive and compact statements for rich content are as follows.

**If math is marked up in MathML:**
: Math as MathML

Math formulas in accessible format (MathML)

**If math is marked up in LaTeX:**
: Math as LaTeX

Math formulas in accessible format (LaTeX)

**If math equations are described:**
: Text descriptions of math are provided

Text descriptions of math are provided

**If chemical formulas are marked up in MathML:**
: Chemical formulas in MathML

Chemical formulas in accessible format (MathML)

**If chemical formulas are marked up in LaTeX:**
: Chemical formulas in LaTeX

Chemical formulas in accessible format (LaTeX)

**If extended descriptions are provided for images:**
: Information-rich images are described by extended descriptions

Information-rich images are described by extended descriptions

**If closed captions are provided for videos:**
:  Videos have closed captions

 Videos included in publications have closed captions

**If open captions are provided for videos:**
:  Videos have open captions

 Videos included in publications have open captions

**If transcripts are provided for auditory content:**
: Transcript(s) provided

Transcript(s) provided

**If no metadata is provided:**
: No information is available

No information is available
#### 3.4.2 Examples
[](#rc-examples)[Example 6](#example-publication-with-math-and-video): Publication with math and video

The following example shows the descriptive and compact statements that would display for a publication with a math equations in MathML and videos with closed captions and transcripts of the dialogue.

**Compact display**
: Rich content

- Math as MathML
- Videos have closed captions
- Transcript(s) provided)

**Descriptive display**
: Rich content

- Math formulas in accessible format (MathML)
- Videos included in publications have closed captions
- Transcript(s) provided)

#### 3.4.3 Display techniques for rich content support
[](#rc-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Rich content](../techniques/epub-metadata/index.html#rich-content)
- [ONIX: Rich content](../techniques/onix-metadata/index.html#rich-content)

### 3.5 Hazards
[](#hazards)Note

This display field can be hidden if metadata is missing. Alternatively it can be stated that No information is available

Identifies any potential hazards (e.g., flashing elements, sounds, and motion simulation) that could afflict physiologically sensitive users.Note

 Research has not identified a source for clarification on what constitutes a sound hazard in digital publications. When a best practice is available, it will be included in these guidelines. It is left to the discretion of the publisher on what to include in the metadata. If there is a possible sound hazard,one option is to add information in the accessibility summary.

Unlike other accessibility properties, the presence of hazards can be expressed either positively or negatively. This is because users search for content that is safe for them as well as want to know when content is potentially dangerous to them.

The hazards property vocabulary includes a value of unknown, which means the content creator of the metadata explicitly acknowledges that the resource has not been checked for hazards. This is different than providing no metadata for this property.
#### 3.5.1 Display statements
[](#hazards-statements)

The descriptive and compact statements for hazards are as follows.

**If there are no hazards:**
: No hazards

The publication contains no hazards

**If there is a flashing hazard:**
: Flashing content

The publication contains flashing content which can cause photosensitive seizures

**If there is a motion simulation hazard:**
: Motion simulation

The publication contains motion simulations that can cause motion sickness

**If there is a sound hazard:**
: Sounds

The publication contains sounds which can be uncomfortable

**If hazards are not known:**
: The presence of hazards is unknown

The presence of hazards is unknown

**If no metadata is provided:**
: No information is available

No information is available
#### 3.5.2 Examples
[](#hazards-examples)[Example 7](#example-publication-with-no-hazards): Publication with no hazards

The following example shows the descriptive and compact statements that would display for a publication with no flashing, motion simulation, or sound hazards.

**Compact display**
: Hazards

No hazards

**Descriptive display**
: Hazards

The publication contains no hazards
#### 3.5.3 Display techniques for hazards reporting
[](#hazards-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Hazards](../techniques/epub-metadata/index.html#hazards)
- [ONIX: Hazards](../techniques/onix-metadata/index.html#hazards)

### 3.6  Accessibility summary
[](#accessibility-summary)Note

This display field can be hidden if metadata is missing. Alternatively it can be stated that No information is available

The accessibility summary was intended (in EPUB Accessibility 1.0) to describe in human-readable prose the accessibility features present in the publication as well as any shortcomings. Starting with EPUB Accessibility version 1.1 the accessibility summary became a human-readable summary of the accessibility that complements, but does not duplicate, the other discoverability metadata.

It is a free-form field that allows authors to add additional information to the accessible properties of the resource.

Due to its nature, no specific processing of the content is required; it is sufficient to extract the text from the metadata and display it to end users.
#### 3.6.1 Examples
[](#sum-examples)[Example 8](#example-an-example-accessibility-summary): An example accessibility summary
#### Accessibility summary
[](#example-an-example-accessibility-summary)

Subject experts were used to create the ALT text. The tables are represented as images, and the full text of the table is provided below the image within the details element, which can be expanded. There are several short videos in American Sign Language that explains key concepts.

No information is available
#### 3.6.2 Display techniques for accessibility summary support 
[](#sum-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Accessibility Summary](../techniques/epub-metadata/index.html#accessibility-summary)
- [ONIX: Accessibility Summary](../techniques/onix-metadata/index.html#accessibility-summary)

### 3.7 Legal considerations
[](#legal-considerations)Note

This display field should be hidden if metadata is not present .NoteDisclaimer: nothing here may be construed as legal advice supplied by W3C or any the groups or individuals who have contributed to this document. Always get legal advice from in-house or your retained counsel to assess legal compliance and risk.

In some jurisdictions publishers may be able to claim an exemption from the provision of accessible publications, including the provision of accessibility metadata. This should always be subject to clarification by legal counsel for each jurisdiction. One example of this, at time of writing, is from the European Accessibility Act (EAA) when the publisher is a micro-enterprise (i.e., enterprises employing fewer than 10 people and with annual turnover or balance sheet total not exceeding 2 million euro).

Other legal considerations currently included in the EAA may include exceptions on individual versions of a title, where jurisdiction will not require the title to be accessible if it involves a fundamental alteration of the content, or if making it accessible would place a disproportionate burden on the publisher. (This may vary in other jurisdictions).

Publishers may need to include information about an exemption or exception in metadata for legal or clarity reasons, either to bodies that enforce legislation or for other business to business communication. However this is not information that needs to be displayed on public sites as it does not mean anything to most consumers and could lead to misunderstandings. Nevertheless, the objective is to provide as much accessibility information as possible.
#### 3.7.1 Display statements
[](#legal-statements)

The descriptive and compact statements for legal exemptions are as follows.Note

 In many cases no legal exception or exemption information will be presented. The following example is provided as a possible explanation when legal exception or exemption information needs to be presented.

**If the publication claims an exemption:**
: Claims an accessibility exemption in some jurisdictions

This publication claims an accessibility exemption in some jurisdictions

**If no metadata is provided:**
: No information is available

No information is available
#### 3.7.2 Examples
[](#legal-examples)[Example 9](#example-publication-with-an-exemption): Publication with an exemption

The following example shows the descriptive and compact statements that would display for a publication that claims legal exemption in a jurisdiction's accessibility requirements.

**Compact display**
: Legal considerations

Claims an accessibility exemption in some jurisdictions

**Descriptive display**
: Legal considerations

This publication claims an accessibility exemption in some jurisdictions
#### 3.7.3  Display techniques for legal considerations
[](#legal-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: legal considerations](../techniques/epub-metadata/index.html#legal-considerations)
- [ONIX: legal considerations](../techniques/onix-metadata/index.html#legal-considerations)

### 3.8 Additional accessibility information
[](#additional-accessibility-information)Note

This display field can be hidden if metadata is missing.

This section lists additional metadata categories that can help users better understand the accessibility characteristics of digital publications. These are for metadata that do not fit into the other categories or are rarely used in trade publishing.

Additional accessibility information includes a wide range of information related to the publication's content. Therefore, the features are grouped below so that the presentation is more understandable. Implementors may choose to group the additional information by these categories in their presentations.

The categories are:

**Structure**
: For information on any structuring aids that facilitate use of a resource (e.g., ARIA).

**Page breaks**
: The inclusion of page break markers from a print source allows users to identify where they are in a digital publication relative to its print equivalent. 

**Adaptation**
: For information on provisions in the content that enable reading in alternative access modes (e.g., ruby annotations, sign language, transcripts).

**Clarity**
: For information on ways that the content has been enhanced for improved auditory or visual clarity (e.g., pronunciation markup).

**Tactile**
: For information on content that is available in a tactile form (e.g., tactile content, tactile graphics, tactile objects).

**Other**
: For information that does not fall into one of the preceding categories (e.g., timing control).
#### 3.8.1 Display statements
[](#add-info-statements)

The descriptive and compact statements for additional information are as follows.NoteThere are many features that may be present. Only some of the features are listed here. A complete list can be found in the techniques.

**If there are ARIA roles:**
: ARIA roles included

Content is enhanced with ARIA roles to optimize organization and facilitate navigation

**If there are page break markers:**
: Page breaks included

Page breaks included from the original print source

**If there are tactile graphics:**
: Tactile graphics included

Tactile graphics have been integrated to facilitate access to visual elements for blind people
#### 3.8.2 Examples
[](#add-info-examples)[Example 10](#example-publication-with-aria-roles-and-page-breaks): Publication with ARIA roles and page breaks

The following example shows the descriptive and compact statements that would display for a publication that includes ARIA roles and has static page numbers.

**Compact display**
: Additional accessibility information

- ARIA roles included
- Page breaks included

**Descriptive display**
: Additional accessibility information

- Content is enhanced with ARIA roles to optimize organization and facilitate navigation
- Page breaks included from the original print source

#### 3.8.3 Display techniques for additional accessibility information
[](#add-info-techniques)

Specific techniques for meeting this principle are defined in the following documents:

- [EPUB Accessibility: Additional accessibility information](../techniques/epub-metadata/index.html#additional-accessibility-information)
- [ONIX: Additional accessibility information](../techniques/onix-metadata/index.html#additional-accessibility-information)

## 4. Discovering accessible content
[](#discovering-accessible-content)

The guidelines for presenting accessibility metadata detailed in this document are intended to improve the user experience when readers browse the catalogue entry for a publication. However, accessibility metadata also has a vital role to play in helping readers discover publications that are accessible to them.

Publication providers, such as vendors and libraries create searching and filtering tools that interpret accessibility metadata to aid in discovery. The set and variety of filters depend on the public they address and the type of book they propose. 

User feedback indicates that in the absence of specific accessibility filters, they find product details like file format and protection measures (e.g., digital rights management) crucial information in determining usability.

Taking into consideration those realities, the following sections propose a minimum and an extended set for filtering options. Mostly any specific information could be added if considered of use for the public of the platform.
### 4.1 Minimum filtering set
[](#minimum-filtering-set)

 Reading systems, commerce, and distribution platforms will typically have specific filtering options; having uniformity for key aspects and providing guidance for a standardized approach can help the discovery process for users searching for relevant titles. Accomplishing this, however, should not prevent users with specific reading needs from finding books they are looking for. To achieve this goal, it is recommended that all platforms present two minimum capabilities, centered around the ways of consuming the content. These are:

1. Titles that support visual adjustments
2. Titles that support nonvisual reading

Of note, only the positive values should be used.Note

It is recommended to filter on the original accessibility metadata values. The strings presented to the user for filtering may draw from the user-facing strings.[Example 11](#example-minimum-filtering-options): Minimum filtering options

- Support for Nonvisual Reading
- Supports Visual Adjustments

### 4.2 Extended filtering set
[](#extended-filtering-set)

 In specific domains, the addition of other options will be important to help users find content that responds to a particular need or scenario. Each domain case would drive the selection of appropriate items. Some examples of these domains (not exclusive) are:

-  In an academic context, the presence of printed page numbers may be crucial to make sure the reader will be able to find or make a citation. 
-  In a technical or scientific context, information about access rich content like charts, diagrams, figures, graphs, math, and chemical formulas will be important.
-  In markets where compliance to legislation is required, understanding conformance information may be mandatory. 
-  Platforms dedicated to selling children's books and interactive content may want to allow users to select books with no hazards or inform them about the presence of prerecorded audio. 
[Example 12](#example-extended-filtering-options): Extended filtering options

- Go to page
- Contains charts, diagrams, figures, graphs, math, or chemical formulas
- This publication meets accepted accessibility standards
- No hazards
- Prerecorded audio

## 5. Localization
[](#localization)

 An ebook can be purchased in any country without limited availability or additional delivery costs. Readers want consistent display of accessibility information, and that’s the primary role of the display guide. The wording proposed in this guide has been widely discussed by a large group representing different actors of the English-speaking geographies. It has been improved after proof-of-concept implementations and reviewed by panels of testers. 

 We understand that different countries or different target audience services may want to use specific language, and we have provided flexibility in the guide to accommodate this while maintaining a high level of understanding and similar quality to help users in a country find likewise information between two bookstores or libraries in the same language area. Simply translating the strings is not enough; the subtle meaning of the words and phrases of accessibility concepts must be localized for maximum understanding. Therefore, we intend to provide a mechanism for the publishing community to provide translations that localizes the strings for equally effective communication in many languages.

The [Display guide localization strings page](../localizations) list translations with contextualization of the localization process.

The following subsections proposes a localization framework to help establishing linguistic areas wordings agreed between actors of the concerned geographical area. 
### 5.1 Localization strategy
[](#localization-strategy)

 With the rapidly evolving landscape of accessible ebooks available, most concerned persons are discovering a new world. To ensure the information is widely spread and understood, the implementation by local actors like libraries serving persons with disabilities and other local actors in the fight to end the book famine for readers with print disabilities is crucial and should be highlighted. 

 The localization of the display guide is a good opportunity to make known the rich accessibility features offered by modern formats like EPUB. In addition, having a local project scale to write an understandable vocabulary to describe such features is a precious qualitative approach that will benefit every player in the value chain. 

 To build a local project and facilitate feedback comparisons, you can use open source methodology, resources, and prototypes published by EDRLab for the original [Signposting accessible digital books project](https://edition-accessible.github.io/signalement/en/index-en.html) that led to the initial [Feedback letter (PDF)](https://edition-accessible.github.io/signalement/documents/EDRLab-Signalement_lettreW3C_EN.pdf) addressed in early 2022, and has already been used and adapted in various places. 

 In these projects, emphasis was placed on the implications for the end users. For instance, the French wording proposed by EDRLab resulted from a quantitative survey of different reader groups, carefully selected panels of individual observations, and an extended feedback process through a dedicated formula available on the 140 first implementation platforms. 

 Additionally, companies like VitalSource that need wide localization have offered to open-source their professional translation work, which has produced the needed quantity and that is better to use than nothing when no national project has issued a handcrafted vocabulary. 

 To reconcile both sources of provided localization materials, we propose a collection mechanism based on a detailed identification of the provenance. Because persons and organizations with different levels of technicality must be able to contribute, we accept both raw files via Pull requests and also propose a friendly localization user interface through GitLocalize. 
### 5.2 How to contribute?
[](#How-to-contribute)

First let us know as soon as possible that you are working on a localization and wish to submit it. That allows us to prepare a placeholder for your work. This is not mandatory but we invite you to contact the group and participate to a regular call of the working group as those are open to anyone. 

When you are ready to publish your work, two options are possible:

- If you don’t know what a JSON or a Pull Request is, you are welcome to contact us so we can attribute a translator role at the [Gitlocalize dedicated project page](https://gitlocalize.com/repo/9555).
- If you feel technically ready or have a collaborator that can push a pull request, the process is to duplicate the canonical original file UX-Guide-Metadata/draft/localizations/en-US/display_guide_vocabulary_w3c_en-US.json, modify it by changing the values in front of each key, and open a pull request so we can review it. Please be aware that we could have questions or ask for precision in the process before accepting and merging your contribution.

### 5.3 How to choose between localization files?
[](#How-to-choose-between-localization-files)

The first keys of each JSON files contains descriptive information about it, including:

- Author, name of the organisation responsible for the establishment and maintenance of this localization 
- Language, is a 4 letters code where the two first letters specifies the language as per ISO 639-1 and the two others the country as per ISO 3166-1 alpha-2 
- Variant, a one word free name to identify your work 
- Audience describes the public. We recommend to use any vocabulary from the [ONIX list 28](https://ns.editeur.org/onix/en/28/). More than one audience can be informed with a comma separating each.
- Description, a free field including a short description of how this localization was obtained 

## 6. Implementations
[](#implementations)[Issue 268](https://github.com/w3c/publ-a11y/issues/268): Contact details of implementors [a11y-display-guide](https://github.com/w3c/publ-a11y/issues/?q=is%3Aissue+is%3Aopen+label%3A%22a11y-display-guide%22)We are collecting information on companies and organizations that wish to possibly commit examples of their implementation. Please visit this GitHub issue to review companies and organizations that have put their name forward. To possibly volunteer an implementation, please put your company name, your name and your contact information. 

These guidelines provide a general framework and make suggestions on the display of accessibility metadata. It is not a normative description of what must be done. It is instructive to provide examples of implementations from the community. 

Linked below are static pages that show real-life implementations. We have captured these examples from organization's websites that have agreed to allow us to showcase the work they have done to display accessibility metadata.

Links TBD
## A. Acknowledgements
[](#acknowledgements)

*This section is non-normative.*

The leadership and editing contributions of the following individuals were central to producing this guide:

- Avneesh Singh
- Charles LaPierre
- Chris Saynor
- Gautier Chomel
- George Kerscher
- Gregorio Pellegrino
- Madeleine Rothberg
- Matt Garrish

The following members of the Publishing Community Group contributed to the development of this document:

- Chris Oliver
- Christopher Carr
- Hadrien Gardeur
- James Yanchak
- Jason White
- Jonas Lillqvist
- Miia Kirsi
- Naomi Kennedy
- Rick Johnson
- Simon Mellins

## B. References
[](#references)
### B.1 Informative references
[](#informative-references)

**[epub-a11y-11]**
: [EPUB Accessibility 1.1](https://www.w3.org/TR/epub-a11y-11/). George Kerscher; Matt Garrish; Charles LaPierre; Avneesh Singh; Gregorio Pellegrino. W3C. 17 October 2024. W3C Recommendation. URL: [https://www.w3.org/TR/epub-a11y-11/](https://www.w3.org/TR/epub-a11y-11/)

**[epub-a11y-tech-11]**
: [EPUB Accessibility Techniques 1.1](https://www.w3.org/TR/epub-a11y-tech-11/). Matt Garrish; George Kerscher; Charles LaPierre; Gregorio Pellegrino; Avneesh Singh. W3C. 3 December 2024. W3C Working Group Note. URL: [https://www.w3.org/TR/epub-a11y-tech-11/](https://www.w3.org/TR/epub-a11y-tech-11/)

**[iso14289-1]**
: [ISO 14289-1:2024: Document management applications — Electronic document file format enhancement for accessibility — Part 1: Use of ISO 32000-1 (PDF/UA-1)](https://www.iso.org/standard/82278.html). ISO. URL: [https://www.iso.org/standard/82278.html](https://www.iso.org/standard/82278.html)

**[iso14289-2]**
: [ISO 14289-2:2024: Document management applications — Electronic document file format enhancement for accessibility — Part 2: Use of ISO 32000-2 (PDF/UA-2)](https://www.iso.org/standard/64599.html). ISO. URL: [https://www.iso.org/standard/64599.html](https://www.iso.org/standard/64599.html)

**[onix]**
: [ONIX for Books 3.0](https://www.editeur.org/8/ONIX/). URL: [https://www.editeur.org/8/ONIX/](https://www.editeur.org/8/ONIX/)

[↑](#title)[Permalink](#dfn-digital-publication)

**Referenced in:**

- Not referenced in this document.
[Permalink](#dfn-dynamic-braille)

**Referenced in:**

- [§ 3.1.2 Support for nonvisual reading](#ref-for-dfn-dynamic-braille-1)
[Permalink](#dfn-read-aloud-speech)

**Referenced in:**

- [§ 3.1.2 Support for nonvisual reading](#ref-for-dfn-read-aloud-speech-1)
[Permalink](#dfn-reading-system)

**Referenced in:**

- Not referenced in this document.