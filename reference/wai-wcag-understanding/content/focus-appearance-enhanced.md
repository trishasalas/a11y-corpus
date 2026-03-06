---
source: wai-wcag-understanding
path: content/focus-appearance-enhanced.html
type: general
---

Understanding Success Criterion 2.4.12: Focus Appearance (Enhanced)

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.4.12:Focus Appearance (Enhanced) (Level AAA) 

When [user interface components](#dfn-user-interface-component) have keyboard focus, all of the following are true: 

- **Contrasting area:** There is an area of the [focus indicator](#dfn-focus-indicator) that has a contrast ratio of at least 4.5:1 between the colors in the focused and unfocused states. 
- **Minimum area:** The contrasting area is at least double the area of a 1 [CSS pixel](#dfn-css-pixel) thick [perimeter](#dfn-perimeter) of the unfocused component; 
- **Not obscured:** No part of the focus indicator is hidden by author-created content. 

## Status

This understanding document is part of the [**draft** WCAG 2.2 content](https://w3c.github.io/wcag/guidelines/22/). It may change or be removed before the final WCAG 2.2 is published. 
## Intent

The purpose of this Success Criterion is to ensure a keyboard focus indicator is highly visible. This criterion is closely related to [Success Criterion 2.4.11 Focus Appearance (Minimum)](./focus-appearance-minimum.html) and defines a higher level of visibility for the focus indicator. 

In relation to Focus Visible (enhanced) this criterion:

- Expands the minimum area to 2 CSS pixels around the perimeter.
- Increases the change of contrast to 4.5:1.
- Does not allow for any part of the focus indicator to be obscured by other, author-created content. 

The other aspects of the Success Criterion are the same as Focus Visible (Minimum).
## Benefits

The benefits of this Success Criterion are similar to Focus Appearance (Minimum).

- Sighted keyboard users can visually determine which component will be interacted with using keyboard operations. 
- People with low vision are better able to follow a highly visible focus indicator.
- People with attention limitations, short term memory limitations, or limitations in executive processes benefit by being able to discover where the focus is located. 

## Examples

The examples of this Success Criterion are similar to Focus Appearance (Minimum).

- When links receive focus, an outline is displayed around the link that contrasts with the background adjacent to the link. 
- When buttons receive focus, an outline is displayed within the button (around the text) that contrasts with the button’s background. 
- When text fields receive focus, an outline is displayed around the field, indicating that the input has focus. 
- When radio buttons receive focus, an outline is displayed around the control, indicating that the input has focus. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G223: Using an author-supplied, highly visible focus indicator](/techniques/general/G223)
2. [C40: Creating a two-color focus indicator to ensure sufficient contrast with all components](/techniques/css/C40)
3. [C41: Creating a strong focus indicator within the component](/techniques/css/C41)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F78: Failure of Success Criterion 2.4.7 due to styling element outlines and borders in a way that removes or renders non-visible the visual focus indicator](/techniques/failures/F78)
- [F55: Failure of Success Criteria 2.1.1, 2.4.7, and 3.2.1 due to using script to remove focus when focus is received](/techniques/failures/F55)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)