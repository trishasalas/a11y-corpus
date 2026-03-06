---
source: publ-a11y
path: a11y-meta-display-guide/2.0/techniques/onix-metadata/onix-metadata-draft-note-20250220.html
type: general
---

Display Techniques for ONIX Accessibility Metadata 2.0
# Display Techniques for ONIX Accessibility Metadata 2.0

[Draft Community Group Report](https://www.w3.org/standards/types#reports)20 February 2025

**This version:**
: [https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/techniques/onix-metadata/onix-metadata-draft-note-20250220.html](https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/techniques/onix-metadata/onix-metadata-draft-note-20250220.html)

**Latest published version:**
: [https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/onix-metadata/](https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/onix-metadata/)

**Latest editor's draft:**
: [https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/draft/techniques/onix-metadata/](https://w3c.github.io/publ-a11y/a11y-meta-display-guide/2.0/draft/techniques/onix-metadata/)

**Editors:**
: Gregorio Pellegrino ([Fondazione LIA](https://fondazionelia.org)) 
: Gautier Chomel ([EDRLab ](https://www.edrlab.org)) 
: Christopher Saynor ([EDItEUR](https://www.editeur.org)) 

**Feedback:**
: [GitHub w3c/publ-a11y](https://github.com/w3c/publ-a11y/) ([pull requests](https://github.com/w3c/publ-a11y/pulls/), [new issue](https://github.com/w3c/publ-a11y/issues/new/choose), [open issues](https://github.com/w3c/publ-a11y/issues/)) 

[Copyright](https://www.w3.org/policies/#copyright) © 2025 the Contributors to the Display Techniques for ONIX Accessibility Metadata 2.0 Specification, published by the [Publishing Community Group](https://www.w3.org/groups/cg/publishingcg) under the [W3C Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/agreements/cla/). A human-readable [summary](https://www.w3.org/community/about/agreements/cla-deed/) is available. 
## Abstract

## Status of This Document

 This specification was published by the [Publishing Community Group](https://www.w3.org/groups/cg/publishingcg). It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the [W3C Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/agreements/cla/) there is a limited opt-out and other conditions apply. Learn more about [W3C Community and Business Groups](https://www.w3.org/community/). 

[GitHub Issues](https://github.com/w3c/publ-a11y/issues/) are preferred for discussion of this specification. 
## 1. Introduction
[](#introduction)
### 1.1 ONIX Metadata
[](#onix-metadata)

 ONIX messages describe products for the global book supply chain and will be sent from publisher or creator of the EPUB or digital books with full audio to those who will make the products available for sale, lending or subscription. These platforms may not yet have the actual files, as they may not yet be ready, or may only choose to list them for sale if they have certain accessibility features. ONIX also only describes a product, it cannot describe the features of the reading systems on which a product may be accessed. It is important to use ONIX metadata as a complement to the accessibility data embedded within the publication itself, if describing accessible books, books with full audio and related products for the global book supply chain. An ONIX file can be used to display accessibility information in advance of publication or when you do not have access to the metadata in the digital file itself. Some accessibility information may only be available when you have access to the file itself. If you are unfamiliar with ONIX, then there is more documentation available from [EDItEUR.org](https://www.editeur.org/83/Overview/). 

 It is important to note that ONIX 3.0 includes a number of new accessibility metadata codes, some of which may not be expressible in earlier versions of ONIX. Note Techniques for displaying accessibility metadata in other metadata formats can be found in the [Display Techniques for Displaying Accessibility Metadata](../../guidelines/#techniques)Note This document provides techniques for meeting the guidelines of the [Accessibility Metadata Display Guide for Digital Publications 2.0](../../guidelines/). It provides practical examples for extracting information from the ONIX metadata for showing it to the end users. Note The examples provided in this document demonstrate the "compact" version of what is to be displayed. For every text string both the "compact" or the "descriptive" options are available. [Example 1](#example-compact-versus-descriptive): Compact Versus Descriptive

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
[](#preprocessing)

Before working directly with the metadata we must read the ONIX record. This is a common starting point for all techniques that allows us to query the record directly.Note

This algorithm does not describe how the ONIX record is discovered and obtained.

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.

To generate the internal representation, run the following steps:

1. **LET**record be textual representation of the ONIX record for the publication given onix_record_as_text.
2. **LET**onix be the DOM tree that results from parsing record using an XML DOM parser.
3. return onix.
Note

The XML file being processed may contain namespaces, in the techniques when we use XPATH we will assume that the default namespace of the root record is used.
### 2.2 Check for Node
[](#check-for-node)

Many of the techniques rely on checking for the presence or absence of metadata in the ONIX record.

This algorithm takes:

- the onix argument: the internal representation of ONIX record (output of [preprocessing](#preprocessing));
- the path argument: the XPATH of the node to check the presence of.

To check for node, run the following steps:

1. **IF**onix contains path:**THEN** return `True`.
2. **ELSE** return `False`.

## 3. Techniques
[](#techniques)
### 3.1 Ways of reading
[](#ways-of-reading)

This technique relates to the [Ways of reading accessibility display field](../../guidelines/#ways-of-reading).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.
#### 3.1.1 Visual adjustments
[](#visual-adjustments)

This technique relates to the [Visual adjustments accessibility display field](../../guidelines/#visual-adjustments).
##### 3.1.1.1 Understanding the variables
[](#understanding-the-variables)

**all_textual_content_can_be_modified**
: If true it indicates that the [code 36 of codelist 196](https://ns.editeur.org/onix/en/196/36) (All textual content can be modified) is present in the ONIX record, otherwise if false it means that the metadata is not present.

*All textual content can be modified* means that the digital publication does not restrict the ability of users to modify and reflow the display of any textual content to the full extent allowed by the reading system (i.e. to change the text size or typeface, line height and word spacing, colors).

**is_fixed_layout**
: If true it indicates that the [code E201 of codelist 175](https://ns.editeur.org/onix/en/175/E201) (Fixed format) is present in the ONIX record, otherwise if false it means that the metadata is not present.

*Fixed format* means that digital publication is in fixed format (e.g. EPUB Fixed Layout).
##### 3.1.1.2 Variables setup
[](#variables-setup)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**all_textual_content_can_be_modified be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "36"]`.
3. **LET**is_fixed_layout be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormDetail[normalize-space() = "E201"]`**AND****NOT** the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormDetail[normalize-space() = "E200"]`.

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
: If true it indicates that the [code 52 of codelist 196](https://ns.editeur.org/onix/en/196/52) (All non-decorative content supports reading without sight) is present in the ONIX record, otherwise if false it means that the metadata is not present.

*All non-decorative content supports reading without sight* means that all contents of the digital publication necessary to use and understanding, including text, images (via their alternative descriptions), audio and video material (via their transcripts, descriptions, captions or subtitles) are fully accessible via suitable reading devices, for example text-to-speech screen readers or tactile reading devices (‘Braille displays’), and nothing in the digital publication prevents or blocks the use of alternative reading modes. The entire publication can be navigated and ‘read’ using only text rendered via sound or touch, and does not require visual perception.

**audio_only_content**
: If true it indicates that the [code 01 of codelist 81](https://ns.editeur.org/onix/en/81/01) (Audiobook) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the primary content is an Audio recording of a reading of a book or other text.

**real_text**
: If true it indicates that the [code 10 of codelist 81](https://ns.editeur.org/onix/en/81/10) (Text) is present in the ONIX record, otherwise if false it means that the metadata is not present.

*Text* means that digital publication contains "real" text (user-selectable) as its main content (or as secondary content).

**textual_alternatives**
: If true it indicates that at least one of the following is present in the ONIX record:

- [code 14 of codelist 196](https://ns.editeur.org/onix/en/196/14) (Short alternative textual descriptions);
- [code 15 of codelist 196](https://ns.editeur.org/onix/en/196/15) (Full alternative textual descriptions);
- [code 16 of codelist 196](https://ns.editeur.org/onix/en/196/16) (Visualized data also available as non-graphical data);
- [code V212 of codelist 175](https://ns.editeur.org/onix/en/175/V212) (Transcript);
- otherwise if false it means that this metadata is not present.

This means that there are textual alternatives for the non-textual content.
##### 3.1.2.2 Variables setup
[](#variables-setup-0)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**all_necessary_content_textual be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "52"]`.
3. **LET**audio_only_content be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[PrimaryContentType = "81" or ProductContentType = "81"] `.
4. **LET**real_text be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[PrimaryContentType = "10" or ProductContentType = "10"]`.
5. **LET**textual_alternatives be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and (ProductFormFeatureValue = "14" or ProductFormFeatureValue = "15" or ProductFormFeatureValue = "16")]`**OR** calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormDetail[normalize-space() = "V212"]`.

##### 3.1.2.3 Instructions
[](#instructions-0)

1. **IF**all_necessary_content_textual:**THEN** display `"Readable in read aloud or dynamic braille"`[ID: ways-of-reading-nonvisual-reading-readable].
2. **ELSE IF**real_text**OR**textual_alternatives:**THEN** display `"Not fully readable in read aloud or dynamic braille"`[ID: ways-of-reading-nonvisual-reading-not-fully].
3. **ELSE IF**audio_only_content:**THEN** display `"Not readable in read aloud or dynamic braille"`[ID: ways-of-reading-nonvisual-reading-none].
4. **ELSE** display `"No information about nonvisual reading is available"`[ID: ways-of-reading-nonvisual-reading-no-metadata].
5. **IF**textual_alternatives:**THEN** display `"Has alternative text"`[ID: ways-of-reading-nonvisual-reading-alt-text].

#### 3.1.3 Prerecorded audio
[](#prerecorded-audio)

This technique relates to the [Pre-recorded audio accessibility display field](../../guidelines/#prerecorded-audio).
##### 3.1.3.1 Understanding the variables
[](#understanding-the-variables-1)

**all_content_audio**
: If true it indicates that the [code 39 of codelist 196](https://ns.editeur.org/onix/en/196/39) (Supplementary material to an audiobook is accessible) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that all supplementary visual or textual material necessary for understanding of an audiobook, is available as pre-recorded audio, or has full alternative text that can be read via text-to- speech. Only for use in ONIX 3.0 or later.

**all_content_pre_recorded**
: If true it indicates that the [code 51 of codelist 196](https://ns.editeur.org/onix/en/196/51) (All non-decorative content supports reading via pre-recorded audio) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that all contents of the digital publication necessary to use and understanding, including any text, images (via alternative descriptions), video (via audio description) is fully accessible via suitable audio reproduction. The entire publication can be navigated and ‘read’ using only pre-recorded sound, and does not require visual or tactile perception.

**audiobook**
: If true it indicates that the [code 01 of codelist 81](https://ns.editeur.org/onix/en/81/01) (Audiobook) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the primary content is an Audio recording of a reading of a book or other text.

**non_textual_content_audio**
: If true it indicates that one of the following codes is present in the ONIX record: 

- [code 21 of codelist 81](https://ns.editeur.org/onix/en/81/21) (Partial performance – spoken word);
- [code 22 of codelist 81](https://ns.editeur.org/onix/en/81/22) (Additional audio content not part of main content);

Otherwise, if false, it means that none of the above metadata is present.

This indicates that pre-recorded audio content is included as part of the work. It can be Audio recording of a reading, performance or dramatization of part of the work or additional pre-recorded audio of any supplementary material such as full or partial reading, lecture, performance, dramatization, interview, background documentary or other audio content not included in the primary or un-enhanced version

**non_textual_content_audio_in_video**
: If true it indicates that one of the following codes is present in the ONIX record: 

- [code 06 of codelist 81](https://ns.editeur.org/onix/en/81/06) (Video);
- [code 25 of codelist 81](https://ns.editeur.org/onix/en/81/25) (Narrative animation);
- [code 26 of codelist 81](https://ns.editeur.org/onix/en/81/26) (Video recording of a reading);
- [code 27 of codelist 81](https://ns.editeur.org/onix/en/81/27) (Performance – visual);
- [code 28 of codelist 81](https://ns.editeur.org/onix/en/81/28) (Other video);
- [code 29 of codelist 81](https://ns.editeur.org/onix/en/81/29) (Partial performance – video);
- [code 30 of codelist 81](https://ns.editeur.org/onix/en/81/30) (Additional video content not part of main work);

Otherwise, if false, it means that none of the above metadata is present.

This indicates that pre-recorded video including audio content is included as part of the work. It can be video recording of a reading, performance of part of the work or additional pre-recorded video of any supplementary material such as full or partial reading, lecture, performance, dramatization, interview, background documentary or other video containing audio content.

**synchronised_pre_recorded_audio**
: If true it indicates that one of the following codes is present in the ONIX record: 

- [code 20 of codelist 196](https://ns.editeur.org/onix/en/196/20) (Synchronised pre-recorded audio)
- [code A305 of codelist 175](https://ns.editeur.org/onix/en/175/A305) (Synchronised audio)

Otherwise, if false, it means that none of the above metadata is present.

This indicates that text-synchronised pre-recorded audio narration (natural or synthesized voice) is included for substantially all textual matter, including all alternative descriptions, e.g. via a SMIL media overlay.
##### 3.1.3.2 Variables setup
[](#variables-setup-1)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**all_content_audio be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "39"]`.
3. **LET**all_content_pre_recorded be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "51"]`.
4. **LET**audiobook be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[PrimaryContentType = "81" or ProductContentType = "81"] `.
5. **LET**non_textual_content_audio be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[PrimaryContentType = "21" or ProductContentType = "22" or ProductContentType = "21" or ProductContentType = "22"] `.
6. **LET**non_textual_content_audio_in_video be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[PrimaryContentType = "06" or PrimaryContentType = "25" or PrimaryContentType = "26" or PrimaryContentType = "27" or PrimaryContentType = "28" or PrimaryContentType = "29" or PrimaryContentType = "30" or ProductContentType = "06" or ProductContentType = "25" or ProductContentType = "26" or ProductContentType = "27" or ProductContentType = "28" or ProductContentType = "29" or ProductContentType = "30"] `.
7. **LET**synchronised_pre_recorded_audio be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "20"]`**AND** calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormDetail[normalize-space() = "A305"]`.

##### 3.1.3.3 Instructions
[](#instructions-1)

1. **IF**all_content_audio**AND****NOT**synchronised_pre_recorded_audio:**THEN** display `"Prerecorded audio only"`[ID: ways-of-reading-prerecorded-audio-only].
2. **ELSE IF**audiobook OR non_textual_content_audio OR non_textual_content_audio_in_video**AND****NOT**all_content_pre_recorded:**THEN** display `"Prerecorded audio clips"`[ID: ways-of-reading-prerecorded-audio-complementary].
3. **ELSE IF**all_content_pre_recorded**AND**synchronised_pre_recorded_audio:**THEN** display `"Prerecorded audio synchronized with text"`[ID: ways-of-reading-prerecorded-audio-synchronized].
4. **ELSE** either omit this display field if metadata is missing or display `"No information about prerecorded audio is available"`[ID: ways-of-reading-prerecorded-audio-no-metadata]. 

### 3.2 Conformance
[](#conformance-group)

This technique relates to the [Conformance accessibility display field](../../guidelines/#conformance-group).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.
#### 3.2.1 Understanding the variables
[](#understanding-the-variables-2)

**certifier**
: Returns the description of [code 90 of codelist 196](https://ns.editeur.org/onix/en/196/90) (Compliance certification by (name)) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the name of the organization responsible for compliance testing and certification of the product is present.

**certification_date**
: Returns the description of [code 91 of codelist 196](https://ns.editeur.org/onix/en/196/91) (Latest accessibility assessment date) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the date of the latest assessment or re-assessment of the accessibility of the product is present.

**certifier_credentials**
: Returns the description of [code 93 of codelist 196](https://ns.editeur.org/onix/en/196/93) (Compliance certification by (URL)) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the the URL of a web page belonging to an organization responsible for compliance testing and certification of the product is present – typically a ‘home page’ or a page describing the certification scheme itself.

**certifier_report**
: Returns the description of [code 94 of codelist 196](https://ns.editeur.org/onix/en/196/94) (Compliance web page for detailed accessibility information) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that is present the URL of a compliance web page for detailed accessibility information. The web page should be maintained by an independent compliance scheme or testing organization. Note the web page may include information about specific national requirements or voluntary conformance reports.

**epub_accessibility_10**
: If true it indicates that either the [code 02 of codelist 196](https://ns.editeur.org/onix/en/196/02) (EPUB Accessibility Specification 1.0 A) or the [code 03 of codelist 196](https://ns.editeur.org/onix/en/196/03) (EPUB Accessibility Specification 1.0 AA) are present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with either the requirements of EPUB Accessibility Spec 1.0, at level A or level AA.

**epub_accessibility_11**
: If true it indicates that the [code 04 of codelist 196](https://ns.editeur.org/onix/en/196/04) (EPUB Accessibility Specification 1.1) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of EPUB Accessibility Spec 1.1.

**level_a**
: If true it indicates that the [code 84 of codelist 196](https://ns.editeur.org/onix/en/196/84) (WCAG level A) or the [code 02 of codelist 196](https://ns.editeur.org/onix/en/196/02) (EPUB Accessibility Specification 1.0 A) are present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of WCAG level A or with the requirements of EPUB Accessibility Spec 1.0 level A.

**level_aa**
: If true it indicates that the [code 85 of codelist 196](https://ns.editeur.org/onix/en/196/85) (WCAG level AA) or the [code 03 of codelist 196](https://ns.editeur.org/onix/en/196/03) (EPUB Accessibility Specification 1.0 AA) are present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of WCAG level AA or with the requirements of EPUB Accessibility Spec 1.0 level AA.

**level_aaa**
: If true it indicates that the [code 86 of codelist 196](https://ns.editeur.org/onix/en/196/86) (WCAG level AAA) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of WCAG level AAA.

**lia_compliant**
: If true it indicates that the [code 01 of codelist 196](https://ns.editeur.org/onix/en/196/01) (LIA Compliance Scheme) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of Fondazione LIA.

**wcag_20**
: If true it indicates that the [code 80 of codelist 196](https://ns.editeur.org/onix/en/196/80) (WCAG v2.0) or the [code 02 of codelist 196](https://ns.editeur.org/onix/en/196/02) (EPUB Accessibility Specification 1.0 A) or the [code 03 of codelist 196](https://ns.editeur.org/onix/en/196/03) (EPUB Accessibility Specification 1.0 AA) are present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of WCAG version 2.0 or with the requirements of EPUB Accessibility Spec 1.0 (at level A or level AA). This is because being compliant with EPUB Accessibility 1.0 specification means at least being compliant with WCAG 2.0 specification.

**wcag_21**
: If true it indicates that the [code 81 of codelist 196](https://ns.editeur.org/onix/en/196/81) (WCAG v2.1) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of WCAG version 2.1.

**wcag_22**
: If true it indicates that the [code 82 of codelist 196](https://ns.editeur.org/onix/en/196/82) (WCAG v2.2) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication conforms with the requirements of WCAG version 2.2.
#### 3.2.2 Variables setup
[](#variables-setup-2)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**certifier be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "90"]/ProductFormFeatureDescription`.
3. **LET**certification_date be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "91"]/ProductFormFeatureDescription`.
4. **LET**certifier_credentials be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "93"]/ProductFormFeatureDescription`.
5. **LET**certifier_report be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "94"]/ProductFormFeatureDescription`.
6. **LET**epub_accessibility_10 be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "02"]`**OR** calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "03"]`.
7. **LET**epub_accessibility_11 be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "04"]`.
8. **LET**level_a be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "84"]`**OR** calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "02"]`.
9. **LET**level_aa be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "85"]`**OR** calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "03"]`.
10. **LET**level_aaa be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "86"]`.
11. **LET**lia_compliant be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "01"]`.
12. **LET**wcag_20 be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "80"]`**OR** calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "02"]`**OR** calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "03"]`.
13. **LET**wcag_21 be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "81"]`.
14. **LET**wcag_22 be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "82"]`.

#### 3.2.3 Instructions
[](#conformance-instructions)

1. **IF** ((epub_accessibility_10**OR**epub_accessibility_11**OR**wcag_20**OR**wcag_21**OR**wcag_22) **AND** (level_a**OR**level_aa**OR**level_aaa)) **OR**lia_compliant:**THEN**

  1. **IF**level_aaa:**THEN** display `"This publication exceeds accepted accessibility standards"`[ID: conformance-aaa].
  2. **ELSE IF**level_aa**OR**lia_compliant:**THEN** display `"This publication meets accepted accessibility standards"`[ID: conformance-aa].
  3. **ELSE IF**level_a:**THEN** display `"This publication meets minimum accessibility standards"`[ID: conformance-a].

2. **ELSE**:**THEN** display `"No information is available"`[ID: conformance-no].
3. **IF**certifier is **NOT** empty:**THEN**

  - display `"The publication was certified by "`[ID: conformance-certifier]
  - display certifier.

4. **IF**certifier_credentials is **NOT** empty:**THEN**

  - display `"The certifier's credential is"`[ID: conformance-certifier-credentials]
  - display certifier_credentials as link **IF**certifier_credentials is an URL.

5. Note

The instructions from here on define the output for the detailed conformance information. Refer to the [Detailed Conformance section](../../guidelines/#detailed-conformance-information) in the guidelines for more information on how to present these strings.**IF**epub_accessibility_10**OR**epub_accessibility_11**OR**wcag_20**OR**wcag_21**OR**wcag_22**OR**level_aaa**OR**level_aa**OR**level_a:**THEN** display `"This publication claims to meet"`[ID: conformance-details-claim].
6. **IF**epub_accessibility_10:**THEN** display `" EPUB Accessibility 1.0"`[ID: conformance-details-epub-accessibility-1-0].
7. **ELSE IF**epub_accessibility_11:**THEN** display `" EPUB Accessibility 1.1"`[ID: conformance-details-epub-accessibility-1-1].
8. **IF**wcag_22:**THEN** display `" WCAG 2.2"`[ID: conformance-details-wcag-2-2].
9. **ELSE IF**wcag_21:**THEN** display `" WCAG 2.1"`[ID: conformance-details-wcag-2-1].
10. **ELSE IF**wcag_20:**THEN** display `" WCAG 2.0"`[ID: conformance-details-wcag-2-0].
11. **IF**level_aaa:**THEN** display `" Level AAA"`[ID: conformance-details-level-aaa].
12. **ELSE IF**level_aa:**THEN** display `" Level AA"`[ID: conformance-details-level-aa].
13. **ELSE IF**level_a:**THEN** display `" Level A"`[ID: conformance-details-level-a].
14. **IF**certification_date:**THEN**

  - display `"The publication was certified on"`[ID: conformance-details-certification-info]
  - display certification_date.

15. **IF**certifier_report:**THEN**

  - display `"For more information refer to the certifier's report"`[ID: conformance-details-certifier-report] as a named link with certifier_report as the URL used.

### 3.3 Navigation
[](#navigation)

This technique relates to the [Navigation accessibility display field](../../guidelines/#navigation).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.
#### 3.3.1 Understanding the variables
[](#understanding-the-variables-3)

**index_navigation**
: If true it indicates that the [code 12 of codelist 196](https://ns.editeur.org/onix/en/196/12) (Index navigation) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is an index that provides direct (eg hyperlinked) access to uses of the index terms in the document body.

**next_previous_structural_navigation**
: If true it indicates that the [code 29 of codelist 196](https://ns.editeur.org/onix/en/196/29) (Next / Previous structural navigation) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that all levels of heading and other structural elements of the content are correctly marked up and (if applicable) numbered, to enable fast next heading / previous heading, next chapter / previous chapter navigation without returning to the table of contents.

**page_navigation**
: If true it indicates that the [code 19 of codelist 196](https://ns.editeur.org/onix/en/196/19) (Print-equivalent page numbering) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that in the publication contains references to the page numbering of an equivalent printed product.

**table_of_contents_navigation**
: If true it indicates that the [code 11 of codelist 196](https://ns.editeur.org/onix/en/196/11) (Table of contents navigation) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a Table of Contents in the publication that allows direct (eg hyperlinked) access to all levels of text organization above individual paragraphs (eg to all sections and subsections) and to all tables, figures, illustrations etc.
#### 3.3.2 Variables setup
[](#variables-setup-3)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**index_navigation be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "12"]`.
3. **LET**next_previous_structural_navigation be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "29"]`.
4. **LET**page_navigation be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "19"]`.
5. **LET**table_of_contents_navigation be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "11"]`.

#### 3.3.3 Instructions
[](#navigation-instructions)

1. **IF**table_of_contents_navigation**OR**index_navigation**OR**page_navigation**OR**next_previous_structural_navigation:

  1. **IF**table_of_contents_navigation:**THEN** display `"Table of contents"`[ID: navigation-toc].
  2. **IF**index_navigation:**THEN** display `"Index"`[ID: navigation-index].
  3. **IF**page_navigation:**THEN** display `"Go to page"`[ID: navigation-page-navigation].
  4. **IF**next_previous_structural_navigation:**THEN** display `"Headings"`[ID: navigation-structural].

2. **ELSE** either omit this display field if metadata is missing or display `"No information is available"`[ID: navigation-no-metadata]. 

### 3.4 Rich content
[](#rich-content)

This technique relates to the [Rich content accessibility display field](../../guidelines/#rich-content).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.
#### 3.4.1 Understanding the variables
[](#understanding-the-variables-4)

**charts_diagrams_as_non_graphical_data**
: If true it indicates that the [code 16 of codelist 196](https://ns.editeur.org/onix/en/196/16) (Visualized data also available as non-graphical data) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that all data presented in a visual format (graph, chart, etc) has an alternative non-graphical presentation of the same data.

**chemical_formula_as_mathml**
: If true it indicates that the [code 34 of codelist 196](https://ns.editeur.org/onix/en/196/34) (Accessible chemistry content as MathML) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the chemical formulae are presented using MathML and works with compatible assistive technology.

**closed_captions**
: If true it indicates that the [code V210 of codelist 175](https://ns.editeur.org/onix/en/175/V210) (Closed captions) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication contains videos with closed captions or subtitles.

**contains_math_formula**
: If true it indicates that the [code 48 of codelist 81](https://ns.editeur.org/onix/en/81/48) (Mathematical content) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the publication contains mathematical notation, equations, formulae.

**full_alternative_textual_descriptions**
: If true it indicates that the [code 15 of codelist 196](https://ns.editeur.org/onix/en/196/15) (Full alternative textual description) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that a full alternative textual description has been supplied for all of the graphs, charts, diagrams, or figures necessary to understand the content.

**math_formula_as_latex**
: If true it indicates that the [code 35 of codelist 196](https://ns.editeur.org/onix/en/196/35) (Accessible math content as LaTeX) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the chemical formulae are presented using LaTeX and works with compatible assistive technology.

**math_formula_as_mathml**
: If true it indicates that the [code 17 of codelist 196](https://ns.editeur.org/onix/en/196/17) (Accessible math content as MathML) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that all mathematical content is presented using MathML and works with compatible assistive technology.

**open_captions**
: If true it indicates that the [code V211 of codelist 175](https://ns.editeur.org/onix/en/175/V211) (Open captions) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication contains videos with ‘burnt-in’ or hard captions or subtitles.

**short_textual_alternative_images**
: If true it indicates that the [code 14 of codelist 196](https://ns.editeur.org/onix/en/196/14) (Short alternative textual descriptions) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that all or substantially all non-text content has short alternative (textual) descriptions, usually provided via alt attributes.

**transcript**
: If true it indicates that the [code V212 of codelist 175](https://ns.editeur.org/onix/en/175/V212) (Transcript) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the publication contains full transcript of audio and audiovisual content.
#### 3.4.2 Variables setup
[](#variables-setup-4)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**charts_diagrams_as_non_graphical_data be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "16"]`.
3. **LET**chemical_formula_as_mathml be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "34"]`.
4. **LET**closed_captions be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[ProductFormDetail = "V210"]`.
5. **LET**contains_math_formula be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[PrimaryContentType = "48" or ContentType = "48"] `.
6. **LET**full_alternative_textual_descriptions be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "15"]`.
7. **LET**math_formula_as_latex be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "35"]`.
8. **LET**math_formula_as_mathml be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "17"]`.
9. **LET**open_captions be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[ProductFormDetail = "V211"]`.
10. **LET**short_textual_alternative_images be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "14"]`.
11. **LET**transcript be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[ProductFormDetail = "V212"]`.

#### 3.4.3 Instructions
[](#rich-content-instructions)

1. **IF**math_formula_as_mathml:**THEN** display `"Math as MathML"`[ID: rich-content-accessible-math-as-mathml].
2. **ELSE IF**math_formula_as_latex:**THEN** display `"Math as LaTeX"`[ID: rich-content-accessible-math-as-latex].
3. **ELSE IF**contains_math_formula**AND**short_textual_alternative_images:**THEN** display `"Text descriptions of math are provided"`[ID: rich-content-accessible-math-described].
4. **IF**chemical_formula_as_mathml:**THEN** display `"Chemical formulas in MathML"`[ID: rich-content-accessible-chemistry-as-mathml].
5. **IF**charts_diagrams_as_non_graphical_data**OR**full_alternative_textual_descriptions:**THEN** display `"Information-rich images are described by extended descriptions"`[ID: rich-content-extended].
6. **IF**closed_captions:**THEN** display `"Videos have closed captions"`[ID: rich-content-closed-captions].
7. **IF**open_captions:**THEN** display `"Videos have open captions"`[ID: rich-content-open-captions].
8. **IF**transcript:**THEN** display `"Transcript(s) provided"`[ID: rich-content-transcript].
9. **IF****NOT** (math_formula_as_mathml**OR**math_formula_as_latex**OR** (contains_math_formula**AND**short_textual_alternative_images) **OR**chemical_formula_as_mathml**OR**charts_diagrams_as_non_graphical_data**OR**full_alternative_textual_descriptions**OR**closed_captions**OR**open_captions**OR**transcript):**THEN** either omit this display field if metadata is missing or display `"No information is available"`[ID: rich-content-unknown].

### 3.5 Hazards
[](#hazards)

This technique relates to the [Hazards accessibility display field](../../guidelines/#hazards).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.
#### 3.5.1 Understanding the variables
[](#understanding-the-variables-5)

**flashing_hazard**
: If true it indicates that the [code 13 of codelist 143](https://ns.editeur.org/onix/en/143/13) (WARNING - Flashing hazard) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the product has a flashing hazard which must be displayed.

**motion_simulation_hazard**
: If true it indicates that the [code 17 of codelist 143](https://ns.editeur.org/onix/en/143/17) (WARNING - Motion simulation hazard) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the product has a motion simulation hazard which must be displayed.

**no_flashing_hazards**
: If true it indicates that the [code 14 of codelist 143](https://ns.editeur.org/onix/en/143/14) (No flashing hazard warning necessary) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the ONIX record confirming there are no flashing hazards associated with this product.

**no_hazards_or_warnings_confirmed**
: If true it indicates that the [code 00 of codelist 143](https://ns.editeur.org/onix/en/143/00) (No known hazards or warnings) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the ONIX record confirming there are no associated hazard warnings with this product.

**no_motion_hazards**
: If true it indicates that the [code 18 of codelist 143](https://ns.editeur.org/onix/en/143/18) (No motion simulation hazard warning necessary) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the ONIX record confirming there are no motion simulation hazards associated with this product.

**no_sound_hazards**
: If true it indicates that the [code 16 of codelist 143](https://ns.editeur.org/onix/en/143/16) (No sound hazard warning necessary) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means there is a positive indication in the ONIX record confirming there are no sound hazards associated with this product.

**sound_hazard**
: If true it indicates that the [code 15 of codelist 143](https://ns.editeur.org/onix/en/143/15) (WARNING - Sound hazard) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that there is a positive indication that the product has a sound hazard which must be displayed.

**unknown_if_contains_hazards**
: If true it indicates that the [code 08 of codelist 196](https://ns.editeur.org/onix/en/196/08) (Unknown accessibility) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the product has not been assessed for hazards and there is no information about potential hazards.
#### 3.5.2 Variables setup
[](#variables-setup-5)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**flashing_hazard be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "12" and ProductFormFeatureValue = "13"]`.
3. **LET**motion_simulation_hazard be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "12" and ProductFormFeatureValue = "17"]`.
4. **LET**no_flashing_hazards be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "12" and ProductFormFeatureValue = "14"]`.
5. **LET**no_hazards_or_warnings_confirmed be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "12" and ProductFormFeatureValue = "00"]`.
6. **LET**no_motion_hazards be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "12" and ProductFormFeatureValue = "18"]`.
7. **LET**no_sound_hazards be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "12" and ProductFormFeatureValue = "16"]`.
8. **LET**sound_hazard be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "12" and ProductFormFeatureValue = "15"]`.
9. **LET**unknown_if_contains_hazards be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "08"]`.

#### 3.5.3 Instructions
[](#hazards-instructions)

1. **IF**no_hazards_or_warnings_confirmed**OR** (no_flashing_hazards**AND**no_motion_hazards**AND**no_sound_hazards):**THEN** display `"No hazards"`[ID: hazards-none].
2. **ELSE IF**flashing_hazard**OR**motion_simulation_hazard**OR**sound_hazard:**THEN**

  1. **IF**flashing_hazard:**THEN** display `"Flashing content"`[ID: hazards-flashing].
  2. **IF**motion_simulation_hazard:**THEN** display `"Motion simulation"`[ID: hazards-motion].
  3. **IF**sound_hazard:**THEN** display `"Sounds"`[ID: hazards-sound].

3. **ELSE IF**unknown_if_contains_hazards:**THEN** display `"The presence of hazards is unknown"`[ID: hazards-unknown].
4. **ELSE** display `"No information is available"`[ID: hazards-no-metadata]. NoteThis display field can be hidden if metadata is missing.

### 3.6 Accessibility summary
[](#accessibility-summary)

This technique relates to the [Accessibility summary accessibility display field](../../guidelines/#accessibility-summary).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.Note Being human-written, the accessibility summary and addendum will appear in the original language of the publication. Therefore it is necessary of take care of setting up the correct language tag information. NoteAccessibility summary existed when no system exposed the computed accessibility metadata. With more and more systems displaying this information, most of the accessibility summary may be redundant. It may be advised to display only the accessibility addendum.
#### 3.6.1 Understanding the variables
[](#understanding-the-variables-6)

**accessibility_addendum**
: Returns the description of [code 92 of codelist 196](https://ns.editeur.org/onix/en/196/92) (Accessibility addendum) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This means there is a human-written text containing a short addendum to the accessibility detail of the product. It contains precise information that the publisher could not express with the other's codes.

**accessibility_summary**
: Returns the description of [code 00 of codelist 196](https://ns.editeur.org/onix/en/196/00) (Accessibility summary) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This means there is a human-written text containing a short explanatory summary of the accessibility of the product or the URL of a web page comprising such a summary. Summarizes the already existent information and may add information that the publisher could not express with the other codes.

**known_limited_accessibility**
: Returns the description of [code 09 of codelist 196](https://ns.editeur.org/onix/en/196/09) (Inaccessible, or known limited accessibility) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This means there is a human-written text containing details of and reasons for limitations on accessibility of an ebook.

**lang_attribute_accessibility_addendum**
: Returns the lang attribute of the node containing the accessibility_addendum, or the lang attribute of the nearest ancestor.

This is the language code in which the text of the Accessibility addendum was written.

**lang_attribute_accessibility_summary**
: Returns the lang attribute of the node containing the accessibility_summary, or the lang attribute of the nearest ancestor.

This is the language code in which the text of the Accessibility summary was written.

**lang_known_limited_accessibility**
: Returns the lang attribute of the node containing the known_limited_accessibility, or the lang attribute of the nearest ancestor.

This is the language code in which the text of the Inaccessible, or known limited accessibility was written.

**language_of_text**
: Returns the value of nearest [code 01 of codelist 22](https://ns.editeur.org/onix/en/22/01) (Language of text) if present in the ONIX record, otherwise if false it means that the metadata is not present.

This indicates the main language of the content and therefore the most probable language of accessibility summary and addendum.
#### 3.6.2 Variables setup
[](#variables-setup-6)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**accessibility_addendum be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "92"]/ProductFormFeatureDescription`.
3. **LET**accessibility_summary be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "00"]/ProductFormFeatureDescription`.
4. **LET**known_limited_accessibility be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "09"]/ProductFormFeatureDescription`.
5. **LET**lang_attribute_accessibility_addendum be the value extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "92"]/ProductFormFeatureDescription/(@lang|ancestor::*/@lang)[last()]`.
6. **LET**lang_attribute_accessibility_summary be the value extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "00"]/ProductFormFeatureDescription/(@lang|ancestor::*/@lang)[last()]`.
7. **LET**lang_known_limited_accessibility be the value extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "09"]/ProductFormFeatureDescription/(@lang|ancestor::*/@lang)[last()]`.
8. **LET**language_of_text be the value of the node extracted from onix, using the xpath `/ONIXMessage/Product/DescriptiveDetail/Language[LanguageRole="01"]/LanguageCode`.

#### 3.6.3 Instructions
[](#accessibility-summary-instructions)

1. **IF**lang_attribute_accessibility_addendum is **NOT** empty:**THEN****LET**language_accessibility_addendum be the value of lang_attribute_accessibility_addendum.
2. **ELSE****LET**language_accessibility_addendum be the value of language_of_text. 
3. **IF**lang_known_limited_accessibility is **NOT** empty:**THEN****LET**language_known_limited_accessibility be the value of lang_known_limited_accessibility.
4. **ELSE****LET**language_known_limited_accessibility be the value of language_of_text. 
5. **IF**lang_attribute_accessibility_summary is **NOT** empty:**THEN****LET**language_accessibility_summary be the value of lang_attribute_accessibility_summary.
6. **ELSE****LET**language_accessibility_summary be the value of language_of_text. 
7. **IF**known_limited_accessibility is **NOT** empty:**THEN** display the content of known_limited_accessibility with language_known_limited_accessibility as language.
8. **IF**accessibility_addendum is **NOT** empty:**THEN** display the content of accessibility_addendum with language_accessibility_addendum as language.
9. **ELSE IF**accessibility_summary is **NOT** empty:**THEN** display the content of accessibility_summary with language_accessibility_summary as language.
10. **ELSE** either omit this display field if metadata is missing or display `"No information is available"`[ID: accessibility-summary-no-metadata]. 

### 3.7 Legal considerations
[](#legal-considerations)[Issue 350](https://github.com/w3c/publ-a11y/issues/350): Feedback requested on exceptions and exemptions from publishers [a11y-display-guide](https://github.com/w3c/publ-a11y/issues/?q=is%3Aissue+is%3Aopen+label%3A%22a11y-display-guide%22)

We are actively seeking comments on this "legal consideration" section. If you are a publisher, we want your feedback! Please visit the GitHub Issue tracking linked above to leave a comment.

This technique relates to the [Legal considerations accessibility display field](../../guidelines/#legal-considerations).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.
#### 3.7.1 Understanding the variables
[](#understanding-the-variables-7)

**eaa_exception_disproportionate_burden**
: If true it indicates that the [code 76 of codelist 196](https://ns.editeur.org/onix/en/196/76) (EAA exception 2 – Disproportionate burden) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the digital product falls under European Accessibility Act exception for Disproportionate burden (as defined by current regulations). The product may not have to comply with requirements of the EAA if doing so would financially overburden the publisher.

**eaa_exception_fundamental_modification**
: If true it indicates that the [code 77 of codelist 196](https://ns.editeur.org/onix/en/196/77) (EAA exception 3 – Fundamental modification) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the digital product falls under European Accessibility Act exception for Fundamental modification (as defined by current regulations). The product may not have to comply with requirements of the EAA if doing so requires a fundamental modification of the nature of the product or service.

**eaa_exemption_micro_enterprises**
: If true it indicates that the [code 75 of codelist 196](https://ns.editeur.org/onix/en/196/75) (EEA exception 1 – Micro-enterprises) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the digital product falls under European Accessibility Act exemption for Micro-enterprises (as defined by current regulations). The product may not have to comply with requirements of the EAA if the publisher is a micro-enterprise.
#### 3.7.2 Variables setup
[](#variables-setup-7)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**eaa_exception_disproportionate_burden be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "76"]`.
3. **LET**eaa_exception_fundamental_modification be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "77"]`.
4. **LET**eaa_exemption_micro_enterprises be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "75"]`.

#### 3.7.3 Instructions
[](#legal-considerations-instructions)

1. **IF**eaa_exemption_micro_enterprises**OR**eaa_exception_disproportionate_burden**OR**eaa_exception_fundamental_modification:**THEN** display `"Claims an accessibility exemption in some jurisdictions"`[ID: legal-considerations-exempt].
2. **ELSE** either omit this display field if metadata is missing or display `"No information is available"`[ID: legal-considerations-no-metadata]. 

### 3.8 Additional accessibility information
[](#additional-accessibility-information)

This technique relates to the [Additional accessibility information accessibility display field](../../guidelines/#additional-accessibility-information).

This algorithm takes the onix_record_as_text argument: a UTF-8 string representing the ONIX record.
#### 3.8.1 Understanding the variables
[](#understanding-the-variables-8)

**color_not_sole_means_of_conveying_information**
: If true it indicates that the [code 25 of codelist 196](https://ns.editeur.org/onix/en/196/25) (Use of color is not sole means of conveying information) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that for readers with color vision deficiency, use of color (eg in diagrams, graphs and charts, in prompts or on buttons inviting a response) is not the sole means of graphical distinction or of conveying information.

**dyslexia_readability**
: If true it indicates that the [code 24 of codelist 196](https://ns.editeur.org/onix/en/196/24) (Dyslexia readability) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the product has been specifically adapted or has features specifically to improve readability for dyslexic readers, for example specialized font, character and/or line spacing, justification and paragraph spacing, coloring and other options provided specifically to improve readability for dyslexic readers.

**high_contrast_between_foreground_and_background_audio**
: If true it indicates that the [code 27 of codelist 196](https://ns.editeur.org/onix/en/196/27) (Use of high contrast between foreground and background audio) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that foreground audio content (eg voice) is presented with no or low background noise (eg ambient sounds, music), at least 20dB below the level of the foreground, or background noise can be switched off (eg via an alternative audio track). Brief and occasional sound effects may be as loud as foreground voice so long as they are isolated from the foreground.

**high_contrast_between_text_and_background**
: If true it indicates that the [code 26 of codelist 196](https://ns.editeur.org/onix/en/196/26) (Use of high contrast between text and background color) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that body text is presented with a contrast ratio of at least 4.5:1 (or 3:1 for large/heading text).

**sign_language**
: If true it indicates that the [code V213 of codelist 175](https://ns.editeur.org/onix/en/175/V213) (Sign language interpretation) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that a full signing of audio content of the product supplied with the video file.

**text_to_speech_hinting**
: If true it indicates that the [code 21 of codelist 196](https://ns.editeur.org/onix/en/196/21) (Text-to-speech hinting provided) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that text-to-speech has been optimized through provision of PLS lexicons, SSML or CSS Speech synthesis hints or other speech synthesis markup languages or hinting.

**ultra_high_contrast_between_text_and_background**
: If true it indicates that the [code 37 of codelist 196](https://ns.editeur.org/onix/en/196/37) (Use of ultra-high contrast between text foreground and background) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that body text is presented with a contrast ratio of at least 7:1 (or 4.5:1 for large/heading text).

**visible_page_numbering**
: If true it indicates that the [code E205 of codelist 175](https://ns.editeur.org/onix/en/175/E205) (Visible page numbering) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that the e-publication (mostly in the case of a fixed-format) contains visible page numbers.

**without_background_sounds**
: If true it indicates that the [code A312 of codelist 175](https://ns.editeur.org/onix/en/175/A312) (Without background sounds) is present in the ONIX record, otherwise if false it means that the metadata is not present.

This means that pre-recorded audiobook narration does not contain any background sounds, including music, sound effects, etc, though music and effects may be present if isolated from the speech (ie the sounds do not overlap).
#### 3.8.2 Variables setup
[](#variables-setup-8)

1. **LET**onix be the result of calling [preprocessing](#preprocessing) given onix_record_as_text.
2. **LET**color_not_sole_means_of_conveying_information be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "25"]`.
3. **LET**dyslexia_readability be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "24"]`.
4. **LET**high_contrast_between_foreground_and_background_audio be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "27"]`.
5. **LET**high_contrast_between_text_and_background be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "26"]`.
6. **LET**sign_language be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[ProductFormDetail = "V213"]`.
7. **LET**text_to_speech_hinting be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "21"]`.
8. **LET**ultra_high_contrast_between_text_and_background be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType = "09" and ProductFormFeatureValue = "37"]`.
9. **LET**visible_page_numbering be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[ProductFormDetail = "E205"]`.
10. **LET**without_background_sounds be the result of calling [check for node](#check-for-node) on onix, `/ONIXMessage/Product/DescriptiveDetail[ProductFormDetail = "A312"]`.

#### 3.8.3 Instructions
[](#instructions-8)

1. **IF**color_not_sole_means_of_conveying_information:**THEN** display `"Color is not the sole means of conveying information"`[ID: additional-accessibility-information-color-not-sole-means-of-conveying-information].
2. **IF**dyslexia_readability:**THEN** display `"Dyslexia readability"`[ID: additional-accessibility-information-dyslexia-readability].
3. **IF**high_contrast_between_foreground_and_background_audio:**THEN** display `"High contrast between foreground and background audio"`[ID: additional-accessibility-information-high-contrast-between-foreground-and-background-audio].
4. **IF**high_contrast_between_text_and_background:**THEN** display `"High contrast between text and background"`[ID: additional-accessibility-information-high-contrast-between-text-and-background].
5. **IF**sign_language:**THEN** display `"Sign language"`[ID: additional-accessibility-information-sign-language].
6. **IF**text_to_speech_hinting:**THEN** display `"Text-to-speech hinting provided"`[ID: additional-accessibility-information-text-to-speech-hinting].
7. **IF**ultra_high_contrast_between_text_and_background:**THEN** display `"Ultra high contrast between text and background"`[ID: additional-accessibility-information-ultra-high-contrast-between-text-and-background].
8. **IF**visible_page_numbering:**THEN** display `"Visible page numbering "`[ID: additional-accessibility-information-visible-page-numbering].
9. **IF**without_background_sounds:**THEN** display `"Without background sounds"`[ID: additional-accessibility-information-without-background-sounds].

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

[↑](#title)