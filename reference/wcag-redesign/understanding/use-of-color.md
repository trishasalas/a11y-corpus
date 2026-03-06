---
source: wcag-redesign
path: understanding/use-of-color.html
type: general
---

Understanding Success Criterion 1.4.1: Use of Color | WAI | W3C[Skip to content](#main)[WCAG 2.2 Understanding Docs](/understanding/)Informative explanations, not required to meet WCAG[About WCAG Understanding Docs](/understanding/about)[](http://w3.org/)[](http://w3.org/WAI/)

- [Intent](#intent)
- [Benefits](#benefits)
- [Examples](#examples)
- [Related Resources](#resources)
- [Techniques](#techniques)

# Understanding SC 1.4.1:Use of Color (Level A)

Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element. Note

This success criterion addresses color perception specifically. Other forms of perception are covered in [Guideline 1.3](#adaptable) including programmatic access to color and other visual presentation coding.
## Intent

The intent of this Success Criterion is to ensure that all sighted users can access information that is conveyed by color differences, that is, by the use of color where each color has a meaning assigned to it. If the information is conveyed through color differences in an image (or other non-text format), the color may not be seen by users with color deficiencies. In this case, providing the information conveyed with color through another visual means ensures users who cannot see color can still perceive the information. 

Color is an important asset in design of Web content, enhancing its aesthetic appeal, its usability, and its accessibility. However, some users have difficulty perceiving color. People with partial sight often experience limited color vision, and many older users do not see color well. In addition, people using limited-color or monochrome displays and browsers will be unable to access information that is presented only in color. 

Examples of information conveyed by color differences: “required fields are red", “error is shown in red", and “Mary's sales are in red, Tom's are in blue". Examples of indications of an action include: using color to indicate that a link will open in a new window or that a database entry has been updated successfully. An example of prompting a response would be: using highlighting on form fields to indicate that a required field had been left blank. Note

This should not in any way discourage the use of color on a page, or even color coding if it is complemented by other visual indication. Note

If content is conveyed through the use of colors that differ not only in their hue, but that also have a significant difference in lightness, then this counts as an additional visual distinction, as long as the difference in relative luminance between the colors leads to a contrast ratio of 3:1 or greater. For example, a light green and a dark red differ **both** by color (hue) **and** by lightness, so they would pass if the contrast ratio is at least 3:1. Similarly, if content is distinguished by inverting an element's foreground and background colors, this would pass (again, assuming that the foreground and background colors have a sufficient contrast). 

However, if content relies on the user's ability to accurately perceive or differentiate a particular color an additional visual indicator will be required regardless of the contrast ratio between those colors. For example, knowing whether an outline is green for valid or red for invalid. Note

This criterion does not directly address the needs of users with assistive technologies. It aims to ensure that sighted users who cannot distinguish between some colors can still understand content. How information is conveyed to assistive technology users is covered separately in other criteria, including (but not limited to) [1.1.1 Non-text Content](non-text-content), [1.3.1 Info and Relationships](info-and-relationships), and [4.1.2 Name, Role, Value](name-role-value). 

Conversely, even if information that is conveyed by color differences is appropriately conveyed to assistive technologies, it does not necessarily pass this criterion, as sighted users who cannot distinguish between certain color may not necessarily be using any assistive technologies. This criterion requires a visible alternative to color. 
## Benefits

- Users with partial sight often experience limited color vision.
- Some older users may not be able to see color well.
- Users who have color-blindness benefit when information conveyed by color is available in other visual ways. 
- People using limited color monochrome displays may be unable to access color-dependent information. 
- Users who have problems distinguishing between colors can look or listen for text cues. 

## Examples

- 

**A form that uses color and text to indicate required fields**

A form contains both required and optional fields. Instructions at the top of the form explain that required fields are labeled with red text and also with an icon. Users who cannot perceive the difference between the optional field labels and the red labels for the required fields will still be able to see the icon next to the red labels. 
- 

** An examination.**

Students view an SVG image of a chemical compound and identify the chemical elements present based **both** on the colors used, as well as numbers next to each element. A legend shows the color and number for each type of element. Sighted users who cannot perceive all the color differences can still understand the image by relying on the numbers. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Vischeck](https://www.vischeck.com/)
- [AWARE Color Laboratory](http://colorlab.wickline.org/colorblind/colorlab/)
- [Wikipedia: Color Blindness](https://en.wikipedia.org/wiki/Color_blindness)
- [Microsoft: Verify that a page is usable by people with color blindness](https://docs.microsoft.com/en-us/microsoft-edge/devtools-guide-chromium/accessibility/test-color-blindness)
- [Causes of Color: How do people inherit colorblindness? How often?: Genetics](http://www.webexhibits.org/causesofcolor/2C.html)
- [How to make figures and presentations that are friendly to Colorblind people](https://jfly.uni-koeln.de/color/)
- [The Color Tutor application](https://colortutorial.design/tutor.html)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section.
### Sufficient Techniques

Select the situation below that matches your content. Each situation includes techniques or combinations of techniques that are known and documented to be sufficient for that situation. 
#### Situation A: If the color of particular words, backgrounds, or other content is used to indicate information: 

1. [G14: Ensuring that information conveyed by color differences is also available in text](/techniques/general/G14)
2. [G205: Including a text cue for colored form control labels](/techniques/general/G205)
3. [G182: Ensuring that additional visual cues are available when text color differences are used to convey information](/techniques/general/G182)
4. [G183: Using a contrast ratio of 3:1 with surrounding text and providing additional visual cues on hover for links or controls where color alone is used to identify them](/techniques/general/G183)

#### Situation B: If color is used within an image to convey information:

1. [G111: Using color and pattern](/techniques/general/G111)
2. [G14: Ensuring that information conveyed by color differences is also available in text](/techniques/general/G14)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations.

- [C15: Using CSS to change the presentation of a user interface component when it receives focus](/techniques/css/C15)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group.

- [F13: Failure of Success Criterion 1.1.1 and 1.4.1 due to having a text alternative that does not include information that is conveyed by color differences in the image](/techniques/failures/F13)
- [F73: Failure of Success Criterion 1.4.1 due to creating links that are not visually evident without color vision](/techniques/failures/F73)
- [F81: Failure of Success Criterion 1.4.1 due to identifying required or error fields using color differences only](/techniques/failures/F81)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)