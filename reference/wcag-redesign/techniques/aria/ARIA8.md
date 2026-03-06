---
source: wcag-redesign
path: techniques/aria/ARIA8.html
type: general
---

ARIA8: Using aria-label for link purpose | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique ARIA8:Using aria-label for link purpose

This technique is **Sufficient** to meet [2.4.4: Link Purpose (In Context)](/understanding/link-purpose-in-context) and **Sufficient** to meet [2.4.9: Link Purpose (Link Only)](/understanding/link-purpose-link-only) .
## Applicability

Technologies that support [Accessible Rich Internet Applications (WAI-ARIA)](https://www.w3.org/TR/wai-aria/). 

This technique relates to:

- [2.4.4: Link Purpose (In Context)](/understanding/link-purpose-in-context) (Sufficient when used with Identifying the purpose of a link using link text combined with programmatically determined link context using one of the following techniques: )
- [2.4.9: Link Purpose (Link Only)](/understanding/link-purpose-link-only) (Sufficient)

## Description

The objective of this technique is to describe the purpose of a link using the `aria-label` attribute. The `aria-label` attribute provides a way to place a descriptive text label on an object, such as a link, when there are no elements visible on the page that describe the object. If descriptive elements are visible on the page, the `aria-labelledby` attribute should be used instead of `aria-label`. Providing a descriptive text label lets a user distinguish the link from links in the Web page that lead to other destinations and helps the user determine whether to follow the link. In some assistive technologies the `aria-label` value will show in the list of links instead of the actual link text.

Per the [Accessible Name and Description Computation](https://www.w3.org/TR/accname/) and the [HTML to Platform Accessibility APIs Implementation Guide](https://www.w3.org/TR/html-aapi/#accessible-name-and-description-calculation), the `aria-label` text will override the text supplied within the link. As such the text supplied will be used instead of the link text by AT. Due to this it is recommended to start the text used in `aria-label` with the text used within the link. This will allow consistent communication between users.
## Examples

### Example 1: Describing the purpose of a link in HTML using aria-label.

In some situations, designers may choose to lessen the visual appearance of links on a page by using shorter, repeated link text such as "read more". These situations provide a good use case for aria-label in that the simpler, non-descriptive "read more" text on the page can be replaced with a more descriptive label of the link. The words 'read more' are repeated in the aria-label (which replaces the original anchor text of "[Read more...]") to allow consistent communication between users.

```
 <h4>Neighborhood News</h4>
 <p>Seminole tax hike:  Seminole city managers are proposing a 75% increase in 
 property taxes for the coming fiscal year.
 <a href="taxhike.html" aria-label="Read more about Seminole tax hike">[Read more...]</a>
 </p> 

 <p>Baby Mayor:  Seminole voters elect the city's youngest mayor ever by voting in 3 year
 old Willy "Dusty" Williams in yesterday's mayoral election.
 <a href="babymayor.html" aria-label="Read more about Seminole's new baby mayor">[Read more...]</a>
 </p>
```

### Other sources

*No endorsement implied.*

- [HTML to Platform Accessibility APIs Implementation Guide: Accessible Name and Description Calculation](https://www.w3.org/TR/html-aapi/#accessible-name-and-description-calculation)
- [Accessible Name and Description Computation](https://www.w3.org/TR/accname/)

## Related Techniques

- [ARIA6](../aria/ARIA6)
- [ARIA14](../aria/ARIA14)
- [ARIA7](../aria/ARIA7)
- [G91](../general/G91)
- [H30](../html/H30)

## Tests

### Procedure

For link elements that use `aria-label`:

1. Check that the value of the `aria-label` attribute properly describes the purpose of the link element.

### Expected Results

- #1 is true.
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)