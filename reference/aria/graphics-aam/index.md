---
source: aria
path: graphics-aam/index.html
type: aam
---

Graphics Accessibility API Mappings

 The Graphics Accessibility API Mappings defines how [user agents]() map the WAI-ARIA Graphics Module [[GRAPHICS-ARIA-1.0]] markup to platform [accessibility APIs](). It is intended for user agent developers responsible for accessibility in their user agent so that they can support the accessibility of graphics such as that created for [[SVG]] or [[HTML52]]. 

 The implementation of this specification in user agents enables authors to produce more accessible graphics by conveying common graphics semantics to assistive technologies. It provides Accessibility API Mapping guidance for the roles defined in the WAI-ARIA Graphics Module [[GRAPHICS-ARIA-1.0]]. 

 The Graphics Accessibility API Mappings is part of the WAI-ARIA suite described in the [WAI-ARIA Overview](https://www.w3.org/WAI/intro/aria.php). 

 This is an Editor's Draft of Graphics Accessibility API Mappings 1.0 by the [SVG Accessibility Task Force](https://www.w3.org/WAI/PF/svg-a11y-tf/), a joint task force of the [Accessible Rich Internet Applications Working Group](https://www.w3.org/WAI/ARIA/) and the [SVG Working Group](https://www.w3.org/Graphics/SVG/WG/). It provides guidance for mapping roles in [WAI-ARIA Graphics Module]() [[GRAPHICS-ARIA-1.0]] to accessibility APIs, and complements SVG-specific mappings in the [SVG Accessibility API Mappings]() [[SVG-AAM-1.0]]. It extends [Core Accessibility Mappings 1.1]() [[CORE-AAM-1.1]], and is part of a suite of similar technology-specific Accessibility API Mappings specifications. 

Feedback on any aspect of the specification is accepted. For this publication, the SVG Accessibility Task Force particularly seeks feedback on the following questions:

- Are mappings of graphics features clear and appropriate?
- Do the platform API mappings appropriately reflect the semantics defined for these roles in the WAI-ARIA Graphics Module?
- Is the relationship of this specification to [Core Accessibility API Mappings 1.1]() clear?
- Is the relationship of this specification to [WAI-ARIA Graphics Module]() and [WAI-ARIA 1.1]() clear?

 To comment, [file an issue in the W3C graphics-aam GitHub repository](https://github.com/w3c/graphics-aam/issues/new). If this is not feasible, send email to [public-aria@w3.org](mailto:public-aria@w3.org?subject=Graphics%20AAM%20public%20comment) ([comment archive](https://lists.w3.org/Archives/Public/public-aria/)). In-progress updates to the document may be viewed in the [publicly visible editors' draft](https://w3c.github.io/graphics-aam). 
## Introduction

The Graphics Accessibility API Mappings specification provides role mappings for the roles in the WAI-ARIA Graphics Module [[GRAPHICS-ARIA-1.0]].

 For web documents and applications, the essential semantic information is encapsulated within the Document Object Model (DOM). Assistive technologies obtain this information from the user agent, which maps elements and attributes to the platform Accessibility API. 

 The original suite of element semantics defined by WAI-ARIA 1.0 only considered graphics as individual embedded images, with no interactivity or meaningful semantic structure. It was therefore not sufficient for communicating complex graphics, such as labelled diagrams or data charts, or for interactive graphics. The WAI-ARIA Graphics Module defines a core set of three roles that can convey the structure of a graphic. This specification defines how [user agents]() should expose those roles to the [accessibility APIs]() currently in use, so that the semantic information is available to [assistive technologies]() that use those APIs. 

 For an introduction to WAI-ARIA, see the [WAI-ARIA Overview](https://www.w3.org/WAI/intro/aria.php). It is part of a set of resources that define and support the WAI-ARIA specification, including the following documents: 

- [Accessible Rich Internet Applications (WAI-ARIA) 1.1](https://www.w3.org/TR/wai-aria-1.1/) [[WAI-ARIA-1.1]], a planned W3C recommendation that extends the exising ARIA standard [[WAI-ARIA-1.0]]. It defines the core roles, states, and properties. 
- [WAI-ARIA Graphics Module](https://www.w3.org/TR/graphics-aria-1.0/) [[GRAPHICS-ARIA-1.0]], a planned W3C recommendation that defines graphics roles, states, and properties not included in [Accessible Rich Internet Applications (WAI-ARIA) 1.1](https://www.w3.org/TR/wai-aria-1.1/) [[WAI-ARIA-1.1]]. 
- [Core Accessibility API Mappings](https://www.w3.org/TR/core-aam-1.1/) specification [[CORE-AAM-1.1]], which expresses how WAI-ARIA[roles](), [states](), and [=ARIA/properties=] should be supported in user agents using platform accessibility APIs. 
- [SVG Accessibility API Mappings](https://www.w3.org/TR/svg-aam-1.0/) [[SVG-AAM-1.0]], a planned W3C recommendation, which expresses how WAI-ARIA[roles](), [states](), and [=ARIA/properties=] should be supported in user agents using platform accessibility APIs. 
- [Accessible Name and Description: Computation and API Mappings 1.1](https://www.w3.org/TR/accname-aam-1.1/) [[ACCNAME-AAM-1.1]], which outlines the specific steps user agents should follow in order to identify accessible names (labels) and descriptions (alternative text) for elements that are exposed to assistive technologies. 
- [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/), a WAI resource that describes how web content developers can develop accessible rich internet applications using WAI-ARIA. It provides detailed advice and examples directed primarily to web application developers, yet also useful to developers of user agents and assistive technologies. 

 Normative sections provide requirements that user agents and assistive technologies MUST follow for an implementation to conform to this specification. 

 Non-normative (informative) sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification. 
## Mapping WAI-ARIA to Accessibility APIs

### General rules for exposing WAI-ARIA semantics

This section MUST conform to [General rules for exposing WAI-ARIA semantics](#mapping_general) in [[!CORE-AAM-1.1]].
### Conflicts between native markup semantics and WAI-ARIA

User agents MUST conform to [Conflicts between native markup semantics and WAI-ARIA](#mapping_conflicts) in [[!CORE-AAM-1.1]].
### Exposing attributes that do not directly map to accessibility API properties

 User agents MUST conform to [Exposing attributes that do not directly map to accessibility API properties](#mapping_nodirect) in [[!CORE-AAM-1.1]]. 
## Role mapping

 Platform [accessibility APIs]() traditionally have had a finite set of predefined [roles]() that are expected by [assistive technologies]() on that platform and only one or two roles may be exposed. In contrast, WAI-ARIA allows multiple roles to be specified as an ordered set of space-separated valid role tokens. The additional roles are fallback roles similar to the concept of specifying multiple fonts in case the first choice font type is not supported. 
### General Rules

 User agents MUST conform to the Role Mapping [General Rules](#roleMappingGeneralRules) accessibility API computational requirements in [[!CORE-AAM-1.1]]. 
### Role Mapping Table

 This section defines how roles in graphics map to platform accessibility APIs based on their native host language semantics and when WAI-ARIA roles are applied. This section refers directly to the Core Accessibility API Mappings specification. 
#### `graphics-document`

|
|
| Graphics-ARIA Specification | [`graphics-document`](#graphics-document) | [Computed Role](https://w3c.github.io/core-aam/#roleMappingComputedRole) | `graphics-document` | MSAA + IAccessible2 Role + Other IAccessible2 Features | 

`ROLE_SYSTEM_DOCUMENT` + `STATE_SYSTEM_READONLY`

|
|IAccessible2: Object attribute `xml-roles:graphics-document`. | UIA Control Type + Other Features | Control Type: `'Document'`. | ATK/AT-SPI Role | 

|

Expose `ROLE_DOCUMENT_FRAME` and object attribute `xml-roles:graphics-document`. | AXAPI |  AXRole: `AXGroup` AXSubrole: `AXDocument` AXRoleDescription: `'document'` |
#### `graphics-object`

|
|
| Graphics-ARIA Specification | [`graphics-object`](#graphics-object) | [Computed Role](https://w3c.github.io/core-aam/#roleMappingComputedRole) | `graphics-object` | MSAA + IAccessible2 Role + Other IAccessible2 Features | `ROLE_SYSTEM_GROUPING` + 

|
|IAccessible2: Object attribute `xml-roles:graphics-object`. | UIA Control Type + Other Features | Control Type: `'Group'`. | ATK/AT-SPI Role | 

|

Expose `ROLE_PANEL` and object attribute `xml-roles:graphics-object`. | AXAPI |  AXRole: `AXGroup` AXSubrole: `<nil>` AXRoleDescription: `'group'` |
#### `graphics-symbol`

|
|
| Graphics-ARIA Specification | [`graphics-symbol`](#graphics-symbol) | [Computed Role](https://w3c.github.io/core-aam/#roleMappingComputedRole) | `graphics-symbol` | MSAA + IAccessible2 Role + Other IAccessible2 Features | `ROLE_SYSTEM_GRAPHIC`

|
|IAccessible2: Object attribute `xml-roles:graphics-symbol`. | UIA Control Type + Other Features | Control Type: `'Image'`. | ATK/AT-SPI Role | 

|

Expose `ROLE_IMAGE` and object attribute `xml-roles:graphics-symbol`. | AXAPI |  AXRole: `AXImage` AXSubrole: `<nil>` AXRoleDescription: `'image'` |
## Change Log

The full [commit history to Graphics Accessibility API Mappings 1.0](https://github.com/w3c/graphics-aam/commits/main/index.html) is available.
## Substantive changes since the [First Public Working Draft](https://www.w3.org/TR/2016/WD-graphics-aam-1.0-20160908/)

- 2017-11-10: Fix macOS mapping for graphics-symbol.
- 2017-11-15: Fix ATK mappings
- 2017-12-04: Fix macOS mapping for graphics-symbol; Update UIA mappings

### Acknowledgments

The following people contributed to the development of this document.

#### Participants active in the SVG accessibility task force at the time of publication

- Amelia Bellamy-Royds (Invited expert)
- Fred Esch (IBM Corporation)
- Charles McCathieNevile (Yandex)
- Charu Pandhi (IBM Corporation)
- Doug Schepers (W3C Staff)
- Richard Schwerdtfeger (Knowbility)
- Léonie Watson (The Paciello Group)
- Jason White (Educational Testing Service)

#### Participants active in the ARIA WG at the time of publication