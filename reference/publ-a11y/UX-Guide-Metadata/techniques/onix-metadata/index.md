---
source: publ-a11y
path: UX-Guide-Metadata/techniques/onix-metadata/index.html
type: general
---

Display Techniques for ONIX Accessibility Metadata 1.0
# Display Techniques for ONIX Accessibility Metadata 1.0

##  Final Community Group Report 27 September 2021

**Latest published version:**
: [https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/onix-metadata/](https://www.w3.org/publishing/a11y/UX-Guide-metadata/techniques/onix-metadata/)

**Latest editor's draft:**
: [https://w3c.github.io/publ-a11y/UX-Guide-Metadata/draft/techniques/onix-metadata/](https://w3c.github.io/publ-a11y/UX-Guide-Metadata/draft/techniques/onix-metadata/)

**Editor:**
: Gregorio Pellegrino ([Fondazione LIA](https://fondazionelia.org)) 

**Participate:**
: [GitHub w3c/publ-a11y](https://github.com/w3c/publ-a11y/)
: [File an issue](https://github.com/w3c/publ-a11y/issues/)
: [Commit history](https://github.com/w3c/publ-a11y/commits/main)
: [Pull requests](https://github.com/w3c/publ-a11y/pulls/)

[Copyright](https://www.w3.org/Consortium/Legal/ipr-notice#Copyright) © 2021 the Contributors to the Display Techniques for ONIX Accessibility Metadata 1.0 Specification, published by the [Publishing Community Group](https://www.w3.org/community/publishingcg/) under the [W3C Community Final Specification Agreement (FSA)](https://www.w3.org/community/about/agreements/fsa/). A human-readable [summary](https://www.w3.org/community/about/agreements/fsa-deed/) is available. 
## Abstract

## Status of This Document

 This specification was published by the [Publishing Community Group](https://www.w3.org/community/publishingcg/). It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the [W3C Community Final Specification Agreement (FSA)](https://www.w3.org/community/about/agreements/final/) other conditions apply. Learn more about [W3C Community and Business Groups](https://www.w3.org/community/). 

[GitHub Issues](https://github.com/w3c/publ-a11y/issues/) are preferred for discussion of this specification. 
## 1. ONIX Metadata[](#onix-metadata)
Note

 Other techniques for implementing EPUB accessibility metadata are available: [Display Techniques for Displaying Accessibility Metadata](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#techniques)Note

 This document provides techniques for meeting the guidelines of the [User Experience Guide for Displaying Accessibility Metadata](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/). It provides practical examples for extracting information from the ONIX metadata for showing it to the end users. Note

 ONIX messages describe products for the global book supply chain and will be sent from publisher or creator of the epub or digital books with full audio to those who will make the products available for sale, lending or subscription. These platforms may not yet have the actual files, as they may not yet be ready, or may only choose to list them for sale if they have certain accessibility features. ONIX also only describes a product, it cannot describe the features of the reading systems on which a product may be accessed. It is important to use ONIX metadata as a complement to the accessibility data embedded within the publication itself, if describing accessible books, books with full audio and related products for the global book supply chain. An ONIX file can be used to display accessibility information in advance of publication or when you do not have access to the metadata in the digital file itself. Some accessibility information may only be available when you have access to the file itself. If you are unfamiliar with ONIX, then there is more documentation available from [EDItEUR.org](https://www.editeur.org/83/Overview/). Note

 ONIX does not have a 1:1 mapping with EPUB accessibility metadata. As some accessibility assertions are posed differently between the two mechanisms, direct mapping between the two may not always be possible. The [EPUB to ONIX crosswalk](http://www.a11ymetadata.org/the-specification/metadata-crosswalk/) outlines the current high degree of overlap in metadata and will be updated as these two specifications evolve. It is important to note that ONIX 3.0 includes a number of new accessibility metadata codes, some of which may not be expressible in earlier versions of ONIX. 
### 1.1 ONIX record examples[](#onix-record-examples)

#### 1.1.1 ONIX record describing an EPUB[](#onix-record-describing-an-epub)

Here is an example of an ONIX record (version 3.0), which will be used as a reference point for the following examples on EPUB accessibility metadata: the results of the XPath shown are based on this example.[Example 1](#onix-example-1)

```
<?xml version="1.0" encoding="UTF-8"?>
<ONIXMessage xmlns="http://ns.editeur.org/onix/3.0/reference" release="3.0">
    <Header>...</Header>
    <Product>
        <RecordReference>123456789</RecordReference>
        <NotificationType>01</NotificationType>
        <ProductIdentifier>
            <ProductIDType>03</ProductIDType>
            <IDValue>9780000000000</IDValue>
        </ProductIdentifier>
        <ProductIdentifier>
            <ProductIDType>15</ProductIDType>
            <IDValue>9780000000000</IDValue>
        </ProductIdentifier>
        <DescriptiveDetail>
            <ProductComposition>00</ProductComposition>
            <ProductForm>ED</ProductForm>
            <ProductFormDetail>E101</ProductFormDetail>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>00</ProductFormFeatureValue>
                <ProductFormFeatureDescription>
                    This publication includes mark-up to enable accessibility and compatibility with assistive technology. Images, audio, and video in the publication are well-described in conformance with WCAG 2.0 A.
                </ProductFormFeatureDescription>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>03</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>10</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>11</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>13</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>14</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>20</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>22</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>12</ProductFormFeatureType>
                <ProductFormFeatureValue>14</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>12</ProductFormFeatureType>
                <ProductFormFeatureValue>16</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>12</ProductFormFeatureType>
                <ProductFormFeatureValue>18</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>12</ProductFormFeatureType>
                <ProductFormFeatureValue>20</ProductFormFeatureValue>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>94</ProductFormFeatureValue>
                <ProductFormFeatureDescription>http://www.certifier.com/</ProductFormFeatureDescription>
            </ProductFormFeature>
            <ProductFormFeature>
                <ProductFormFeatureType>09</ProductFormFeatureType>
                <ProductFormFeatureValue>94</ProductFormFeatureValue>
                <ProductFormFeatureDescription>http://www.example.com/a11y/report/9780000000001</ProductFormFeatureDescription>
            </ProductFormFeature>
            <PrimaryContentType>10</PrimaryContentType>
            <EpubTechnicalProtection>03</EpubTechnicalProtection>
            <EpubUsageConstraint>
                <EpubUsageType>04</EpubUsageType>
                <EpubUsageStatus>02</EpubUsageStatus>
            </EpubUsageConstraint>
            <TitleDetail>...</TitleDetail>
            <Contributor>...</Contributor>
            <Extent>...</Extent>
            <Subject>...</Subject>
        </DescriptiveDetail>
        <CollateralDetail>...</CollateralDetail>
        <PublishingDetail>...</PublishingDetail>
        <RelatedMaterial>...</RelatedMaterial>
        <ProductSupply>...</ProductSupply>
    </Product>
</ONIXMessage>
```

#### 1.1.2 ONIX record describing an audiobook[](#onix-record-describing-an-full-audio-book-here-is-an-example-of-an-onix-record-version-3.0-for-describing-a-full-audio-book)

Here is an example of an ONIX record (version 3.0) for describing an audiobook, which will be used as a reference point for the some of the following examples on EPUB accessibility metadata: the results of the XPath shown are based on this example.[Example 2](#onix-example-2)

```
<?xml version="1.0" encoding="UTF-8"?>
<ONIXMessage xmlns="http://ns.editeur.org/onix/3.0/reference" release="3.0">
    <Header>...</Header>
    <Product>
        <RecordReference>123456789</RecordReference>
        <NotificationType>01</NotificationType>
        <ProductIdentifier>
            <ProductIDType>03</ProductIDType>
            <IDValue>0000000000000</IDValue>
        </ProductIdentifier>
        <DescriptiveDetail>
            <ProductComposition>00</ProductComposition>
            <ProductForm>AO</ProductForm>
            <PrimaryContentType>01</PrimaryContentType>
            ...
            <TitleDetail>...</TitleDetail>
            <Contributor>...</Contributor>
            <Extent>...</Extent>
            <Subject>...</Subject>
        </DescriptiveDetail>
        <CollateralDetail>...</CollateralDetail>
        <PublishingDetail>...</PublishingDetail>
        <RelatedMaterial>...</RelatedMaterial>
        <ProductSupply>...</ProductSupply>
    </Product>
</ONIXMessage>
```

## 2. Techniques[](#techniques)

### 2.1 Screen Reader Friendly[](#screen-reader-friendly)

**Value**: *Yes* / *No* / *Unknown*

This technique relates to [Screen Reader Friendly principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#screen-reader-friendly).

This information can be retrieved from ONIX [List 81](https://ns.editeur.org/onix/en/81); Code: 10 combined with [code list 196](https://ns.editeur.org/onix/en/196); Code: 10 means all text is actual text.Note

[List 81](https://ns.editeur.org/onix/en/81); Code: 10 on its own (without [List 196](https://ns.editeur.org/onix/en/196); Code: 10) admits the possibility that the ‘text’ is inaccessible because it is an image of text. 
#### 2.1.1 Example 1.1[](#example-1.1)

##### 2.1.1.1 XPath[](#xpath-1.1)

This field is true if the both XPath elements exist:[Example 3](#code-example-1.1)

```
//Product/DescriptiveDetail/PrimaryContentType[text()="10"] and
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="10"]
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.1.1.2 UI[](#ui-1)

Screen Reader Friendly: Yes
### 2.2 Full Audio[](#full-audio)

**Values**: *Yes / (if No - Omit this section)*

This technique relates to [Full Audio principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#full-audio).

If the publication is based on text with synchronized audio, this information can be retrieved from ONIX [code list: 196](https://ns.editeur.org/onix/en/196); Code: 20: Synchronised pre-recorded audio.

If the publication is audio-only (e.g. audiobook), this information can be retrieved from ONIX [code list 81](https://ns.editeur.org/onix/en/81); Code: 01: Audiobook.
#### 2.2.1 Example 2.1[](#example-2.1)

##### 2.2.1.1 XPath[](#xpath-2.1)

If the following XPath returns at least one result:[Example 4](#code-example-2.1)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="20"]
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.2.1.2 UI[](#ui-2.1)

Full Audio: Yes
#### 2.2.2 Example 2.2[](#example-2.2)

##### 2.2.2.1 XPath[](#xpath-2.2)

This field is true if the XPath returns one element for:[Example 5](#code-example-2.2)

```
//Product/DescriptiveDetail/PrimaryContentType[text()="01"]
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 2](#onix-example-2).
##### 2.2.2.2 UI[](#ui-2.2)

Full Audio: Yes
### 2.3 Accessibility Summary[](#accessibility-summary)

**Value**: Textual Data from metadata

This technique relates to [Accessibility Summary principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#accessibility-summary).

This information can be retrieved from ONIX [code list: 196](https://ns.editeur.org/onix/en/196); Code: 00: Accessibility Summary.
#### 2.3.1 Example 3.1[](#example-3.1)

##### 2.3.1.1 XPath[](#xpath-3.1)

The value can be retrieved using XPath:[Example 6](#code-example-3.1)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="00"]/ProductFormFeatureDescription/text()
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.3.1.2 UI[](#ui-3)

Accessibility Summary:

This publication includes markup to enable accessibility and compatibility with assistive technology. Images, audio, and video in the publication are well-described in conformance with WCAG 2.0 A.
### 2.4 Accessibility Conformance[](#accessibility-conformance)

**Value**: Textual Link based on Metadata

This technique relates to [Accessibility Conformance principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#accessibility-conformance).

- For EPUB Accessibility, WCAG-A: [List: 196](https://ns.editeur.org/onix/en/196); Code: 02: EPUB Accessibility Specification 1.0 A
- For EPUB Accessibility, WCAG-AA: [List: 196](https://ns.editeur.org/onix/en/196); Code: 03: EPUB Accessibility Specification 1.0 AA
- For EPUB Accessibility, WCAG-AAA: Not available in ONIX.

#### 2.4.1 Example 4.1[](#example-4.1)

##### 2.4.1.1 XPath[](#xpath-4.1)

If the following XPath returns at least one result:[Example 7](#code-example-4.1)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="02"]
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.4.1.2 UI[](#ui-4.1)

Accessibility Conformance: EPUB Accessibility, WCAG-A
#### 2.4.2 Example 4.2[](#example-4.2)

##### 2.4.2.1 XPath[](#xpath-4.2)

If the following XPath returns at least one result:[Example 8](#code-example-4.2)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="03"] returns at least one result
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.4.2.2 UI[](#ui-4.2)

Accessibility Conformance: EPUB Accessibility, WCAG-AA
### 2.5 Certified By[](#certified-by)

**Value**: Textual Data from metadata

This technique relates to [Certified By principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#certified-by).

[List: 196](https://ns.editeur.org/onix/en/196); Code: 93: Compliance certification by
#### 2.5.1 Example 5.1[](#example-5.1)

##### 2.5.1.1 XPath[](#xpath-5.1)

The value can be retrieve using XPath:[Example 9](#code-example-5.1)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="93"]/ProductFormFeatureDescription/text()
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.5.1.2 UI[](#ui-5.1)

Certified By: [http://www.certifier.com/](http://www.certifier.com/)Note

*(Clickable URI to web page belonging to the organisation responsible for compliance testing and certification of the product)*
### 2.6 Certifier Credential[](#certifier-credential)

**Value**: Potentially linked textual data from metadata

This technique relates to [Certifier Credential principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#certifier-credential).

Not available in ONIX
### 2.7 Certifier Report[](#certifier-report)

**Value**: Potentially linked textual data from metadata

This technique relates to [Certifier Report principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#certifier-report).

[List: 196](https://ns.editeur.org/onix/en/196); Code: 94: Compliance web page for detailed accessibility information

**Or**

If it is certified by a trusted intermediary, [List: 196](https://ns.editeur.org/onix/en/196); Code: 95: Trusted intermediary’s web page for detailed accessibility information

**Or**

If a publisher is self-certifying, [List: 196](https://ns.editeur.org/onix/en/196); Code: 96: Publisher’s web page for detailed accessibility information
#### 2.7.1 Example 6.1[](#example-6.1)

##### 2.7.1.1 XPath[](#xpath-6.1)

The value can be retrieve using XPath:[Example 10](#code-example-6.1.1)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="94"]/ProductFormFeatureDescription/text()
```
[Example 11](#code-example-6.1.2)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="95"]/ProductFormFeatureDescription/text()
```
[Example 12](#code-example-6.1.3)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="09" and ProductFormFeatureValue="96"]/ProductFormFeatureDescription/text()
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.7.1.2 UI[](#ui-6.1)

Certifier Report

[](http://www.example.com/a11y/report/9780000000001)[Example 13](#example-13)

*(Clickable Image to the URI of the report from metadata)*

*alt-text Report webpage*

*(Image here of checkmark with clipboard is just for reference feel free to choose your own image)*

**Or**[Example 14](#example-14)

Certifier Report: *Accessibility Report*

*(Clickable link to the URI of the report from metadata)*
### 2.8 Hazards[](#hazards)

**Values**: flashing, motion simulation, sound, no flashing, no motion simulation, no sound, none, or Unknown.

This technique relates to [Hazards principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#hazards).

ONIX uses a composite to indicate different hazards.

To list the presence or absence of hazards it is used the *ProductFormFeature* element, with *ProductFormFeatureType* equal to 12 (*"US CPSIA or other international hazard warning"*, from [code list 79](https://ns.editeur.org/onix/en/79)) and *ProductFormFeatureValue* from [code list 143](https://ns.editeur.org/onix/en/143).
#### 2.8.1 Example 7.1[](#example-7.1)

##### 2.8.1.1 XPath[](#xpath-7.1)

The value can be retrieve using XPath:[Example 15](#code-example-7.1)

```
//Product/DescriptiveDetail/ProductFormFeature[ProductFormFeatureType="12"]/ProductFormFeatureValue
```

For this example, this XPath was evaluated on the ONIX record presented in [EXAMPLE 1](#onix-example-1).
##### 2.8.1.2 UI[](#ui-7.1)

Hazard: no Flashing, no Sound, no Motion Simulation

(because *ProductFormFeature* with *ProductFormFeatureType* equal to 12 and *ProductFormFeatureValue*s equal to: 14, 16, 18)
### 2.9 All Accessibility Metadata[](#all-accessibility-metadata)

**Value**: Link to complete list of all metadata fields

This technique relates to [All Accessibility Metadata principle](https://www.w3.org/2021/09/UX-Guide-metadata-1.0/principles/#all-accessibility-metadata).

For a complete list of [ONIX accessibility metadata refer to the crosswalk.](http://www.a11ymetadata.org/the-specification/metadata-crosswalk/)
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

- The report icon used in [Example 6.1 UI](#ui-6.1) is [report by Bastian König](https://thenounproject.com/search/?q=report&i=231003) from the [Noun Project](https://thenounproject.com/)

[↑](#title)