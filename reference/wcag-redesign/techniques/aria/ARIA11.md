---
source: wcag-redesign
path: techniques/aria/ARIA11.html
type: general
---

ARIA11: Using ARIA landmarks to identify regions of a page | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique ARIA11:Using ARIA landmarks to identify regions of a page

This technique is **Sufficient** to meet [1.3.1: Info and Relationships](/understanding/info-and-relationships) and **Sufficient** to meet [1.3.6: Identify Purpose](/understanding/identify-purpose) and **Sufficient** to meet [2.4.1: Bypass Blocks](/understanding/bypass-blocks) .
## Applicability

Technologies that support [Accessible Rich Internet Applications (WAI-ARIA)](https://www.w3.org/TR/wai-aria/). 

This technique relates to:

- [1.3.1: Info and Relationships](/understanding/info-and-relationships) (Sufficient)
- [1.3.6: Identify Purpose](/understanding/identify-purpose) (Sufficient)
- [2.4.1: Bypass Blocks](/understanding/bypass-blocks) (Sufficient when used with Grouping blocks of repeated material in a way that can be skipped, using one of the following techniques: )

## Description

The purpose of this technique is to provide programmatic access to sections of a web page. Landmark roles (or "landmarks") programmatically identify sections of a page. Landmarks help assistive technology (AT) users orient themselves to a page and help them navigate easily to various sections of a page. 

They also provide an easy way for users of assistive technology to skip over blocks of content that are repeated on multiple pages and notify them of programmatic structure of a page. For instance, if there is a common navigation menu found on every page, landmark roles (or "landmarks") can be used to skip over it and navigate from section to section. This will save assistive technology users and keyboard users the trouble and time of tabbing through a large amount of content to find what they are really after, much like a traditional "skip links" mechanism. (Refer to User Agent Notes above for specifics of AT support). A blind user who may be familiar with a news site's menu, and is only interested in getting to the top story could easily navigate to the "main" landmark, and bypass dozens of menu links. In another circumstance, a user who is blind may want to quickly find a navigation menu, and can do so by jumping to the navigation landmark. 

Landmarks also can help sighted keyboard-only users navigate to sections of a page using a [browser plugin](https://www.paciellogroup.com/blog/2013/07/enabling-landmark-based-keyboard-navigation-in-firefox/). 

Landmarks are inserted into the page using the role attribute on an element that marks the section. The value of the attribute is the name of the landmark. These role values are listed below: 

- banner: A region that contains the prime heading or internal title of a page. 
- complementary: Any section of the document that supports the main content, yet is separate and meaningful on its own. 
- contentinfo: A region that contains information about the parent document such as copyrights and links to privacy statements. 
- form: A region of the document that represents a collection of form-associated elements, some of which can represent editable values that can be submitted to a server for processing. 
- main: Main content in a document. In almost all cases a page will have only one role="main". 
- navigation: A collection of links suitable for use when navigating the document or related documents. 
- search: The search tool of a Web document. 

There are cases when a particular landmark role could be used more than once on a page, such as on primary and secondary navigation menus. In these cases, identical roles should be disambiguated from each other using a valid technique for labelling regions (see examples below). 

Landmarks should supplement native semantic markup such as HTML headings, lists and other structural markup. Landmarks are interpretable by WAI-ARIA-aware assistive technologies and are not exposed by browsers directly to users. 

It is a best practice to include ALL content on the page in landmarks, so that screen reader users who rely on them to navigate from section to section do not lose track of content. 
## Examples

### Example 1: Simple landmarks

The following example shows how landmarks might be added to an HTML4 or XHTML 1.0 document:

```
<div id="header" role="banner">A banner image and introductory title</div>
<div id="sitelookup" role="search">....</div>
<div id="nav" role="navigation">...a list of links here ... </div>
<div id="content" role="main"> ... Ottawa is the capital of Canada ...</div>
<div id="rightsideadvert" role="complementary">....an advertisement here...</div>
<div id="footer" role="contentinfo">(c)The Freedom Company, 123 Freedom Way, Helpville, USA</div>
```

### Example 2: Multiple landmarks of the same type and aria-labelledby

The following example shows a best practice of how landmarks might be added to an HTML4 or XHTML 1.0 document in situations where there are more than two of the same type of landmark on the same page. For instance, if a navigation role is used multiple times on a Web page, each instance may have a unique label specified using `aria-labelledby`: 

```
<div id="leftnav" role="navigation" aria-labelledby="leftnavheading">
<h2 id="leftnavheading">Institutional Links</h2>
<ul><li>...a list of links here ...</li> </ul></div>
<div id="rightnav" role="navigation" aria-labelledby="rightnavheading">
<h2 id="rightnavheading">Related topics</h2>
<ul><li>...a list of links here ...</li></ul></div>
```

### Example 3: Multiple landmarks of the same type and aria-label

The following example shows a best practice of how landmarks might be added to an HTML4 or XHTML 1.0 document in situations where there are more than two of the same type of landmark on the same page, and there is no existing text on the page that can be referenced as the label.

```
<div id="leftnav" role="navigation" aria-label="Primary">
<ul><li>...a list of links here ...</li></ul> </div>
<div id="rightnav" role="navigation" aria-label="Secondary">
<ul><li>...a list of links here ...</li> </ul></div>
```

### Example 4: Search form

The following example shows a search form with a "search" landmark. The search role typically goes on the form element or a div surrounding the form.

```
<form role="search">
<label for="s6">search</label><input id="s6" type="text" size="20">
...
</form> 
```

### Other sources

*No endorsement implied.*

- [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)
- [Accessible Rich Internet Applications (WAI-ARIA) 1.0, Using WAI-ARIA Roles](https://www.w3.org/TR/wai-aria/#usage_intro)
- [Accessible Rich Internet Applications (WAI-ARIA) 1.0, Supported States and Properties](https://www.w3.org/TR/wai-aria/#states_and_properties)
- [Enabling landmark-based keyboard navigation in Firefox](https://www.paciellogroup.com/blog/2013/07/enabling-landmark-based-keyboard-navigation-in-firefox/)
- [Landmarks browser extension](http://matatk.agrip.org.uk/landmarks/)

## Related Techniques

- [G1](../general/G1)
- [G124](../general/G124)
- [H69](../html/H69)
- [SCR28](../client-side-script/SCR28)

## Tests

### Procedure

1. Examine each element with a [landmark role](https://www.w3.org/TR/wai-aria/#landmark_roles). 
2. Examine whether the landmark role attribute is applied to the section of the page that corresponds with that role. (i.e., the "navigation" role is applied to a navigation section, the "main" role is applied to where the main content begins.) 

### Expected Results

- #1 and #2 are true.
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)