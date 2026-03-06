---
source: css-aam
path: index.html
type: general
---

CSS Accessibility API Mappings

 The CSS Accessibility API Mappings (CSS-AAM) defines how [user agents]() map the Cascading Stylesheets [[!css-2015]] features to platform [accessibility APIs](). It is intended for user agent developers responsible for accessibility in their user agent so that they can support the accessibility of content that uses CSS. 

 The CSS-AAM is part of the WAI-ARIA suite described in the [WAI-ARIA Overview](http://www.w3.org/WAI/intro/aria.php). 

This is a stub document intended to collect features where CSS accessibility can be enhanced by providing user agent accessibility guidance.
## Introduction

This specification indicates whether a section is [normative]() or [informative]() and the classification applies to the entire section. A statement "This section is normative" or "This section is informative" applies to all sub-sections of that section.

Normative sections provide requirements that [user agents]() must follow for an implementation to conform to this specification. The keywords **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **RECOMMENDED**, **MAY**, and **OPTIONAL** in this document are to be interpreted as described in [Keywords for use in RFCs to indicate requirement levels](http://www.rfc-editor.org/rfc/rfc2119.txt) [[!RFC2119]]. RFC-2119 keywords are formatted in uppercase and contained in a `strong` element with `class="rfc2119"`. When the keywords shown above are used, but do not share this format, they do not convey formal information in the RFC 2119 sense, and are merely explanatory, i.e., informative. As much as possible, such usages are avoided in this specification.

Informative sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification.
## Important Terms
Placeholder for glossary
## Supporting Keyboard Navigation

Enabling keyboard navigation in web applications is a necessary step toward making accessible web applications possible. Conforming [user agents]()MUST conform to [Supporting Keyboard Navigation](#keyboard-focus) requirements in [[!CORE-AAM]].
## Mapping WAI-ARIA to Accessibility APIs

### General rules for exposing WAI-ARIA semantics

This section MUST conform to [General rules for exposing WAI-ARIA semantics](#mapping_general) in [[!CORE-AAM]].
### Conflicts between native markup semantics and WAI-ARIA

User agents MUST conform to [Conflicts between native markup semantics and WAI-ARIA](#mapping_conflicts) in [[!CORE-AAM]]. 
### Exposing attributes that do not directly map to accessibility API properties

User agents MUST conform to [Exposing attributes that do not directly map to accessibility API properties](#mapping_nodirect) in [[!CORE-AAM]].
## Role mapping

Platform [accessibility APIs]() traditionally have had a finite set of predefined [roles]() that are expected by [assistive technologies]() on that platform and only one or two roles may be exposed. In contrast, WAI-ARIA allows multiple roles to be specified as an ordered set of space-separated valid role tokens. The additional roles are fallback roles similar to the concept of specifying multiple fonts in case the first choice font type is not supported.
### General Rules

User agents MUST conform to the Role Mapping [General Rules](#roleMappingGeneralRules) accessibility API computational requirements in [[!CORE-AAM]].
### Feature Mapping Table

Translators: For label text associated with the following table and its toggle buttons, see the `mappingTableLabels` object in the `<head>` section of this document.
## Special Processing Requiring Additional Computation

### Generated Content

## Actions

User agents MUST conform to the [Actions](#mapping_actions) accessibility API computational requirements in [[!CORE-AAM]].
## Events

[User agents]() fire [events]() for user actions, WAI-ARIA[state]() changes, changes to document content or node visibility, changes in selection, and operation of menus. Conforming [user agents]()MUST support the [[!CORE-AAM]] [Events](#mapping_events) mappings.
## Special Document Handling Procedures

User agents MUST conform to the [Special Document Handling Procedures](#document-handling) in [[!CORE-AAM]].
## Appendices

## Change Log

### Acknowledgments

The following people contributed to the development of this document.