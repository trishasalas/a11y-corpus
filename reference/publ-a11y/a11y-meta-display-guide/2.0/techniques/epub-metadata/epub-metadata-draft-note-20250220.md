---
source: publ-a11y
path: a11y-meta-display-guide/2.0/techniques/epub-metadata/epub-metadata-draft-note-20250220.html
type: general
---

Display Techniques for EPUB Accessibility Metadata 2.0
# Display Techniques for EPUB Accessibility Metadata 2.0

[Draft Community Group Report](https://www.w3.org/standards/types#reports)20 February 2025

**This version:**
: [https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/techniques/epub-metadata/epub-metadata-draft-note-20250220.html](https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/techniques/epub-metadata/epub-metadata-draft-note-20250220.html)

**Latest published version:**
: [https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/epub-metadata/](https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/epub-metadata/)

**Latest editor's draft:**
: [https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/draft/techniques/epub-metadata/](https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/draft/techniques/epub-metadata/)

**Editor:**
: Charles LaPierre ([Benetech](http://www.benetech.org)) 

**Feedback:**
: [GitHub w3c/publ-a11y](https://github.com/w3c/publ-a11y/) ([pull requests](https://github.com/w3c/publ-a11y/pulls/), [new issue](https://github.com/w3c/publ-a11y/issues/new/choose), [open issues](https://github.com/w3c/publ-a11y/issues/)) 

[Copyright](https://www.w3.org/policies/#copyright) © 2025 the Contributors to the Display Techniques for EPUB Accessibility Metadata 2.0 Specification, published by the [Publishing Community Group](https://www.w3.org/groups/cg/publishingcg) under the [W3C Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/agreements/cla/). A human-readable [summary](https://www.w3.org/community/about/agreements/cla-deed/) is available. 
## Abstract

## Status of This Document

 This specification was published by the [Publishing Community Group](https://www.w3.org/groups/cg/publishingcg). It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the [W3C Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/agreements/cla/) there is a limited opt-out and other conditions apply. Learn more about [W3C Community and Business Groups](https://www.w3.org/community/). 

[GitHub Issues](https://github.com/w3c/publ-a11y/issues/) are preferred for discussion of this specification. 
## 1. Introduction
[](#introduction)
### 1.1 EPUB Accessibility Metadata
[](#epub-accessibility-metadata)

This metadata as outlined in EPUB Accessibility 1.1 [[epub-a11y-11](#bib-epub-a11y-11)], can be found in the EPUB package document [[EPUB-33](#bib-epub-33)].Note Techniques for displaying accessibility metadata in other metadata formats can be found in the [Display Techniques for Displaying Accessibility Metadata](../../guidelines/#techniques)Note This document provides techniques for meeting the guidelines of the [Accessibility Metadata Display Guide for Digital Publications 2.0](../../guidelines/). It provides practical examples for extracting information from the ONIX metadata for showing it to the end users. Note The examples provided in this document demonstrate the "compact" version of what is to be displayed. For every text string both the "compact" or the "descriptive" options are available. [Example 1](#example-compact-versus-descriptive): Compact Versus Descriptive

```

    "visual-adjustments":
        {
        "visual-adjustments-title": "Visual adjustments",
        "visual-adjustments-modifiable":
            {
            "descriptive": "Appearance of the text and page layout can be modified according to the capabilities of the reading system (font family and font size, spaces between paragraphs, sentences, words, and letters, as well as color of background and text)",
            "compact": "Appearance can be modified"
            }
        }

```
 The option is yours to provide either the "compact" or "descriptive" versions to the end user or perhaps even allow the user to choose what they wish to see. Editor's note Link to the English JSON file where this example is taken from. 
### 1.2 Conventions for Implementations
[](#conventions)
#### 1.2.1 Heading Structure
[](#heading-structure)

The algorithms defined in this document do not include instructions for outputting their respective headings because if a given technique does not result in any information (i.e., would output a statement that no information is available), the section may be omitted (i.e., no heading would be displayed). Whether there is any information to display is only known after an algorithm is processed, which would lead to the algorithms having to include instructions to remove headings.

The headings structure to use for the techniques is defined in the guidelines but is repeated here to help guide implementations. The headings are linked to the algorithm they are associated with.

1. `"[Ways of reading](#ways-of-reading)"`[ID: ways-of-reading-title]
2. `"[Conformance](#conformance-instructions)"`[ID: conformance-title]
3. `"[Navigation](#navigation-instructions)"`[ID: navigation-title]
4. `"[Rich content](#rich-content-instructions)"`[ID: rich-content-title]
5. `"[Hazards](#hazards-instructions)"`[ID: hazards-title]
6. `"[Accessibility summary](#accessibility-summary-instructions)"`[ID: accessibility-summary-title]
7. `"[Legal considerations](#legal-considerations-instructions)"`[ID: legal-considerations-title]
8. `"[Additional accessibility information](#additional-accessibility-information)"`[ID: additional-accessibility-information-title]

#### 1.2.2 Coding Conventions
[](#coding-conventions)

The code conventions used in the provided code snippet follow a structure commonly found in programming languages like Python, Java, or C++. Here's an explanation of the conventions:

**Conditionals and Control Flow:**
: **IF**, **ELSE IF**, and **ELSE** (in bold and capital letters) statements are used to define different conditions and the corresponding actions to be taken.

**Operators:**
: Written operators (*is present*) are used to check if a particular code or codelist is present (or not) in the metadata record.

**Logical operators:**
: Logical operators (**AND**, **OR**, **NOT**, in bold and capital letters) are used to combine conditions.

**String Literals:**
: String literals are used to represent the text that should be displayed when a particular condition is met.

**Variable Naming:**
: The terms like "property" and "value" are used in a way that suggests a variable or data structure representing the metadata record.

**Indentation:**
: The code uses consistent indentation to define blocks of code within conditional statements. This is crucial for readability and maintaining a clear structure.

**Readability:**
: The code is written in a way that is intended to be easily readable and understandable even by non-coders.
## 2. Common Functions
[](#common-functions)

In this section we define the functions common to all techniques, which are called by them during execution.
### 2.1 Preprocessing
[](#pre-processing)

Before working directly with the metadata we must read the metadata in the Package document (package document) inside the EPUB. This is a common starting point for all techniques that allows us to query the metadata directly.Note

This algorithm does not describe how the Package document is discovered and extracted within an EPUB.

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.

To generate the internal representation, run the following steps:

1. **LET**package_document be the DOM tree that results from parsing package_document_as_text using an XML DOM parser.
2. Return package_document.

### 2.2 Check for Node
[](#check-for-node)

Many of the techniques rely on checking for the presence or absence of metadata in the metadata section of the Package document.Note

All XPATHs are made for EPUB 3, while for EPUB 2 they would need to be adjusted.

This algorithm takes:

- the package_document argument: the internal representation of the Package document (output of [preprocessing](#pre-processing));
- the path argument: the XPATH of the node to check the presence of.

To check for node, run the following steps:

1. **IF**package_document contains path:**THEN** return `True`.
2. **ELSE** return `False`.

## 3. Techniques
[](#techniques)
### 3.1 Ways of reading
[](#ways-of-reading)

This technique relates to the [Ways of reading accessibility display field](../../guidelines/#ways-of-reading).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.
#### 3.1.1 Visual adjustments
[](#visual-adjustments)

This technique relates to the [Visual adjustments accessibility display field](../../guidelines/#visual-adjustments).
##### 3.1.1.1 Understanding the variables
[](#understanding-the-variables)

**all_textual_content_can_be_modified**
: If true it indicates that the *accessibilityFeature="displayTransformability"* (All textual content can be modified) is present in the package document, otherwise if false it means that the metadata is not present.

*All textual content can be modified* means that the digital publication does not restrict the ability of users to modify and reflow the display of any textual content to the full extent allowed by the reading system (i.e. to change the text size or typeface, line height and word spacing, colors).

**is_fixed_layout**
: If true it indicates that the *layout="pre-paginated"* (Fixed format) is present in the package document, otherwise if false it means that the metadata is not present.

*Fixed format* means that digital publication is in fixed format (e.g. EPUB Fixed Layout).
##### 3.1.1.2 Variables setup
[](#variables-setup)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**all_textual_content_can_be_modified be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*displayTransformability*"]`.
3. **LET**is_fixed_layout be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="rendition:*layout*" and normalize-space()="*pre-paginated*"]`.

##### 3.1.1.3 Instructions
[](#instructions)

1. **IF**all_textual_content_can_be_modified:**THEN** display `"Appearance can be modified"`[ID: ways-of-reading-visual-adjustments-modifiable].
2. **ELSE IF**is_fixed_layout:**THEN** display `"Appearance cannot be modified"`[ID: ways-of-reading-visual-adjustments-unmodifiable].
3. **ELSE** display `"No information about appearance modifiability is available"`[ID: ways-of-reading-visual-adjustments-unknown].

#### 3.1.2 Supports nonvisual reading
[](#supports-nonvisual-reading)

This technique relates to the [Supports nonvisual reading accessibility display field](../../guidelines/#supports-nonvisual-reading).
##### 3.1.2.1 Understanding the variables
[](#understanding-the-variables-0)

**all_necessary_content_textual**
: If true it indicates that there is only a single access mode of textual or *accessModeSufficient="textual"* (all main content is provided in textual form) is present in the package document.

**audio_only_content**
: If true it indicates that there is only a single access mode of auditory (an audiobook).

**some_sufficient_text**
: If true it indicates that sufficient access mode metadata indicates that the content is at least partially readable in textual form (i.e., "textual" is one of a set of sufficient access modes).

**textual_alternatives**
: If true it indicates that at least one of the following is present in the package document:

- *accessibilityFeature="alternativeText"* (Short alternative textual descriptions);
- *accessibilityFeature="longDescription"* (Full alternative textual descriptions);
- *accessibilityFeature="describedMath"* (Visual of math fully described));
- *accessibilityFeature="transcript"* (Transcripts for audio and visual content);
- otherwise if false it means that this metadata is not present.

This means that there are textual alternatives for the non-textual content.

**visual_only_content**
: If true it indicates that there is only a single access mode of visual and there are no sufficient access modes that include textual (e.g., comics and manga with no alternative text).
##### 3.1.2.2 Variables setup
[](#variables-setup-0)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text. 
2. **LET**all_necessary_content_textual be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[(@property="schema:*accessMode*" and normalize-space() = "textual" and count(//meta[@property="schema:*accessMode*"]) = 1) or (@property="schema:*accessModeSufficient*" and normalize-space()="*textual*")]`. 
3. **LET**audio_only_content be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessMode*" and normalize-space() = "auditory" and count(//meta[@property="schema:*accessMode*"]) = 1]`. 
4. **LET**some_sufficient_text be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[(@property="schema:accessMode" and contains(normalize-space(), "textual")) or (@property="schema:accessModeSufficient" and contains(normalize-space(), "textual"))]`. 
5. **LET**textual_alternatives be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="*schema:accessibilityFeature*" and normalize-space()=("*longDescription*", "*alternativeText*", "*describedMath"*, "*transcript*")]`. 
6. **LET**visual_only_content be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[(@property="schema:*accessMode*" and normalize-space() = "visual" and count(//meta[@property="schema:*accessMode*"]) = 1) and not(//meta[@property="schema:*accessModeSufficient*" and contains(normalize-space(), "*textual*")])]`. 

##### 3.1.2.3 Instructions
[](#instructions-0)

1. **IF**all_necessary_content_textual:**THEN** display `"Readable in read aloud or dynamic braille"`[ID: ways-of-reading-nonvisual-reading-readable].
2. **ELSE IF**some_sufficient_text**OR**textual_alternatives:**THEN** display `"Not fully readable in read aloud or dynamic braille"`[ID: ways-of-reading-nonvisual-reading-not-fully].
3. **ELSE IF**audio_only_content or visual_only_content:**THEN** display `"Not readable in read aloud or dynamic braille"`[ID: ways-of-reading-nonvisual-reading-none].
4. **ELSE** display `"No information about nonvisual reading is available"`[ID: ways-of-reading-nonvisual-reading-no-metadata].
5. **IF**textual_alternatives:**THEN** display `"Has alternative text"`[ID: ways-of-reading-nonvisual-reading-alt-text].

#### 3.1.3 Prerecorded audio
[](#prerecorded-audio)

This technique relates to the [Prerecorded audio accessibility display field](../../guidelines/#prerecorded-audio).
##### 3.1.3.1 Understanding the variables
[](#understanding-the-variables-1)

**all_content_audio**
: If true it indicates that the *accessModeSufficient="auditory"* (all main content is provided in audio form) is present in the package document, otherwise if false it means that the metadata is not present.

**audio_content**
: If true it indicates that the *accessMode="auditory"* is present in the package document, otherwise, if false, it means that the metadata is not present.

This indicates that prerecorded audio content is included as part of the work.

**synchronised_pre_recorded_audio**
: If true it indicates that the *accessibilityFeature="synchronizedAudioText"* is present in the package document, otherwise, if false, it means that the metadata is not present.

This indicates that text-synchronised prerecorded audio narration (natural or synthesized voice) is included for substantially all textual matter, including all alternative descriptions, e.g. via a SMIL media overlay.
##### 3.1.3.2 Variables setup
[](#variables-setup-1)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**all_content_audio be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessModeSufficient*" and normalize-space()="*auditory*"]`.
3. **LET**audio_content be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessMode*" and normalize-space()="*auditory*"]`.
4. **LET**synchronised_pre_recorded_audio be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*synchronizedAudioText*"]`.

##### 3.1.3.3 Instructions
[](#instructions-1)

1. **IF**synchronised_pre_recorded_audio:**THEN** display `"Prerecorded audio synchronized with text"`[ID: ways-of-reading-prerecorded-audio-synchronized].
2. **ELSE IF**all_content_audio:**THEN** display `"Prerecorded audio only"`[ID: ways-of-reading-prerecorded-audio-only].
3. **ELSE IF**audio_content:**THEN** display `"Prerecorded audio clips"`[ID: ways-of-reading-prerecorded-audio-complementary].
4. **ELSE** either omit this display field if metadata is missing or display `"No information about prerecorded audio is available"`[ID: ways-of-reading-prerecorded-audio-no-metadata]. 

### 3.2 Conformance
[](#conformance-group)

This technique relates to the [Conformance accessibility display field](../../guidelines/#conformance-group).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.
#### 3.2.1 Understanding the variables
[](#understanding-the-variables-2)

**certifier**
: Returns the description of *a11y:certifiedBy* (Compliance certification by (name)) if present in the package document, otherwise if false it means that the metadata is not present.

This means that the name of the organization responsible for compliance testing and certification of the product is present.

**certifier_credentials**
: Returns the description of *a11y:certifierCredential* (Compliance certification by (URL) or text) if present in the package document, otherwise if false it means that the metadata is not present.

This means that the the URL of a web page belonging to an organization responsible for compliance testing and certification of the product is present – typically a ‘home page’ or a page describing the certification scheme itself.

**certification_date**
: Returns the description of *dcterms:date* if that date property is associated with the *a11y:certifiedBy* (Latest accessibility assessment date) if present in the package document, otherwise if false it means that the metadata is not present.

This means that the date of the latest assessment or re-assessment of the accessibility of the product is present.

**certifier_report**
: Returns the description of *a11y:certifierReport* (Compliance web page for detailed accessibility information) if present in the OPF, otherwise if false it means that the metadata is not present.

This means that is present the URL of a compliance web page for detailed accessibility information. The web page should be maintained by an independent compliance scheme or testing organization. Note the web page may include information about specific national requirements or voluntary conformance reports.

**conformance-claimed**
: If true it indicates that the *conformsTo* is present in the package document, otherwise if false it means that the metadata is not present.

This means that the publication conforms to some specification.

**epub_version**
: If set, provides the version of the EPUB Accessibility specification the publication conforms to.

**wcag_version**
: If set, provides the WCAG 2 conformance level claimed.
#### 3.2.2 Variables setup
[](#variables-setup-2)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **IF** the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/link[@rel="dcterms:*conformsTo*" and @href="*http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a*"] | /package/metadata/meta[@property="dcterms:conformsTo" and normalize-space() = "http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a"]` :**THEN LET**epub_version = '1.0', and**LET**wcag_version = '2.0', and**LET**wcag_level = 'A'.
3. **IF** the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/link[@rel="dcterms:*conformsTo*" and @href="*http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa*"] | /package/metadata/meta[@property="dcterms:conformsTo" and normalize-space() = "http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa"]`:**THEN LET**epub_version = '1.0', and**LET**wcag_version = '2.0', and**LET**wcag_level = 'AA'.
4. **IF** the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/link[@rel="dcterms:*conformsTo*" and @href="*http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aaa*"] | /package/metadata/meta[@property="dcterms:conformsTo" and normalize-space() = "http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aaa"]`:**THEN LET**epub_version = '1.0', and**LET**wcag_version = '2.0', and**LET**wcag_level = 'AAA'.
5. **LET**conformance be the value of the node extracted from package_document, using the xpath `/package/metadata/meta[@property="dcterms:*conformsTo*" and matches(normalize-space(), 'EPUB Accessibility 1\.1 - WCAG 2\.[0-2] Level [A]+')]`.
6. **IF**conformance is **NOT** empty:**THEN LET**epub_version = '1.1', and**LET**wcag_version = replace(conformance, 'EPUB Accessibility 1\.1 - WCAG (2\.[0-2]) Level [A]+', '$1'), and**LET**wcag_level = replace(conformance, 'EPUB Accessibility 1\.1 - WCAG 2\.[0-2] Level ', '').
7. **LET**certifier be the value of the node extracted from package_document, using the xpath `/package/metadata/meta[@property="a11y:*certifiedBy*"]`.
8. **LET**certifier_credentials be the value of the node extracted from package_document, using the xpath `/package/metadata/meta[@property="a11y:*certifierCredential*"]`.
9. **LET**certification_date be the value of the node extracted from package_document, using the xpath `/package/metadata/meta[@property="dcterms:date" and @refines=//meta[@property="a11y:certifiedBy"]/@id]`.
10. **LET**certifier_report be the value of the node extracted from package_document, using the xpath `/package/metadata/meta[@property="a11y:*certifierReport*"]`.

#### 3.2.3 Instructions
[](#conformance-instructions)

1. **IF****NOT**epub_version**AND NOT**wcag_version:**THEN** display `"No information is available"`[ID: conformance-no].
2. **ELSE**:

  - **IF**wcag_level == 'AAA':**THEN** display `"This publication exceeds accepted accessibility standards"`[ID: conformance-aaa].
  - **ELSE IF**wcag_level == 'AA':**THEN** display `"This publication meets accepted accessibility standards"`[ID: conformance-aa].
  - **ELSE IF**wcag_level == 'A':**THEN** display `"This publication meets minimum accessibility standards"`[ID: conformance-a].
  - **ELSE****THEN** display `"Conformance to accepted standards for accessibility of this publication cannot be determined"`[ID: conformance-unknown-standard].
  - **IF**certifier is **NOT** empty:**THEN**

    - display `"The publication was certified by "`[ID: conformance-certifier]
    - display certifier.

  - **IF**certifier_credentials is **NOT** empty:**THEN**

    - display `"The certifier's credential is "`[ID: conformance-certifier-credentials]
    - **IF**certifier_credentials is a URL.**THEN** display certifier_credentials as link.
    - **ELSE** display certifier_credentials as text.

  - Note

The instructions from here on define the output for the detailed conformance information. Refer to the [Detailed Conformance section](../../guidelines/#detailed-conformance-information) in the guidelines for more information on how to present these strings.Display `"This publication claims to meet"`[ID: conformance-details-claim].

    - **IF**epub_version == '`1.0`':**THEN** display `" EPUB Accessibility 1.0"`[ID: conformance-details-epub-accessibility-1-0].
    - **ELSE IF**epub_version == '`1.1`':**THEN** display `" EPUB Accessibility 1.1"`[ID: conformance-details-epub-accessibility-1-1].
    - **IF**wcag_version == '`2.2`':**THEN** display `" WCAG 2.2"`[ID: conformance-details-wcag-2-2].
    - **ELSE IF**wcag_version == '`2.1`':**THEN** display `" WCAG 2.1"`[ID: conformance-details-wcag-2-1].
    - **ELSE IF**wcag_version == '`2.0`':**THEN** display `" WCAG 2.0"`[ID: conformance-details-wcag-2-0].
    - **IF**wcag_level == '`AAA`':**THEN** display `" Level AAA"`[ID: conformance-details-level-aaa].
    - **ELSE IF**wcag_level == '`AA`':**THEN** display `" Level AA"`[ID: conformance-details-level-aa].
    - **ELSE IF**wcag_level == '`A`':**THEN** display `" Level A"`[ID: conformance-details-level-a].

  - **IF**certification_date**THEN**:

    - display `"The publication was certified on "`[ID: conformance-details-certification-info]
    - display certification_date.

  - **IF**certifier_report:**THEN**

    - display `"For more information refer to the certifier's report"`[ID: conformance-details-certifier-report] as a named link with certifier_report as the URL used.

### 3.3 Navigation
[](#navigation)

This technique relates to the [Navigation accessibility display field](../../guidelines/#navigation).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.
#### 3.3.1 Understanding the variables
[](#understanding-the-variables-3)

**index_navigation**
: If true it indicates that the *accessibilityFeature="index"* (Index navigation) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is an index that provides direct (eg hyperlinked) access to uses of the index terms in the document body.

**next_previous_structural_navigation**
: If true it indicates that the *accessibilityFeature="structuralNavigation"* (Next / Previous structural navigation) is present in the package document, otherwise if false it means that the metadata is not present.

This means that all levels of heading and other structural elements of the content are correctly marked up and (if applicable) numbered, to enable fast next heading / previous heading, next chapter / previous chapter navigation without returning to the table of contents.

**page_navigation**
: If true it indicates that the *accessibilityFeature="pageNavigation"* (Page Navigation) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the e-publication includes a means of navigating to static page break locations.

**table_of_contents_navigation**
: If true it indicates that the *accessibilityFeature="tableOfContents"* (Table of contents navigation) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the resource includes a table of contents that provides links to the major sections of the content.
#### 3.3.2 Variables setup
[](#variables-setup-3)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**index_navigation be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*index*"]`.
3. **LET**next_previous_structural_navigation be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*structuralNavigation*"]`.
4. **LET**page_navigation be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*pageNavigation*"]`.
5. **LET**table_of_contents_navigation be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*tableOfContents*"]`.

#### 3.3.3 Instructions
[](#navigation-instructions)

1. **IF**table_of_contents_navigation**OR**index_navigation**OR**page_navigation**OR**next_previous_structural_navigation:

  1. **IF**page_navigation:**THEN** display `"Go to page"`[ID: navigation-page-navigation].
  2. **IF**next_previous_structural_navigation:**THEN** display `"Headings"`[ID: navigation-structural].
  3. **IF**index_navigation:**THEN** display `"Index"`[ID: navigation-index].
  4. **IF**table_of_contents_navigation:**THEN** display `"Table of contents"`[ID: navigation-toc].

2. **ELSE** either omit this display field if metadata is missing or display `"No information is available"`[ID: navigation-no-metadata]. 

### 3.4 Rich content
[](#rich-content)

This technique relates to the [Rich content accessibility display field](../../guidelines/#rich-content).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.
#### 3.4.1 Understanding the variables
[](#understanding-the-variables-4)

**chemical_formula_as_latex**
: If true it indicates that the *accessibilityFeature="latex-chemistry"* (Accessible chemistry content as Latex) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the chemical formulae are presented using Latex and works with compatible assistive technology.

**chemical_formula_as_mathml**
: If true it indicates that the *accessibilityFeature="MathML-chemistry"* (Accessible chemistry content as MathML) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the chemical formulae are presented using MathML and works with compatible assistive technology.

**closed_captions**
: If true it indicates that the *accessibilityFeature="closedCaptions"* (Closed captions) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the audio content of a video can be seen via closed captions that can be turned on or off by the viewer and which will be a separate file from the video itself.

**contains_charts_diagrams**
: If true it indicates that the *accessMode="chartOnVisual"* (charts encoded in visual form) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the product has some information conveyed via some form of illustration, such as a graph, a chart, a diagram, a figure, etc).

**contains_chemical_formula**
: If true it indicates that the *accessMode="chemOnVisual"* (Chemical content) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the publication contains chemical notations, formulae.

**contains_math_formula**
: If true it indicates that the *accessibilityFeature="describedMath"* (Mathematical content) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the publication contains mathematical notation, equations, formulae.

**full_alternative_textual_descriptions**
: If true it indicates that the *accessibilityFeature="longDescriptions"* (Full alternative textual description) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that a full alternative textual description has been supplied for all of the graphs, charts, diagrams, or figures necessary to understand the content.

**math_formula_as_latex**
: If true it indicates that the *accessibilityFeature="latex"* (Accessible math content as LaTeX) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the math is presented using LaTeX and works with compatible assistive technology.

**math_formula_as_mathml**
: If true it indicates that the *accessibilityFeature="MathML"* (Accessible math content as MathML) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that all mathematical content is presented using MathML and works with compatible assistive technology.

**open_captions**
: If true it indicates that the *accessibilityFeature="openCaptions"* (Open captions) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the audio content of a video can be seen via open captions, which means they cannot be turned off and are always visible when the video plays.

**transcript**
: If true it indicates that the *accessibilityFeature="transcript"* (transcript) is present in the package document, otherwise if false it means that the metadata is not present.

This means that a transcript of the audio content of the product is supplied with it.
#### 3.4.2 Variables setup
[](#variables-setup-4)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**chemical_formula_as_latex be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*latex-chemistry*"]`.
3. **LET**chemical_formula_as_mathml be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*MathML-chemistry*"]`.
4. **LET**closed_captions be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*closedCaptions*"]`.
5. **LET**contains_charts_diagrams be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessMode*" and normalize-space()="*chartOnVisual*"]`.
6. **LET**contains_chemical_formula be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessMode*" and normalize-space()="*chemOnVisual*"]`.
7. **LET**contains_math_formula be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*describedMath*"]`.
8. **LET**full_alternative_textual_descriptions be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*longDescriptions*"]`.
9. **LET**math_formula_as_latex be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*latex*"]`.
10. **LET**math_formula_as_mathml be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*MathML*"]`.
11. **LET**open_captions be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*openCaptions*"]`.
12. **LET**transcript be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*transcript*"]`.

#### 3.4.3 Instructions
[](#rich-content-instructions)

1. **IF**full_alternative_textual_descriptions:**THEN** display `"Information-rich images are described by extended descriptions"`[ID: rich-content-extended].
2. **IF**chemical_formula_as_latex:**THEN** display `"Chemical formulas in LaTeX"`[ID: rich-content-accessible-chemistry-as-latex].
3. **IF**chemical_formula_as_mathml:**THEN** display `"Chemical formulas in MathML"`[ID: rich-content-accessible-chemistry-as-mathml].
4. **IF**contains_math_formula:**THEN** display `"Text descriptions of math are provided"`[ID: rich-content-accessible-math-described].
5. **IF**math_formula_as_latex:**THEN** display `"Math as LaTeX"`[ID: rich-content-accessible-math-as-latex].
6. **IF**math_formula_as_mathml:**THEN** display `"Math as MathML"`[ID: rich-content-accessible-math-as-mathml].
7. **IF**closed_captions:**THEN** display `"Videos have closed captions"`[ID: rich-content-closed-captions].
8. **IF**open_captions:**THEN** display `"Videos have open captions"`[ID: rich-content-open-captions].
9. **IF**transcript:**THEN** display `"Transcript(s) provided"`[ID: rich-content-transcript].
10. **IF****NOT** (math_formula_as_mathml**OR**math_formula_as_latex**OR** (contains_math_formula**AND**full_alternative_textual_descriptions) **OR**chemical_formula_as_mathml**OR**full_alternative_textual_descriptions**OR**closed_captions**OR**open_captions**OR**transcript):**THEN** either omit this display field if metadata is missing or display `"No information is available"`[ID: rich-content-unknown].

### 3.5 Hazards
[](#hazards)

This technique relates to the [Hazards accessibility display field](../../guidelines/#hazards).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.
#### 3.5.1 Understanding the variables
[](#understanding-the-variables-5)

**flashing_hazard**
: If true it indicates that the *accessibilityHazard="flashing"* (WARNING - Flashing hazards) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication in the accessibility metadata within the EPUB confirming that the product has a flashing hazard which must be displayed.

**motion_simulation_hazard**
: If true it indicates that the *accessibilityHazard="motionSimulation"* (WARNING - Motion simulation hazard) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication in the accessibility metadata within the EPUB confirming that the product has a motion simulation hazard which must be displayed.

**no_flashing_hazards**
: If true it indicates that the *accessibilityHazard="noFlashingHazard"* (No flashing hazard warning necessary) is present in the package document, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the accessibility metadata within the EPUB confirming there are no flashing hazards associated with this product.

**no_hazards_or_warnings_confirmed**
: If true it indicates that the *accessibilityHazard="none"* (no accessibility hazards) is present in the package document, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the accessibility metadata within the EPUB confirming there are no associated hazard warnings with this product.

**no_motion_hazards**
: If true it indicates that the *accessibilityHazard="noMotionSimulationHazard"* (No motion simulation hazard warning necessary) is present in the package document, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the accessibility metadata within the EPUB confirming there are no motion simulation hazards associated with this product.

**no_sound_hazards**
: If true it indicates that the *accessibilityHazard="noSoundHazard"* (No sound hazard warning necessary) is present in the package document, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the accessibility metadata within the EPUB confirming there are no sound hazards associated with this product.

**sound_hazard**
: If true it indicates that the *accessibilityHazard="Sound"* (WARNING - Sound hazard) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is a positive indication in the accessibility metadata within the EPUB confirming that the product has a sound hazard which must be displayed.

**unknown_if_contains_hazards**
: If true it indicates that the *accessibilityHazard="unknown"* (unknown hazards) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the product has not been assessed for hazards and there is no information about potential hazards.
#### 3.5.2 Variables setup
[](#variables-setup-5)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**flashing_hazard be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*flashing*"]`.
3. **LET**motion_simulation_hazard be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*motionSimulation*"]`.
4. **LET**no_flashing_hazards be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*noFlashingHazard*"]`.
5. **LET**no_hazards_or_warnings_confirmed be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*none*"]`.
6. **LET**no_motion_hazards be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*noMotionSimulationHazard*"]`.
7. **LET**no_sound_hazards be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*noSoundHazard*"]`.
8. **LET**sound_hazard be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*sound*"]`.
9. **LET**unknown_if_contains_hazards be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityHazard*" and normalize-space()="*unknown*"]`.

#### 3.5.3 Instructions
[](#hazards-instructions)

1. **IF**no_hazards_or_warnings_confirmed**OR** (no_flashing_hazards**AND**no_motion_hazards**AND**no_sound_hazards):**THEN** display `"No hazards"`[ID: hazards-none].
2. **ELSE IF**flashing_hazard**OR**motion_simulation_hazard**OR**sound_hazard:**THEN**

  - **IF**flashing_hazard:**THEN** display `"Flashing content"`[ID: hazards-flashing].
  - **IF**motion_simulation_hazard:**THEN** display `"Motion simulation"`[ID: hazards-motion].
  - **IF**sound_hazard:**THEN** display `"Sounds"`[ID: hazards-sound].

3. **ELSE IF**unknown_if_contains_hazards:**THEN** display `"The presence of hazards is unknown"`[ID: hazards-unknown].
4. **ELSE** either omit this display field if metadata is missing or display `"No information is available"`[ID: hazards-no-metadata]. 

### 3.6 Accessibility summary
[](#accessibility-summary)

This technique relates to the [Accessibility summary accessibility display field](../../guidelines/#accessibility-summary).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.Note

 Being human-written, the accessibility summary will appear in the original language of the publication. Therefore it is necessary to take care of setting up the correct language tag information. Note

Accessibility summaries were necessary when no systems exposed computed accessibility metadata. With more systems now displaying this information, much of the accessibility summary may be redundant. Publishers should focus on adding information not provided within the computed metadata, such as specifying where in a video file a flashing hazard exists, or noting the reason why they failed to meet WCAG-AA due to color contrast issues in the Appendix.
#### 3.6.1 Understanding the variables
[](#understanding-the-variables-6)

**accessibility_summary**
: Contains the *accessibilitySummary* from the package document if it exists, otherwise it will be blank.

This means there is a human-written text containing a short explanatory summary of the accessibility of the product or the URL of a web page comprising such a summary. Summarizes the already existent information and may add information that the publisher could not express with the other codes.

**lang_attribute_accessibility_summary**
: Returns the lang attribute of the node containing the accessibility_summary, or the lang attribute of the nearest ancestor.

This is the language code in which the text of the Accessibility summary was written.

**language_of_text**
: Returns the value of nearest "language" (Language of content) if present in the package document, otherwise if false it means that the metadata is not present.

This indicates the main language of the content and therefore the most probable language of accessibility summary.
#### 3.6.2 Variables setup
[](#variables-setup-6)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**accessibility_summary be the value of the node extracted from package_document, using the xpath `/package/metadata/meta[@property="schema:*accessibilitySummary*"]`.
3. **LET**lang_attribute_accessibility_summary be the value of the node extracted from [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="*schema:accessibilitySummary*"]/(@lang|/package/@lang)[last()]/normalize-space(.)`.
4. **LET**language_of_text be the value of the node extracted from [check for node](#check-for-node) on package_document, `/package/metadata/dc:language[1]`.

#### 3.6.3 Instructions
[](#accessibility-summary-instructions)

1. **IF**lang_attribute_accessibility_summary is **NOT** empty:**THEN****LET**language_accessibility_summary be the value of lang_attribute_accessibility_summary.
2. **ELSE****LET**language_accessibility_summary be the value of language_of_text. 
3. **IF**accessibility_summary is **NOT** empty:**THEN** display the content of accessibility_summary with language_accessibility_summary as language.
4. **ELSE** either omit this display field if metadata is missing or display `"No information is available"`[ID: accessibility-summary-no-metadata]. 

### 3.7 Legal considerations
[](#legal-considerations)[Issue 350](https://github.com/w3c/publ-a11y/issues/350): Feedback requested on exceptions and exemptions from publishers [a11y-display-guide](https://github.com/w3c/publ-a11y/issues/?q=is%3Aissue+is%3Aopen+label%3A%22a11y-display-guide%22)We are actively seeking comments on this "legal consideration" section. If you are a publisher, we want your feedback! Please visit the GitHub Issue tracking linked above to leave a comment.

This technique relates to the [Legal considerations accessibility display field](../../guidelines/#legal-considerations).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.
#### 3.7.1 Understanding the variables
[](#understanding-the-variables-7)

**eaa_exception_disproportionate_burden**
: If true it indicates that the *[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)="[eaa_disproportionate_burden](https://www.w3.org/TR/epub-a11y-exemption/#exemption-values)"* (EAA exception 2 – Disproportionate burden) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the digital product falls under European Accessibility Act exception for Disproportionate burden (as defined by current regulations). The product may not have to comply with requirements of the EAA if doing so would financially overburden the publisher.

**eaa_exception_fundamental_modification**
: If true it indicates that the *[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)="[eaa_fundamental_modification](https://www.w3.org/TR/epub-a11y-exemption/#exemption-values)"* (EAA exception 3 – Fundamental modification) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the digital product falls under European Accessibility Act exception for Fundamental modification (as defined by current regulations). The product may not have to comply with requirements of the EAA if doing so requires a fundamental modification of the nature of the product or service.

**eaa_exemption_micro_enterprises**
: If true it indicates that the *[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)="[eaa-microenterprise](https://www.w3.org/TR/epub-a11y-exemption/#exemption-values)"* (EEA exception 1 – Micro-enterprises) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the digital product falls under European Accessibility Act exemption for Micro-enterprises (as defined by current regulations). The product may not have to comply with requirements of the EAA if the publisher is a micro-enterprise.
#### 3.7.2 Variables setup
[](#variables-setup-7)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**eaa_exception_disproportionate_burden be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="a11y:*exemption*" and normalize-space()="*eaa-disproportionate-burden*"]`.
3. **LET**eaa_exception_fundamental_modification be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="a11y:*exemption*" and normalize-space()="*eaa-fundamental-alteration*"]`.
4. **LET**eaa_exemption_micro_enterprises be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="a11y:*exemption*" and normalize-space()="*eaa-microenterprise*"]`.

#### 3.7.3 Instructions
[](#legal-considerations-instructions)

1. **IF**eaa_exemption_micro_enterprises**OR**eaa_exception_disproportionate_burden**OR**eaa_exception_fundamental_modification:**THEN** display `"Claims an accessibility exemption in some jurisdictions"`[ID: legal-considerations-exempt].
2. **ELSE** either omit this display field if metadata is missing or display `"No information is available"`[ID: legal-considerations-no-metadata]. 

### 3.8 Additional accessibility information
[](#additional-accessibility-information)

This technique relates to the [Additional accessibility information accessibility display field](../../guidelines/#additional-accessibility-information).

This algorithm takes the package_document_as_text argument: a UTF-8 string representing the Package document.
#### 3.8.1 Understanding the variables
[](#understanding-the-variables-8)

**aria**
: If true it indicates that the *accessibilityFeature="aria"* (ARIA roles - semantic markup) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the use of ARIA, including [DPUB ARIA](https://w3c.github.io/dpub-aria/) is used to improve the semantic markup of the publication.

**audio_descriptions**
: If true it indicates that the *accessibilityFeature="audioDescriptions"* (Audio Descriptions) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is an audio descriptions track available for video content.

**braille**
: If true it indicates that the *accessibilityFeature="braille"* (Braille) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is braille available within the publication.

**full_ruby_annotations**
: If true it indicates that the *accessibilityFeature="fullRubyAnnotations"* (Full Ruby Annotations) is present in the package document, otherwise if false it means that the metadata is not present.

This means that ruby annotations are attached to every CJK ideographic character in the content. Ruby annotations are used as pronunciation guides for the logographic characters for languages like Chinese or Japanese. They make difficult CJK ideographic characters more accessible.

**high_contrast_between_foreground_and_background_audio**
: If true it indicates that the *accessibilityFeature="highContrastAudio"* (Use of high contrast between foreground and background audio) is present in the package document, otherwise if false it means that the metadata is not present.

This means that foreground audio content (eg voice) is presented with no or low background noise (eg ambient sounds, music), at least 20dB below the level of the foreground, or background noise can be switched off (eg via an alternative audio track). Brief and occasional sound effects may be as loud as foreground voice so long as they are isolated from the foreground.

**high_contrast_between_text_and_background**
: If true it indicates that the *accessibilityFeature="highContrastDisplay"* (Use of high contrast between text and background color) is present in the package document, otherwise if false it means that the metadata is not present.

This means that body text is presented with a contrast ratio of at least 4.5:1 (or 3:1 for large/heading text).

**large_print**
: If true it indicates that the *accessibilityFeature="largePrint"* (Large Print) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the e-publication has been formatted to meet large print guidelines.

**page_break_markers**
: If true it indicates that the *accessibilityFeature="pageBreakMarkers"* (Print-equivalent page numbering) is present in the package document, otherwise if false it means that the metadata is not present.

This means that the publication contains references to the page numbering.

**ruby_annotations**
: If true it indicates that the *accessibilityFeature="rubyAnnotations"* (Ruby Annotations) is present in the package document, otherwise if false it means that the metadata is not present.

This means that ruby annotations are attached to some but not all CJK ideographic characters in the content.

**sign_language**
: If true it indicates that the *accessibilityFeature="signLanguage"* (Sign language interpretation) is present in the package document, otherwise if false it means that the metadata is not present.

This means that a full signing of audio content of the product is supplied with the video file.

**tactile_graphic**
: If true it indicates that the *accessibilityFeature="tactileGraphic"* (tactile 2D graphic) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is tactile graphic(s) contained within this publication.

**tactile_object**
: If true it indicates that the *accessibilityFeature="tactileObject"* (tactile 3D object) is present in the package document, otherwise if false it means that the metadata is not present.

This means that there is tactile 3D object(s) contained within this publication.

**text_to_speech_hinting**
: If true it indicates that the *accessibilityFeature="ttsMarkup"* (Text-to-speech markup provided) is present in the package document, otherwise if false it means that the metadata is not present.

This means that text-to-speech has been optimized through provision of PLS lexicons, SSML or CSS Speech synthesis hints or other speech synthesis markup languages or hinting.
#### 3.8.2 Variables setup
[](#variables-setup-8)

1. **LET**package_document be the result of calling [preprocessing](#pre-processing) given package_document_as_text.
2. **LET**aria be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*aria*"]`.
3. **LET**audio_descriptions be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*audioDescription*"]`.
4. **LET**braille be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*braille*"]`.
5. **LET**full_ruby_annotations be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*fullRubyAnnotations*"]`.
6. **LET**high_contrast_between_foreground_and_background_audio be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*highContrastAudio*"]`.
7. **LET**high_contrast_between_text_and_background be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*highContrastDisplay*"]`.
8. **LET**large_print be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*largePrint*"]`.
9. **LET**page_break_markers be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*pageBreakMarkers*"]`.
10. **LET**ruby_annotations be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*rubyAnnotations*"]`.
11. **LET**sign_language be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*signLanguage*"]`.
12. **LET**tactile_graphic be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*tactileGraphic*"]`.
13. **LET**tactile_object be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*tactileObject*"]`.
14. **LET**text_to_speech_hinting be the result of calling [check for node](#check-for-node) on package_document, `/package/metadata/meta[@property="schema:*accessibilityFeature*" and normalize-space()="*ttsMarkup*"]`.

#### 3.8.3 Instructions
[](#additional-accessibility-information-instructions)

1. **IF**page_break_markers:**THEN** display `"Page breaks included"`[ID: additional-accessibility-information-page-breaks].
2. **IF**aria:**THEN** display `"ARIA roles included"`[ID: additional-accessibility-information-aria].
3. **IF**audio_descriptions:**THEN** display `"Audio descriptions"`[ID: additional-accessibility-information-audio-descriptions].
4. **IF**braille:**THEN** display `"Braille"`[ID: additional-accessibility-information-braille].
5. **IF**full_ruby_annotations:**THEN** display `"Full ruby annotations"`[ID: additional-accessibility-information-full-ruby-annotations].
6. **IF**high_contrast_between_foreground_and_background_audio:**THEN** display `"High contrast between foreground and background audio"`[ID: additional-accessibility-information-high-contrast-between-foreground-and-background-audio] .
7. **IF**high_contrast_between_text_and_background:**THEN** display `"High contrast between foreground text and background"`[ID: additional-accessibility-information-high-contrast-between-text-and-background].
8. **IF**large_print:**THEN** display `"Large print"`[ID: additional-accessibility-information-large-print].
9. **IF**ruby_annotations:**THEN** display `"Some Ruby annotations"`[ID: additional-accessibility-information-ruby-annotations].
10. **IF**sign_language:**THEN** display `"Sign language"`[ID: additional-accessibility-information-sign-language].
11. **IF**tactile_graphic:**THEN** display `"Tactile graphics included"`[ID: additional-accessibility-information-tactile-graphics].
12. **IF**tactile_object:**THEN** display `"Tactile 3D objects"`[ID: additional-accessibility-information-tactile-objects].
13. **IF**text_to_speech_hinting:**THEN** display `"Text-to-speech hinting provided"`[ID: additional-accessibility-information-text-to-speech-hinting].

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

**[EPUB-33]**
: [EPUB 3.3](https://www.w3.org/TR/epub-33/). Ivan Herman; Matt Garrish; Dave Cramer. W3C. 7 January 2025. W3C Recommendation. URL: [https://www.w3.org/TR/epub-33/](https://www.w3.org/TR/epub-33/)

**[epub-a11y-11]**
: [EPUB Accessibility 1.1](https://www.w3.org/TR/epub-a11y-11/). George Kerscher; Matt Garrish; Charles LaPierre; Avneesh Singh; Gregorio Pellegrino. W3C. 17 October 2024. W3C Recommendation. URL: [https://www.w3.org/TR/epub-a11y-11/](https://www.w3.org/TR/epub-a11y-11/)

[↑](#title)