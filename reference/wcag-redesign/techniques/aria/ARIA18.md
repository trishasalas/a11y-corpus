---
source: wcag-redesign
path: techniques/aria/ARIA18.html
type: general
---

ARIA18: Using aria-alertdialog to Identify Errors | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique ARIA18:Using aria-alertdialog to Identify Errors

This technique is **Sufficient** to meet [3.3.1: Error Identification](/understanding/error-identification) and **Sufficient** to meet [3.3.3: Error Suggestion](/understanding/error-suggestion) and **Advisory** for [4.1.3: Status Messages](/understanding/status-messages) .
## Applicability

Technologies that support [Accessible Rich Internet Applications (WAI-ARIA)](https://www.w3.org/TR/wai-aria/). 

This technique relates to:

- [3.3.1: Error Identification](/understanding/error-identification) (Sufficient)
- [3.3.3: Error Suggestion](/understanding/error-suggestion) (Sufficient)
- [4.1.3: Status Messages](/understanding/status-messages) (Advisory)

## Description

The purpose of this technique is to alert people that an input error has occured. Using role="alertdialog" creates a notification. This notification should be modal with the following characteristics: 

- `aria-label` or `aria-labelledby` attribute gives the alertdialog an accessible name. 
- `aria-describedby` provides a reference to the text of the alert. 
- The alertdialog contains at least one focusable control, and the focus should move to that control when the alertdialog opens. 
- The tab order is constrained within the alertdialog whilst it is open. 
- When the dialog is dismissed, the focus moves back to the position it had before the dialog opened, if possible. 

Note that the alertdialog should not be present in a way that it will be accessed by AT until it is needed. One way to do this is not to include it in the static HTML and instead to insert it into the DOM via script when the error condition is triggered. The insertion would correspond to the following HTML sample. 
## Examples

### Example 1: Alert dialog

This example shows how a notification using role="alertdialog" can be used to notify someone they have entered invalid information.

```
<div role="alertdialog" aria-labelledby="alertHeading" aria-describedby="alertText">
<h1 id="alertHeading">Error</h1>
<div id="alertText">Employee's Birth Date is after their hire date. Please verify the birth date and hire date.</div>
<button>Save and Continue</button>
<button>Return to page and correct error</button>
</div>
```

Working example: [Alert dialog](../../working-examples/aria-alertdialog-identify-errors/).
### Other sources

*No endorsement implied.*

- [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)

## Tests

### Procedure

1. Trigger the error that causes the alertdialog to appear. 
2. Determine that the alertdialog contains at least one focusable control, and the focus moves to that control when the alertdialog opens. 
3. Determine that the tab order is constrained within the alertdialog while it is open, and when the dialog is dismissed, the focus moves back to the position it had before the dialog opene, if possible. 
4. Examine the element with role="alertdialog" applied. 
5. Determine that either the `aria-label` or `aria-labelledby` attribute has been correctly used to give the alertdialog an accessible name. 
6. Determine that the contents of the alertdialog identifies the input error. 
7. Determine whether contents of the alertdialog suggests how to fix the error. 

### Expected Results

- Checks 2, 3, 5 and 6 are true. For SC 3.3.3, Check 7 is also true.
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)