---
source: publ-a11y
path: UX-Guide-Metadata/techniques/epub-metadata/index.html
type: general
---

Display Techniques for EPUB Accessibility Metadata 1.0
# Display Techniques for EPUB Accessibility Metadata 1.0

##  Final Community Group Report 27 September 2021

**Latest published version:**
: [https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/epub-metadata/](https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/epub-metadata/)

**Latest editor's draft:**
: [https://w3c.github.io/publ-a11y/UX-Guide-Metadata/draft/techniques/epub-metadata/](https://w3c.github.io/publ-a11y/UX-Guide-Metadata/draft/techniques/epub-metadata/)

**Editor:**
: Charles LaPierre ([Benetech](http://www.benetech.org)) 

**Participate:**
: [GitHub w3c/publ-a11y](https://github.com/w3c/publ-a11y/)
: [File an issue](https://github.com/w3c/publ-a11y/issues/)
: [Commit history](https://github.com/w3c/publ-a11y/commits/main)
: [Pull requests](https://github.com/w3c/publ-a11y/pulls/)

[Copyright](https://www.w3.org/Consortium/Legal/ipr-notice#Copyright) © 2021 the Contributors to the Display Techniques for EPUB Accessibility Metadata 1.0 Specification, published by the [Publishing Community Group](https://www.w3.org/community/publishingcg/) under the [W3C Community Final Specification Agreement (FSA)](https://www.w3.org/community/about/agreements/fsa/). A human-readable [summary](https://www.w3.org/community/about/agreements/fsa-deed/) is available. 
## Abstract

## Status of This Document

 This specification was published by the [Publishing Community Group](https://www.w3.org/community/publishingcg/). It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the [W3C Community Final Specification Agreement (FSA)](https://www.w3.org/community/about/agreements/final/) other conditions apply. Learn more about [W3C Community and Business Groups](https://www.w3.org/community/). 

[GitHub Issues](https://github.com/w3c/publ-a11y/issues/) are preferred for discussion of this specification. 
## 1. EPUB Accessibility Metadata[](#schema.org-metadata)

This metadata as outlined in the [1.0 Accessibility Specification Conformance and Discoverability](http://www.idpf.org/epub/a11y/) can be found in the [EPUB Package Document](https://www.w3.org/publishing/epub3/epub-packages.html#sec-package-doc)Note

 Other techniques for implementing EPUB accessibility metadata are available: [Display Techniques for Displaying Accessibility Metadata](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#techniques)Note

 This document provides techniques for meeting the guidelines of the [User Experience Guide for Displaying Accessibility Metadata](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/). It provides practical examples for extracting information from EPUB Package Document for showing it to the end users. 
## 2. Techniques[](#techniques)

### 2.1 Screen Reader Friendly[](#screen-reader-friendly)

**Value**: *Yes* / *No* / *Unknown*

This technique relates to [Screen Reader Friendly principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#screen-reader-friendly).

This data is derived from the EPUB package metadata inside the Package Document:[Example 1](#cb1)

```
<meta property="schema:accessModeSufficient">textual</meta>
```

If this metadata exists (ie. **textual** within `accessModeSufficient` by itself) then report *Screen Reader Friendly: Yes*

**Important**: This is not the same as **visual**, **textual** or **textual, visual** because the combination means that the book requires both visual and textual abilities to access the data, not textual alone. Only having `accessModeSufficient` be ***textual*** as a separate entry ensures the document is screen reader friendly.Note

As long as there is an entry that reads `<meta property="schema:accessModeSufficient">textual</meta>` the book can claim *Screen Reader Friendly: Yes*.

There may also be other `accessModeSufficient` entries with combinations of access modes such as textual, visual which indicate other ways to read the book.

When `accessModeSufficient` exists but does not have textual by itself, report *Screen Reader Friendly: No*.

When there is no `accessModeSufficient` metadata present, report *Screen Reader Friendly: Unknown or not provided*.
#### 2.1.1 Example 1.1 (metadata present)[](#example-1.1)

##### 2.1.1.1 Metadata[](#metadata-1.1)
[Example 2](#code-example-1.1)

```
<meta property="schema:accessModeSufficient">textual</meta>
```

##### 2.1.1.2 UI[](#ui-1.1)

Screen Reader Friendly: Yes

(because ***textual*** was present by itself in `accessModeSufficient`)
#### 2.1.2 Example 1.2 (multiple metadata accessModeSufficient fields present)[](#example-1.2)

##### 2.1.2.1 Metadata[](#metadata-1.2)
[Example 3](#code-example-1.2)

```
<meta property="schema:accessModeSufficient">visual</meta>
<meta property="schema:accessModeSufficient">textual</meta>
<meta property="schema:accessModeSufficient">textual, visual</meta>
```

##### 2.1.2.2 UI[](#ui-1.2)

Screen Reader Friendly: Yes

(because ***textual*** was present by itself in `accessModeSufficient`)
#### 2.1.3 Example 1.3 (metadata present but not Screen Reader Friendly)[](#example-1.3)

##### 2.1.3.1 Metadata[](#metadata-1.3)
[Example 4](#code-example-1.3)

```
<meta property="schema:accessModeSufficient">visual</meta>
<meta property="schema:accessModeSufficient">textual, visual</meta>
```

##### 2.1.3.2 UI[](#ui-1.3)

Screen Reader Friendly: No

(because ***textual*** was not present by itself in `accessModeSufficient`)
#### 2.1.4 Example 1.4 (metadata missing)[](#example-1.4)

##### 2.1.4.1 Metadata[](#metadata-1.4)

*{No Data}*
##### 2.1.4.2 UI[](#ui-1.4)

Screen Reader Friendly: Unknown

(because `accessModeSufficient` is not found at all in the metadata)
### 2.2 Full Audio[](#full-audio)

**Values**: *Yes / (if No - Omit this section)*

This technique relates to [Full Audio principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#full-audio).

This data is derived from the EPUB package metadata inside the Package Document:[Example 5](#cb5)

```
<meta property="schema:accessModeSufficient">auditory</meta>
```

If this metadata exists (ie. **auditory** within `accessModeSufficient` by itself) then report *Full Audio: Yes.*

**Important**: This is not the same as **textual**, **auditory** or **auditory**, **textual** as this indicates that the book requires both textual and auditory abilities to access the data, not auditory alone. Only having `accessModeSufficient` be **auditory** as a separate entry ensures the document contains full audio.Note

As long as you find `<meta property="schema:accessModeSufficient">auditory</meta>` the book can claim **Full Audio: Yes**.

There may also be other `accessModeSufficient` entries with combinations of access modes such as textual, visual which indicate other ways to read the book.Note

If you can not report that this is a book with full audio then do not present any information to the user for this category. Simply omit this section.
#### 2.2.1 Example 2.1 (metadata present auditory)[](#example-2.1)

##### 2.2.1.1 Metadata[](#metadata-2.1)
[Example 6](#code-example-2.1)

```
<meta property="schema:accessModeSufficient">auditory</meta>
<meta property="schema:accessModeSufficient">visual</meta>
```

##### 2.2.1.2 UI[](#ui-2.1)

Full Audio: Yes

(because **auditory** was found alone in `accessModeSufficient`)
#### 2.2.2 Example 2.2 (metadata present but not a Full Audio ebook)[](#example-2.2)

##### 2.2.2.1 Metadata[](#metadata-2.2)
[Example 7](#code-example-2.2)

```
<meta property="schema:accessModeSufficient">visual</meta>
<meta property="schema:accessModeSufficient">auditory, visual</meta>
```

##### 2.2.2.2 UI[](#ui-2.2)

Omit this section

(Nothing presented to the user because **auditory** was not found alone in `accessModeSufficient`)
#### 2.2.3 Example 2.3 (metadata not present)[](#example-2.3)

##### 2.2.3.1 Metadata[](#metadata-2.3)

*{No Data}*
##### 2.2.3.2 UI[](#ui-2.3)

Omit this section

(Nothing presented to the user because `accessModeSufficient` is not present at all in the metadata)
### 2.3 Accessibility Summary[](#accessibility-summary)

**Value**: Textual Data from metadata

This technique relates to [Accessibility Summary principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#accessibility-summary).

This data is pulled directly from the EPUB package metadata inside the Package Document:[Example 8](#cb8)

```
<meta property="schema:accessibilitySummary">
```
Note

We will be creating additional guidance for publishers on how to best write these summaries.Note

If the metadata does not exist this should say No Summary AvailableNote

This data could be in a language other than English but would be tagged as such.
#### 2.3.1 Example 3.1 (metadata present)[](#example-3.1)

##### 2.3.1.1 Metadata[](#metadata-3.1)
[Example 9](#code-example-3.1)

```
<meta property="schema:accessibilitySummary">
    This publication includes markup to enable accessibility and compatibility with assistive technology. Images, audio, and video in the publication are well-described in conformance with WCAG 2.0 AA. Structural navigation may be inconsistent.
</meta>
```

##### 2.3.1.2 UI[](#ui-3.1)

Accessibility Summary:

This publication includes markup to enable accessibility and compatibility with assistive technology. Images, audio, and video in the publication are well-described in conformance with WCAG 2.0 A.
#### 2.3.2 Example 3.2 (metadata missing)[](#example-3.2)

##### 2.3.2.1 Metadata[](#metadata-3.2)

*{No Data}*
##### 2.3.2.2 UI[](#ui-3.2)

Accessibility Summary: None provided
### 2.4 Accessibility Conformance (Links)[](#accessibility-conformance-links)

**Value**: Textual Link based on Metadata or raw URL found in EPUB Package Document

This technique relates to [Accessibility Conformance principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#accessibility-conformance).[Example 10](#cp-link)

```
<link rel="dcterms:conformsTo">
```
Note

Interpret this metadata to be as human friendly as possible. So if the URI is:

- http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a report it as [**EPUB Accessibility, WCAG2.0-A**](http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a) which links to this URL.
- http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa report it as [**EPUB Accessibility, WCAG2.0-AA**](http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa) which links to this URL.
- http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aaa report it as [**EPUB Accessibility, WCAG2.0-AAA**](http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a) which links to this URL.

If the URL is anything other than the three listed above, then providing the raw URL which is also a link is the only option, since this may be a link to a different conformance standard (i.e. some audio conformance specification for an audio book).Note

A case insensitive comparison should be done to replace the URI with human-readable text for WCAG-AA, etc.Note

If you do not wish to have clickable links here, you may omit them as long as you make the links available in the section [All Accessibility Metadata](#all-accessibility-metadata), described below.Note

The above three URLs could change in the future since they reference the IDPF domain. Updates to the EPUB Accessibility standard are now being conducted in the W3C, so when a new revision is released a new referencing scheme will likely be recommended.[Issue 1767](https://github.com/w3c/epub-specs/issues/1767): Is 0 tolerance for accessibility conformance practical? [Cat-Accessibility](https://github.com/w3c/epub-specs/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Cat-Accessibility%22)

At the time of publication of this document there is an open issue [#1767](https://github.com/w3c/epub-specs/issues/1767) (Is zero tolerance for accessibility conformance practical?) in the working draft of EPUB Accessibility 1.1. It may change the values for the Accessibility Conformance metadata in the future revision of these guidelines.
#### 2.4.1 Example 4.1 (metadata present)[](#example-4.1)

##### 2.4.1.1 Metadata[](#metadata-4.1)
[Example 11](#code-example-4.1)

```
<link rel="dcterms:conformsTo" href="http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa" />
```

##### 2.4.1.2 UI[](#ui-4.1)

Accessibility Conformance: [EPUB Accessibility, WCAG2.0-AA](http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa)

(Because this links to one of the three URIs outlined above)
#### 2.4.2 Example 4.2 (metadata pointing to another specification)[](#example-4.2)

##### 2.4.2.1 Metadata[](#metadata-4.2)
[Example 12](#code-example-4.2)

```
<link rel="dcterms:conformsTo" href="http://www.daisy.org/guidelines/epub/navigable-audio-only-epub3-guidelines" />
```

##### 2.4.2.2 UI[](#ui-4.2)

Accessibility Conformance: [Custom specification](http://www.daisy.org/guidelines/epub/navigable-audio-only-epub3-guidelines)

(Because this URI is different than what was outlined above. The book may qualify for conformance as an optimized publication.)
#### 2.4.3 Example 4.3 (metadata missing)[](#example-4.3)

##### 2.4.3.1 Metadata[](#metadata-4.3)

*{No Data}* in either

```
<meta property="dcterms:conformsTo">
```

and

```
<link rel="dcterms:conformsTo">
```

##### 2.4.3.2 UI[](#ui-4.3)

Accessibility Conformance: None provided
### 2.5 Accessibility Conformance (Strings)[](#accessibility-conformance-string)
Note

These techniques are for public draft of EPUB Accessibility 1.1, and the pre defined strings may change

Predefined Token Values:

- EPUB-A11Y-11_WCAG-20-A
- EPUB-A11Y-11_WCAG-20-AA
- EPUB-A11Y-11_WCAG-20-AAA
- EPUB-A11Y-11_WCAG-21-A
- EPUB-A11Y-11_WCAG-21-AA
- EPUB-A11Y-11_WCAG-21-AAA

This technique relates to [Accessibility Conformance principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#accessibility-conformance).[Example 13](#cp-property)

```
<meta property="dcterms:conformsTo">
```
Note

If the string is one of our predefined token values defined in EPUB Accessibility 1.1:

- EPUB-A11Y-11_WCAG-20-A report it as **EPUB Accessibility, WCAG2.0-A**
- EPUB-A11Y-11_WCAG-20-AA report it as **EPUB Accessibility, WCAG2.0-AA**
- EPUB-A11Y-11_WCAG-20-AAA report it as **EPUB Accessibility, WCAG2.0-AAA**
- EPUB-A11Y-11_WCAG-21-A report it as **EPUB Accessibility, WCAG2.1-A**
- EPUB-A11Y-11_WCAG-21-AA report it as **EPUB Accessibility, WCAG2.1-AA**
- EPUB-A11Y-11_WCAG-21-AAA report it as **EPUB Accessibility, WCAG2.1-AAA**
Note

If the value is anything other than the six tokens listed above, then providing the raw string value as is.[Issue 1767](https://github.com/w3c/epub-specs/issues/1767): Is 0 tolerance for accessibility conformance practical? [Cat-Accessibility](https://github.com/w3c/epub-specs/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Cat-Accessibility%22)

At the time of publication of this document there is an open issue [#1767](https://github.com/w3c/epub-specs/issues/1767) (Is zero tolerance for accessibility conformance practical?) in the working draft of EPUB Accessibility 1.1. It may change the values for the Accessibility Conformance metadata in the future revision of these guidelines.
#### 2.5.1 Example 5.1 (metadata present token)[](#example-5.1)

##### 2.5.1.1 Metadata[](#metadata-5.1)
[Example 14](#code-example-5.1)

```
<meta property="dcterms:conformsTo">EPUB-A11Y-11_WCAG-21-AA</meta>
```

##### 2.5.1.2 UI[](#ui-5.1)

Accessibility Conformance: EPUB Accessibility, WCAG 2.1 AA
#### 2.5.2 Example 5.2 (metadata present non-token string)[](#example-5.2)

##### 2.5.2.1 Metadata[](#metadata-5.2)
[Example 15](#code-example-5.2)

```
<meta property="dcterms:conformsTo">WCAG AA</meta>
```

##### 2.5.2.2 UI[](#ui-5.2)

Accessibility Conformance: WCAG AA
### 2.6 Certified By[](#certified-by)

**Value**: Textual Data from metadata

This technique relates to [Certified By principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#certified-by).

This data is pulled directly from the EPUB package metadata inside the Package Document:[Example 16](#cb13)

```
<meta property="a11y:certifiedBy">
```
Note

If the metadata does not exist this should say None provided
#### 2.6.1 Example 6.1 (metadata present 3rd party)[](#example-6.1)

##### 2.6.1.1 Metadata[](#metadata-6.1)
[Example 17](#code-example-6.1)

```
<meta property="a11y:certifiedBy">3rd Party Company Name</meta>
```

##### 2.6.1.2 UI[](#ui-6.1)

Certified By: 3rd Party Company Name
#### 2.6.2 Example 6.2 (metadata present self Certified)[](#example-6.2)

##### 2.6.2.1 Metadata[](#metadata-6.2)
[Example 18](#code-example-6.2)

```
<dc:publisher>Publisher Name</dc:publisher>
<meta property="a11y:certifiedBy">Publisher Name</meta>
```

##### 2.6.2.2 UI[](#ui-6.2)

Self Certified By: Publisher Name
#### 2.6.3 Example 6.3 (metadata missing)[](#example-6.3)

##### 2.6.3.1 Metadata[](#metadata-6.3)

##### 2.6.3.2 UI[](#ui-6.3)

Certified By: None provided
### 2.7 Certifier Credential[](#certifier-credential)

**Value**: Potentially linked textual data from metadata

This technique relates to [Certifier Credential principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#certifier-credential).

This data is pulled directly from the EPUB package metadata inside the Package Document:[Example 19](#cb16)

```
<meta property="a11y:certifierCredential">
```
Note

This metadata could be a simple text string in which case you would just display it, or it could be a URI to the certifier’s credential web page.

If the metadata value is a URI, you could have some standard certification logo which would be clickable and link to the certifier’s credential webpage.

If you do not wish to have clickable links here, you may omit them as long as you make the links available in the section [All Accessibility Metadata](#all-accessibility-metadata), described below.

If you are aware of a list of organizations who offer third-party certification, a short list of certifier’s logos could be cached and displayed when appropriate. For example:
#### 2.7.1 Example 7.1 (Text)[](#example-7.1)

##### 2.7.1.1 Metadata[](#metadata-7.1)
[Example 20](#code-example-7.1)

```
<meta property="a11y:certifierCredential">XYZ Certified
Accessible</meta>
```

##### 2.7.1.2 UI[](#ui-7.1)

Certifier Credential: XYZ Certified Accessible
#### 2.7.2 Example 7.2 (Generic 3rd party URL)[](#example-7.2)

##### 2.7.2.1 Metadata[](#metadata-7.2)
[Example 21](#code-example-7.2)

```
<meta property="a11y:certifiedBy">ACME Inc.</meta>
<meta property="a11y:certifierCredential">https://3rd-party-certifier-credential.com</meta>
```

##### 2.7.2.2 UI[](#ui-7.2)

Certifier Credential[Example 22](#example-22)

[](https://3rd-party-certifier-credential.com)

*(Clickable Image to the URI of the certifiers credential’s webpage from metadata)*

*alt-text ACME Inc. credential webpage*

*(Image here of a checkmark inside a shield is just for reference feel free to choose your own image)*Note

There may be an image that is associated with specific Certifier Credential image (ie. Mark/Stamp/Seal) which could be used here. If you would like to display this image, or any other, you would need to be coordinate this out of band with the certifier agency as it is not part of the metadata delivered with the book.

**Or**[Example 23](#example-23)

Certifier’s Credential: [ACME Inc. credential webpage](https://3rd-party-certifier-credential.com)

*(Clickable link to the URI to the certifiers credentials from metadata)*
#### 2.7.3 Example 7.3 (metadata missing)[](#example-7.3)

##### 2.7.3.1 Metadata[](#metadata-7.3)

*{No Data}*
##### 2.7.3.2 UI[](#ui-7.3)

Certifier Credential: None provided
### 2.8 Certifier Report[](#certifier-report)

**Value**: Potentially linked textual data from metadata

This technique relates to [Certifier Report principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#certifier-report).

This data is pulled directly from the EPUB package metadata inside the Package Document:[Example 24](#cb19)

```
<link rel="a11y:certifierReport" href="http://www.example.com/a11y/report/9780000000001"/>
```

Ideally you would have a clickable link to the certification accessibility report.

If you do not wish to have clickable links here, you may omit them as long as you make the links available in the section [All Accessibility Metadata](#all-accessibility-metadata), described below.
#### 2.8.1 Example 8.1 (URL)[](#example-8.1)

##### 2.8.1.1 Metadata[](#metadata-8.1)
[Example 25](#code-example-8.1)

```
<meta property="a11y:certifiedBy">ACME Inc.</meta>
<link rel="a11y:certifierReport" href="http://www.example.com/a11y/report/9780000000001"/>
```

##### 2.8.1.2 UI[](#ui-8.1)

Certifier Report

[](http://www.example.com/a11y/report/9780000000001)[Example 26](#example-26)

*(Clickable Image to the URI of the report from metadata)*

*alt-text ACME Inc. Report webpage*

*(Image here of checkmark with clipboard is just for reference feel free to choose your own image)*

**Or**[Example 27](#example-27)

Certifier Report: [ACME Inc. Accessibility Report](http://www.example.com/a11y/report/9780000000001)

*(Clickable link to the URI of the report from metadata)*
#### 2.8.2 Example 8.2 (metadata missing)[](#example-8.2)

##### 2.8.2.1 Metadata[](#metadata-8.2)

*{No Data}*
##### 2.8.2.2 UI[](#ui-8.2)

Omit this section

(Omit this section if the metadata is missing, as most of the time there will be no report available.)
### 2.9 Hazards[](#hazards)

**Values**: flashing, motion simulation, sound, no flashing, no motion simulation, no sound, none, or unknown.

This technique relates to [Hazards principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#hazards).

This data is found in the EPUB package metadata inside the Package Document:[Example 28](#cb21)

```
<meta property="schema:accessibilityHazard">none</meta>
```

Hazards are the only metadata which can be expressed as either positive or negative statements, so metadata authors can confirm either the presence of the hazard, such as *flashing*, or the absence of the hazard, *noFlashingHazard* and similarly for *sound* / *noSoundHazard* and *motion* / *noMotionSimulationHazard*. There is also the metadata value *none*, which covers all three categories and corresponds to *noFlashingHazard*, *noSoundHazard* and *noMotionSimulationHazard*.Note

In the section [All Accessibility Metadata](#all-accessibility-metadata) Hazards will be displayed exactly how the publisher provided them so simplifying here with using none can be an option instead of saying explicitly no Sound, no Flashing, no Motion Simulation
#### 2.9.1 Example 9.1 (metadata present flashing)[](#example-9.1)

##### 2.9.1.1 Metadata[](#metadata-9.1)
[Example 29](#code-example-9.1)

```
<meta property="schema:accessibilityHazard">flashing</meta>
```

##### 2.9.1.2 UI[](#ui-9.1)

Hazard: Flashing

(because ***flashing*** was found in `accessibilityHazard`)
#### 2.9.2 Example 9.2 (metadata present motionSimulation)[](#example-9.2)

##### 2.9.2.1 Metadata[](#metadata-9.2)
[Example 30](#code-example-9.2)

```
<meta property="schema:accessibilityHazard">motionSimulation</meta>
```

##### 2.9.2.2 UI[](#ui-9.2)

Hazard: Motion Simulation

(because ***motionSimulation*** was found in `accessibilityHazard`)
#### 2.9.3 Example 9.3 (metadata present sound)[](#example-9.3)

##### 2.9.3.1 Metadata[](#metadata-9.3)
[Example 31](#code-example-9.3)

```
<meta property="schema:accessibilityHazard">sound</meta>
```

##### 2.9.3.2 UI[](#ui-9.3)

Hazard: Sound

(because ***sound*** was found in `accessibilityHazard`)
#### 2.9.4 Example 9.4 (multiple hazards present)[](#example-9.4)

##### 2.9.4.1 Metadata[](#metadata-9.4)
[Example 32](#code-example-9.4)

```
<meta property="schema:accessibilityHazard">sound</meta>
<meta property="schema:accessibilityHazard">motionSimulation</meta>
<meta property="schema:accessibilityHazard">flashing</meta>
```

##### 2.9.4.2 UI[](#ui-9.4)

Hazard: Sound, Motion Simulation, and Flashing

(because ***sound***, ***motionSimulation***, and ***flashing*** were all found in `accessibilityHazard`)
#### 2.9.5 Example 9.5 (metadata present none)[](#example-9.5)

##### 2.9.5.1 Metadata[](#metadata-9.5)
[Example 33](#code-example-9.5)

```
<meta property="schema:accessibilityHazard">none</meta>
```

##### 2.9.5.2 UI[](#ui-9.5)

Hazards: none

(because ***none*** was found in `accessibilityHazard`)
#### 2.9.6 Example 9.6 (metadata present: noFlashingHazard, noSoundHazard, and noMotionSimulationHazard)[](#example-9.6)

##### 2.9.6.1 Metadata[](#metadata-9.6)
[Example 34](#code-example-9.6)

```
<meta property="schema:accessibilityHazard">noFlashingHazard</meta>
<meta property="schema:accessibilityHazard">noSoundHazard</meta>
<meta property="schema:accessibilityHazard">noMotionSimulationHazard</meta>
```

##### 2.9.6.2 UI[](#ui-9.6)

Hazards: No Flashing, No Sound, No Motion Simulation

**Or**

Hazards: none

(because ***none*** is equivalent to all three ***noSoundHazard***, ***noMotionSimulationHazard***, and ***noFlashingHazard*** combined.) 
#### 2.9.7 Example 9.7 (metadata not present) or (metadata present unknown)[](#example-9.7)

##### 2.9.7.1 Metadata[](#metadata-9.7)

*{No Data}*

or[Example 35](#code-example-9.7)

```
<meta property="schema:accessibilityHazard">unknown</meta>
```

##### 2.9.7.2 UI[](#ui-9.7)

Hazards: unknown

We want to make the distinction here between No Hazards and missing or `unknown` hazard metadata therefore for the missing metadata case we need to inform the user we don’t know about any hazards which may or maynot be present.
### 2.10 All Accessibility Metadata[](#all-accessibility-metadata)

**Value**: Link to complete list of all metadata fields

This technique relates to [All Accessibility Metadata principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#all-accessibility-metadata).

Here are [all the possible accessibility metadata properties](https://www.w3.org/wiki/WebSchemas/Accessibility).

This section can either be a separate page that is linked to or better yet an HTML Summary/Details element that users can expand to get all the accessibility metadata field elements. Here you would expose: `accessibilityFeature`, `accessibilityHazard`, `accessMode`, `accessModeSufficient`, as well as all the accessibility metadata and conformance metadata listed above.
#### 2.10.1 Example 10.1 (all metadata fields present)[](#example-10.1)

##### 2.10.1.1 Metadata[](#metadata-10.1)
[Example 36](#code-metadata-10.1)

```
<meta property="schema:accessibilityFeature">alternativeText</meta>
	<meta property="schema:accessibilityFeature">longDescription</meta>
	<meta property="schema:accessibilityFeature">printPageNumbers</meta>
	<meta property="schema:accessibilityHazards">noSoundHazard</meta>
	<meta property="schema:accessibilityHazards">noMotionSimulationHazard</meta>
	<meta property="schema:accessibilityHazards">noFlashingHazard</meta>
	<meta property="schema:accessMode">visual</meta>
	<meta property="schema:accessMode">textual</meta>
	<meta property="schema:accessModeSufficient">visual</meta>
	<meta property="schema:accessModeSufficient">textual</meta>
	<meta property="schema:accessModeSufficient">visual,textual</meta>
	<meta property="a11y:certifiedBy">ACME Certification</meta>
	<meta property="a11y:certifierCredential">https://ACME-Certification.org/</meta>
	<link rel="dcterms:conformsTo" href="http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a/" />
	<meta property="schema:accessibilitySummary">
		This publication includes mark-up to enable accessibility and compatibility with assistive technology. Images, audio, and video in the publication are well-described in conformance with WCAG 2.0 A.
	</meta>
```

##### 2.10.1.2 UI[](#ui-10.1)

**Accessibility Features**:

- 

Alternative Text
- 

Long Descriptions
- 

Print Page Numbers

**Accessibility Hazards**:

- 

No Sound Hazard
- 

No Motion Simulation Hazard
- 

No Flashing Hazard

**AccessMode**:

- 

Visual
- 

Textual

**Access Mode Sufficient**:

- 

Visual
- 

Textual
- 

Both Visual and Textual

**Certified By**:

ACME Certification

**Certifier’s Credential**:

[https://ACME-Certification.org/](https://acme-certification.org/)

**Conforms To**:

[http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a](http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a)

**Accessibility Summary**:

This publication includes markup to enable accessibility and compatibility with assistive technology. Images, audio, and video in the publication are well-described in conformance with WCAG 2.0 A.
#### 2.10.2 Example 10.2 (all metadata fields missing)[](#example-10.2)

##### 2.10.2.1 Metadata[](#metadata-10.2)

*{No Data}*
##### 2.10.2.2 UI[](#ui-10.2)

**Accessibility Features**:

None provided

**Accessibility Hazards**:

None provided

**AccessMode**:

None provided

**Access Mode Sufficient**:

None provided

**Certified By**:

None provided

**Certifier’s Credential**:

None provided

**Conforms To**:

None provided

**Accessibility Summary**:

None provided
## A. Acknowledgements[](#acknowledgements)

*This section is non-normative.*
### A.1 Contributors[](#contributors)

- Avneesh Singh
- Charles LaPierre
- Dave Cramer
- George Kerscher
- Gregorio Pellegrino
- Jason White
- Madeleine Rothberg
- Matt Garrish
- Rachel Comerford
- Rick Johnson

### A.2 Reviewers[](#reviewers)

- Erin Kirchner-Lucas
- Luc Audrain

### A.3 Intellectual Property Rights[](#ipr)

- The report icon used in [Example 7.1 (URL) UI](#example-7.1) is [report by Bastian König](https://thenounproject.com/search/?q=report&i=231003) from the [Noun Project](https://thenounproject.com/)

[↑](#title)