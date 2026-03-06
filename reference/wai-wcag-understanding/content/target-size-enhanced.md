---
source: wai-wcag-understanding
path: content/target-size-enhanced.html
type: general
---

Understanding Success Criterion 2.5.5: Target Size (Enhanced)

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.5.5:Target Size (Enhanced) (Level AAA) 

The size of the [target](#dfn-target) for [pointer inputs](#dfn-pointer-input) is at least 44 by 44 [CSS pixels](#dfn-css-pixel) except when: 

**Equivalent**
: The target is available through an equivalent link or control on the same page that is at least 44 by 44 CSS pixels; 

**Inline**
: The target is in a sentence or block of text;

**User Agent Control**
: The size of the target is determined by the user agent and is not modified by the author; 

**Essential**
: A particular presentation of the target is [essential](#dfn-essential) to the information being conveyed. 
## Intent

The intent of this success criterion is to help users who may have trouble activating a small target because of hand tremors, limited dexterity or other reasons. If the target is too small, it may be difficult to aim at the target. Mice and similar pointing devices can be hard to use for these users, and a larger target will help them greatly in having positive outcomes on the web page. 

Touch is particularly problematic as it is an input mechanism with coarse precision. Users lack the same level of fine control as on inputs such as a mouse or stylus. A finger is larger than a mouse pointer, and generally obstructs the user's view of the precise location on the screen that is being touched/activated. 

The issue can be further complicated for responsive/mobile sites which need to accommodate different types of fine and coarse inputs (e.g. a site that can be accessed both on a traditional desktop/laptop with a mouse, as well as on a tablet or mobile phone with a touch screen). 

While this criterion defines a minimum target size, it is recommended that larger sizes are used to reduce the possibility of unintentional actions. This is particularly relevant if any of the following are true: 

- the control is used frequently;
- the result of the interaction cannot be easily undone;
- the control is positioned where it will be difficult to reach, or is near the edge of the screen; 
- the control is part of a sequential task.

## Benefits

- Users who use a mobile device where touch screen is the primary mode of interaction
- Users with mobility impairments, such as hand tremors
- Users who find fine motor movements difficult
- Users who access a device using one hand
- Users with large fingers, or who are operating the device with only a part of their finger or knuckle 
- Users who have low vision may better see the target

## Examples

- 
**Example 1: Buttons** Three buttons are on-screen and the touch target area of each button is 44 by 44 CSS pixels. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Apple touch target size recommendations](https://developer.apple.com/ios/human-interface-guidelines/visual-design/layout/)
- [Windows UWP Guidelines for touch targets](https://docs.microsoft.com/en-us/windows/uwp/design/input/guidelines-for-targeting)
- [Google Material Design Touch targets](https://material.io/design/layout/spacing-methods.html#touch-targets)
- [web.dev Accessible tap targets](https://web.dev/accessible-tap-targets/)
- [Human Fingertips to Investigate the Mechanics of Tactile Sense (PDF)](http://touchlab.mit.edu/publications/2003_009.pdf)
- [One-Handed Thumb Use on Small Touchscreen Devices](http://www.cs.umd.edu/hcil/trs/2006-11/2006-11.htm)
- [Microsoft Guidelines for Building Touch Friendly Sites](https://docs.microsoft.com/en-us/archive/blogs/ie/guidelines-for-building-touch-friendly-sites)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 

Each numbered item in this section represents a technique or combination of techniques that the WCAGWorking Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

Select the situation below that matches your content. Each situation includes techniques or combinations of techniques that are known and documented to be sufficient for that situation. 

- Ensuring that touch targets are at least 44 by 44 CSS pixels.
- Ensuring inline links provide sufficiently large activation target.

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- none documented

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- Failure of success criterion 2.5.5 due to touch target being less than 44 by 44 CSS pixels. 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)