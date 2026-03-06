---
source: a11y-discov-vocab
path: crosswalk/indexOld.html
type: general
---

Schema.org Accessibility Properties Crosswalk

This document crosswalks the accessibility metadata for Schema.org, EPUB, and ONIX.
## EPUB and ONIX

The following table provides a crosswalk between the properties defined in the [EPUB Accessibility specification](https://www.w3.org/TR/epub-a11y-11) [[EPUB-A11Y-11]] and [The EPUB Accessibility exemption property](https://www.w3.org/TR/epub-a11y-exemption/) [[EPUB-A11Y-Exemption]] and the equivalents defined in the ONIX metadata standard [[ONIX]].

The `conformsTo` term used in EPUB is drawn from [Dublin Core](http://www.dublincore.org/specifications/dublin-core/dcmi-terms/#terms-conformsTo).

Unless stated otherwise, all code values are from ONIX [code list 196](https://ns.editeur.org/onix/en/196): E-publication Accessibility Details.

| EPUB | ONIX |
|---|
| 

[`certifiedBy`](https://www.w3.org/TR/epub-a11y/#certifiedBy) | 

|[Code 90](https://ns.editeur.org/onix/en/196/90): Compliance certification by (name) | 

[`certifierReport`](https://www.w3.org/TR/epub-a11y/#certifierReport) | 

[Code 94](https://ns.editeur.org/onix/en/196/94): Compliance web page for detailed accessibility information

or, if a publisher is self-certifying,

|[Code 96](https://ns.editeur.org/onix/en/196/96): Publisher's web page for detailed accessibility information | 

[`certifierCredential`](https://www.w3.org/TR/epub-a11y/#certifierCredential) | 

|[Code 93](https://ns.editeur.org/onix/en/196/93): Compliance certification by (URL) | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.0 Level A` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 80](https://ns.editeur.org/onix/en/196/80): WCAG v2.0

|[Code 84](https://ns.editeur.org/onix/en/196/84): WCAG level A | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.0 Level AA` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 80](https://ns.editeur.org/onix/en/196/80): WCAG v2.0

|[Code 85](https://ns.editeur.org/onix/en/196/85): WCAG level AA | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.0 Level AAA` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 80](https://ns.editeur.org/onix/en/196/80): WCAG v2.0

|[Code 86](https://ns.editeur.org/onix/en/196/86): WCAG level AAA | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.1 Level A` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 81](https://ns.editeur.org/onix/en/196/81): WCAG v2.1

|[Code 84](https://ns.editeur.org/onix/en/196/84): WCAG level A | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.1 Level AA` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 81](https://ns.editeur.org/onix/en/196/81): WCAG v2.1

|[Code 85](https://ns.editeur.org/onix/en/196/85): WCAG level AA | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.1 Level AAA` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 81](https://ns.editeur.org/onix/en/196/81): WCAG v2.1

|[Code 86](https://ns.editeur.org/onix/en/196/86): WCAG level AAA | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.2 Level A` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 82](https://ns.editeur.org/onix/en/196/82): WCAG v2.2

|[Code 84](https://ns.editeur.org/onix/en/196/84): WCAG level A | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.2 Level AA` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 82](https://ns.editeur.org/onix/en/196/82): WCAG v2.2

|[Code 85](https://ns.editeur.org/onix/en/196/85): WCAG level AA | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the text string`EPUB Accessibility 1.1 - WCAG 2.1 Level AAA` | 

[Code 04](https://ns.editeur.org/onix/en/196/04): EPUB Accessibility Specification 1.1

[Code 82](https://ns.editeur.org/onix/en/196/82): WCAG v2.2

|[Code 86](https://ns.editeur.org/onix/en/196/86): WCAG level AAA | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the URL `http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-a` | 

|[Code 02](https://ns.editeur.org/onix/en/196/02): EPUB Accessibility Specification 1.0 A | 

[`dcterms:conformsTo`](https://www.w3.org/TR/epub-a11y/#sec-conf-reporting-pub) with the URL `http://www.idpf.org/epub/a11y/accessibility-20170105.html#wcag-aa` | 

|[Code 03](https://ns.editeur.org/onix/en/196/03): EPUB Accessibility Specification 1.0 AA | 

`[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)` with the text string`[eaa-microenterprise](https://www.w3.org/TR/epub-a11y-exemption/#eaa-microenterprise)` | 

|[Code 75](https://ns.editeur.org/onix/en/196/75): EAA exception 1 - Micro-enterprises | 

`[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)` with the text string`[eaa-disproportionate-burden](https://www.w3.org/TR/epub-a11y-exemption/#eaa-disproportionate-burden)` | 

|[Code 76](https://ns.editeur.org/onix/en/196/76): EAA exception 2 - Disproportionate burden | 

`[a11y:exemption](https://www.w3.org/TR/epub-a11y-exemption/#exemption-property)` with the text string`[eaa-fundamental-alteration](https://www.w3.org/TR/epub-a11y-exemption/#eaa-fundamental-alteration)` | 

[Code 77](https://ns.editeur.org/onix/en/196/77): EAA exception 3 - Fundamental modification |
## Schema.org and ONIX

The following table provides a crosswalk between the Schema.org metadata and ONIX standard [[ONIX]].

Unless stated otherwise, all code values are from ONIX [code list 196](https://ns.editeur.org/onix/en/196): E-publication Accessibility Details.

| Schema.org | ONIX |
|---|
|
| accessibilityFeature | 

[`alternativeText`](https://www.w3.org/2021/a11y-discov-vocab/latest/#alternativeText) | 

|[Code 14](https://ns.editeur.org/onix/en/196/14): Short alternative descriptions | 

[`annotations`](https://www.w3.org/2021/a11y-discov-vocab/latest/#annotations) | 

|[List 21](https://ns.editeur.org/onix/en/21): Edition type, [Code ANN](https://ns.editeur.org/onix/en/21/ANN): Annotated edition | 

[`ARIA`](https://www.w3.org/2021/a11y-discov-vocab/latest/#alternativeText) | 

|[Code 30](https://ns.editeur.org/onix/en/196/30): ARIA roles provided | 

[`audioDescription`](https://www.w3.org/2021/a11y-discov-vocab/latest/#audioDescription) | 

|[Code 28](https://ns.editeur.org/onix/en/196/28): Full alternative audio descriptions | 

[`bookmarks`](https://www.w3.org/2021/a11y-discov-vocab/latest/#bookmarks) (*deprecated*) | 

|– | 

[`braille`](https://www.w3.org/2021/a11y-discov-vocab/latest/#braille) | 

[List 21](https://ns.editeur.org/onix/en/21): Edition type, [Code BRL](https://ns.editeur.org/onix/en/21/BRL): Braille edition

or

|[List 175](https://ns.editeur.org/onix/en/175): Product form detail, [Code E146](https://ns.editeur.org/onix/en/175/E146): BRF(Braille-ready file) Electronic Braille file | 

[`captions`](https://www.w3.org/2021/a11y-discov-vocab/latest/#captions) (*deprecated*) | 

|– | 

[`ChemML`](https://www.w3.org/2021/a11y-discov-vocab/latest/#ChemML) | 

|[Code 18](https://ns.editeur.org/onix/en/196/18): Accessible chem content | 

[`closedCaptions`](https://www.w3.org/2021/a11y-discov-vocab/latest/#closedCaptions) | 

|[List 175](https://ns.editeur.org/onix/en/175): Product form detail, [Code V210](https://ns.editeur.org/onix/en/175/V210): Closed captions | 

[`describedMath`](https://www.w3.org/2021/a11y-discov-vocab/latest/#describedMath) | 

[Code 14](https://ns.editeur.org/onix/en/196/14): Short alternative textual descriptions

along with

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 48](https://ns.editeur.org/onix/en/81/48): Mathematical content | 

[`displayTransformability`](https://www.w3.org/2021/a11y-discov-vocab/latest/#displayTransformability) | 

|[Code 36](https://ns.editeur.org/onix/en/196/36): All textual content can be modified | 

[`fullRubyAnnotations`](https://www.w3.org/2021/a11y-discov-vocab/latest/#fullRubyAnnotations) | 

|– | 

[`highContrastAudio`](https://www.w3.org/2021/a11y-discov-vocab/latest/#highContrastAudio) | 

|[Code 27](https://ns.editeur.org/onix/en/196/27): Use of high contrast between foreground and background audio | 

[`highContrastDisplay`](https://www.w3.org/2021/a11y-discov-vocab/latest/#highContrastDisplay) | 

[Code 26](https://ns.editeur.org/onix/en/196/26): Use of high contrast between text and background color

and

|[Code 37](https://ns.editeur.org/onix/en/196/37): Use of ultra-high contrast between text foreground and background | 

[`horizontalWriting`](https://www.w3.org/2021/a11y-discov-vocab/latest/#horizontalWriting) | 

|– | 

[`index`](https://www.w3.org/2021/a11y-discov-vocab/latest/#index) | 

|[Code 12](https://ns.editeur.org/onix/en/196/12): Index navigation | 

[`largePrint`](https://www.w3.org/2021/a11y-discov-vocab/latest/#largePrint) | 

[List 21](https://ns.editeur.org/onix/en/21): Edition type, [Code LTE](https://ns.editeur.org/onix/en/21/LTE): Large type / large print edition

and

|[List 21](https://ns.editeur.org/onix/en/21): Edition type, [Code ULP](https://ns.editeur.org/onix/en/21/ULP): Ultra large print edition | 

[`latex`](https://www.w3.org/2021/a11y-discov-vocab/latest/#latex) | 

[Code 35](https://ns.editeur.org/onix/en/196/35): Accessible math content (as LaTeX)

should be used with

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 48](https://ns.editeur.org/onix/en/81/48): Mathematical content | 

[`latex-chemistry`](https://www.w3.org/2021/a11y-discov-vocab/latest/#latext-chemistry) | 

|– | 

[`longDescription`](https://www.w3.org/2021/a11y-discov-vocab/latest/#longDescription) | 

[Code 15](https://ns.editeur.org/onix/en/196/15): Full alternative descriptions

|[Code 16](https://ns.editeur.org/onix/en/196/16): Visualised data also available as non-graphical data | 

[`MathML`](https://www.w3.org/2021/a11y-discov-vocab/latest/#mathml) | 

|[Code 17:](https://ns.editeur.org/onix/en/196/17) Accessible math content | 

[`MathML-chemistry`](https://www.w3.org/2021/a11y-discov-vocab/latest/#mathml-chemistry) | 

|[Code 34:](https://ns.editeur.org/onix/en/196/34) Accessible chemistry content (as MathML) | 

[`none`](https://www.w3.org/2021/a11y-discov-vocab/latest/#feature-none) | 

|[Code 09](https://ns.editeur.org/onix/en/196/09): Inaccessible, or known limited accessibility | 

[`openCaptions`](https://www.w3.org/2021/a11y-discov-vocab/latest/#openCaptions) | 

|[List 175](https://ns.editeur.org/onix/en/175): Product form detail, [Code V211](https://ns.editeur.org/onix/en/175/V211): Open captions | 

[`pageBreakMarkers`](https://www.w3.org/2021/a11y-discov-vocab/latest/#pageBreakMarkers) (formerly `printPageNumbers`) | 

|[Code 19](https://ns.editeur.org/onix/en/196/19): Print-equivalent page numbering | 

[`pageNavigation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#pageNavigation) | 

|– | 

[`readingOrder`](https://www.w3.org/2021/a11y-discov-vocab/latest/#readingOrder) | 

|[Code 13](https://ns.editeur.org/onix/en/196/13): Reading order | 

[`rubyAnnotations`](https://www.w3.org/2021/a11y-discov-vocab/latest/#rubyAnnotations) | 

|– | 

[`signLanguage`](https://www.w3.org/2021/a11y-discov-vocab/latest/#signLanguage) | 

|[List 175](https://ns.editeur.org/onix/en/175): Product form detail, [Code V213](https://ns.editeur.org/onix/en/175/V213): Sign language interpretation | 

[`structuralNavigation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#structuralNavigation) | 

|[Code 29](https://ns.editeur.org/onix/en/196/29): Next / Previous structural navigation | 

[`sychronizedAudioText`](https://www.w3.org/2021/a11y-discov-vocab/latest/#sychronizedAudioText) | 

|[Code 20](https://ns.editeur.org/onix/en/196/20): Synchronised pre-recorded audio | 

[`tableOfContents`](https://www.w3.org/2021/a11y-discov-vocab/latest/#tableOfContents) | 

|[Code 11](https://ns.editeur.org/onix/en/196/11): Table of contents navigation | 

[`taggedPDF`](https://www.w3.org/2021/a11y-discov-vocab/latest/#taggedPDF) | 

[Code 05](https://ns.editeur.org/onix/en/196/05): PDF/UA

|[Code 06](https://ns.editeur.org/onix/en/196/06): PDF/UA-2 | 

[`tactileGraphic`](https://www.w3.org/2021/a11y-discov-vocab/latest/#tactileGraphic) | 

|– | 

[`tactileObject`](https://www.w3.org/2021/a11y-discov-vocab/latest/#tactileObject) | 

|– | 

[`timingControl`](https://www.w3.org/2021/a11y-discov-vocab/latest/#timingControl) | 

|– | 

[`transcript`](https://www.w3.org/2021/a11y-discov-vocab/latest/#transcript) | 

|[List 175](https://ns.editeur.org/onix/en/175): Product form detail, [Code V212](https://ns.editeur.org/onix/en/175/V212): Transcript | 

[`ttsMarkup`](https://www.w3.org/2021/a11y-discov-vocab/latest/#ttsMarkup) | 

[Code 21](https://ns.editeur.org/onix/en/196/21): Text-to-speech hinting provided

|[Code 22](https://ns.editeur.org/onix/en/196/22): Language tagging provided | 

[`unknown`](https://www.w3.org/2021/a11y-discov-vocab/latest/#feature-unknown) | 

|[Code 08](https://ns.editeur.org/onix/en/196/08): Unknown accessibility | 

[`unlocked`](https://www.w3.org/2021/a11y-discov-vocab/latest/#unlocked) | 

|[List 144:](https://ns.editeur.org/onix/en/144) E-publication technical protection, [Code 00](https://ns.editeur.org/onix/en/144/00): None | 

[`verticalWriting`](https://www.w3.org/2021/a11y-discov-vocab/latest/#verticalWriting) | 

|– | 

[`withAdditionalWordSegmentation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#withAdditionalWordSegmentation) | 

|– | 

[`withoutAdditionalWordSegmentation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#withoutAdditionalWordSegmentation) | 

|– | 

– | 

|[Code 31](https://ns.editeur.org/onix/en/196/31): Accessible controls provided | 

– | 

|[Code 24](https://ns.editeur.org/onix/en/196/24): Dyslexia readability | 

– | 

|[Code 32](https://ns.editeur.org/onix/en/196/32): Landmark navigation | 

– | 

|[Code 10](https://ns.editeur.org/onix/en/196/10): No reading system accessibility options disabled | 

– | 

|
|[Code 25](https://ns.editeur.org/onix/en/196/25): Use of color is not sole means of conveying information | accessibilityHazard | 

[`flashing`](https://www.w3.org/2021/a11y-discov-vocab/latest/#flashing) | 

|[List 143](https://ns.editeur.org/onix/en/143): US CPSIA or other international hazard warning type, [Code 13](https://ns.editeur.org/onix/en/143/13): WARNING – Flashing hazard | 

[`motionSimulation`](https://www.w3.org/2021/a11y-discov-vocab/latest/#motionSimulation) | 

|[List 143](https://ns.editeur.org/onix/en/143): US CPSIA or other international hazard warning type, [Code 17](https://ns.editeur.org/onix/en/143/17): WARNING – Motion simulation hazard | 

[`sound`](https://www.w3.org/2021/a11y-discov-vocab/latest/#sound) | 

|[List 143](https://ns.editeur.org/onix/en/143): US CPSIA or other international hazard warning type, [Code 15](https://ns.editeur.org/onix/en/143/15): WARNING – Sound hazard | 

[`none`](https://www.w3.org/2021/a11y-discov-vocab/latest/#hazard-none) | 

|[List: 143; Code: 00](https://ns.editeur.org/onix/en/143/00) No known hazards or warnings | 

[`noFlashingHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#noFlashingHazard) | 

|[List 143](https://ns.editeur.org/onix/en/143): US CPSIA or other international hazard warning type, [Code 14](https://ns.editeur.org/onix/en/143/14): No flashing hazard warning necessary | 

[`noMotionSimulationHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#noMotionSimulationHazard) | 

|[List 143](https://ns.editeur.org/onix/en/143): US CPSIA or other international hazard warning type, [Code 18](https://ns.editeur.org/onix/en/143/18): No motion simulation hazard warning necessary | 

[`noSoundHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#noSoundHazard) | 

|[List 143](https://ns.editeur.org/onix/en/143): US CPSIA or other international hazard warning type, [Code 16](https://ns.editeur.org/onix/en/143/16): No sound hazard warning necessary | 

[`unknown`](https://www.w3.org/2021/a11y-discov-vocab/latest/#hazard-unknown) | 

|
|– | 

[`unknownFlashingHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#unknownFlashingHazard) | 

|[List: 143; Code: 24](https://ns.editeur.org/onix/en/143/24) Flashing risk unknown | 

[`unknownMotionSimulationHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#unknownMotionSimulationHazard) | 

|[List: 143; Code: 26](https://ns.editeur.org/onix/en/143/26) Motion simulation unknown | 

[`unknownSoundHazard`](https://www.w3.org/2021/a11y-discov-vocab/latest/#unknownSoundHazard) | 

|
|
|
|
|
|[List: 143; Code: 25](https://ns.editeur.org/onix/en/143/25) Sound risk unknown | accessibilityAPI | The metadata accessibilityAPI does not really apply to EPUBs directly but rather to the Reading System itself. Therefore we have not included it here in this crosswalk to ONIX. | accessibilityControl | The metadata accessibilityControl does not really apply to EPUBs directly but rather to the Reading System itself. Therefore we have not included it here in this crosswalk to ONIX. | accessMode | 

[`auditory`](https://www.w3.org/2021/a11y-discov-vocab/latest/#auditory) | 

[List 81](https://ns.editeur.org/onix/en/81): Product content type, 

- [Code 01](https://ns.editeur.org/onix/en/81/01): Audiobook

plus types of audio content
- [Code 22](https://ns.editeur.org/onix/en/81/22): Additional audio content not part of main content
- [Code 13](https://ns.editeur.org/onix/en/81/13): Other speech content
- [Code 03](https://ns.editeur.org/onix/en/81/03): Music recording
- [Code 04](https://ns.editeur.org/onix/en/81/04): Other audio
- [Code 21](https://ns.editeur.org/onix/en/81/21): Partial performance – spoken word
- [Code 23](https://ns.editeur.org/onix/en/81/23): Promotional audio for other book product

| | 

[`chartOnVisual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#chartOnVisual) | 

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 19](https://ns.editeur.org/onix/en/81/19): Figures, Diagrams, Charts | 

[`chemOnVisual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#chemOnVisual) | 

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 47](https://ns.editeur.org/onix/en/81/47): Chemical content | 

[`colorDependent`](https://www.w3.org/2021/a11y-discov-vocab/latest/#colorDependent) | 

|– | 

[`diagramOnVisual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#diagramOnVisual) | 

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 19](https://ns.editeur.org/onix/en/81/19): Figures, Diagrams, Charts | 

[`mathOnVisual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#mathOnVisual) | 

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 48](https://ns.editeur.org/onix/en/81/48): Mathematical content | 

[`musicOnVisual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#musicOnVisual) | 

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 11](https://ns.editeur.org/onix/en/81/11): Musical notation | 

[`tactile`](https://www.w3.org/2021/a11y-discov-vocab/latest/#tactile) | 

|– | 

[`textOnVisual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#textOnVisual) | 

|[List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 49](https://ns.editeur.org/onix/en/81/49): Images of text | 

[`textual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#textual) | 

- [List 196](https://ns.editeur.org/onix/en/196): E-publication Accessibility Details, [Code 52](https://ns.editeur.org/onix/en/196/52): All non-decorative content supports reading without sight
- [List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 10](https://ns.editeur.org/onix/en/81/10): Text

| | 

[`visual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#visual) | 

[List 81](https://ns.editeur.org/onix/en/81): Product content type,

- [Code 07](https://ns.editeur.org/onix/en/81/07): Still images / graphics, or
- [Code 18](https://ns.editeur.org/onix/en/81/18): Photographs, or 
- [Code 19](https://ns.editeur.org/onix/en/81/19): Figures, diagrams, charts, graphs, or 
- [Code 20](https://ns.editeur.org/onix/en/81/20): Additional images / graphics not part of main work, or 
- [Code 12](https://ns.editeur.org/onix/en/81/12): Maps and/or other cartographic content, or
- [Code 46](https://ns.editeur.org/onix/en/81/46): Decorative images or graphics, or
- [Code 50](https://ns.editeur.org/onix/en/81/50): Video content without audio, or
- [Code 24](https://ns.editeur.org/onix/en/81/24): Animated / interactive illustrations

|
|
| | accessModeSufficient | ONIX crosswalks are for instances where accessModeSufficient includes this vocabulary entry alone; combinations may occur but are more difficult to crosswalk | 

[`auditory`](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-auditory) | 

- [List 81](https://ns.editeur.org/onix/en/81): Product content type, [Code 01](https://ns.editeur.org/onix/en/81/01): Audiobook
- [List 196](https://ns.editeur.org/onix/en/196): E-publication Accessibility Details, [Code 51](https://ns.editeur.org/onix/en/196/51): All non-decorative content supports reading via pre-recorded audio

| | 

[`tactile`](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-tactile) | 

|– | 

[`textual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-textual) | 

|[List 196](https://ns.editeur.org/onix/en/196): E-publication Accessibility Details, [Code 52](https://ns.editeur.org/onix/en/196/52): All non-decorative content supports reading without sight | 

[`visual`](https://www.w3.org/2021/a11y-discov-vocab/latest/#ams-visual) | 

|
|– | accessibilitySummary | 

[`accessibilitySummary`](https://www.w3.org/2021/a11y-discov-vocab/latest/#accessibilitySummary)

Human-readable text | 

- [Code 00](https://ns.editeur.org/onix/en/196/00): Accessibility summary
- [Code 92](https://ns.editeur.org/onix/en/196/92): Accessibility addendum

If present, include information from Codes:

- [95](https://ns.editeur.org/onix/en/196/95): Trusted intermediary's web page for detailed accessibility information
- [96](https://ns.editeur.org/onix/en/196/96): Publisher's web page for detailed accessibility information
- [98](https://ns.editeur.org/onix/en/196/98): Trusted Intermediary contact
- [99](https://ns.editeur.org/onix/en/196/99): Publisher contact for further accessibility information
 |
## Acknowledgements

The editors would like to thank Christopher Saynor (Editeur) for his invaluable help reviewing this document.