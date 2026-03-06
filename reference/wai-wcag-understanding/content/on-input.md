---
source: wai-wcag-understanding
path: content/on-input.html
type: general
---

Understanding Success Criterion 3.2.2: On Input

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.2.2:On Input (Level A) 

Changing the setting of any [user interface component](#dfn-user-interface-component) does not automatically cause a [change of context](#dfn-changes-of-context) unless the user has been advised of the behavior before using the component. 
## Intent

The intent of this Success Criterion is to ensure that entering data or selecting a form control has predictable effects. Changing the setting of any user interface component is changing some aspect in the control that will persist when the user is no longer interacting with it. So checking a checkbox, entering text into a text field, or changing the selected option in a list control changes its setting, but activating a link or a button does not. Changes in context can confuse users who do not easily perceive the change or are easily distracted by changes. Changes of context are appropriate only when it is clear that such a change will happen in response to the user's action. Note

This Success Criterion covers changes in context due to changing the setting of a control. Clicking on links or tabs in a tab control is activating the control, not changing the setting of that control. Note

What is meant by "component" and "user interface component" here is also sometimes called "user interface element". 
## Benefits

- This Success Criterion helps users with disabilities by making interactive content more predictable. Unexpected changes of context can be so disorienting for users with visual disabilities or cognitive limitations that they are unable to use the content. 
- 

Individuals who are unable to detect changes of context are less likely to become disoriented while navigating a site. For example: 

  - Individuals who are blind or have low vision may have difficulty knowing when a visual context change has occurred, such as a new window popping up. In this case, warning users of context changes in advance minimizes confusion when the user discovers that the back button no longer behaves as expected. 

- Some individuals with low vision, with reading and intellectual disabilities, and others who have difficulty interpreting visual cues may benefit from additional cues in order to detect changes of context. 

## Examples

-  A form is provided for creating calendar entries in a Web based calendaring and scheduling application. Along with the standard fields for subject, time and location, there is a set of radio buttons to select the type of calendar entry to create. The calendar entry type can be meeting, appointment or reminder. If the user selects the radio for meeting, additional fields are displayed on the page for entering the meeting participants. Different fields appear if the reminder button is chosen. Because only parts of the entry change and the overall structure remains the same the basic context remains for the user. 
-  A form contains fields representing US phone numbers. All of the numbers have a three digit area code followed by a three digit prefix and finally a four digit number, and each part of the phone number is entered into a separate field. When the user completes the entry of one field the focus automatically moves to the next field of the phone number. This behavior of phone fields is described for the user at the beginning of the form. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. 

[G80: Providing a submit button to initiate a change of context](/techniques/general/G80) using a technology-specific technique listed below 

  - [H32: Providing submit buttons](/techniques/html/H32)
  - [H84: Using a button with a select element to perform an action](/techniques/html/H84)
  - [PDF15: Providing submit buttons with the submit-form action in PDF forms](/techniques/pdf/PDF15)
  - [SL10: Implementing a Submit-Form Pattern in Silverlight](/techniques/silverlight/SL10)

2. [G13: Describing what will happen before a change to a form control that causes a change of context to occur is made](/techniques/general/G13)
3. [SCR19: Using an onchange event on a select element without causing a change of context](/techniques/client-side-script/SCR19)
Note

A change of content is not always a [change of context](#dfn-changes-of-context). This success criterion is automatically met if changes in content are not also changes of context. 
### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [G201: Giving users advanced warning when opening a new window](/techniques/general/G201)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F36: Failure of Success Criterion 3.2.2 due to automatically submitting a form and given a value](/techniques/failures/F36)
- [F37: Failure of Success Criterion 3.2.2 due to launching a new window without prior warning when the selection of a radio button, check box or select list is changed](/techniques/failures/F37)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)