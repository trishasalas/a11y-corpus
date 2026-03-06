---
source: wai-wcag-understanding
path: content/error-identification.html
type: general
---

Understanding Success Criterion 3.3.1: Error Identification

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.3.1:Error Identification (Level A) 

If an [input error](#dfn-input-error) is automatically detected, the item that is in error is identified and the error is described to the user in text. 
## Intent

The intent of this Success Criterion is to ensure that users are aware that an error has occurred and can determine what is wrong. The error message should be as specific as possible. In the case of an unsuccessful form submission, re-displaying the form and indicating the fields in error is insufficient for some users to perceive that an error has occurred. Screen reader users, for example, will not know there was an error until they encounter one of the indicators. They may abandon the form altogether before encountering the error indicator, thinking that the page simply is not functional. Per the definition in WCAG 2.0, an "input error" is information provided by the user that is not accepted. This includes: 

- information that is required by the web page but omitted by the user, or
- information that is provided by the user but that falls outside the required data format or allowed values. 

For example:

- the user fails to enter the proper abbreviation in to state, province, region, etc. field; 
- the user enters a state abbreviation that is not a valid state; 
- the user enters a non existent zip or postal code;
- the user enters a birth date 2 years in the future;
- the user enters alphabetic characters or parentheses into their phone number field that only accepts numbers; 
- the user enters a bid that is below the previous bid or the minimum bid increment.
Note

If a user enters a value that is too high or too low, and the coding on the page automatically changes that value to fall within the allowed range, the user's error would still need to be described to them as required by the success criterion. Such an error description telling the person of the changed value would meet both this success criterion (Error Identification) and [Success Criterion 3.3.3 (Error Suggestion)](error-suggestion). 

The identification and description of an error can be combined with programmatic information that user agents or assistive technologies can use to identify an error and provide error information to the user. For example, certain technologies can specify that the user's input must not fall outside a specific range, or that a form field is required. Currently, few technologies support this kind of programmatic information, but the Success Criterion does not require, nor prevent it. 

It is perfectly acceptable to indicate the error in other ways such as image, color etc, in addition to the text description. 

See also [3.3.1: Error Suggestion](error-suggestion). 
## Benefits

-  Providing information about input errors in text allows users who are blind or colorblind to perceive the fact that an error occurred. 
-  This Success Criterion may help people with cognitive, language, and learning disabilities who have difficulty understanding the meaning represented by icons and other visual cues. 

## Examples

- 

**Identifying errors in a form submission**

 An airline Web site offers a special promotion on discounted flights. The user is asked to complete a simple form that asks for personal information such as name, address, phone number, seating preference and e-mail address. If any of the fields of the form are either not completed or completed incorrectly, an alert is displayed notifying the user which field or fields were missing or incorrect. Note

This Success Criterion does not mean that color or text styles cannot be used to indicate errors. It simply requires that errors also be identified using text. In this example, two asterisks are used in addition to color. 
- 

**Providing multiple cues**

The user fails to fill in two fields on the form. In addition to describing the error and providing a unique character to make it easy to search for the fields, the fields are highlighted in yellow to make it easier to visually search for them as well. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

Select the situation below that matches your content. Each situation includes techniques or combinations of techniques that are known and documented to be sufficient for that situation. 
#### Situation A: If a form contains fields for which information from the user is mandatory.

1. [G83: Providing text descriptions to identify required fields that were not completed](/techniques/general/G83)
2. [ARIA21: Using Aria-Invalid to Indicate An Error Field](/techniques/aria/ARIA21)
3. [SCR18: Providing client-side validation and alert](/techniques/client-side-script/SCR18)
4. [PDF5: Indicating required form controls in PDF forms](/techniques/pdf/PDF5)
5. [SL35: Using the Validation and ValidationSummary APIs to Implement Client Side Forms Validation in Silverlight](/techniques/silverlight/SL35)

#### Situation B: If information provided by the user is required to be in a specific data format or of certain values. 

1. [ARIA18: Using aria-alertdialog to Identify Errors](/techniques/aria/ARIA18)
2. [ARIA19: Using ARIA role=alert or Live Regions to Identify Errors](/techniques/aria/ARIA19)
3. [ARIA21: Using Aria-Invalid to Indicate An Error Field](/techniques/aria/ARIA21)
4. [G84: Providing a text description when the user provides information that is not in the list of allowed values](/techniques/general/G84)
5. [G85: Providing a text description when user input falls outside the required format or values](/techniques/general/G85)
6. [SCR18: Providing client-side validation and alert](/techniques/client-side-script/SCR18)
7. [SCR32: Providing client-side validation and adding error text via the DOM](/techniques/client-side-script/SCR32)
8. [PDF22: Indicating when user input falls outside the required format or values in PDF forms](/techniques/pdf/PDF22)
9. [SL35: Using the Validation and ValidationSummary APIs to Implement Client Side Forms Validation in Silverlight](/techniques/silverlight/SL35)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [G139: Creating a mechanism that allows users to jump to errors](/techniques/general/G139)
- [G199: Providing success feedback when data is submitted successfully](/techniques/general/G199)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)