---
source: wcag-act
path: act-implementations.html
type: general
---

Accessibility Conformance Testing (ACT) Rules Implementations
# Accessibility Conformance Testing (ACT) Rules Implementations

**Status: DRAFT 11 July 2019**

This page tracks implementations of the [Accessibility Conformance Testing (ACT) Rules Format 1.0](https://www.w3.org/TR/act-rules-format/) for the Candidate Recommendation (CR) phase.
## Summary

As part of the [W3C Accessibility Guidelines Working Group (AGWG)](https://www.w3.org/WAI/GL/), the [Accessibility Conformance Testing (ACT) Task Force](https://www.w3.org/WAI/GL/task-forces/conformance-testing/) documents at least **11 test rules** that meet the ['Exit Criteria' of the ACT Rules Format 1.0 CR specification](https://www.w3.org/TR/2019/CR-act-rules-format-1.0-20190416/#Exit_Criteria):

- [ARIA state or property allowed (5c01ea)](https://act-rules.github.io/rules/5c01ea/)
- [Attributes are not duplicated (e6952f)](https://act-rules.github.io/rules/e6952f/)
- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [EPUB Metadata 'schema:accessMode' is defined](https://github.com/daisy/epub-act-rules/blob/master/rules/metadata-accessMode-is-defined.md)
- [Form field has accessible name (e086e5)](https://act-rules.github.io/rules/e086e5/)
- [HTML Page has a title (2779a5)](https://act-rules.github.io/rules/2779a5/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [No keyboard trap non-standard navigation (ebe86a)](https://act-rules.github.io/rules/ebe86a/)
- [No keyboard trap standard navigation (a1b64e)](https://act-rules.github.io/rules/a1b64e/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)
- [Video with audio has audio descriptions or transcript (c5a4ea)](https://act-rules.github.io/rules/c5a4ea/)

This set of 11 test rules is a subset of a lerger set currently being developed by the [W3C ACT Rules Community Group (CG)](https://www.w3.org/community/act-r/). Thier development includes review, involvement, and other contribution from a broad representation of the community, including:

- Access42
- Accessibility Foundation
- Agency for Public Management and eGovernment (Difi)
- British Broadcasting Corporation
- DAISY Consortium
- Deque Systems Inc.
- IBM Corporation Inc.
- Level Access
- Power Mapper
- Siteimprove
- Universidade de Lisboa
- US Access Board

In addition to completing the ['Review Process' of the ACT Rules Community Group](https://act-rules.github.io/pages/design/process/), some of these test rules have [documented use](https://act-rules.github.io/pages/implementations/overview/) by automated testing tools and manual methodologies, including:

- Access Engine, automated testing tool by Level Access
- Alfa, automated testing tool by Siteimprove 
- Axe-Core, automated testing tool by Deque Systems Inc.
- RGAA, manual methodology from the French government
- Trusted Tester, manual methodology from the US government
- QualWeb, automated testing tool by Universidade de Lisboa

This initial set of test rules developed through an open and consensus-based process as well as implementations of these test rules in automated testing tools and manual methodologies demonstrates that the ACT Rules Format 1.0 CR specification is sufficiently mature and supported by a variety of stakeholders, to meet the CR requirements. Other test rules are currently in development, and active involvement and uptake has been increasing since the CR publication. To date, there have been no objections to the specification.
## Implementations

The following sections list the 'Exit Criteria' that reflect the normative requirements defined by the ACT Rules Format 1.0 specification. For each exit criterion there is a list of test rules that meet this criterion.
### General

#### (C1) All rules must conform to the ACT Rules Format

- [ARIA state or property allowed (5c01ea)](https://act-rules.github.io/rules/5c01ea/)
- [Attributes are not duplicated (e6952f)](https://act-rules.github.io/rules/e6952f/)
- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [EPUB Metadata 'schema:accessMode' is defined](https://github.com/daisy/epub-act-rules/blob/4b04166e378607073f1c031dd8caff4b3199ac7e/rules/metadata-accessMode-is-defined.md)
- [Form field has accessible name (e086e5)](https://act-rules.github.io/rules/e086e5/)
- [HTML Page has a title (2779a5)](https://act-rules.github.io/rules/2779a5/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [No keyboard trap non-standard navigation (ebe86a)](https://act-rules.github.io/rules/ebe86a/)
- [No keyboard trap standard navigation (a1b64e)](https://act-rules.github.io/rules/a1b64e/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)
- [Video with audio has audio descriptions or transcript (c5a4ea)](https://act-rules.github.io/rules/c5a4ea/)

### Mapping

#### (C2) At least one atomic rule that has a requirement in WCAG 2

- [Attributes are not duplicated (e6952f)](https://act-rules.github.io/rules/e6952f/)
- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [HTML Page has a title (2779a5)](https://act-rules.github.io/rules/2779a5/)

#### (C3) At least one composite rule that has a requirement in WCAG 2

- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [Video with audio has audio descriptions or transcript (c5a4ea)](https://act-rules.github.io/rules/c5a4ea/)

#### (C4) At least one rule that is a satisfying test, and one rule that is not

- [ARIA state or property allowed (5c01ea)](https://act-rules.github.io/rules/5c01ea/)
- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)

#### (C5) At least one rule that has an accessibility requirement mapping that is not part of WCAG

- [ARIA state or property allowed (5c01ea)](https://act-rules.github.io/rules/5c01ea/)

#### (C6) At least one atomic rule has no accessibility requirement mapping, but is used in a composite rule that has

- [No keyboard trap non-standard navigation (ebe86a)](https://act-rules.github.io/rules/ebe86a/)
- [No keyboard trap standard navigation (a1b64e)](https://act-rules.github.io/rules/a1b64e/)

### Rule input

#### (C7) At least two different input aspects are used

- [Attributes are not duplicated (e6952f)](https://act-rules.github.io/rules/e6952f/)
- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)

#### (C8) At least two different web content technologies

- [ARIA state or property allowed (5c01ea)](https://act-rules.github.io/rules/5c01ea/)
- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [EPUB Metadata 'schema:accessMode' is defined](https://github.com/daisy/epub-act-rules/blob/4b04166e378607073f1c031dd8caff4b3199ac7e/rules/metadata-accessMode-is-defined.md)

Note: rules [for CSS](https://github.com/act-rules/act-rules.github.io/pull/408) and [for SVG](https://github.com/act-rules/act-rules.github.io/pull/419) are currently in development too.
### Applicability

#### (C9) At least one atomic rule has an applicability different from the composite rule it is used in

- [No keyboard trap non-standard navigation (ebe86a)](https://act-rules.github.io/rules/ebe86a/) (part of [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)

### Expectations

#### (C10) At least one rule with one expectation

- [Attributes are not duplicated (e6952f)](https://act-rules.github.io/rules/e6952f/)
- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)

#### (C11) At least one rule with more than one expectation

- [HTML Page has a title (2779a5)](https://act-rules.github.io/rules/2779a5/)
- [No keyboard trap non-standard navigation (ebe86a)](https://act-rules.github.io/rules/ebe86a/)

### Assumptions

#### (C12) At least one rule without assumptions

- [Attributes are not duplicated (e6952f)](https://act-rules.github.io/rules/e6952f/)
- [Form field has accessible name (e086e5)](https://act-rules.github.io/rules/e086e5/)
- [HTML Page has a title (2779a5)](https://act-rules.github.io/rules/2779a5/)

#### (C13) At least one rule where exceptions are documented in an assumption

- [Video with audio has audio descriptions or transcript (c5a4ea)](https://act-rules.github.io/rules/c5a4ea/)

#### (C14) At least one rule where interpretation is documented in an assumption

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)

### Accessibility support

#### (C15) At least one rule where no accessibility support information was necessary

- [Attributes are not duplicated (e6952f)](https://act-rules.github.io/rules/e6952f/)
- [HTML Page has a title (2779a5)](https://act-rules.github.io/rules/2779a5/)

#### (C16) At least one rule where accessibility support information was included

- [Form field has accessible name (e086e5)](https://act-rules.github.io/rules/e086e5/)
- [Video with audio has audio descriptions or transcript (c5a4ea)](https://act-rules.github.io/rules/c5a4ea/)

### Change log

#### (C17) At least two rules that include a changelog

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)

### Glossary

#### (C18) At least two rules with more than one definition

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)

### Issues list

#### (C19) At least two rules that include an issues list

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [Form field has accessible name (e086e5)](https://act-rules.github.io/rules/e086e5/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)

### Test cases

#### (C20) Every applicability must have at least one inapplicable test case

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)

#### (C21) Every expectation must have at least one pass and one fail test case

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)

### Background

#### (C22) At least two rules with a background section

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)

### Acknowledgements

#### (C23) At least two rules with an acknowledgements section

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1/)
- [No keyboard trap (80af7b)](https://act-rules.github.io/rules/80af7b/)
- [Video element transcript (1a02b0)](https://act-rules.github.io/rules/1a02b0/)

### Implementations and data format

#### (C24) At least two fully automated independent implementations of the same ACT rule (All test cases that should pass are passing, all test cases that should fail are failing)

- [Buttons have an accessible name (97a4e1)](https://act-rules.github.io/rules/97a4e1)

  - Access Engine (Level Access)
  - Alfa (Siteimprove)
  - Axe-core (Deque Systems)

- [HTML Page has a title (2779a5)](https://act-rules.github.io/rules/2779a5)

  - Alfa (Siteimprove)
  - Axe-core (Deque Systems)
  - QualWeb (Universidade de Lisboa) [External report](https://github.com/act-rules/act-rules-implementation-qualweb/blob/master/reports/qualweb-2779a5.json)

#### (C25) At least two semi-automated independent implementations of the same ACT rule (Some results running against test cases are inconclusive, none of the results contradict the test cases)

- [Video has captions (f51b46)](https://act-rules.github.io/rules/f51b46)

  - Alfa (Siteimprove) [External report](https://raw.githubusercontent.com/act-rules/act-rules-implementation-alfa/master/report.json)
  - Axe-core (Deque Systems)

#### (C26) At least two independent implementations of the same ACT rule in manual testing methodologies

- [No keyboard trap non-standard navigation (ebe86a)](https://act-rules.github.io/rules/ebe86a)

  - RGAA 2 (Tested by Access42)
  - Trusted Tester version 5 [External report](https://github.com/act-rules/act-rules-implementation-trusted-tester/blob/master/reports/no-keyboard-trap-evaluation-report.json)