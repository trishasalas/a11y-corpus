---
source: wcag
path: understanding/refer-to-wcag.html
type: general
---

How to refer to WCAG {{ versionDecimal }} from other documents
# How to refer to WCAG {{ versionDecimal }} from other documents

The following examples show how to reference WCAG {{ versionDecimal }} in various situations. For additional guidance, see [Referencing and Linking to WAI Guidelines and Technical Documents](https://www.w3.org/WAI/intro/linking.html).

 Please note that the following language for referencing WCAG {{ versionDecimal }} can be inserted into your own documents. 
## Information references

When referencing WCAG {{ versionDecimal }} in an informational fashion, the following format can be used.

*Web Content Accessibility Guidelines {{ versionDecimal }}, W3C World Wide Web Consortium Recommendation XX Month Year (https://www.w3.org/TR/YYYY/REC-WCAG{{ version }}-YYYYMMDD/, Latest version at https://www.w3.org/TR/WCAG{{ version }}/)*
## When referring to WCAG {{ versionDecimal }} from another standard with a "should" statement

When referencing WCAG {{ versionDecimal }} from within a **should** statement in a standard (or advisory statement in a regulation), then the full WCAG {{ versionDecimal }} should be referenced. This would mean that all three levels of WCAG {{ versionDecimal }} should be considered but that none are required. The format for referencing WCAG {{ versionDecimal }} from a "should" statement therefore, is:

*Web Content Accessibility Guidelines {{ versionDecimal }}, W3C World Wide Web Consortium Recommendation XX Month Year. (https://www.w3.org/TR/YYYY/REC-WCAG{{ version }}-YYYYMMDD/)*
## When referring to WCAG {{ versionDecimal }} from another standard with a "shall or must" statement

When citing WCAG {{ versionDecimal }} as part of a requirement (e.g., a **shall or must ** statement in a standard or regulation), the reference must include the specific parts of WCAG {{ versionDecimal }} that are intended to be required. When referencing WCAG {{ versionDecimal }} in this manner, the following rules apply: 

1. 

Conformance at any level of WCAG {{ versionDecimal }} requires that all of the Level A success criteria be met. References to WCAG {{ versionDecimal }} conformance cannot be for any subset of Level A. 
2. 

Beyond Level A, a "shall or must" reference may include any subset of provisions in Levels AA and AAA. For example, "*all of Level A and [some specific list of success criteria in Level AA and Level AAA]*" be met. 
3. 

If Level AA conformance to WCAG {{ versionDecimal }} is specified, then all Level A and all Level AA success criteria must be met.
4. 

If Level AAA conformance to WCAG {{ versionDecimal }} is specified, then all Level A, all Level AA, and all Level AAA success criteria must be met.

*Note 1: *It is not recommended that Level AAA conformance ever be required for entire sites as a general policy because it is not possible to satisfy all Level AAA success criteria for some content. 

*Note 2: *The sets of success criteria defined in WCAG {{ versionDecimal }} are interdependent and individual success criteria rely on each other's definitions in ways which may not be immediately obvious to the reader. Any set of success criteria must include all of the Level A provisions.

## Examples

**To cite only the Level A Success Criteria (Single-A conformance):**

*Web Content Accessibility Guidelines {{ versionDecimal }}, W3C World Wide Web Consortium Recommendation XX Month Year, Level A success criteria. (https://www.w3.org/TR/YYYY/REC-WCAG{{ version }}-YYYYMMDD/)*

**To cite the Levels A and AA Success Criteria (Double-A conformance):**

*Web Content Accessibility Guidelines {{ versionDecimal }}, W3C World Wide Web Consortium Recommendation XX Month Year, Level A & Level AA success criteria. (https://www.w3.org/TR/YYYY/REC-WCAG{{ version }}-YYYYMMDD/)*

**To cite Level A Success Criteria and selected Success Criteria from Level AA and Level AAA: **

*Web Content Accessibility Guidelines {{ versionDecimal }}, W3C World Wide Web Consortium Recommendation XX Month Year, Level A Success Criteria plus Success Criteria 1.x.x, 2.y.y, … 3.z.z. (https://www.w3.org/TR/YYYY/REC-WCAG{{ version }}-YYYYMMDD/)*

**Example of use of a WCAG {{ versionDecimal }} reference in a "shall or must" statement.**

All web content on publicly available websites shall conform to Web Content Accessibility Guidelines {{ versionDecimal }}, W3C World Wide Web Consortium Recommendation XX Month Year, Level A Success Criteria plus Success Criteria 1.2.3, 2.4.5-6, 3.1.2 (https://www.w3.org/TR/YYYY/REC-WCAG{{ version }}-YYYYMMDD/)
## Referring to content from WCAG {{ versionDecimal }} support documents

Techniques, which are listed in Understanding WCAG {{ versionDecimal }} and described in other supporting documents, are not part of the normative WCAG {{ versionDecimal }} Recommendation and should not be cited using the citation for the WCAG {{ versionDecimal }} Recommendation itself. References to techniques in support documents should be cited separately.

Techniques can be cited based on the individual Technique document or on the master WCAG {{ versionDecimal }} Techniques document. For example, the technique "Using alt attributes on img elements" could be cited as

*"Using alt attributes on img elements," W3C World Wide Web Consortium Note. (URI: {URI of technique}) *

or

*W3C World Wide Web Consortium (20xx): WCAG{{ versionDecimal }} HTML Techniques (URI: {URI of HTML Techniques})*

**Techniques are not designed to be referenced as "required"** from any standard or regulation. Standards and regulations should not make any specific technique mandatory, though they may choose to recommend techniques.