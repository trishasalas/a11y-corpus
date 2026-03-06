---
source: wcag-eo
path: understanding/21/target-size-enhanced.html
type: general
---

WCAG 2.0 Understanding Page
# Understanding SC 2.5.4 Target Size (Enhanced)

## Intent

The intent of this success criterion is to help users who may have trouble activating a small target because of hand tremors, limited dexterity or other reasons. If the target is too small, it may be difficult to aim at the target. Mice and similar pointing devices can be hard to use for these users, and a larger target will help them greatly in having positive outcomes on the web page.

Touch is particularly problematic as it is an input mechanism with coarse precision. Users lack the same level of fine control as on inputs such as a mouse or stylus. A finger is larger than a mouse pointer, and generally obstructs the user's view of the precise location on the screen that is being touched/activated.

The issue can be further complicated on for responsive/mobile which need to accommodate different types of fine and coarse inputs (e.g. a site that can be accessed both on a traditional desktop/laptop with a mouse, as well as on a tablet or mobile phone with a touch screen).

While this criterion defines a minimum target size, it is recommended that larger sizes are used to reduce the possibility of unintentional actions. This is particularly relevant if any of the following are true:

- the control is used frequently;
- the result of the interaction cannot be easily undone;
- the control is positioned where it will be difficult to reach, or is near the edge of the screen;
- the control is part of a sequential task.

### Benefits

- Users who use a mobile device where touch screen is the primary mode of interaction
- Users with mobility impairments, such as hand tremors
- Users who find fine motor movements difficult
- Users who access a device using one hand
- Users with large fingers, or who are operating the device with only a part of their finger or knuckle
- Users who have low vision may better see the target

## Examples

- 
**Example 1: Buttons** Three buttons are on-screen and the touch target area of each button is 44 by 44 CSS pixels.

## Resources

- [Apple touch target size recommendations](https://developer.apple.com/ios/human-interface-guidelines/visual-design/layout/)
- [Android touch target size recommendations](https://developers.google.com/speed/docs/insights/SizeTapTargetsAppropriately)
- [Microsoft’s Windows Phone UI Design and Interaction Guide (PDF)](http://go.microsoft.com/?linkid=9713252)
- [Human Fingertips to Investigate the Mechanics of Tactile Sense (PDF)](http://touchlab.mit.edu/publications/2003_009.pdf)
- [One-Handed Thumb Use on Small Touchscreen Devices](http://hcil.cs.umd.edu/trs/2006-11/2006-11.htm)
- [Microsoft Guidelines for Building Touch Friendly Sites](http://blogs.msdn.com/b/ie/archive/2012/04/20/guidelines-for-building-touch-friendly-sites.aspx)
- [Microsoft Design Language (PDF)](https://developer.microsoft.com/en-us/windows/design/microsoft-design-language)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAGWorking Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section.
### Sufficient

Techniques that are sufficient to meet the Guideline or Success Criterion.

-  Ensuring that touch targets are at least 44 by 44 CSS pixels. 
- Ensuring inline links provide sufficiently large activation target.

## Advisory

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations.

- none documented

## Failure

The following are common mistakes that are considered failures of Success Criterion 2.5.3 by the WCAG Working Group.

- Failure of success criterion 2.5.3 and 2.5.4 due to touch target being less than 44 by 44 CSS pixels.