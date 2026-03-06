---
source: wcag-eo
path: understanding/21/target-size.html
type: general
---

WCAG 2.0 Understanding Page
# Understanding SC 2.5.3 Target Size

## Intent

The intent of this success criteria is to ensure that target sizes are large enough for users to easily activate them, even if the user is accessing content on a small handheld touch screen device, has limited dexterity, or has trouble activating small targets for other reasons. For instance, mice and similar pointing devices can be hard to use for these users, and a larger target will help them activate the target.

Touch is particularly problematic as it is an input mechanism with coarse precision. Users lack the same level of fine control when using inputs such as a mouse or stylus. A finger is larger than a mouse pointer, and generally obstructs the user's view of the precise location on the screen that is being touched/activated.

The issue can even be further complicated with responsive layouts on small screens like mobile, which need to accommodate different types of fine and coarse inputs. Both input types must be supported for a site that can be accessed both on a traditional desktop/laptop with a mouse, as well as on a tablet or mobile phone with a touch screen.

While this criterion defines a minimum target size, as a best practice it is recommended that larger sizes are used to reduce the possibility of unintentional activations. This is particularly relevant if any of the following are true:

- A control is used frequently;
- Results of the interaction cannot be easily undone;
- The control is positioned where it will be difficult to reach, e.g. is near the edge of the screen;
- The control is part of a sequential task.

The targets on a screen can have different purposes and uses, and this Success Criterion specifies how each is to be handled.

**Equivalent targets:** If there is more than one target on a screen that performs the same action, only one of the targets need to meet the target size of 44 by 44 CSS pixels.

**Inline:** Content displayed can often be reflowed based on the screen width available. This is known as responsive design and makes it easier to read since you do not need to scroll both horizontally and vertically. In reflowed content, the targets can appear anywhere on a line and can change position based on the width of the available screen. Since targets can appear anywhere on the line, the size cannot be larger than the available text and spacing between the sentences or paragraphs, otherwise the targets could overlap. It is for this reason targets which are contained within one or more sentences are excluded from the target size requirements. *Note 1:* If the target is the full sentence and the sentence is not in a block of text, then the target needs to be at least 44 by 44 CSS pixels. *Note 2:* A footnote or an icon within or at the end of a sentence is considered to be part of a sentence and therefore are excluded from the minimum target size.

**User Agent Control:** If the size of the target is not modified by the author through CSS or other size properties, then the target does not need to meet the target size of 44 by 44 CSS pixels.

**Essential:** If the target is required to be a particular target size and cannot be provided in another way, while changing it would essentially change the information or functionality of the content, then the target does not need to meet the target size of 44 by 44 CSS pixels.
### Benefits

- Users who use a mobile device where touch screen is the primary mode of interaction;
- Users with mobility impairments such as hand tremors;
- Users who use a mobile device in environments where they are exposed to shaking such as public transportation;
- Users who have difficulty with fine motor movements;
- Users who access a device using one hand;
- Users with large fingers, or who are operating the device with only a part of their finger or knuckle;
- Users who have low vision may better see the target.

## Examples

- 
**Example 1: Buttons** Three buttons are on-screen and the touch target area of each button is 44 by 44 CSS pixels.
- 
**Example 2: Equivalent target** Multiple targets are provided on the page that perform the same function. One of the targets is 44 by 44 CSS pixels. The other targets do not have a minimum touch target of 44 by 44 CSS pixels.
- 
**Example 3: Anchor Link** The target is an in-page link and the target is less than 44px by 44px. Users can scroll the screen using browser functions so target size does not need to be met.
- 
**Example 4: Text Link in a paragraph** Links within a paragraph of text have varying touch target dimensions. Links within paragraphs of text do no need to meet the 44 by 44 CSS pixels requirements.
- 
**Example 5: Text Link in a sentence** A text link that is in a sentence is excluded and does not need to meet the 44 by 44 CSS pixel requirement. If the text link is the full sentence, then the text link target touch area does need to meet the 44 x 44 CSS pixels.
- 
**Example 6: Footnote** A footnote link at the end of a sentence does not need to meet the 44 by 44 CSS pixels requirements. The footnote at the end of the sentence is considered to be part of the sentence.
- 
**Example 7: Help icon** A help icon within or at the end of a sentence does not need to meet the 44 by 44 CSS pixels requirements. The icon at the end of the sentence is considered to be part of the sentence.

## Resources

- [Apple touch target size recommendations](https://developer.apple.com/ios/human-interface-guidelines/visual-design/layout/)
- [Android touch target size recommendations](https://developers.google.com/speed/docs/insights/SizeTapTargetsAppropriately)
- [Microsoft's Windows Phone UI Design and Interaction Guide (PDF)](http://download.microsoft.com/download/2/4/A/24A81A29-77CF-4AA5-967E-64E42554F21B/UWP%20app%20design%20guidelines%20v1509.pdf)
- [Human Fingertips to Investigate the Mechanics of Tactile Sense (PDF)](http://touchlab.mit.edu/publications/2003_009.pdf)
- [One-Handed Thumb Use on Small Touchscreen Devices](http://hcil.cs.umd.edu/trs/2006-11/2006-11.htm)
- [Microsoft Guidelines for Building Touch Friendly Sites](http://blogs.msdn.com/b/ie/archive/2012/04/20/guidelines-for-building-touch-friendly-sites.aspx)
- [Microsoft Design Language (PDF)](https://developer.microsoft.com/en-us/windows/design/microsoft-design-language)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAGWorking Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section.
### Sufficient

Techniques that are sufficient to meet the Guideline or Success Criterion.

-  Ensuring that touch targets are at least 44 by 44 CSS pixels. 
- Providing a mechanism to change the size of the target independent of magnification.

## Advisory

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations.

- Ensuring inline links provide sufficiently large activation target.

## Failure

The following are common mistakes that are considered failures of Success Criterion 2.5.3 by the WCAG Working Group.

- Failure of success criterion 2.5.3 due to target size being less than 44 by 44 CSS pixels.
- Failure of success criterion 2.5.3 due to target size of a paragraph that is also a link being less than 44 x 44 CSS pixels.