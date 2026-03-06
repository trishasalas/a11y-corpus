---
source: aria
path: mathml-aam/index.html
type: aam
---

MathML Accessibility API Mappings 1.0

 The MathML Accessibility API Mappings (MathML-AAM) specification defines how [=user agents=] map Mathematical Markup Language (MathML) [[MathML3]] to platform [accessibility APIs](). It extends the Core Accessibility API Mappings (CORE-AAM) specification [[CORE-AAM-1.2]]. 

 This specification is intended for user agent developers responsible for MathML accessibility in their product. The goal of this specification is to maximize the accessibility of MathML content by ensuring each [assistive technology]() receives MathML content with the [roles](), [states](), and [=ARIA/properties=] it expects. 

 At the present time, this specification contains mappings for the subset of MathML contained in the MathML Core specification [[MathML-Core]]. The reason why is that this subset contains the [=elements=] and [=attributes=] from MathML which are exposed to [assistive technologies]() via platform [accessibility APIs](). 

 The MathML-AAM is part of the WAI-ARIA suite described in the [WAI-ARIA Overview](http://www.w3.org/WAI/intro/aria.php). 

This document is a work in progress.

 To provide feedback, please [create or comment on an issue](https://github.com/w3c/mathml-aam/issues/) in the W3C MathML Accessibility API Mappings GitHub repository. If this is not feasible, send email to [public-aria@w3.org](mailto:public-aria@w3.org?subject=MathML-AAM%20public%20comment). 
## Introduction

 Normative sections provide requirements that user agents and assistive technologies MUST follow for an implementation to conform to this specification. 

 Non-normative (informative) sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification. 
### Deprecated

There are currently no deprecated requirements.
### Mapping MathML to Accessibility APIs

### General rules for exposing WAI-ARIA semantics

 User agents MUST conform to [General rules for exposing WAI-ARIA semantics]() in [[!CORE-AAM-1.2]]. 
### Conflicts between native semantics and WAI-ARIA

 User agents MUST conform to [Conflicts between native markup semantics and WAI-ARIA]() in [[!CORE-AAM-1.2]]. 
### Exposing features that do not directly map to accessibility API

User agents MUST conform to [Exposing attributes that do not directly map to accessibility API properties]() in [[!CORE-AAM-1.2]].
### MathML Element Mappings

#### `annotation`

|
|
|
|
|

|
 MathML Specification | [`annotation`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_STATIC`Object Attribute: `tag:annotation` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `TBD` |
#### `annotation-xml`

|
|
|
|
|

|
 MathML Specification | [`annotation-xml`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:annotation-xml` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `TBD` |
#### `maction`

|
|
|
|
|

|
 MathML Specification | [`maction`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:maction` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `TBD` |
#### `math`

|
|
|
|
|
| MathML Specification | [`math`]() | [[wai-aria-1.1]] | [`math`](#role-map-math) role | MSAA + IAccessible2 | Use WAI-ARIA mapping | UIA | Use WAI-ARIA mapping | ATK | Use WAI-ARIA mapping | AX API | Use WAI-ARIA mapping |
#### `merror`

|
|
|
|
|

|
 MathML Specification | [`merror`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:merror` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathRow` |
#### `mfrac`

|
|
|
|
|

|

 MathML Specification | [`mfrac`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_MATH_FRACTION`Object Attribute: `tag:mfrac` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathFraction`AXAttributes: `AXMathFractionNumerator` pointing to the first in-flow child`AXMathFractionDenominator` pointing to the second in-flow child  |
#### `mi`

|
|
|
|
|

|
 MathML Specification | [`mi`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_STATIC`Object Attribute: `tag:mi` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathIdentifier` |
#### `mmultiscripts`

|
|
|
|
|

|

 MathML Specification | [`mmultiscripts`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:mmultiscripts` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathMultiscript` AXAttributes: 

- `AXMathPostscripts` is an array of dictionaries of `AXMathSubscript` and `AXMathSupscript` pointing to postsubscript and postsupscript elements , i.e. N and N + 1 in-flow children starting from the second in-flow child and preceeding [`mprescripts`]() element if any; 
- `AXMathPrescripts` is an array of dictionaries of `AXMathSubscript` and `AXMathSupscript` pointing to presubscript and presupscript elements, i.e. N and N + 1 in-flow children starting after [`mprescripts`]() element if any or from index 1. 
 |
#### `mn`

|
|
|
|
|

|
 MathML Specification | [`mn`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_STATIC`Object Attribute: `tag:ms` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathNumber` |
#### `mo`

|
|
|
|
|

|
 MathML Specification | [`mo`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_STATIC`Object Attribute: `tag:mo` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathOperator` |
#### `mover`

|
|
|
|
|

|

 MathML Specification | [`mover`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:mover` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathUnderOver`AXAttributes: `AXMathBase` pointing to the first in-flow child `AXMathOver` pointing to the second in-flow child  |
#### `mpadded`

|
|
|
|
|

|
 MathML Specification | [`mpadded`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:mpadded` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `TBD` |
#### `mphantom`

|
|
|
|
|

|
 MathML Specification | [`mphantom`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:mphantom` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathRow` |
#### `mprescripts`

|
|
|
|
|

| MathML Specification | [`mprescripts`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:mprescripts` | AX API | Not mapped |
#### `mroot`

|
|
|
|
|

|

 MathML Specification | [`mroot`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_MATH_ROOT`Object Attribute: `tag:mroot` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathRoot`AXAttributes: `AXMathRootRadicand` is an array containing the first in-flow child as its unique element,`AXMathRootIndex` pointing to the second in-flow child  |
#### `mrow`

|
|
|
|
|

|
 MathML Specification | [`mrow`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:mrow` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathRow` |
#### `ms`

|
|
|
|
|

|
 MathML Specification | [`ms`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_STATIC`Object Attribute: `tag:ms` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `nil` |
#### `mspace`

|
|
|
|
|
| MathML Specification | [`mspace`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Not mapped | AX API | Not mapped |
#### `msqrt`

|
|
|
|
|

|

 MathML Specification | [`msqrt`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_MATH_ROOT`Object Attribute: `tag:mroot` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathSquareRoot`AXAttributes: `AXMathRootRadicand` is an array containing the in-flow children  |
#### `mstyle`

|
|
|
|
|

|
 MathML Specification | [`mstyle`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:mstyle` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathRow` |
#### `msub`

|
|
|
|
|

|

 MathML Specification | [`msub`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:msub` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathSubscriptSuperscript`AXAttributes: `AXMathBase` pointing to the first in-flow child`AXMathSubscript` pointing to the second in-flow child  |
#### `msubsup`

|
|
|
|
|

|

 MathML Specification | [`msubsup`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:msubsup` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathSubscriptSuperscript`AXAttributes: `AXMathBase` pointing to the first in-flow child `AXMathSubscript` pointing to the second in-flow child`AXMathSuperscript` pointing to the third in-flow child  |
#### `msup`

|
|
|
|
|

|

 MathML Specification | [`msup`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:msup` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathSubscriptSuperscript`AXAttributes: `AXMathBase` pointing to the first in-flow child`AXMathSuperscript` pointing to the second in-flow child  |
#### `mtable`

|
|
|
|
|

|
 MathML Specification | [`mtable`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_TABLE`Object Attribute: `tag:mtable`Interface(s): `AtkTable` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathTable` |
#### `mtd`

|
|
|
|
|

|
 MathML Specification | [`mtd`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_TABLE_CELL`Object Attribute: `tag:mtd`Interface(s): `AtkTableCell` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathTableCell` |
#### `mtext`

|
|
|
|
|

|
 MathML Specification | [`mtext`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_STATIC`Object Attribute: `tag:mtext` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathText` |
#### `mtr`

|
|
|
|
|

|
 MathML Specification | [`mtr`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_TABLE_ROW`Object Attribute: `tag:mtr` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathTableRow` |
#### `munder`

|
|
|
|
|

|

 MathML Specification | [`munder`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:munder` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathUnderOver`AXAttributes: `AXMathBase` pointing to the first in-flow child`AXMathUnder` pointing to the second in-flow child  |
#### `munderover`

|
|
|
|
|

|

 MathML Specification | [`munderover`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:munderover` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `AXMathUnderOver`AXAttributes: `AXMathBase` pointing to the first in-flow child`AXMathUnder` pointing to the second in-flow child`AXMathOver` pointing to the third in-flow child  |
#### `none`

|
|
|
|
|

|
 MathML Specification | [`none`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:none` | AX API | AXRole: `TBD`AXSubrole: `TBD` |
#### `semantics`

|
|
|
|
|

|
 MathML Specification | [`semantics`]() | [[wai-aria-1.1]] | No corresponding role | MSAA + IAccessible2 | TBD | UIA | TBD | ATK | Role: `ATK_ROLE_SECTION`Object Attribute: `tag:semantics` | AX API | AXRole: `NSAccessibilityGroupRole`AXSubrole: `TBD` |
## Change Log

## Substantive changes since the last public working draft

## Substantive changes since the creation of this specification

### Acknowledgments

The following people contributed to the development of this document.

#### ARIA WG participants at the time of publication