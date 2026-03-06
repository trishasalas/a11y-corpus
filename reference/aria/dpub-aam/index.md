---
source: aria
path: dpub-aam/index.html
type: aam
---

Digital Publishing Accessibility API Mappings 1.1

 Digital Publishing Accessibility API Mappings (DPUB-AAM) defines how [=user agents=] map the Digital Publishing WAI-ARIA Module [[dpub-aria-1.1]] markup to platform [accessibility APIs](). It is intended for developers who are responsible for accessibility in their user agent so that they can support the accessibility content produced for digital publishing. 

Future updates to this specification may incorporate [new features](https://www.w3.org/policies/process/20231103/#allow-new-features).

**Living specification** — This document is maintained as a living specification. For the latest normative version, visit [Digital Publishing Accessibility API Mappings](https://www.w3.org/TR/dpub-aam/). 
## Introduction

 The implementation of this specification in user agents enables authors to produce more accessible e-books by conveying structural book constructs that are used by the digital publishing industry to assistive technologies. It does this by extending the [Core Accessibility API Mappings 1.1](https://www.w3.org/TR/core-aam-1.1/) [[CORE-AAM-1.1]] and the [Accessible Name and Description Computation 1.2](https://www.w3.org/TR/accname-1.2/) [[ACCNAME-1.2]] specifications for user agents. It provides Accessibility API Mapping guidance for the roles defined in the Digital Publishing WAI-ARIA Module. 

 The DPUB-AAM is part of the WAI-ARIA suite that is described in the [WAI-ARIA Overview](https://www.w3.org/WAI/standards-guidelines/aria/). 

Normative sections provide requirements that user agents and assistive technologies MUST follow for an implementation to conform to this specification.

 Non-normative (informative) sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification. 
### Roles deprecated in DPUB-ARIA

 The DPUB-ARIA specification [[dpub-aria-1.1]] lists some roles as deprecated. Although this means authors are encouraged not to use these roles, it is expected that the roles could still be used in legacy content. Therefore, it is important that user agents continue to map these roles to accessibility APIs, and doing so is part of conformance to this specification. When future versions of the DPUB-ARIA specification change such roles from deprecated to removed, they will be removed from the mappings as well and user agents will no longer be asked to continue support for those roles. 
## Supporting keyboard navigation

 Enabling keyboard navigation in web applications is a necessary step toward making accessible web applications possible. Conforming [=user agents=] MUST conform to [Supporting Keyboard Navigation]() requirements in [[!CORE-AAM-1.1]]. 
## Mapping WAI-ARIA to accessibility APIs

### General rules for exposing WAI-ARIA semantics

This section MUST conform to [General rules for exposing WAI-ARIA semantics]() in [[!CORE-AAM-1.1]].
## Conflicts between native markup semantics and WAI-ARIA

User agents MUST conform to [Conflicts between native markup semantics and WAI-ARIA]() in [[!CORE-AAM-1.1]].
## Exposing attributes that do not directly map to accessibility API properties

 User agents MUST conform to [Exposing attributes that do not directly map to accessibility API properties]() in [[!CORE-AAM-1.1]]. 
## Role mapping

 Platform [accessibility APIs]() traditionally have had a finite set of predefined [roles]() that are expected by [assistive technologies]() on that platform and only one or two roles are usually exposed. In contrast, WAI-ARIA allows multiple roles to be specified as an ordered set of space-separated valid role tokens. The additional roles are fallback roles similar to the concept of specifying multiple fonts in case the first choice font type is not supported. 
### General Rules

 User agents MUST conform to the Role Mapping [General Rules]() accessibility API computational requirements in [[!CORE-AAM-1.1]]. 
### Role Mapping Tables

 Translators: For label text associated with the following table and its toggle buttons, see the `mappingTableLabels` object in the `<head>` section of this document. 

 This section defines how WAI-ARIA digital publishing roles map to platform accessibility APIs. Elements having roles with a prefix value of `doc-`, that are not listed in this role mapping table, have no normative mappings. 
#### `doc-abstract`

|
|
| DPUB-ARIA Specification | [`doc-abstract`](#doc-abstract) | [Computed Role]() | `doc-abstract` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_SECTION`
- Object attribute `xml-roles:doc-abstract`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`abstract`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-abstract`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "abstract" }`
 |
#### `doc-acknowledgments`

|
|
| DPUB-ARIA Specification | [`doc-acknowledgments`](#doc-acknowledgments) | [Computed Role]() | `doc-acknowledgments` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-acknowledgments`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`acknowledgements`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`acknowledgements`'

| | ATK/AT-SPI Role | 

| Expose ``ROLE_LANDMARK`` and object attribute `xml-roles:doc-acknowledgments`.  | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "acknowledgements" }`
 |
#### `doc-afterword`

|
|
| DPUB-ARIA Specification | [`doc-afterword`](#doc-afterword) | [Computed Role]() | `doc-afterword` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-afterword`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`afterword`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`afterword`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-afterword`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "afterword" }`
 |
#### `doc-appendix`

|
|
| DPUB-ARIA Specification | [`doc-appendix`](#doc-appendix) | [Computed Role]() | `doc-appendix` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-appendix`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`appendix`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`appendix`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-appendix`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "appendix" }`
 |
#### `doc-backlink`

|
|
| DPUB-ARIA Specification | [`doc-backlink`](#doc-backlink) | [Computed Role]() | `doc-backlink` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

- `ROLE_SYSTEM_LINK` + `STATE_LINKED`
- `STATE_LINKED` on all descendants

IAccessible2:

- Object attribute `xml-roles:doc-backlink`.
- `AccessibleHypertext` interface

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`backlink`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LINK` and object attribute `xml-roles:doc-backlink`. | Mac AX API | 

- AXRole: `AXLink`
- AXSubrole: `<nil>`
- AXRoleDescription: `'link'`
- AXCustomContent: `{ label: "type", value: "back" }`
 |
#### `doc-biblioentry`

|
|
| DPUB-ARIA Specification | [`doc-biblioentry`](#doc-biblioentry) | [Computed Role]() | `doc-biblioentry` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`ROLE_SYSTEM_LISTITEM` + `STATE_SYSTEM_READONLY`

IAccessible2:

|Object attribute `xml-roles:doc-biblioentry`. | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`biblioentry`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LIST_ITEM` and object attribute `xml-roles:doc-bilioentry`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `<nil>`
- AXRoleDescription: `'group'`
- AXCustomContent: `{}`
 |
#### `doc-bibliography`

|
|
| DPUB-ARIA Specification | [`doc-bibliography`](#doc-biblioentry) | [Computed Role]() | `doc-bibliography` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-bibliography`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`bibliography`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`biblography`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-bibliography`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "bibliography" }`
 |
#### `doc-biblioref`

|
|
| DPUB-ARIA Specification | [`doc-biblioref`](#doc-biblioref) | [Computed Role]() | `doc-biblioref` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

- `ROLE_SYSTEM_LINK` + `STATE_LINKED`
- `STATE_LINKED` on all descendants

IAccessible2:

- Object attribute `xml-roles:doc-biblioref`.
- `AccessibleHypertext` interface

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`biblioref`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LINK` and object attribute `xml-roles:doc-biblioref`. | Mac AX API | 

- AXRole: `AXLink`
- AXSubrole: `<nil>`
- AXRoleDescription: `'link'`
- AXCustomContent: `{ label: "type", value: "bibliography" }`
 |
#### `doc-chapter`

|
|
| DPUB-ARIA Specification | [`doc-chapter`](#doc-chapter) | [Computed Role]() | `doc-chapter` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-chapter`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`chapter`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`chapter`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:chapter`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkChapter`
- AXRoleDescription: `'chapter'`
- AXCustomContent: `{}`
 |
#### `doc-colophon`

|
|
| DPUB-ARIA Specification | [`doc-colophon`](#doc-colophon) | [Computed Role]() | `doc-colophon` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_SECTION`

|IAccessible2: Object attribute `xml-roles:doc-colophon`. | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`colophon`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-colophon`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "colophon" }`
 |
#### `doc-conclusion`

|
|
| DPUB-ARIA Specification | [`doc-conclusion`](#doc-conclusion) | [Computed Role]() | `doc-conclusion` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-conclusion`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`conclusion`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`conclusion`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-conclusion`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "conclusion" }`
 |
#### `doc-cover`

|
|
| DPUB-ARIA Specification | [`doc-cover`](#doc-cover) | [Computed Role]() | `doc-cover` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`ROLE_SYSTEM_GRAPHIC`

|
|IAccessible2: Object attribute `xml-roles:doc-cover`. | UIA Control Type + Other Features | Control Type is `Image` | ATK/AT-SPI Role | 

|expose `ROLE_IMAGE` and object attribute `xml-roles:doc-cover`. | Mac AX API | 

- AXRole: `AXImage`
- AXSubrole: `<nil>`
- AXRoleDescription: `'cover image'`
- AXCustomContent: `{}`
 |
#### `doc-credit`

|
|
| DPUB-ARIA Specification | [`doc-credit`](#doc-cover) | [Computed Role]() | `doc-credit` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_SECTION`

|IAccessible2: Object attribute `xml-roles:doc-credit` | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`credit`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-credit`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{}`
 |
#### `doc-credits`

|
|
| DPUB-ARIA Specification | [`doc-credits`](#doc-credits) | [Computed Role]() | `doc-credits` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-credits`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`credits`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`credits`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-credits`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "credits" }`
 |
#### `doc-dedication`

|
|
| DPUB-ARIA Specification | [`doc-dedication`](#doc-dedication) | [Computed Role]() | `doc-dedication` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_SECTION`

|IAccessible2: Object attribute `xml-roles:doc-dedication` | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`dedication`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-dedication`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "dedication" }`
 |
#### `doc-endnote`

|
|
| DPUB-ARIA Specification | [`doc-endnote`](#doc-endnote) | [Computed Role]() | `doc-endnote` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`ROLE_SYSTEM_LISTITEM` + `STATE_SYSTEM_READONLY`

IAccessible2:

|Object attribute `xml-roles:doc-endnote`. | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`endnote`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LIST_ITEM` and object attribute `xml-roles:doc-endnote`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `<nil>`
- AXRoleDescription: `'group'`
- AXCustomContent: `{}`
 |
#### `doc-endnotes`

|
|
| DPUB-ARIA Specification | [`doc-endnotes`](#doc-endnote) | [Computed Role]() | `doc-endnotes` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-endnotes`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`endnotes`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`endnotes`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-endnotes`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "end notes" }`
 |
#### `doc-epigraph`

|
|
| DPUB-ARIA Specification | [`doc-epigraph`](#doc-epigraph) | [Computed Role]() | `doc-epigraph` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_SECTION`

|IAccessible2: Object attribute `xml-roles:doc-epigraph` | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`epigraph`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-epigraph`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "epigraph" }`
 |
#### `doc-epilogue`

|
|
| DPUB-ARIA Specification | [`doc-epilogue`](#doc-epilogue) | [Computed Role]() | `doc-epilogue` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-epilogue`.

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`epilogue`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`epilogue`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-epilogue`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "epilog" }`
 |
#### `doc-errata`

|
|
| DPUB-ARIA Specification | [`doc-errata`](#doc-cover) | [Computed Role]() | `doc-errata` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-errata`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`errata`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`errata`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-errata`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "errata" }`
 |
#### `doc-example`

|
|
| DPUB-ARIA Specification | [`doc-example`](#doc-cover) | [Computed Role]() | `doc-example` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_SECTION`

|IAccessible2: Object attribute `xml-roles:doc-example` | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`example`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-example`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "example" }`
 |
#### `doc-footnote`

|
|
| DPUB-ARIA Specification | [`doc-footnote`](#doc-footnote) | [Computed Role]() | `doc-footnote` | MSAA + IAccessible2 Role + Other IAccessible2 Features | 

Expose IAccessible2:

- `IA2_ROLE_FOOTNOTE`
- Object attribute: `xml-roles:doc-footnote`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`footnote`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_FOOTNOTE` and object attribute `xml-roles:doc-footnote`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "footnote" }`
 |
#### `doc-foreword`

|
|
| DPUB-ARIA Specification | [`doc-foreword`](#doc-foreword) | [Computed Role]() | `doc-foreword` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-foreword`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`foreword`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`foreword`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-foreword`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "foreword" }`
 |
#### `doc-glossary`

|
|
| DPUB-ARIA Specification | [`doc-glossary`](#doc-glossary) | [Computed Role]() | `doc-glossary` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-glossary`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`glossary`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`glossary`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-glossary`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "glossary" }`
 |
#### `doc-glossref`

|
|
| DPUB-ARIA Specification | [`doc-glossref`](#doc-glossref) | [Computed Role]() | `doc-glossref` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

- `ROLE_SYSTEM_LINK` + `STATE_LINKED`
- `STATE_LINKED` on all descendants

IAccessible2:

- Object attribute `xml-roles:doc-glossref`.
- `AccessibleHypertext` interface

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`glossref`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LINK` and object attribute `xml-roles:doc-glossref`. | Mac AX API | 

- AXRole: `AXLink`
- AXSubrole: `<nil>`
- AXRoleDescription: `'link'`
- AXCustomContent: `{ label: "type", value: "glossary" }`
 |
#### `doc-index`

|
|
| DPUB-ARIA Specification | [`doc-index`](#doc-index) | [Computed Role]() | `doc-index` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-index`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`index`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`index`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-index`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkNavigation`
- AXRoleDescription: `'navigation'`
- AXCustomContent: `{ label: "type", value: "index" }`
 |
#### `doc-introduction`

|
|
| DPUB-ARIA Specification | [`doc-introduction`](#doc-introduction) | [Computed Role]() | `doc-introduction` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-introduction`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`introduction`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`introduction`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-introduction`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "introduction" }`
 |
#### `doc-noteref`

|
|
| DPUB-ARIA Specification | [`doc-noteref`](#doc-noteref) | [Computed Role]() | `doc-noteref` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

- `ROLE_SYSTEM_LINK` + `STATE_LINKED`
- `STATE_LINKED` on all descendants

IAccessible2:

- Object attribute `xml-roles:doc-noteref`.
- `AccessibleHypertext` interface

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`noteref`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LINK` and object attribute `xml-roles:doc-noteref`. | Mac AX API | 

- AXRole: `AXLink`
- AXSubrole: `<nil>`
- AXRoleDescription: `'link'`
- AXCustomContent: `{ label: "type", value: "note" }`
 |
#### `doc-notice`

|
|
| DPUB-ARIA Specification | [`doc-notice`](#doc-notice) | [Computed Role]() | `doc-notice` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_NOTE`

|IAccessible2: Object attribute `xml-roles:doc-notice`.  | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`notice`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_COMMENT` and object attribute `xml-roles:doc-notice`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXDocumentNote`
- AXRoleDescription: `'note'`
- AXCustomContent: `{}`
 |
#### `doc-pagebreak`

|
|
| DPUB-ARIA Specification | [`doc-pagebreak`](#doc-pagebreak) | [Computed Role]() | `doc-pagebreak` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`ROLE_SYSTEM_SEPARATOR`

|IAccessible2: Object attribute `xml-roles:doc-pagebreak`.  | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`pagebreak`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SEPARATOR` and object attribute `xml-roles:doc-pagebreak`. | Mac AX API | 

- AXRole: `AXSplitter`
- AXSubrole: `<nil>`
- AXRoleDescription: `'splitter'`
- AXCustomContent: `{ label: "type", value: "page break" }`
 |
#### `doc-pagefooter`

|
|
| DPUB-ARIA Specification | [`doc-pagefooter`](#doc-pagefooter) | [Computed Role]() | `doc-pagefooter` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_FOOTER`
- Object attribute `xml-roles:doc-pagefooter`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Control Pattern: `Annotation`
- `Annotation.AnnotationTypeId`: `Footer`

| | ATK/AT-SPI Role |  Expose 

|`ROLE_FOOTER` and object attribute `xml-roles:doc-pagefooter`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `<nil>`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "footer" }`
 |
#### `doc-pageheader`

|
|
| DPUB-ARIA Specification | [`doc-pageheader`](#doc-pageheader) | [Computed Role]() | `doc-pageheader` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_HEADER`
- Object attribute `xml-roles:doc-pageheader`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Control Pattern: `Annotation`
- `Annotation.AnnotationTypeId`: `Header`

| | ATK/AT-SPI Role |  Expose 

|`ROLE_HEADER` and object attribute `xml-roles:doc-pageheader`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `<nil>`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "header" }`
 |
#### `doc-pagelist`

|
|
| DPUB-ARIA Specification | [`doc-pagelist`](#doc-pagelist) | [Computed Role]() | `doc-pagelist` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-pagelist`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`pagelist`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`pagelist`'

| | ATK/AT-SPI Role |  Expose 

|`ROLE_LANDMARK` and object attribute `xml-roles:doc-pagelist`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkNavigation`
- AXRoleDescription: `'navigation'`
- AXCustomContent: `{ label: "type", value: "page list" }`
 |
#### `doc-part`

|
|
| DPUB-ARIA Specification | [`doc-part`](#doc-part) | [Computed Role]() | `doc-part` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-part`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`part`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`part`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-part`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "part" }`
 |
#### `doc-preface`

|
|
| DPUB-ARIA Specification | [`doc-preface`](#doc-preface) | [Computed Role]() | `doc-preface` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARKi`
- Object attribute `xml-roles:doc-preface`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`preface`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`preface`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-preface`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "preface" }`
 |
#### `doc-prologue`

|
|
| DPUB-ARIA Specification | [`doc-prologue`](#doc-prologue) | [Computed Role]() | `doc-prologue` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-prologue`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`prologue`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`prologue`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-prologue`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkRegion`
- AXRoleDescription: `'region'`
- AXCustomContent: `{ label: "type", value: "prolog" }`
 |
#### `doc-pullquote`

|
|
| DPUB-ARIA Specification | [`doc-pullquote`](#doc-pullquote) | [Computed Role]() | `doc-pullquote` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_SECTION`
- Object attribute `xml-roles:doc-pullquote`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`pullquote`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-pullquote`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "pull quote" }`
 |
#### `doc-qna`

|
|
| DPUB-ARIA Specification | [`doc-qna`](#doc-qna) | [Computed Role]() | `doc-qna` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_SECTION`

|IAccessible2: Object attribute `xml-roles:doc-qna` | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`qna`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_SECTION` and object attribute `xml-roles:doc-qna`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXApplicationGroup`
- AXRoleDescription: `'group'`
- AXCustomContent: `{ label: "type", value: "Q&A" }`
 |
#### `doc-subtitle`

|
|
| DPUB-ARIA Specification | [`doc-subtitle`](#doc-subtitle) | [Computed Role]() | `doc-subtitle` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_HEADING`
- Object attribute `xml-roles:doc-subtitle`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`subtitle`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_HEADING` and object attribute `xml-roles:doc-subtitle`. | Mac AX API | 

- AXRole: `AXHeading`
- AXSubrole: `AXSubtitle`
- AXRoleDescription: `'subtitle'`
- AXCustomContent: `{}`
 |
#### `doc-tip`

|
|
| DPUB-ARIA Specification | [`doc-tip`](#doc-tip) | [Computed Role]() | `doc-tip` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose 

`IA2_ROLE_NOTE`

|IAccessible2: Object attribute `xml-roles:doc-tip` | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`tip`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_COMMENT` and object attribute `xml-roles:doc-tip`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXDocumentNote`
- AXRoleDescription: `'note'`
- AXCustomContent: `{ label: "type", value: "tip" }`
 |
#### `doc-toc`

|
|
| DPUB-ARIA Specification | [`doc-toc`](#doc-toc) | [Computed Role]() | `doc-toc` | MSAA + IAccessible2 Role + Other IAccessible2 Features |  Expose IAccessible2: 

- `IA2_ROLE_LANDMARK`
- Object attribute `xml-roles:doc-toc`

| | UIA Control Type + Other Features | 

- Control Type is `Text`
- Localized Control Type is '`toc`'
- Landmark Type is `Custom`
- Localized Landmark Type is '`toc`'

| | ATK/AT-SPI Role | 

|Expose `ROLE_LANDMARK` and object attribute `xml-roles:doc-toc`. | Mac AX API | 

- AXRole: `AXGroup`
- AXSubrole: `AXLandmarkNavigation`
- AXRoleDescription: `'navigation'`
- AXCustomContent: `{ label: "type", value: "table of contents" }`
 |
## Translatable Values

 The HTML specification states that other specifications can define [translatable attributes](https://html.spec.whatwg.org/multipage/dom.html#translatable-attributes) [[html]]. The language and directionality of each attribute value is the same as the [=Node/language=] and [directionality](https://html.spec.whatwg.org/multipage/dom.html#the-directionality) of the element [[html]]. 

To be understandable by assistive technology users, the following `role` mapping values intended for human consumption SHOULD be translated when a page is localized:

- AXRoleDescription
- the `value` property of AXCustomContent
- Localized Control Type
- Localized Landmark Type

## State and Property Mapping

 This section describes how to expose WAI-ARIA[states]() and object [properties](). User agents MUST conform to the [State and Property Mapping]() accessibility API computational requirements in [[!CORE-AAM-1.1]]. 
## Special Processing Requiring Additional Computation

### Name and Description

 When computing an [accessible name]() or [accessible description](), [=user agents=] MUST conform to the section titled [Text Alternative Computation]() of the [[!ACCNAME-1.2]] specification. 
### Relations

 User agents MUST conform to the [Relation]() accessibility API computational requirements in [[!CORE-AAM-1.1]]. 
### Group Position

 User agents MUST conform to the [Group Position]() accessibility API computational requirements in [[!CORE-AAM-1.1]]. 
## Actions

User agents MUST conform to the [Actions]() accessibility API computational requirements in [[!CORE-AAM-1.1]].
## Events

 [=user agents=] fire [events]() for user actions, WAI-ARIA[state]() changes, changes to document content or node visibility, changes in selection, and operation of menus. Conforming [=user agents=] MUST support the [[!CORE-AAM-1.1]] [Events]() mappings. 
## Security Considerations

This specification introduces no new security considerations.
## Privacy Considerations

 In accordance with [Web Platform Design Principles](https://w3ctag.github.io/design-principles/#do-not-expose-use-of-assistive-tech), this specification provides no programatic interface to determine if information is being used by assistive technologies. However, this specification does allow an author to present different information to users of assistive technologies from the information available to users who do not use assistive technologies. This is possible using many features of the DPUB-ARIA specification, just as this is possible using many other parts of the web technology stack. This content disparity could be abused to perform [active fingerprinting]() of users of assistive technologies. 
## Appendices

### Change Log

### Substantive changes since the [First Public Working Draft](https://www.w3.org/TR/2021/WD-dpub-aam-1.1-20211130/)

- 01-Dec-2023: Removed the mappings that implied doc-biblioentry and doc-endnote on listitem descendants doc-bibliograph and doc-endnotes, respectively.
- 10-Jan-2023: Added section on translatable values.
- 04-Jan-2023: Fixed incorrect doc-pagebreak role mentioned in ATK/AT-SPI mapping for doc-preface.
- 04-Jan-2023: Updated Mac AX API mappings to add AXCustomContent fields.

#### Other substantive changes since [Digital Publishing Accessibility API Mappings 1.0](https://www.w3.org/TR/2017/REC-dpub-aam-1.0-20171214/)

- 20-Sep-2021: Added mappings for doc-pageheader and doc-pagefooter roles.

### Acknowledgments

The following people contributed to the development of this document:

#### ARIA WG participants at the time of publication