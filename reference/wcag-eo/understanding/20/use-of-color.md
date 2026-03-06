---
source: wcag-eo
path: understanding/20/use-of-color.html
type: general
---

Understanding Use of Color
# Understanding Use of Color

## Intent of Use of Color

The intent of this Success Criterion is to ensure that all users can access information that is conveyed by color differences, that is, by the use of color where each color has a meaning assigned to it. If the information is conveyed through color differences in an image (or other non-text format), the color may not be seen by users with color deficiencies. In this case, providing the information conveyed with color through another visual means ensures users who cannot see color can still perceive the information. 

Color is an important asset in design of Web content, enhancing its aesthetic appeal, its usability, and its accessibility. However, some users have difficulty perceiving color. People with partial sight often experience limited color vision, and many older users do not see color well. In addition, people using text-only, limited-color or monochrome displays and browsers will be unable to access information that is presented only in color. 

Examples of information conveyed by color differences: “required fields are red", “error is shown in red", and “Mary's sales are in red, Tom's are in blue". Examples of indications of an action include: using color to indicate that a link will open in a new window or that a database entry has been updated successfully. An example of prompting a response would be: using highlighting on form fields to indicate that a required field had been left blank. 

This should not in any way discourage the use of color on a page, or even color coding if it is redundant with other visual indication. 
## Benefits of Use of Color

- Users with partial sight often experience limited color vision.
- Some older users may not be able to see color well.
- Users who have color-blindness benefit when information conveyed by color is available in other visual ways. 
- People using text-only, limited color, or monochrome displays may be unable to access color-dependent information. 
- Users who have problems distinguishing between colors can look or listen for text cues. 
- People using Braille displays or other tactile interfaces can detect text cues by touch. 

## Examples of Use of Color

- 

**A form that uses color and text to indicate required fields**

A form contains both required and optional fields. Instructions at the top of the form explain that required fields are labeled with red text and also with an icon whose text alternative says, "Required." Both the red text and the icon are programmatically associated with the appropriate form fields so that assistive technology users can determine the required fields. 
- 

** An examination.**

Students view an SVG image of a chemical compound and identify the chemical elements present based on the colors and numbers used in the diagram. The text alternatives associated with each element name the color of the element and indicate the element's position in the diagram. Students who cannot perceive color have the same information about the compound as their classmates. (This technique also satisfies [Guideline 1.1](non-text-content) Level A.) 
- 

** Disabled Form elements.**

 Form elements which are disabled via markup or scripting, are greyed out and made inactive by the user agent. When in the disabled state these elements do not receive focus. Assistive technologies can programmatically determine the state of disabled elements and will provide this information to the user as the elements are encountered on the page. The change in color and loss of focus provides redundant, visual information about the state of the control. 

## Resources for Use of Color

- [Vischeck](http://www.vischeck.com/)
- [AWARE Color Laboratory](http://colorlab.wickline.org/colorblind/colorlab/)
- [Wikipedia: Color Blindness](https://en.wikipedia.org/wiki/Color_blindness)
- [Microsoft: Can Color-Blind Users See Your Site?](https://msdn.microsoft.com/en-us/library/bb263953.aspx)
- [Causes of Color: How do people inherit colorblindness? How often?: Genetics](http://www.webexhibits.org/causesofcolor/2C.html)
- [How to make figures and presentations that are friendly to Colorblind people](http://jfly.iam.u-tokyo.ac.jp/color/)
- [The Color Tutor application](http://www.tomjewett.com/colors/tutor.html)

## Techniques for Use of Color

### Sufficient Techniques for Use of Color

#### Situation A: If the color of particular words, backgrounds, or other content is used to indicate information: 

1. [Ensuring that information conveyed by color differences is also available in text](https://www.w3.org/WAI/WCAG21/Techniques/general/G14)
2. [Including a text cue whenever color cues are used](https://www.w3.org/WAI/WCAG21/Techniques/general/G205)
3. [Ensuring that additional visual cues are available when text color differences are used to convey information ](https://www.w3.org/WAI/WCAG21/Techniques/general/G182)
4. [Using a contrast ratio of 3:1 with surrounding text and providing additional visual cues on focus for links or controls where color alone is used to identify them ](https://www.w3.org/WAI/WCAG21/Techniques/general/G183)

#### Situation B: If color is used within an image to convey information:

1. [Using color and pattern](https://www.w3.org/WAI/WCAG21/Techniques/general/G111)
2. [Ensuring that information conveyed by color differences is also available in text](https://www.w3.org/WAI/WCAG21/Techniques/general/G14)

### Additional Techniques (Advisory) for Use of Color

- [](https://www.w3.org/WAI/WCAG21/Techniques/css/C15)

### Failures for Use of Color

- [Failure due to having a text alternative that does not include information that is conveyed by color in the image ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F13)
- [Failure of Success Criterion 1.4.1 due to creating links that are not visually evident without color vision ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F73)
- [Failure of 1.4.1 due to identifying required or error fields using color differences only ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F81)