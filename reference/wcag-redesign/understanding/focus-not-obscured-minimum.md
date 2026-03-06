---
source: wcag-redesign
path: understanding/focus-not-obscured-minimum.html
type: general
---

Understanding Success Criterion 2.4.12: Focus Not Obscured (Minimum) | WAI | W3C[Skip to content](#main)[WCAG 2.2 Understanding Docs](/understanding/)Informative explanations, not required to meet WCAG[About WCAG Understanding Docs](/understanding/about)[](http://w3.org/)[](http://w3.org/WAI/)

- [Intent](#intent)
- [Benefits](#benefits)
- [Examples](#examples)
- [Techniques](#techniques)
- [Key Terms](#key-terms)

# Understanding SC 2.4.12:Focus Not Obscured (Minimum) (Level AA)

When a [user interface component](#dfn-user-interface-component) receives keyboard focus, the component is not entirely hidden due to author-created content.
## Status

This understanding document is part of the [**draft** WCAG 2.2 content](https://w3c.github.io/wcag/guidelines/22/). It may change or be removed before the final WCAG 2.2 is published.
## Intent

For sighted people who use a keyboard or keyboard-like device (e.g., a switch, voice input), knowing the current point of focus is very important. However, when progressing through a page, other content may potentially hide the focused element. This Success Criterion ensures that the item receiving focus is not entirely hidden by other content created by the author.

This AA Success Criterion requires that at least some part of the component (and as result, normally part of its focus indicator as well) not be obscured by other author-created content. The AAA version requires that the entire focus indicator of the component not be obscured by other author-created content.

Ideally any overlap of the component receiving focus by other content will be avoided. However, in recognition of the complex responsive designs common today, the minimum version of this requirement requires only that where other content overlaps an item receiving focus, it not do so entirely. Typical types of content that can overlap focused items are sticky footers, sticky headers, or non-modal dialogs. As a user tabs through the page, these layers of content can obscure the focused item and its focus indicator.

A notification implemented as sticky content, such as a cookie banner, will fail this Success Criterion if it obscures an element with focus. Ways of passing include making the banner modal so the user has to dismiss the banner before navigating through the page, or using [scroll padding](https://www.w3.org/TR/css-scroll-snap/#propdef-scroll-padding) so the banner does not overlap other content. Notifications that do not require user action could also meet this criterion by closing (dismissed) on loss of focus.

Another form of obscuring can occur due to light boxes or other semi-opaque effects overlapping the item with focus. While less than 100 percent opacity is not causing the component to be "entirely hidden," such semi-opaque overlaps may cause a failure of [2.4.11 Focus Appearance](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html). When a focus indicator can be covered by a semi-opaque component, the ability of the focus indicator to pass 2.4.11 should be evaluated (and pass) while the focus indicator is under the semi-opaque component. The intention in both situations is that the component receiving focus should never be obscured to the point a user cannot tell which item has focus.Note

If the interface is configurable so that the user can move toolbars and non-modal dialogs around, then only the initial positions of user-movable content would be considered for testing and conformance of this Success Criterion.
## Benefits

- This Success Criterion allows many who rely on a keyboard to operate the page by letting them visually determine the component on which keyboard operations will interact at any point in time. This includes people with low vision and/or mobility impairments, who may rely on keyboard emulators including speech input, sip-and-puff software, onscreen keyboards, scanning software, and a variety of assistive technologies and alternate keyboards.
- People with attention limitations, short term memory limitations, or limitations in executive processes benefit by being able to discover where the focus is located.

## Examples

- A page has a sticky footer (attached to the bottom of the viewport). When tabbing down the page the focused item is not hidden by the footer.

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section.
### Sufficient Techniques

1.  CSS: Using scroll-padding to ensure a sticky header does not obscure the focused item (Potential future technique). 

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group.

1. 

## Key Terms

**user interface component**
: a part of the content that is perceived by users as a single control for a distinct function Note

Multiple user interface components may be implemented as a single programmatic element. "Components" here is not tied to programming techniques, but rather to what the user perceives as separate controls. Note

User interface components include form elements and links as well as components generated by scripts. Note

What is meant by "component" or "user interface component" here is also sometimes called "user interface element". 

An applet has a "control" that can be used to move through content by line or page or random access. Since each of these would need to have a name and be settable independently, they would each be a "user interface component." [ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)