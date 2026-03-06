---
source: wai-wcag-understanding
path: content/page-break-navigation.html
type: general
---

Understanding Success Criterion 2.4.13: Page Break Navigation

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.4.13:Page Break Navigation (Level A) 

For web content with [page break locators](#dfn-page-break-locators), a [mechanism](#dfn-mechanism) is available to navigate to each locator. 
## Status

This understanding document is part of the [**draft** WCAG 2.2 content](https://w3c.github.io/wcag/guidelines/22/). It may change or be removed before the final WCAG 2.2 is published. 
## Intent

The purpose of this Success Criterion is to let all users locate the same content using [page break locators](#dfn-page-break-locators), regardless of whether they use print or digital versions of a publication. This is important to users with disabilities who may transform the information to more easily consume it. 

Page numbering has long been a fundamental way to identify and communicate the location of specific parts of published content. Page numbers are used in references, footnotes, endnotes, bibliographies, and tables of content. Particularly, they are critical in academic and learning environments. When participants use the same edition of a printed book, page numbers provide a means to ensure everyone is "on the same page." 

Digital publishing, while providing greater access to information, threatens the ability for everyone to locate information by page number. This is because screen size and user preferences can alter content. In one implementation, a screen of content may be considered a page, and the pagination may be updated to match the number of screens of content on a specific device. In another, the page numbering may cease to be used at all in a digital version. In either case, a user whose page numbering no longer matches the printed version cannot easily locate information by page number references. 

Digital publishing provides crucial access to content for people who are blind, have low vision, dyslexia or other cognitive disabilities. Such users are likely to adapt content by using a different layout or assistive technology. Providing a mechanism by which users of digital versions can navigate via page numbers, ensures all users can easily reach the same document location. 

The scope of this criterion is web content that is part of a [Web page](#dfn-web-page). EPUB can fulfill this definition if it is available to read at a URI. The more common case that is in scope is an EPUB book converted to be read by a web browser. Note

In publishing, there can be many different editions of a work, such as a second edition or a paperback edition. There is a requirement (separate from accessibility) for metadata in digital publications like EPUB to identify the edition of the title which a digital version represents. The page break locaters would be aligned with the specified edition. Note

Statically paginated formats (such as PDF) where the user agents include a mechanism to navigate by page typically meet this Success Criterion by default. The user agents for the EPUB format also typically provide the navigation mechanism if a page list is included. Web browsers do not have a standard page navigation mechanism, so for HTML content with page break locators it is the author responsibility to add that mechanism. Note

For a Page Break Locator to be a "programmatically determinable destination marker", it needs to have a role that identifies it as a page break, and a method of determining which page in a sequence it represents. This would not apply to an element which visually shows a page number, unless it also has a recognized role. [H99: Provide a page-selection mechanism](/techniques/html/H99) provides an example of a page break locator. 
## Benefits

- People who use a screenreader or adapt the display of the content will still be able to find their place and find references to content that are based on page numbers of the print or default version of the publication. 

## Examples

- An electronic publication (EPUB) document includes navigation to page number references that match the print version of the publication. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Example page list for an EPUB 3 document](https://kb.daisy.org/publishing/docs/navigation/pagelist.html#ex-01)
- [EPUB page breaks](https://w3c.github.io/dpub-aria/#doc-pagebreak)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [H99: Provide a page-selection mechanism](/techniques/html/H99)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)