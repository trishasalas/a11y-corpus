---
source: wcag
path: wcag20/sources/techniques/aria/ARIA2.xml
type: technique
---

Identifying a required field with the aria-required property

Technologies that support Accessible Rich Internet Applications (WAI-ARIA). 

See  for general information on user agent support.

The objective of this technique is to provide programmatic indication that a form field (which shown through presentation to be required) is mandatory for successful submission of a form.

The fact that the element is required is often visually presented (via a text or non-text symbol, or text indicating input is required or color / styling) but this is not programmatically determinable as part of the field's name.

The WAI-ARIA aria-required property indicates that user input is required before submission. The aria-required property can have values of true or false. For example, if a user must fill in an address field, then aria-required is set to true.

Note: Use of `aria-required="true"` might be beneficial even when an asterisk or other text symbol is programmatically associated with the field as it may reinforce its required property for some assistive technology users.

The fact that the element is required is often visually presented (such as a sign or symbol after the control). Using the aria-required property in addition to the visual presentation makes it much easier for user agents to pass on this important information to the user in a user agent-specific manner. Refer to Supporting ARIA in XHTML and HTML 4.01 for information on how to provide WAI-ARIA States and Properties with XHTML and HTML. WAI-ARIA States and Properties is compatible with other languages as well; refer to documentation in those languages. 

The required property is indicated by an asterisk placed next to the label element:

Note: [*]denotes mandatory field

Login name: [*] 

Password[*] 

The required property is indicated by the word "required" placed next to the label element:

First name:  [required] 

Middle name: 

Last name:  [required] 

Email address:  [required] 

Zip / Postal code:  [required] 

Required fields are indicated by a red border around the fields and a star icon rendered via CSS using `content:before`. This example also uses custom radio buttons with `role=radio` but the script to make the span actually work like radio buttons is not included in this example. The CSS properties are available below the form. Account Number

Please send an alert when balance exceeds $3,000.

- Yes
- No

Related CSS style definition for this example: [aria-required=true] { border: red thin solid; } [data-required=true]:after { content: url('/iconStar.gif'); } A required text input field in XHTML

The following example shows an XHTML document using the aria-required property to indicate that a form field must be submitted. The mandatory nature of the field is also indicated in the label as a fallback for user agents that do not support WAI-ARIA. `Required Input
# Required Input

The following form input field must be completed by the user before the form can be submitted.

Test (required)

`Adding aria-required property via script

This example uses scripting to add the aria-required property to a form element. The required property is assigned using the setAttribute() API. 

The array variable, requiredIds, is created with the ids of the elements which need to be marked as required. The setRequired() function is called from the onload event of the window object. 

The setRequired() function loops through all of the ids provided, retrieves the element and assigns the aria-required property of true using the setAttribute() function. 

When this page is accessed using Firefox 3.0 or later and a screen reader that supports WAI-ARIA, the screen reader will speak "required" when reading the label for the input fields. `

Please enter the following data. Required fields have been programmatically identified as required and marked with an asterisk (*) following the field label.

First Name *: Last Name *: `

WAI-ARIA Overview

WAI-ARIA Authoring Practices Guide

Aria-required=true: WCAG 2 Compliance versus Best Practice

For each control which is shown via presentation to be required.

Check whether the aria-required attribute is present:

Check whether the value of the aria-required attribute is the correct required state of the user interface component.

Checks #1 and #2 are true