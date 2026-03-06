---
source: wai-wcag-understanding
path: content/labels-or-instructions.html
type: general
---

Understanding Success Criterion 3.3.2: Labels or Instructions

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.3.2:Labels or Instructions (Level A) 

[Labels](#dfn-label) or instructions are provided when content requires user input. 
## Intent

The intent of this Success Criterion is to have content authors present instructions or labels that identify the controls in a form so that users know what input data is expected. In the case of radio buttons, checkboxes, comboboxes, or similar controls that provide users with options, each option must have an appropriate label so that users know what they are actually selecting. Instructions or labels may also specify data formats for data entry fields, especially if they are out of the customary formats or if there are specific rules for correct input. Content authors may also choose to make such instructions available to users only when the individual control has focus especially when instructions are long and verbose. 

The intent of this Success Criterion is not to clutter the page with unnecessary information but to provide important cues and instructions that will benefit people with disabilities. Too much information or instruction can be just as harmful as too little. The goal is to make certain that enough information is provided for the user to accomplish the task without undue confusion or navigation. 

This Success Criterion does not require that labels or instructions be correctly marked up, identified, or associated with their respective controls - this aspect is covered separately by [1.3.1: Info and Relationships](info-and-relationships). It is possible for content to pass this Success Criterion (providing relevant labels and instructions) while failing Success Criterion 1.3.1 (if the labels or instructions aren't correctly marked up, identified, or associated). 

Further, this Success Criterion does not take into consideration whether or not alternative methods of providing an accessible name or description for form controls and inputs has been used - this aspect is covered separately by [4.1.2: Name, Role and Value](name-role-value). It is possible for controls and inputs to have an appropriate accessible name or description (e.g. using `aria-label="..."`) and therefore pass Success Criterion 4.1.2, but to still fail this Success Criterion (if the labels or instructions aren't presented to all users, not just those using assistive technologies). 

This Success Criterion does not apply to links or other controls (such as an expand/collapse widget, or similar interactive components) that are not associated with data entry. 

While this Success Criterion requires that controls and inputs for data entry and submission have labels, whether or not these labels are sufficiently clear or descriptive is covered separately by [2.4.6: Headings and Labels](headings-and-labels). 
## Benefits

- Providing clear and unambiguous labels and instructions (including examples of expected data formats) helps all users - but particularly those with cognitive, language, and learning disabilities - to enter information correctly. 
- Providing clear and unambiguous labels and instructions (including clear identification of required fields) can prevent users from making incomplete or incorrect form submissions, which prevents users from having to navigate once more through a page/form in order to fix submission errors. 

## Examples

- A field which requires the user to enter the two character abbreviation for a US state has a link next to it which will popup an alphabetized list of state names and the correct abbreviation. 
- A field for entering a date contains initial text which indicates the correct format for the date. 
- A field for entering a given name is clearly labeled with "Given Name" and the field for family name is labeled "Family Name" to avoid confusion over which name is requested. 
- A U.S. phone number separates the area code, exchange, and number into three fields. Parentheses surround the area code field, and a dash separates the exchange and number fields. While the punctuation provides visual clues to those familiar with the U.S. telephone number format, the punctuation is not sufficient to label the fields. The single "Phone number" label also cannot label all three fields. To address this, the three fields are grouped in a fieldset with the legend "Phone number". Visual labels for the fields (beyond the punctuation) cannot be provided in the design, so invisible labels are provided with the "title" attribute to each of the three fields. The value of this attribute for the three fields are, respectively, "Area Code", "Exchange", and "Number". 
- In a form which contains both required and optional fields, the required fields and/or the optional fields are clearly labeled as such. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. 

[G131: Providing descriptive labels](/techniques/general/G131)**AND** one of the following: 

  - [ARIA1: Using the aria-describedby property to provide a descriptive label for user interface controls](/techniques/aria/ARIA1)
  - [ARIA9: Using aria-labelledby to concatenate a label from several text nodes](/techniques/aria/ARIA9)
  - [ARIA17: Using grouping roles to identify related form controls](/techniques/aria/ARIA17)
  - [G89: Providing expected data format and example](/techniques/general/G89)
  - [G184: Providing text instructions at the beginning of a form or set of fields that describes the necessary input](/techniques/general/G184)
  - [G162: Positioning labels to maximize predictability of relationships](/techniques/general/G162)
  - [G83: Providing text descriptions to identify required fields that were not completed](/techniques/general/G83)
  - [H90: Indicating required form controls using label or legend](/techniques/html/H90)
  - [PDF5: Indicating required form controls in PDF forms](/techniques/pdf/PDF5)

2. [H44: Using label elements to associate text labels with form controls](/techniques/html/H44)
3. [PDF10: Providing labels for interactive form controls in PDF documents](/techniques/pdf/PDF10)
4. [SL26: Using LabeledBy to Associate Labels and Targets in Silverlight](/techniques/silverlight/SL26)
5. [H71: Providing a description for groups of form controls using fieldset and legend elements ](/techniques/html/H71)
6. [SL8: Displaying HelpText in Silverlight User Interfaces](/techniques/silverlight/SL8)
7. [G167: Using an adjacent button to label the purpose of a field](/techniques/general/G167)
Note

The techniques at the end of the above list should be considered "last resort" and only used when the other techniques cannot be applied to the page. The earlier techniques are preferred because they increase accessibility to a wider user group. 
### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [G13: Describing what will happen before a change to a form control that causes a change of context to occur is made](/techniques/general/G13)
- [SL19: Providing User Instructions With AutomationProperties.HelpText in Silverlight](/techniques/silverlight/SL19)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F82: Failure of Success Criterion 3.3.2 by visually formatting a set of phone number fields but not including a text label](/techniques/failures/F82)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)