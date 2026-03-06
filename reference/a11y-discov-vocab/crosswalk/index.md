---
source: a11y-discov-vocab
path: crosswalk/index.html
type: general
---

Digital Publishing - Accessibility Metadata Crosswalk

This document is designed to promote interoperability between different accessibility metadata standards and schemas by providing guidance on ways to map between terms used in various accessibility vocabularies.
## Foreword

Accessibility metadata can be provided in different ways:

- via the metadata inside the file of the digital product,
- via a system that maintains and produces bibliographic and supply chain metadata,
- via a system of mapping or ‘translation’ between 1 & 2, that is from the metadata inside the product file to the corresponding metadata in the bibliographic record (which may be supplemented by additional metadata),
- via a system of Master Data Management (MDM) containing shared production and distribution metadata.

Standards and schemas used in these different contexts may vary. This document provides information about ways to express accessibility information within the main standards used by the industry.

The crosswalk tables extends between the three standards that have different approaches and need to be mapped to each other: Schema.org, ONIX and MARC21.

The informative section provides links to standards resources. It includes additional standards beyond the ones presented in the crosswalk tables because some standards provide easy one-to-one mappings and displaying additional columns would make the tables more difficult to use.

This crosswalk is not intended to impose any kind of computer architecture on organizations but instead can serve as a guideline to compare various ways of communicating accessibility metadata.

The crosswalk is an important resource as not all parts of the accessibility metadata supply chain have access to information in all formats. Many organizations will not have access to the metadata inside digital files, which is primarily used by reading systems. Book distributors, resellers, online platforms, booksellers, librarians, educational institutions, and others will generally have access to the distributed bibliographic metadata in one or more forms, and not the metadata inside the files.

By offering a structured comparison of terms the crosswalk helps ensure that accessibility information is consistently described and discovered across platforms, making it easier for developers, content creators, and organizations to align their accessibility metadata.

Definitions are taken from the [Schema.org Accessibility Properties for Discoverability Vocabulary](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20241209/) unless otherwise noted (i.e. some are marked as being ONIX definitions).
## Information and references:

### EPUB resources

Schema definitions are found here: [https://www.w3.org/2021/a11y-discov-vocab/latest/](https://www.w3.org/2021/a11y-discov-vocab/latest/)

“`conformsTo`” term used in EPUB –drawn from [Dublin Core](http://www.dublincore.org/specifications/dublin-core/dcmi-terms/#terms-conformsTo).
### ONIX resources

[ONIX](https://www.editeur.org/83/Overview/) is an XML-based standard for rich book metadata, providing a consistent way for publishers, retailers and their supply chain partners to communicate a wide range of information about their products.

Within ONIX, most metadata relating to the accessibility of the product is carried in the `ProductFormFeature` data element. This uses [ONIX codelist 196](https://ns.editeur.org/onix/en/196/). Plus the metadata to express the access modes in the data element `ProductFormFeature` which uses [ONIX code list 81](https://ns.editeur.org/onix/en/81/).

To help metadata providers, EDItEUR provides two guidance documents:

- [Providing Accessibility metadata in ONIX](https://doi.org/10.4400/heiy)
- [Providing accessibility metadata in ONIX (advanced)](https://doi.org/10.4400/frib)

### MARC21 resources

[MARC 21 information](https://www.loc.gov/marc/bibliographic/)

[Fixed length fields (fixed fields) and variable length fields (very brief summary – fuller details)](https://www.loc.gov/marc/specifications/specrecstruc.html)

MARC 21 fixed field = 3 digit numeric code (except the Leader); no indicators, value in each position has a specific meaning.

MARC 21 variable length field = 3 digit numeric code; each field can have 2 indicators that signify different values; each field can have one or more subfields; convention to designate subfield = $ ; if no subfield, assume $a.

More detailed information about [MARC 21 field 341](https://www.loc.gov/marc/bibliographic/bd341.html), and [ MARC 21 field 532](https://www.loc.gov/marc/bibliographic/bd532.html).

Best practices and procedures for recording accessibility metadata in MARC 21 using the Schema.org Accessibility Properties for Discoverability Vocabulary (sapdv) and ONIX are still under development. Please be aware that future work may result in changes to the crosswalk, though it is expected such changes will be minimal and backwards compatible.

This crosswalk provides recommendations for MARC 21 fields appropriate for each accessibility metadata term. Cataloguing agencies can determine the correct syntax for expressing the metadata in that field.

Currently `certifierReport` uses [MARC 21 field 856](https://www.loc.gov/marc/bibliographic/bd856.html) since [ MARC 21 field 532](https://www.loc.gov/marc/bibliographic/bd532.html) does not currently include a subfield to hold a URL. There is a proposal submitted to include this in the future.
### UNIMARC resources

[UNIMARC 231i (pdf file)](https://cdn.ifla.org/wp-content/uploads/U_B_231_update2021_ONLINE_FINAL-1.pdf
				) offers a easy mapping to ONIX 196. Some references may be best described by other UNIMARC codes.
### RWPM resources

Readium Web Publication Manifest (RWPM) is a JSON-based document meant to represent and distribute publications over HTTPS. It is the primary exchange format used in the Readium Architecture and serves as the main building block for OPDS 2.0.

[RWPM accessibility information schema](https://github.com/readium/webpub-manifest/blob/master/schema/a11y.schema.json) is mainly derived from the Schema.org Accessibility Properties for Discoverability Vocabulary, facilitating one to one mapping. 
## Properties from Dublin Core

### Conformance declarations

The following table provides a crosswalk between the properties defined in the [EPUB Accessibility specification](https://www.w3.org/TR/epub-a11y-11) [[EPUB-A11Y-11]] and the equivalents defined metadata standards [[ONIX]], MARC 21.

| Definition | EPUB | ONIX | MARC 21 Fields | EPUB to MARC 21 | ONIX to MARC 21 using EPUB Vocabulary | ONIX to MARC 21 using ONIX Codes* | UNIMARC |
|---|
| An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.0 Level AA` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 80](https://ns.editeur.org/onix/en/196/80): WCAG v2.0

[List 196; Code 85](https://ns.editeur.org/onix/en/196/85): WCAG level AA | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.0--WCAG level AA | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.0 Level AAA` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 80](https://ns.editeur.org/onix/en/196/80): WCAG v2.0

[List 196; Code 86](https://ns.editeur.org/onix/en/196/86): WCAG level AAA | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.0--WCAG level AAA. | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.1 Level A` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 81](https://ns.editeur.org/onix/en/196/81): WCAG v2.1

[List 196; Code 84](https://ns.editeur.org/onix/en/196/84): WCAG level A | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.1--WCAG level A. | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.1 Level AA` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 81](https://ns.editeur.org/onix/en/196/81): WCAG v2.1

[List 196; Code 85](https://ns.editeur.org/onix/en/196/85): WCAG level AA | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.1--WCAG level AA. | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.1 Level AAA` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 81](https://ns.editeur.org/onix/en/196/81): WCAG v2.1

[List 196; Code 86](https://ns.editeur.org/onix/en/196/86): WCAG level AAA | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.1--WCAG level AAA. | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.2 Level A` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 82](https://ns.editeur.org/onix/en/196/82): WCAG v2.2

[List 196; Code 84](https://ns.editeur.org/onix/en/196/84): WCAG level A | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.2--WCAG level A. | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.2 Level AA` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 82](https://ns.editeur.org/onix/en/196/82): WCAG v2.2

[List 196; Code 85](https://ns.editeur.org/onix/en/196/85): WCAG level AA | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.2--WCAG level AA. | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.2 Level AAA` | 

[List 196; Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[List 196; Code 82](https://ns.editeur.org/onix/en/196/82): WCAG v2.2

[List 196; Code 86](https://ns.editeur.org/onix/en/196/86): WCAG level AAA | **532** | 

**From EPUB: Transcribe contents of dcterms:conformsTofield.

**From ONIX: Concatenate headings from each ONIX code separated by two dashes.

|
|
|**532** 8# **$a**Epub Accessibility Specification 1.1--WCAG v2.2--WCAG level AAA. | (no equivalent) | (no equivalent) | (no equivalent) | An established standard to which the described resource conforms. | [dcterms:conformsTo](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/#http://purl.org/dc/terms/conformsTo) with the URL `http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a` | [List 196; Code 02](https://ns.editeur.org/onix/en/196/02): EPUB Accessibility Specification 1.0 A | **532** | **532** 8# **$a**Conforms with the requirements of EPUB Accessibility Spec 1.0 and WCAG level A. | 532 8# Accessibility Note$a | (no equivalent) | 231 ##$i02$2onix196 | An established standard to which the described resource conforms. | [dcterms:conformsTo](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/#http://purl.org/dc/terms/conformsTo) with the URL `http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa` | [List 196; Code 03](https://ns.editeur.org/onix/en/196/03): EPUB Accessibility Specification 1.0 AA | **532** | **532** 8# **$a**Conforms with the requirements of EPUB Accessibility Spec 1.0 and WCAG level AA. | 532 8# Accessibility Note$a | (no equivalent) | 231 ##$i03$2onix196 | An established standard to which the described resource conforms. | [dcterms:conformsTo](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/#http://purl.org/dc/terms/conformsTo) with the URL `http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aaa` | 

[List 196; Code 03](https://ns.editeur.org/onix/en/196/03): EPUB Accessibility Specification 1.0

along with

[List 196; Code 86](https://ns.editeur.org/onix/en/196/86): WCAG level AAA | **532** | **532** 8# **$a**Conforms with the requirements of EPUB Accessibility Spec 1.0 and WCAG level AAA. | 532 8# Accessibility Note$a | (no equivalent) | 231 ##$i03$2onix196 |
## Properties from EPUB

The following tables provides a crosswalk between the properties defined in the [EPUB Accessibility specification](https://www.w3.org/TR/epub-a11y-11) [[EPUB-A11Y-11]] and the equivalents defined metadata standards [[ONIX]], MARC 21.
### EPUB evaluation declarations

| Definition | EPUB | ONIX | MARC 21 Fields | EPUB to MARC 21 | ONIX to MARC 21 using EPUB Vocabulary | ONIX to MARC 21 using ONIX Codes* | UNIMARC |
|---|
| Identifies a party responsible for the testing and certification of the accessibility of an EPUB publication. | [certifiedBy](https://www.w3.org/TR/epub-a11y-11/#certifiedBy) | 

[List 196; Code 90](https://ns.editeur.org/onix/en/196/90): Compliance certification by `ProductFormFeatureDescription` carries the **name** of the organization responsible for compliance testing and certification of the product. Only for use in ONIX 3.0 or later.

[List 196; Code 93](https://ns.editeur.org/onix/en/196/93) Compliance certification by `ProductFormFeatureDescription` carries the **URL** of the organization, which should also be provided. Only for use in ONIX 3.0 or later.  | 

|**532** | **532** 8# **$a**[Name of Certifier] | 532 8# Accessibility Note$a | *Awaiting clarification on recording ONIX codes in MARC 21 | 231 ##$i93$2onix196 | Identifies a credential or badge that establishes the authority of the party identified in the associated certifiedBy property to certify content accessible. | [certifierCredential](https://www.w3.org/TR/epub-a11y-11/#certifierCredential) | 

[List 196; Code 88](https://ns.editeur.org/onix/en/196/88): Carries the **name** of the organization responsible for credentialling the certifier named as certifying the compliance of the product (88 is the organisation that sets the rules that are used by another organisation to certify the product). For use in ONIX 3.0 or later.

[List 196; Code 89](https://ns.editeur.org/onix/en/196/89): Carries the **URL** of this organisation. For use in ONIX 3.0 or later.  | 

|**532** | Do Not Record | (no equivalent) | (no equivalent) | (no equivalent) | If the evaluator provides a publicly-readable report of its assessment, provide a link to the assessment in an a11y:certifierReport property associated with [epub-3] the evaluator's name. | [certifierReport](https://www.w3.org/TR/epub-a11y-11/#certifierReport) | 

[List 196; Code 94](https://ns.editeur.org/onix/en/196/94): When certification done by an official and independent organization. 

Or

[List 196; Code 95](https://ns.editeur.org/onix/en/196/95): When certification is done by a trusted third party, such as the EPUB creator or distributor. 

Or

[List 196; Code 96](https://ns.editeur.org/onix/en/196/96): When the publisher has self-certified the product.  | **856** | **856** 42 **$3**Certifier report**$u**[URL to Certifier report] | 532 8# Accessibility Note$a | (no equivalent) | 231 ##$i94$2onix196 and/or 231 ##$i96$2onix196 |
### EPUB exemption declarations

| Definition | EPUB | ONIX | MARC 21 Fields | EPUB to MARC 21 | ONIX to MARC 21 using EPUB Vocabulary | ONIX to MARC 21 using ONIX Codes* | UNIMARC |
|---|
| Identifies the accessibility exemption the EPUB publication falls under. | 

`[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)` with the text string`[eaa-microenterprise](https://www.w3.org/TR/epub-a11y-exemption/#eaa-microenterprise)` | 

|[List 196; Code 75](https://ns.editeur.org/onix/en/196/75): EAA exception 1 - Micro-enterprises | **532** | **532** 8# **$a**Digital product falls under European Accessibility Act exception for Micro-enterprises (as defined by current regulations). The product may not have to comply with requirements of the EAA if the publisher is a micro-enterprise. | (no equivalent) | (no equivalent) | (no equivalent) | Identifies the accessibility exemption the EPUB publication falls under. | 

`[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)` with the text string`[eaa-disproportionate-burden](https://www.w3.org/TR/epub-a11y-exemption/#eaa-disproportionate-burden)` | 

|[List 196; Code 76](https://ns.editeur.org/onix/en/196/76): EAA exception 2 - Disproportionate burden | **532** | **532** 8# **$a**Digital product falls under European Accessibility Act exception for Disproportionate burden (as defined by current regulations). The product may not have to comply with requirements of the EAA if doing so would financially overburden the publisher. | (no equivalent) | (no equivalent) | (no equivalent) | Identifies the accessibility exemption the EPUB publication falls under. | 

`[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)` with the text string`[eaa-fundamental-alteration](https://www.w3.org/TR/epub-a11y-exemption/#eaa-fundamental-alteration)` | 

[List 196; Code 77](https://ns.editeur.org/onix/en/196/77): EAA exception 3 - Fundamental alteration | **532** | **532** 8# **$a**Digital product falls under European Accessibility Act exception for Fundamental alteration (as defined by current regulations). The product may not have to comply with requirements of the EAA if doing so requires a fundamental modification of the nature of the product or service. | (no equivalent) | (no equivalent) | (no equivalent) |
### Other EPUB declarations

| Definition | EPUB | ONIX | MARC 21 Fields | EPUB to MARC 21 | ONIX to MARC 21 using EPUB Vocabulary | ONIX to MARC 21 using ONIX Codes* | UNIMARC |
|---|
| 

Provides a unique identifier for the source of the page break markers in an EPUB publication. | 

[`pageBreakSource`](https://www.w3.org/publishing/a11y/page-source-id/#pageBreakSource)

value of `none` indicates digital-only edition | 

[List 51; Code 13](https://ns.editeur.org/onix/en/51/13): Print-equivalent page numbering points from the digital publication to the physical version.

or

[List 51; Code 27](https://ns.editeur.org/onix/en/51/27): Electronic version available points from the physical version to the digital publication. | 

**341**

and

**532** | 

**341** 0# **$a**textual**$b**pageBreakSource**$2**sapdv

and

**532** 8# **$a**Page break source: [insert unique identifier] | (no equivalent) | (no equivalent) | (no equivalent) |
## Properties From Schema.org

The following table provides a crosswalk between the Schema.org metadata and [[ONIX]], MARC 21.
### [accessibilityFeature](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessibilityFeature)

ONIX: [List 196](https://ns.editeur.org/onix/en/196) (specific codes follow)

MARC 21: would not map. Mapping of individual properties is possible as reflected in the following table

| Definition | Schema.org | ONIX | MARC 21 Fields | Schema.org in MARC 21 | ONIX to Schema in MARC 21 | ONIX in MARC 21 using ONIX Codes* | UNIMARC |
|---|
| Alternative text is provided for visual content (e.g., via the [HTML] alt attribute). | [alternativeText](https://www.w3.org/2021/a11y-discov-vocab/latest/#alternativeText) | [List 196; Code 14](https://ns.editeur.org/onix/en/196/14): Short alternative descriptions | **341** | 

**341** 0# **$a**visual**$b**alternativeText**$2**sapdv

|
|*The schema and ONIX terms are not wholly equivalent. Verify that the feature is providing alt text descriptions of still images. | (no equivalent) | *Awaiting clarification on recording ONIX codes in MARC 21 | 231 ##$i14$2onix196 | The work includes annotations from the author, instructor and/or others. | [annotations](https://www.w3.org/2021/a11y-discov-vocab/latest/#annotations) | (no equivalent) | **341** | **341** 0# **$a**textual**$b**annotations**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | 

Resource includes ARIA roles to organize and improve the structure and navigation.

The use of this value corresponds to the inclusion of Document Structure, Landmark, Live Region, and Window roles [[WAI-ARIA]]. | 

[`ARIA`](https://www.w3.org/2021/a11y-discov-vocab/latest/#ARIA) | 

|[List 196; Code 30](https://ns.editeur.org/onix/en/196/30): ARIA roles provided | **341** | **341** 0# **$a**textual**$b**ARIA**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Audio descriptions are available (e.g., via an [HTML] track element with its kind attribute set to "descriptions"). | [audioDescription](https://www.w3.org/2021/a11y-discov-vocab/latest/#audioDescription) | 

|
|[List 175; Code V215](https://ns.editeur.org/onix/en/175/V215): Audio description of video | **341** | **341** 0# **$a**visual**$d**audioDescription**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | (deprecated). The work includes bookmarks to facilitate navigation to key points. *Note: The use of the bookmarks value is now deprecated due to its ambiguity. For PDF bookmarks, the tableOfContents value should be used instead. For bookmarks in ebooks, the annotations value can be used.* | [bookmarks](https://www.w3.org/2021/a11y-discov-vocab/latest/#bookmarks) | (deprecated) | (deprecated) | (deprecated) | (deprecated) | (deprecated) | (deprecated) | Alternatives are available in braille. *Note: Information about the type of braille (e.g., ASCII, unicode, nemeth), whether the braille is contracted or not, and what code the braille conforms to should be provided in the accessibility summary.* | [braille](https://www.w3.org/2021/a11y-discov-vocab/latest/#braille) | 

(no direct equivalent) | **341** | 

In MARC 21 print braille resources are described as tactile materials and resources in electronic braille format are described as computer files, but for resources providing alternative braille access:

For electronic resources enhanced with braille alternatives:

**341** 0# **$a**text**$e**braille**$2**sapdv

and

**Use a 532 note to provide information on how the braille alternative is provided (print braille, electronic braille, etc.)

For print resources enhanced with braille:

**341** 0# **$a**textonVisual**$e**braille**$2**sapdv

and

|
|**Use a 532 note to provide information on how the braille alternative is provided (print braille, electronic braille, etc.) | (no equivalent) | (no equivalent) | (no equivalent) | (deprecated, replaced by closedCaptions, openCaptions) | [captions](https://www.w3.org/2021/a11y-discov-vocab/latest/#captions) | (deprecated) | (deprecated) | (deprecated) | (deprecated) | (deprecated) | (deprecated) | Identifies that chemical information is encoded using the [ChemML markup language](https://hachmannlab.github.io/chemml/). | [ChemML](https://www.w3.org/2021/a11y-discov-vocab/latest/#ChemML) | 

[List 196; Code 18](https://ns.editeur.org/onix/en/196/18): Accessible chemistry content (as ChemML)

along with

[List 81; Code 47](https://ns.editeur.org/onix/en/81/47): Chemical content | 

**341** | 

**341** 0# **$a**textual**$b**ChemML**$2**sapdv

and

|**532** 1# **$a**Chemical equations and formulas are encoded in ChemML. | (no equivalent) | (no equivalent) | 231 ##$i18$2onix196 | Indicates that synchronized captions are available for audio and video content. Closed captions are defined separately from the video, allowing users to control whether they are rendered or not, unlike open captions. | [closedCaptions](https://www.w3.org/2021/a11y-discov-vocab/latest/#closedCaptions) | 

[List 175; Code V210](https://ns.editeur.org/onix/en/175/V210): Closed captions

along with

|[List 175; Code V214](https://ns.editeur.org/onix/en/175/V214): Textual description of audio | **341** | **341** 0# **$a**auditory**$c**closedCaptions**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | For use with legacy content that includes math as images only but offers a text description for those images. Also use the `accessibilityFeature`s of **alternativeText** and/or **longDescription** as appropriate. | [describedMath](https://www.w3.org/2021/a11y-discov-vocab/latest/#describedMath) | 

[List 196; Code 53](https://ns.editeur.org/onix/en/196/53): Described math content

along with

|
|[List 81; Code 48](https://ns.editeur.org/onix/en/81/48): Mathematical content | **341** | **341** 0# **$a**mathOnVisual**$b**describedMath**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Display properties are controllable by the user. This property can be set, for example, if custom CSS style sheets can be applied to the content to control the appearance. It can also be used to indicate that styling in document formats like Word and PDF can be modified. | [displayTransformability](https://www.w3.org/2021/a11y-discov-vocab/latest/#displayTransformability) | [List 196; Code 36](https://ns.editeur.org/onix/en/196/36): All textual content can be modified | **341** | **341** 0# **$a**textual**$b**displayTransformability**$2**sapdv | (no equivalent) | (no equivalent) | 231 ## $iE200$2onix175 | Indicates that ruby annotations [[JLreq]] are attached to every CJK ideographic character in the content. Ruby annotations are used as pronunciation guides for the logographic characters for languages like Chinese or Japanese. They make difficult CJK ideographic characters more accessible. | 

|[`fullRubyAnnotations`](https://www.w3.org/2021/a11y-discov-vocab/latest/#fullRubyAnnotations) | (no equivalent) | **341** | **341** 0# **$a**textual**$b**fullRubyAnnotations**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Audio content with speech in the foreground meets the contrast thresholds set out in [WCAG Success Criteria 1.4.7](https://www.w3.org/WAI/WCAG21/Understanding/low-or-no-background-audio). | [highContrastAudio](https://www.w3.org/2021/a11y-discov-vocab/latest/#highContrastAudio) | 

|[List 196; Code 27](https://ns.editeur.org/onix/en/196/27): Use of high contrast between foreground and background audio | **341** | **341** 0# **$a**auditory**$d**highContrastAudio**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Content meets the visual contrast threshold set out in [WCAG Success Criteria 1.4.6](https://www.w3.org/WAI/WCAG21/Understanding/contrast-enhanced). | [highContrastDisplay](https://www.w3.org/2021/a11y-discov-vocab/latest/#highContrastDisplay) | 

[List 196; Code 37](https://ns.editeur.org/onix/en/196/37): Use of ultra-high contrast between text foreground and background | 

**341** | 

**341** 0# **$a**textual**$b**highContrastDisplay**$2**sapdv

or

|**341** 0# **$a**textOnVisual**$c**highContrastDisplay**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: Body text is presented with a contrast ratio of at least 4.5:1 (or 3:1 for large/heading text). Meets Contrast Minimum (text and images of text) [WCAG Success Criteria 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum). | (no equivalent) | 

[List 196; Code 26](https://ns.editeur.org/onix/en/196/26): Use of high contrast between text and background color | 

|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the content can be laid out horizontally (e.g., using the horizontal-tb writing mode of [[css-writing-modes-3]]). This value should only be set when the language of the content allows both horizontal and vertical directions. Notable examples of such languages are Chinese, Japanese, and Korean. | 

|
|[`horizontalWriting`](https://www.w3.org/2021/a11y-discov-vocab/latest/#horizontalWriting) | (no equivalent) | **341** | **341** 0# **$a**textual**$b**horizontalWriting$**2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | The work includes an index to the content. | [index](https://www.w3.org/2021/a11y-discov-vocab/latest/#index-term) | [List 196; Code 12](https://ns.editeur.org/onix/en/196/12): Index navigation | **341** | **341** 0# **$a**textual**$b**index**$2**sapdv | (no equivalent) | (no equivalent) | 231 $i12$2onix196 | The content has been formatted to meet large print guidelines. The property is not set if the font size can be increased. See displayTransformability. | [largePrint](https://www.w3.org/2021/a11y-discov-vocab/latest/#largePrint) | 

[List 21; Code LTE](https://ns.editeur.org/onix/en/21/LTE): Large type / large print edition

and

[List 21; Code ULP](https://ns.editeur.org/onix/en/21/ULP): Ultra large print edition | 

|**341** | Do not record for electronic resources where font size can be increased. Use displayTransformability. | (no equivalent) | (no equivalent) | (no equivalent) | Identifies that mathematical equations and formulas are encoded in the [LaTeX typesetting system](https://www.latex-project.org/). | [latex](https://www.w3.org/2021/a11y-discov-vocab/latest/#latex) | 

[List 196; Code 35](https://ns.editeur.org/onix/en/196/35): Accessible math content (as LaTeX)

should be used with

[List 81; Code 48](https://ns.editeur.org/onix/en/81/48): Mathematical content | **341** | 

**341** 0# **$a**textual**$b**latex**$2**sapdv

and

|**532** 1# **$a**Mathematical equations and formulas are encoded in latex. | (no equivalent) | (no equivalent) | (no equivalent) | Identifies that the LaTeX typesetting system is used to encode chemical equations and formulas. | 

[`latex-chemistry`](https://www.w3.org/2021/a11y-discov-vocab/latest/#latext-chemistry) | 

[List 196; Code 54](https://ns.editeur.org/onix/en/196/54): Accessible chemistry content (as LaTeX)

along with

[List 81; Code 47](https://ns.editeur.org/onix/en/81/47): Chemical content | 

**341** | 

**341** 0# **$a**textual**$b**latex**$2**sapdv

and

|**532** 1# **$a**Chemical equations and formulas are encoded in latex. | (no equivalent) | (no equivalent) | (no equivalent) | Descriptions are provided for image-based visual content and/or complex structures such as tables, mathematics, diagrams, and charts. *Note: Authors may set this property independent of the method they use to provide the extended descriptions (i.e., it is not required to use the obsolete [HTML] longdesc attribute).* | [longDescription](https://www.w3.org/2021/a11y-discov-vocab/latest/#longDescription) | 

[List 196; Code 15](https://ns.editeur.org/onix/en/196/15): Full alternative descriptions

[List 196; Code 16](https://ns.editeur.org/onix/en/196/16): Visualised data also available as non-graphical data | **341** | 

- **341** 0# **$a**visual**$b**longDescription**$2**sapdv
- **341** 0# **$a**chartOnVisual**$b**longDescription**$2**sapdv
- **341** 0# **$a**chemOnVisual**$b**longDescription**$2**sapdv
- **341** 0# **$a**diagramOnVisual**$b**longDescription**$2**sapdv
- **341** 0# **$a**mathOnVisual**$b**longDescription**$2**sapdv

| | (no equivalent) | (no equivalent) | 231 $i15$2onix196 | Identifies that mathematical equations and formulas are encoded in [[MathML](https://www.w3.org/2021/a11y-discov-vocab/latest/#bib-mathml)]. | [MathML](https://www.w3.org/2021/a11y-discov-vocab/latest/#mathml) | 

[List 196; Code 17](https://ns.editeur.org/onix/en/196/17): Accessible math content

along with

[List 81; Code 48](https://ns.editeur.org/onix/en/81/48): Mathematical content | 

**341** | 

**341** 0# **$a**textual**$b**MathML**$2**sapdv

and

|**532** 1# **$a**Mathematical equations and formulas are encoded in MathML. | (no equivalent) | (no equivalent) | 231 $i17$2onix196 | Identifies that [[MathML]] is used to encode chemical equations and formulas. | 

[`MathML-chemistry`](https://www.w3.org/2021/a11y-discov-vocab/latest/#mathml-chemistry) | 

[List 196; Code 34:](https://ns.editeur.org/onix/en/196/34) Accessible chemistry content (as MathML)

along with

[List 81; Code 47](https://ns.editeur.org/onix/en/81/47): Chemical content | 

**341** | 

**341** 0# **$a**textual**$b**MathML-chemistry**$2**sapdv

and

|**532** 1# **$a**Chemical equations and formulas are encoded in MathML. | (no equivalent) | (no equivalent) | (no equivalent) | 

Indicates that the resource does not contain any accessibility features.

The none value must not be set with any other feature value. | [none](https://www.w3.org/2021/a11y-discov-vocab/latest/#feature-none) | 

|[List 196; Code 09](https://ns.editeur.org/onix/en/196/09): Inaccessible, or known limited accessibility | **532** | **532** 2# **$a**This resource lacks significant accessibility features. | (no equivalent) | (no equivalent) | 231 $i09$2onix196 | Indicates that synchronized captions are available for audio and video content. Open captions are part of the video stream and cannot be turned off by the user, unlike closed captions. | [openCaptions](https://www.w3.org/2021/a11y-discov-vocab/latest/#openCaptions) | 

[List 175; Code V211](https://ns.editeur.org/onix/en/175/V211): Open captions

along with

|[List 175; Code V214](https://ns.editeur.org/onix/en/175/V214): Textual description of audio | **341** | **341** 0# **$a**auditory**$c**openCaptions**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | 

The resource includes static page markers, such as those identified by the doc-pagebreak role [[DPUB-ARIA-1.1]].

This value is most commonly used with ebooks for which there is a statically paginated equivalent, such as a print edition, but it is not required that the page markers correspond to another work. The markers may exist solely to facilitate navigation in purely digital works. | 

[`pageBreakMarkers`](https://www.w3.org/2021/a11y-discov-vocab/latest/#pageBreakMarkers) (formerly `printPageNumbers`) | 

|[List 196; Code 19](https://ns.editeur.org/onix/en/196/19): Print-equivalent page numbering (Source: print book) | **341** | **341** 0# **$a**textual**$b**pageBreakMarkers**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | 

The resource includes a means of navigating to static page break locations.

The most common way of providing page navigation in digital publications is through a page list. The EPUB page-list navigation feature [[EPUB-33]] and the pagelist role [[DPUB-ARIA-1.1]] are two examples. | 

[`pageNavigation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#pageNavigation) | 

|
|
|[List 196; Code 41](https://ns.editeur.org/onix/en/196/41): Page list navigation  | **341** | **341** 0# **$a**textual**$b**pageNavigation**$2**sapdv | (no equivalent) | (no equivalent) | The reading order of the content is clearly defined in the markup (e.g., figures, sidebars and other secondary content has been marked up to allow it to be skipped automatically and/or manually escaped from. | [readingOrder](https://www.w3.org/2021/a11y-discov-vocab/latest/#readingOrder) | [List 196; Code 13](https://ns.editeur.org/onix/en/196/13): Reading order | **341** | **341** 0# **$a**textual**$b**readingOrder**$2**sapdv | (no equivalent) | (no equivalent) | 231 $i13$2onix196 | Indicates that [`ruby` annotations](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-ruby-element) [[HTML](https://www.w3.org/2021/a11y-discov-vocab/latest/#bib-html)] are provided in the content. Ruby annotations are used as pronunciation guides for the logographic characters for languages like Chinese or Japanese. It makes difficult Kanji or CJK ideographic characters more accessible. The absence of `rubyAnnotations` implies that no CJK ideographic characters have ruby. | [rubyAnnotations](https://www.w3.org/2021/a11y-discov-vocab/latest/#rubyAnnotations) | (no equivalent) | **341** | **341** 0# **$a**textual**$b**rubyAnnotations**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Sign language interpretation is available for audio and video content. *Note: Information about the sign language code used should be provided in the accessibility summary.* | [signLanguage](https://www.w3.org/2021/a11y-discov-vocab/latest/#signLanguage) | 

|[List 175; Code V213](https://ns.editeur.org/onix/en/175/V213): Sign language interpretation | **341** | **341** 0# **$a**auditory**$c**signLanguage**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | The use of headings in the work fully and accurately reflects the document hierarchy, allowing navigation by assistive technologies. | [structuralNavigation](https://www.w3.org/2021/a11y-discov-vocab/latest/#structuralNavigation) | 

|[List 196; Code 29](https://ns.editeur.org/onix/en/196/29): Next / Previous structural navigation | **341** | **341** 0# **$a**textual**$b**structuralNavigation**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Describes a resource that offers both audio and text, with information that allows them to be rendered simultaneously. The granularity of the synchronization is not specified. This term is not recommended when the only material that is synchronized is the document headings. | [synchronizedAudioText](https://www.w3.org/2021/a11y-discov-vocab/latest/#synchronizedAudioText) | [List 196; Code 20](https://ns.editeur.org/onix/en/196/20): Synchronised pre-recorded audio | **341** | 

**341** 0# **$a**textual**$d**synchronizedAudioText**$2**sapdv

and/or

|
|**341** 0# **$a**auditory**$b**synchronizedAudioText**$2**sapdv | (no equivalent) | (no equivalent) | 231 $i20$2onix196 | The work includes a table of contents that provides links to the major sections of the content. | [tableOfContents](https://www.w3.org/2021/a11y-discov-vocab/latest/#tableOfContents) | [List 196; Code 11](https://ns.editeur.org/onix/en/196/11): Table of contents navigation | **341** | **341** 0# **$a**textual**$b**tableofContents**$2**sapdv | (no equivalent) | (no equivalent) | 231 $i11$2onix196 | The contents of the PDF have been tagged to permit access by assistive technologies. | [taggedPDF](https://www.w3.org/2021/a11y-discov-vocab/latest/#taggedPDF) | 

[List 196; Code 05](https://ns.editeur.org/onix/en/196/05): PDF/UA

|[List 196; Code 06](https://ns.editeur.org/onix/en/196/06): PDF/UA-2 | **341** | **341** 0# **$a**textual**$b**taggedPDF**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | 

- [1] When used with creative works such as books, indicates that the resource includes tactile graphics.
- [2] When used to describe an image resource or physical object, indicates that the resource is a tactile graphic.
 | [tactileGraphic](https://www.w3.org/2021/a11y-discov-vocab/latest/#tactileGraphic) | (no equivalent) | 

**341** | 

- Use case [1] If tactile alternatives to printed graphics in a print resource are provided: 

**341** 0# **$a**visual**$e**tactileGraphic**$2**sapdv

and

**532** 1# **$a**[Include a note describing how the tactile graphic is provided.]
- Use case [2] (When used to describe an image resource or physical object, indicates that the resource is a tactile graphic): 

In MARC 21 physical tactile graphics are described as tactile resources.

If the resource can generate a tactile image from a resource file, describe how the tactile graphic is provided in a 532 note.

| | (no equivalent) | (no equivalent) | (no equivalent) | 

- [1] When used with creative works such as books, indicates that the resource includes models to generate tactile 3D objects.
- [2] When used to describe a physical object, indicates that the resource is a tactile 3D object.
 | [tactileObject](https://www.w3.org/2021/a11y-discov-vocab/latest/#tactileObject) | (no equivalent) | **532** | 

- Use case [1] (When used with creative works such as books, indicates that the resource includes models to generate tactile 3D objects): **532** 1# **$a**Includes models to generate tactile 3D objects.
- Use case [2] (When used to describe a physical object, indicates that the resource is a tactile 3D object): In MARC 21 tactile objects are described as tactile three-dimensional forms. 

| | (no equivalent) | (no equivalent) | (no equivalent) | For content with timed interaction, this value indicates that the user can control the timing to meet their needs (e.g., pause and reset) | [timingControl](https://www.w3.org/2021/a11y-discov-vocab/latest/#timingControl) | (no equivalent) | **341** | 

**341** 0# **$a**auditory**$d**timingControl**$2**sapdv

or

**341** 0# **$a**visual**$c**timingControl**$2**sapdv

|**Do not use to describe audiovisual resources that allow users to adjust playback speed. Use a 532 note if you wish to record this feature. | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that a transcript of the audio content is available. | [transcript](https://www.w3.org/2021/a11y-discov-vocab/latest/#transcript) | 

[List 175; Code V212](https://ns.editeur.org/onix/en/175/V212): Transcript | **341** | 

If the transcript is provided as a textual file: **341** 0# **$a**auditory**$b**transcript**$2**sapdv

or

|
|If the transcript is provided as an external print resource: **341** 0# **$a**auditory**$c**transcript**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | One or more of [[SSML](https://www.w3.org/2021/a11y-discov-vocab/latest/#bib-ssml)], [[Pronunciation-Lexicon](https://www.w3.org/2021/a11y-discov-vocab/latest/#bib-pronunciation-lexicon)], and [[CSS3-Speech](https://www.w3.org/2021/a11y-discov-vocab/latest/#bib-css3-speech)] properties has been used to enhance text-to-speech playback quality. | [ttsMarkup](https://www.w3.org/2021/a11y-discov-vocab/latest/#ttsMarkup) | [List 196; Code 21](https://ns.editeur.org/onix/en/196/21): Text-to-speech hinting provided | **341** | **341** 0# **$a**text**$b**ttsMarkup**$2**sapdv | (no equivalent) | (no equivalent) | 231 $i21$2onix196 and/or 231 $i22$2onix196 | 

Indicates that the author has not yet checked if the resource contains accessibility features. This value is only intended as a placeholder until an accessibility review can be completed.

The unknown value must not be set with any other feature value. | 

[`unknown`](https://www.w3.org/2021/a11y-discov-vocab/latest/#feature-unknown) | 

|[List 196; Code 08](https://ns.editeur.org/onix/en/196/08): Unknown accessibility | **532** | **532** 8# **$a**The accessibility of this resources in unknown or unassessed. | (no equivalent) | (no equivalent) | (no equivalent) | No digital rights management or other content restriction protocols have been applied to the resource. | [unlocked](https://www.w3.org/2021/a11y-discov-vocab/latest/#unlocked) | 

|[List 144; Code 00](https://ns.editeur.org/onix/en/144/00): None | **532** | **532** 1# **$a**No DRM (digital rights management) or other content restriction protocols have been applied to the resource. | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the content can be laid out vertically (e.g., using the vertical-rl of [[css-writing-modes-3]]). This value should only be set when the language of the content allows both horizontal and vertical directions.  | 

|[`verticalWriting`](https://www.w3.org/2021/a11y-discov-vocab/latest/#verticalWriting) | (no equivalent) | **341** | **341** 0# **$a**textual**$b**verticalWriting**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the content can be rendered with additional word segmentation. | 

|[`withAdditionalWordSegmentation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#withAdditionalWordSegmentation) | (no equivalent) | **341** | **341** 0#**$a**textual**$b**withAdditionalWordSegmentation**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the content can be rendered without additional word segmentation. | 

|[`withoutAdditionalWordSegmentation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#withoutAdditionalWordSegmentation) | (no equivalent) | **341** | **341** 0# **$a**textual**$b**withoutAdditionalWordSegmentation**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | 

ONIX: Where interactive content is included in the product, controls are provided (eg for speed, pause and resume, reset) and labelled to make their use clear. | (no equivalent) | 

[List 196; Code 31](https://ns.editeur.org/onix/en/196/31): Accessible controls provided | 

|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: Includes basic landmark navigation (usually less detailed than TOC-based navigation). | (no equivalent) | 

[List 196; Code 32](https://ns.editeur.org/onix/en/196/32): Landmark navigation | 

|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | 

ONIX: For readers with color vision deficiency, use of color (eg in diagrams, graphs and charts, in prompts or on buttons inviting a response) is not the sole means of graphical distinction or of conveying information.

See related value [Color Dependent](#color-dependent) | (no equivalent) | 

[List 196; Code 25](https://ns.editeur.org/onix/en/196/25): Use of color is not sole means of conveying information | 

|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: The language of the text has been specified (eg via the HTML or XML lang attribute) to optimise text-to-speech (and other alternative renderings), both at whole document level and, where appropriate, for individual words, phrases or passages in a different language. | (no equivalent) | [List 196; Code 22](https://ns.editeur.org/onix/en/196/22): Language tagging provided - helps with TTS in multi-lingual content | 

|**341** | **532** 1# **$a**The language of the text has been specified (eg via the HTML or XML lang attribute) to optimise text-to-speech (and other alternative renderings), both at whole document level and, where appropriate, for individual words, phrases or passages in a different language. | (no equivalent) | 231 $i22$2onix196 | ONIX: Specialised font, character and/or line spacing, justification and paragraph spacing, coloring and other options provided specifically to improve readability for dyslexic readers. Details, including the name of the font if relevant, should be listed in `ProductFormFeatureDescription` | (no equivalent) | [List 196; Code 24](https://ns.editeur.org/onix/en/196/24): Dyslexia readability  | 

|**341** | (no equivalent) | **532** 1# **$a**Specialised font, character and line spacing, justification and paragraph spacing, and coloring for dyslexic readers. | (no equivalent) | (no equivalent) | ONIX: No accessibility features offered by the reading system, device or reading software (including but not limited to choice of text size or typeface, choice of text or background color, text-to-speech) are disabled, overridden or otherwise unusable with the product EXCEPT - in ONIX 3 messages only - those specifically noted as subject to restriction or prohibition in `EpubUsageConstraint`. Note that provision of any significant part of the textual content as images (ie as pictures of text, rather than as text, and without any textual equivalent) inevitably prevents use of these accessibility options. | (no equivalent) | [List 196; Code 10](https://ns.editeur.org/onix/en/196/10): No reading system accessibility options disabled (except) | 

|**341** | (no equivalent) | **532** 8# **$a**No accessibility features offered by the reading system, device or reading software (including but not limited to choice of text size or typeface, choice of text or background color, text-to-speech) are disabled, overridden or otherwise unusable with the product. | (no equivalent) | 231 $i10$2onix196 | ONIX: All or substantially all textual matter is arranged in a single logical reading order (including text that is visually presented as separate from the main text flow, eg in boxouts, captions, tables, footnotes, endnotes, citations, etc). Non-textual content is also linked from within this logical reading order. | (no equivalent) | [List 196; Code 13](https://ns.editeur.org/onix/en/196/13): Single logical reading order  | 

|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: E-publication provides explanations for unusual words, abbreviations, acronyms, idioms, jargon in an accessible form, such as glossaries, scripted pop-ups. | (no equivalent) | [List 196; Code 38](https://ns.editeur.org/onix/en/196/38): Unusual words or abbreviations explained  | 

|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: All supplementary visual or textual material necessary for understanding of an audiobook, is available as pre-recorded audio, or has full alternative text that can be read via text-to- speech.  | (no equivalent) | [List 196; Code 39](https://ns.editeur.org/onix/en/196/39): Supplementary material to an audiobook is accessible  | 

|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: Where links, controls or buttons are included in the product, the purpose or functionality of each link, control or button is apparent from the associated text alone - or where it is unclear, separate link, control or button descriptions are provided. | (no equivalent) | [List 196; Code 40](https://ns.editeur.org/onix/en/196/40): Link purposes clear  | 

|
|
|
|**341** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: <ProductFormFeatureDescription> contains a date in the YYYYMMDD format of the latest assessment or re-assessment of the accessibility of the product. (Note that changes to or re-confirmation of individual accessibility features, standards conformance or certification may be highlighted with a timestamp attribute on the relevant repeat of <ProductFormFeature>).  | (no equivalent) | [List 196; Code 91](https://ns.editeur.org/onix/en/196/91): Latest accessibility assessment date  | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: <ProductFormFeatureDescription> carries the URL of a web page giving a short description of compatibility testing carried out for this product, including detailed compatibility with various assistive technology such as third-party screen-reading software. See also code 00 for a summary of the accessibility features of the product itself  | (no equivalent) | [List 196; Code 97](https://ns.editeur.org/onix/en/196/97): Compatibility tested  | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: <ProductFormFeatureDescription> carries the e-mail address for a contact at a ‘trusted intermediary’, to whom detailed questions about accessibility for this product may be directed | (no equivalent) | [List 196; Code 98](https://ns.editeur.org/onix/en/196/98): Trusted Intermediary contact  | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | ONIX: <ProductFormFeatureDescription> carries the e-mail address for a contact at the publisher to whom detailed questions about accessibility of this product may be directed | (no equivalent) | [List 196; Code 99](https://ns.editeur.org/onix/en/196/99): Publisher contact for further accessibility information  | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) |
### [accessibilityHazard](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessibilityHazard)

| Definition | Schema.org | ONIX | MARC 21 Fields | Schema.org in MARC 21 | ONIX to Schema in MARC 21 | ONIX in MARC 21 using ONIX Codes* | UNIMARC |
|---|
| Indicates that the resource presents a flashing hazard for photosensitive persons. This value should be set when the content meets the hazard thresholds described in [Success Criterion 2.3.1 Three Flashes or Below Threshold](https://www.w3.org/TR/WCAG21/#three-flashes-or-below-threshold) [[WCAG2](https://www.w3.org/2021/a11y-discov-vocab/latest/#bib-wcag2)].  [flashing](https://www.w3.org/2021/a11y-discov-vocab/latest/#flashing) | 

|[List 143; Code 13](https://ns.editeur.org/onix/en/143/13): WARNING - Flashing hazard | **532** | **532** 8# **$a**The resource presents a flashing hazard for photosensitive persons. | (no equivalent) | *Awaiting clarification on recording ONIX codes in MARC 21 | (no equivalent) | Indicates that the resource does not present a flashing hazard. This value should be set when the content conforms to [Success Criterion 2.3.1 Three Flashes or Below Threshold](https://www.w3.org/TR/WCAG21/#three-flashes-or-below-threshold) [[WCAG2](https://www.w3.org/2021/a11y-discov-vocab/latest/#bib-wcag2)].  [noFlashingHazard](https://www.w3.org/2021/a11y-discov-vocab/latest/#noFlashingHazard) | 

[List 143; Code 14](https://ns.editeur.org/onix/en/143/14): No flashing hazard warning necessary | 

|**532** | **532** 8# **$a**This resource does not present a flashing hazard. | (no equivalent) | (no equivalent) | (no equivalent) | 

Indicates that it is unknown if any flashing hazards exist within the content.

The *unknownFlashingHazard* value must not be set when either of the *flashing* or *noFlashingHazard* values is set.

It should not be set when the *none* value is set.

It should not be set when the *unknown* value is set. | 

[`unknownFlashingHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#unknownFlashingHazard) | 

[List 143; Code 24](https://ns.editeur.org/onix/en/143/24): Flashing risk unknown | 

|**532** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains instances of motion simulation that may affect some individuals. Some examples of motion simulation include video games with a first-person perspective and CSS-controlled backgrounds that move when a user scrolls a page.  | [motionSimulation](https://www.w3.org/2021/a11y-discov-vocab/latest/#motionSimulation) | 

|[List 143; Code 17](https://ns.editeur.org/onix/en/143/17): WARNING - Motion simulation hazard | **532** | **532** 8# **$a**Contains instances of motion simulation that may affect some individuals. | (no equivalent) | (no equivalent) | 231 $i17$2onix143 | Indicates that the resource does not contain instances of motion simulation. | [noMotionSimulationHazard](https://www.w3.org/2021/a11y-discov-vocab/latest/#noMotionSimulationHazard) | 

|[List 143; Code 18](https://ns.editeur.org/onix/en/143/18): No motion simulation hazard warning necessary | **532** | **532** 8# **$a**This resource does not contain instances of motion simulation. | (no equivalent) | (no equivalent) | (no equivalent) | 

Indicates that it is unknown if any motion simulation hazards exist within the content.

The *unknownMotionSimulation* value must not be set when either of the *motionSimulation* or *noMotionSimulationHazard* values is set.

It should not be set when the *none* value is set.

It should not be set when the *unknown* value is set. | 

[`unknownMotionSimulationHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#unknownMotionSimulationHazard) | 

[List 143; Code 26](https://ns.editeur.org/onix/en/143/26): Motion simulation unknown | 

|**532** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains auditory sounds that may affect some individuals. *Editor's note: The application of this value is currently under discussion as its application is underspecified.* | [sound](https://www.w3.org/2021/a11y-discov-vocab/latest/#sound) | 

|[List 143; Code 15](https://ns.editeur.org/onix/en/143/15): WARNING - Sound hazard [List 175; Code A310](https://ns.editeur.org/onix/en/175/A310): Sound effects Incidental sounds added to the audiobook narration (eg background environmental sounds). (may not correspond to a hazard) | **532** | **532** 8# **$a**Contains auditory sounds that may affect some individuals. | (no equivalent) | (no equivalent) | 231 $iA310$2onix175 | Indicates that the resource does not contain auditory hazards. *Editor's note: The application of this value is currently under discussion as its application is underspecified.* | [noSoundHazard](https://www.w3.org/2021/a11y-discov-vocab/latest/#noSoundHazard) | 

|[List 143; Code 16](https://ns.editeur.org/onix/en/143/16): No sound hazard warning necessary | **532** | **532** 8# **$a**This resource does not contain auditory hazards. | (no equivalent) | (no equivalent) | (no equivalent) | 

Indicates that it is unknown if any auditory hazards exist within the content.

The *unknownSoundHazard* value must not be set when either of the *sound* or *noSoundHazard* values is set.

It should not be set when the *none* value is set.

It should not be set when the *unknown* value is set. | 

[`unknownSoundHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#unknownSoundHazard) | 

[List 143; Code 25](https://ns.editeur.org/onix/en/143/25): Sound risk unknown | 

|**532** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource does not contain any hazards. | [none](https://www.w3.org/2021/a11y-discov-vocab/latest/#hazard-none) | 

[List 143; Code 00](https://ns.editeur.org/onix/en/143/00): No known hazards or warnings | 

|**532** | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that it is unknown if any hazards exist within the content. | [unknown](https://www.w3.org/2021/a11y-discov-vocab/latest/#unknown) | (no equivalent) | **532** | **532** 8# **$a**This resource has not been evaluated for hazard risks. | (no equivalent) | (no equivalent) | (no equivalent) |
### [accessMode](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessMode)

> The human sensory perceptual system or cognitive faculty through which a person may process or perceive information.

| Definition | Schema.org | ONIX | MARC 21 Fields | Schema.org in MARC 21 | ONIX to Schema in MARC 21 | ONIX in MARC 21 using ONIX Codes* | UNIMARC |
|---|
| Indicates that the resource contains information encoded in auditory form. *Note: This value is not set when the auditory content conveys no information. For example, an instructional video might include background music while all the necessary information to complete the task is conveyed visually and/or through text captions.* | [auditory](https://www.w3.org/2021/a11y-discov-vocab/latest/#auditory) | 

Use the most relevant ones and use 01 if unsure

- [List 81; Code 01](https://ns.editeur.org/onix/en/81/01): Audiobook (for any audio recording of a reading of a book or other text)
- [List 81; Code 02](https://ns.editeur.org/onix/en/81/02): Performance - spoken word
- [List 81; Code 03](https://ns.editeur.org/onix/en/81/03): Music recording
- [List 81; Code 04](https://ns.editeur.org/onix/en/81/04): Other audio
- [List 81; Code 06](https://ns.editeur.org/onix/en/81/06): Video
- [List 81; Code 13](https://ns.editeur.org/onix/en/81/13): Other speech content
- [List 81; Code 21](https://ns.editeur.org/onix/en/81/21): Partial performance - spoken word
- [List 81; Code 22](https://ns.editeur.org/onix/en/81/22): Additional audio content not part of main content
- [List 81; Code 23](https://ns.editeur.org/onix/en/81/23): Promotional audio for other book product
- [List 81; Code 25](https://ns.editeur.org/onix/en/81/25): Narrative animation

| | **341** | **341** 0# **$a**auditory**$2**sapdv | (no equivalent) | *Awaiting clarification on recording ONIX codes in MARC 21 | (no equivalent) | Indicates that the resource contains charts encoded in visual form. | [chartOnVisual](https://www.w3.org/2021/a11y-discov-vocab/latest/#chartOnVisual) | [List 81; Code 19](https://ns.editeur.org/onix/en/81/19): Figures, Diagrams, Charts | 

**341** | 

**341** 0# **$a**chartOnVisual**$2**sapdv

or

|**341** 0# **$a**visual**$2**sapdv and **532** 8# **$a**Resource contains charts encoded in visual form. | (no equivalent) | (no equivalent) | 231 $i19$2onix81 | Indicates that the resource contains chemical equations encoded in visual form. | [chemOnVisual](https://www.w3.org/2021/a11y-discov-vocab/latest/#chemOnVisual) | 

[List 81; Code 47](https://ns.editeur.org/onix/en/81/47): Chemical content | 

**341** | 

**341** 0# **$a**chemOnVisual**$2**sapdv

or

|**341** 0# **$a**visual**$2**sapdv and **532** 8# **$a**Resource contains chemical equations encoded in visual form. | (no equivalent) | (no equivalent) | (no equivalent) | 

Indicates that the resource contains information encoded such that color perception is necessary.

|See related value [Use of Color.](#use-of-color) | [colorDependent](https://www.w3.org/2021/a11y-discov-vocab/latest/#colorDependent) | (no equivalent) | **532** | **532** 2# **$a**The resource contains information encoded in such that color perception is necessary.  | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains diagrams encoded in visual form. | [diagramOnVisual](https://www.w3.org/2021/a11y-discov-vocab/latest/#diagramOnVisual) | [List 81; Code 19](https://ns.editeur.org/onix/en/81/19): Figures, Diagrams, Charts | 

**341** | 

**341** 0# **$a**diagramOnVisual**$2**sapdv

or

|**341** 0#**$a**visual**$2**sapdv and **532** 8# **$a**Resource contains diagrams encoded in visual form. | (no equivalent) | (no equivalent) | 231 $i19$2onix81 | Indicates that the resource contains mathematical notations encoded in visual form. | [mathOnVisual](https://www.w3.org/2021/a11y-discov-vocab/latest/#mathOnVisual) | 

[List 81; Code 48](https://ns.editeur.org/onix/en/81/48): Mathematical content | 

**341** | 

**341** 0# **$a**mathOnVisual**$2**sapdv

or

|**341** 0# **$a**visual**$2**sapdv and **532** 8# **$a**Resource contains mathematical notations encoded in visual form. | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains musical notation encoded in visual form. | [musicOnVisual](https://www.w3.org/2021/a11y-discov-vocab/latest/#musicOnVisual) | 

[List 81; Code 11](https://ns.editeur.org/onix/en/81/11): Musical notation | 

**341**

/

**532** | 

**341** 0# **$a**musicOnVisual**$2**sapdv

or

|
|**341** 0# **$a**visual**$2**sapdv and **532** 8# **$a**Resource contains musical notations encoded in visual form. | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains information encoded in tactile form. Note that although an indication of a tactile mode often indicates the content is encoded using a braille system, this is not always the case. Tactile perception may also indicate, for example, the use of tactile graphics to convey information. | [tactile](https://www.w3.org/2021/a11y-discov-vocab/latest/#tactile) | (no equivalent) | **341** | **341** 0# **$a**tactile**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains text encoded in visual form. | [textOnVisual](https://www.w3.org/2021/a11y-discov-vocab/latest/#textOnVisual) | 

[List 81; Code 49](https://ns.editeur.org/onix/en/81/49): Images of text | 

**341** | 

**341** 0# **$a**textOnVisual**$2**sapdv

or

|**341** 0# **$a**visual**$2**sapdv and **532** 8# **$a**Resource contains text encoded in visual form. | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains information encoded as text character data. *Note: This value is not set if the only textual content is for navigational purposes. For example, an audiobook might include a table of contents, but it is not necessary to read the table of contents to read the work. Likewise, books with synchronized text-audio playback may only include headings to allow structured navigation.* | [textual](https://www.w3.org/2021/a11y-discov-vocab/latest/#textual) | 

- [List 81; Code 10](https://ns.editeur.org/onix/en/81/10) Text: (this is text as text)
- [List 81; Code 16](https://ns.editeur.org/onix/en/81/16) Additional text not part of main content
- [List 81; Code 17](https://ns.editeur.org/onix/en/81/17) Promotional text for other book product
- [List 81; Code 45](https://ns.editeur.org/onix/en/81/45) Text within images

| | **341** | **341** 0# **$a**textual**$2**sapdv | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains information encoded in visual form. *Note: This value is not set if the only visual imagery is presentational or not directly relevant to understanding the content. Examples of this type of imagery include cover images for publications, corporate logos, and purely decorative images.* | [visual](https://www.w3.org/2021/a11y-discov-vocab/latest/#visual) | 

Use the most relevant code

- [List 81; Code 06](https://ns.editeur.org/onix/en/81/06): Video
- [List 81; Code 07](https://ns.editeur.org/onix/en/81/07): Still images / graphics
- [List 81; Code 12](https://ns.editeur.org/onix/en/81/12): Maps and/or other cartographic content
- [List 81; Code 18](https://ns.editeur.org/onix/en/81/18): Photographs, or 
- [List 81; Code 19](https://ns.editeur.org/onix/en/81/19): Figures, diagrams, charts, graphs
- [List 81; Code 20](https://ns.editeur.org/onix/en/81/20): Additional images / graphics not part of main work
- [List 81; Code 24](https://ns.editeur.org/onix/en/81/24): Animated / interactive illustrations
- [List 81; Code 25](https://ns.editeur.org/onix/en/81/25): Narrative animation
- [List 81; Code 26](https://ns.editeur.org/onix/en/81/26): Video recording of a reading
- [List 81; Code 27](https://ns.editeur.org/onix/en/81/27): Performance - visual
- [List 81; Code 28](https://ns.editeur.org/onix/en/81/28): Other video
- [List 81; Code 44](https://ns.editeur.org/onix/en/81/44): Sequential art
- [List 81; Code 50](https://ns.editeur.org/onix/en/81/50): Video content without audio
 | **341** | **341** 0# **$a**visual**$2**sapdv | (no equivalent) | (no equivalent) | 231 $i07$2onix81 |
### [accessModeSufficient](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessModeSufficient)

> A list of single or combined accessModes that are sufficient to understand all the intellectual content of a resource.

ONIX crosswalks are for instances where accessModeSufficient includes this vocabulary entry alone; combinations may occur but are more difficult to crosswalk

| Definition | Schema.org | ONIX | MARC 21 Fields | Schema.org in MARC 21 | ONIX to Schema in MARC 21 | ONIX in MARC 21 using ONIX Codes* | UNIMARC |
|---|
| Indicates that auditory perception is necessary to consume the information. | [auditory](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-auditory) | 

[List 196; Code 51](https://ns.editeur.org/onix/en/196/51): All non-decorative content supports reading via pre-recorded audio

or

[List 81; Code 01](https://ns.editeur.org/onix/en/81/01): Audiobook

or both combined

[List 196; Code 51](https://ns.editeur.org/onix/en/196/51): All non-decorative content supports reading via pre-recorded audio

and

|
|[List 81; Code 01](https://ns.editeur.org/onix/en/81/01): Audiobook | (no equivalent) | (no equivalent) | (no equivalent) | *Awaiting clarification on recording ONIX codes in MARC 21 |  181 #0 $cspw$2rdacontent (may correspond only to human narration) | Indicates that tactile perception is necessary to consume the information. | [tactile](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-tactile) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains information encoded in textual form. *Note: This value is not set if the only textual content is for navigational purposes.* | [textual](https://www.w3.org/2021/a11y-discov-vocab/latest/#textual) | 

|[List 196; Code 52](https://ns.editeur.org/onix/en/196/52): All non-decorative content supports reading without sight | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that the resource contains some information encoded in textual form, but that visual perception is necessary to consume other parts of the resource. | 

[textual](https://www.w3.org/2021/a11y-discov-vocab/latest/#textual), [visual](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-visual)

or

|[visual](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-visual), [textual](https://www.w3.org/2021/a11y-discov-vocab/latest/#textual) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | Indicates that visual perception is necessary to consume the information. | [visual](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-visual) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) | (no equivalent) |
### [accessibilitySummary](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessibilitySummary)

> A human-readable summary of specific accessibility features or deficiencies, consistent with the other accessibility metadata but expressing subtleties such as "short descriptions are present but long descriptions will be needed for non-visual users" or "short descriptions are present and no long descriptions are needed." 

| Definition | Schema.org | ONIX | MARC 21 Fiels | Schema.org in MARC 21 | ONIX to Schema in MARC 21 | ONIX in MARC 21 using ONIX Codes* | UNIMARC |
|---|
| The accessibilitySummary property is a free-form field that allows authors to describe the accessible properties of the resource. As a result, it does not have an associated vocabulary. | [accessibilitySummary](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessibilitySummary) | 

[List 196; Code 00](https://ns.editeur.org/onix/en/196/00): Accessibility Summary - contains a short explanatory summary of the accessibility of the product. Used when the summary includes information also conveyed using other ONIX codes. 

Additionally

[List 196; Code 92](https://ns.editeur.org/onix/en/196/92): Accessibility Addendum - contains a short addendum to the accessibility detail of the product. Used when the summary is for information not conveyed with other ONIX codes.  | **532** | **532** 8# **$a**[Text] | (no equivalent) | *Awaiting clarification on recording ONIX codes in MARC 21 |  231 $i00$2onix196 |
### [accessibilityAPI](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessibilityAPI)

The metadata field accessibilityAPI does not apply to digital publications directly but rather to reading system software. We do not include it in this crosswalk. 
### [accessibilityControl](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessibilityControl)

The metadata field accessibilityControl does not apply to digital publications directly but rather to reading system software. We do not include it in this crosswalk.
## Acknowledgements

The editors would like to thank Christopher Saynor (Editeur), and Christopher Carr (Concordia University) for their invaluable contributions to this document.