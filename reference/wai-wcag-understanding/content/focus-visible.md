---
source: wai-wcag-understanding
path: content/focus-visible.html
type: general
---

Understanding Success Criterion 2.4.7: Focus Visible

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.4.7:Focus Visible (Level A) 

Any keyboard operable user interface has a mode of operation where the keyboard focus indicator is visible. 
## Intent

The purpose of this success criterion is to help a person know which element has the keyboard focus. 

It must be possible for a person to know which element among multiple elements has the keyboard focus. If there is only one keyboard actionable control on the screen, the success criterion would be met because the visual design presents only one keyboard actionable item. 

“Mode of operation” accounts for user-agents which may not always show a focus indicator, or only show the focus indicator when the keyboard is used. User agents may optimise when the focus indicator is shown, such as only showing it when a keyboard is used. Authors are responsible for providing at least one mode of operation where the focus is visible. In most cases there is only one mode of operation so this success criterion applies. The focus indicator must not be time limited, when the keyboard focus is shown it must remain. 

Note that a keyboard focus indicator can take different forms.New in WCAG 22:  This criterion does not specify what the form is, but [Focus Appearance (Minimum)](focus-appearance-minimum) does define how visible the indicator should be. Passing [Focus Appearance (Minimum)](focus-appearance-minimum) would pass this success criterion.
## Benefits

- This Success Criterion helps anyone who relies on the keyboard to operate the page, by letting them visually determine the component on which keyboard operations will interact at any point in time. 
- People with attention limitations, short term memory limitations, or limitations in executive processes benefit by being able to discover where the focus is located. 

## Examples

- When text fields receive focus, a vertical bar is displayed in the field, indicating that the user can insert text, OR all of the text is highlighted, indicating that the user can type over the text. 
- When a user interface control receives focus, a visible border is displayed around it. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Styling form controls with CSS, revisited](http://www.456bereastreet.com/archive/200701/styling_form_controls_with_css_revisited/)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G149: Using user interface components that are highlighted by the user agent when they receive focus](/techniques/general/G149)
2. [C15: Using CSS to change the presentation of a user interface component when it receives focus](/techniques/css/C15)
3. [G165: Using the default focus indicator for the platform so that high visibility default focus indicators will carry over](/techniques/general/G165)
4. [G195: Using an author-supplied, visible focus indicator](/techniques/general/G195)
5. [C40: Creating a two-color focus indicator to ensure sufficient contrast with all components](/techniques/css/C40)
6. [SCR31: Using script to change the background color or border of the element with focus](/techniques/client-side-script/SCR31)
7. [SL2: Changing The Visual Focus Indicator in Silverlight](/techniques/silverlight/SL2)
8. [SL7: Designing a Focused Visual State for Custom Silverlight Controls](/techniques/silverlight/SL7)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F55: Failure of Success Criteria 2.1.1, 2.4.7, and 3.2.1 due to using script to remove focus when focus is received](/techniques/failures/F55)
- [F78: Failure of Success Criterion 2.4.7 due to styling element outlines and borders in a way that removes or renders non-visible the visual focus indicator](/techniques/failures/F78)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)