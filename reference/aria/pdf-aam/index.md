---
source: aria
path: pdf-aam/index.html
type: aam
---

PDF Accessibility API Mappings 1.0
## Abstract

 This document describes how [=user agents=] should expose semantics of PDF content to [accessibility APIs](). This helps users with disabilities to obtain and interact with information using [assistive technologies](). Documenting these mappings promotes interoperable exposure of roles, states, properties, and events implemented by accessibility APIs and helps to ensure that this information appears in a manner consistent with author intent. 
## Status of This Document

 The Accessible Rich Internet Applications Working Group seeks feedback on any aspect of the specification. When submitting feedback, please consider issues in the context of the companion documents. To comment, [file an issue in the W3C pdf-aam GitHub repository](https://github.com/w3c/pdf-aam/issues/new). If this is not feasible, send email to [public-aria@w3.org](mailto:public-aria@w3.org?subject=Comment%20on%20PDF-AAM%201.2) ([comment archive](http://lists.w3.org/Archives/Public/public-aria/)). In-progress updates to the document may be viewed in the [publicly visible editors' draft](http://w3c.github.io/pdf-aam/). 
## Introduction

This section is non-normative.

 PDF pages do not necessarily include semantic markup, which occurs in PDF files via the elements of Tagged PDF, including PDF structure elements, structure attributes, and property lists associated with marked content sequences. These features are defined in PDF’s specification, currently ISO 32000-2, in clauses 14.6 – 14.9. Tagged PDF was introduced to PDF with PDF 1.4 in 2001. 

 This specification defines how PDF user agents (commonly referred to as “PDF processors” in ISO standards for PDF technology) respond to and expose PLSIs (structure elements, structure attributes, or property lists associated with marked content, etc., as defined in ISO 32000-2 clauses 14.7–14.9). 

 Users often access PDF content using assistive technologies that rely on platform accessibility API to obtain and interact with information on a PDF page. This specification is part of the following suite of accessibility API mapping specifications for content rendered by user agents: 

- Accessible Name and Description Computation 1.2
- Core Accessibility API Mappings 1.2
- HTML Accessibility API Mappings 1.0 (this specification)
- MathML Accessibility API Mappings 1.0
- SVG Accessibility API Mappings

## PDF-specific Terms & Definitions

**PDF Logical Structure Item (PLSI)**
: can represent any or all of the following: Structure Element, Structure Attribute, Property list associated with marked content, or Associated File(s)

Normative sections provide requirements that user agents and assistive technologies MUST follow for an implementation to conform to this specification.

 Non-normative (informative) sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification. 
## Mapping PDF Logical Structure Items to Accessibility APIs

### General Rules for Exposing PDF Semantics via HTML or WAI-ARIA Semantics

 Unless indicated otherwise, a PLSI with default Accessible Rich Internet Applications (WAI-ARIA) 1.2 semantics MUST be exposed to the platform accessibility APIs according to the relevant WAI-ARIA mappings defined in the [[[Core-AAM-1.2]]] specification. Where a PLSI has equivalent semantics to a WAI-ARIA role, user agents MUST expose such semantic information to the platform for the WAI-ARIA accessibility APIs in a way that conforms to the WAI-ARIA semantics in the Core Accessibility API Mappings 1.2. 

 In some cases, features present in a PDF may not map to a WAI-ARIA role specified in the [[[Core-AAM-1.2]]]. In such cases a relevant HTML Accessibility API Mapping may exist. In those cases, a PLSI is mapped to that HTML Accessibility API. Where a PLSI has equivalent semantics to an HTML element, but not a WAI-ARIA role, user agents MUST expose such semantic information to the platform for HTML accessibility APIs in a way that conforms to the [HTML Accessibility API Mappings 1.0](https://www.w3.org/TR/html-aam-1.0/). 
### Exposing PLSIs That Do Not Directly Map to Accessibility APIs

 Where a PLSI does not have any default HTML or WAI-ARIA semantics, the applicable mapping for each platform accessibility API is defined by this specification. 
### Exposing PLSIs That Require a Minimum Role

 A minimum role is the equivalent WAI-ARIA role a PLSI will map to if the element does not have a more specific implicit role or platform role mappings, e.g., a non-generic role. Minimum roles help ensure that users of assistive technologies get the best possible experience for valid PLSIs where otherwise a role would not be exposed. 

A minimum role is provided when all of the following conditions are true:

-  the author has not specified a valid explicit WAI-ARIA role to the element, or the specified role is either `none`, `presentation`, or generic; 
-  the element either has no implicit WAI-ARIA role or platform role mappings, or it has an implicit generic or `none` computed role; 
- and the author has specified attributes which require a minimum role mapping for the element.

 The HTML Attribute State and Property Mappings section identifies the specific global attributes which would require an element map to a minimum role. When these conditions are met, the browser MUST expose an object using the mappings defined in CORE-AAM for the specified minimum role. If the element has multiple attributes specified which require a minimum role be returned as the computed role for the element, prioritize the more specific role in the ARIA taxonomy. 
### PDF Element Role Mappings

PLSIs with implicit WAI-ARIA role semantics MUST be mapped to platform accessibility APIs according to the identified WAI-ARIA role mapping as defined in the [Core AAM 1.2](https://www.w3.org/TR/core-aam-1.2/) specification. 

 Where a PLSI is indicated as having “No corresponding (WAI-ARIA) role”, or is mapped to the generic role, user agents MUST NOT expose the `aria-roledescription` property value in the accessibility tree unless the element has an explicit, conforming role attribute value which [WAI-ARIA 1.2](https://www.w3.org/TR/wai-aria-1.2/) does not prohibit the use of `aria-roledescription`. 

 Some HTML elements expose implicit WAI-ARIA roles depending on whether they have been provided an accessible name. How an element participates in the computation of its own or another element’s accessible name and/or accessible description is described in the Accessible Name and Description Computation section of this document. 
## Mapping WAI-ARIA to Accessibility APIs

TBD. Should we duplicate or cross-reference this content from the corresponding Core-AAM section?
## Role mapping

TBD. Should we duplicate or cross-reference this content from the corresponding Core-AAM section?
## General rules

TBD. Should we duplicate or cross-reference this content from the corresponding Core-AAM section?
### Role Mapping Tables

#### ` Document (Child of Structure tree root)`

|
|
|
|
|
|
| ARIA Specification | [Role: `generic `](#role-map-generic) | Analogous HTML Element | [Role: `body`](#el-body) | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: `only processor instructions` |
#### ` Document (Logical document within a parent document)`

|
|
|
|
|
|
| ARIA Specification | [Role: `generic `](#role-map-generic) | Analogous HTML Element | Use WAI-ARIA mapping | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: `Added note - question for the group... A screen reader shouldn't "announce" when it hits the first Document tag but should it "announce" when it hits "nested" (subsequent) Document tags, to tell someone they are in a "second" document? AND... the same question applies to Document Fragment, too. If "Yes," how do we indicate that in the AAM?)` |
#### ` Sect`

|
|
|
|
|
|
| ARIA Specification | [ Role: `region IF there is an accessible name. Otherwise use generic`](role-map-region) | Analogous HTML Element | [Role: `section`](el-section) | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: `To calculate the "accessible name": The first Hn descendant that is not a descendant of another Sect element provides the accessible name.` |
#### ` P`

|
|
|
|
|
|
| ARIA Specification | [Role: `paragraph `](#role-map-paragraph) | Analogous HTML Element | Use WAI-ARIA mapping | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Use WAI-ARIA mapping |
#### ` Hn (H1 thru H6)`

|
|
|
|
|
|
| ARIA Specification | [Role: `ARIA heading (role)`](#role-map-heading)[Property: `ARIA level (property)`](#ariaLevel) | Analogous HTML Element | Use WAI-ARIA mapping | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: `heading with the aria-level property set to the number in the element's tag name.` |
#### ` Lbl` (associated with a Form element)

|
|
|
|
|
|
| ARIA Specification | No corresponding role | Analogous HTML Element | [Role: `label`](#el-label) | MSAA + IAccessible2 | Use HTML-AAM mapping | UIA | Use HTML-AAM mapping | ATK/AT-SPI | Use HTML-AAM mapping | AX API[[Note 1](#ftn.note1)] | Use HTML-AAM mapping | Notes: | `` |
#### ` Lbl` (Not associated with a Form element)

|
|
|
|
|
|
| ARIA Specification | [Role: `generic`](#role-map-generic) | Analogous HTML Element | Use WAI-ARIA mapping | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Label types, especially for lists in UA-2, will receive further guidance at a future time. |
#### ` Lbl (ListNumbering, Description, New ListNumbering in PDF 2.0)`

|
|
|
|
|
|
| ARIA Specification | [Role: `term `](#role-map-term) | Analogous HTML Element | [Role: `dt`](#el-dt) | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: ` Use WAI-ARIA mapping - BUT - "computed role" may change` |
#### `Link`

|
|
|
|
|
|
| ARIA Specification | [Role: `link`](#role-map-link) | Analogous HTML Element | [Role: `a (represents a hyperlink)`](#el-a)[Role: `area (represents a hyperlink)`](#el-area ) | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: `both "a" and "area" point to "link" in ARIA and say to use WAI-ARIA mapping` |
#### ` Link (Does not contain an annotation OR contains an annotation that doesn't go anywhere)`

|
|
|
|
|
|
| ARIA Specification | [`generic `](#role-map-generic) | Analogous HTML Element | [Role: `a (represents a hyperlink)`](#el-a)[Role: `area (represents a hyperlink)`](#el-area ) | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: `Use WAI-ARIA mapping` |
#### ` Attribute (TextDecorationType Underline)`

|
|
|
|
|
|
| ARIA Specification | [`generic `](#role-map-generic) | Analogous HTML Element | Use WAI-ARIA mapping | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK/AT-SPI | Use WAI-ARIA mapping | AX API[[Note 1](#ftn.note1)] | Use WAI-ARIA mapping | Notes: | Note from PDFa: `Exposed by platform specific underline text styles.` |
## Special Processing Requiring Additional Computation

TBD. Should we duplicate or cross-reference this content from the corresponding Core-AAM section?
## Actions

TBD. Should we duplicate or cross-reference this content from the corresponding Core-AAM section?
## Privacy considerations

TBD. Should we duplicate or cross-reference this content from the corresponding Core-AAM section?
## Security considerations

This specification introduces no new security considerations.
## Change Log

TBD. Should we duplicate or cross-reference this content from the corresponding Core-AAM section?
### Acknowledgments

The following people contributed to the development of this document.