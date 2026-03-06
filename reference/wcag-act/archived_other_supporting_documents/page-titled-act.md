---
source: wcag-act
path: archived_other_supporting_documents/page-titled-act.html
type: general
---

Understanding Success Criterion 2.4.2: Page Titled
# Understanding Success Criterion 2.4.2: Page Titled

> 

Success Criterion [2.4.2 Page Titled](https://www.w3.org/TR/WCAG21/#page-titled) (Level A): [Web pages](#dfn-web-page) have titles that describe topic or purpose. 
## Intent

The intent of this Success Criterion is to help users find content and orient themselves within it by ensuring that each Web page has a descriptive title. Titles identify the current location without requiring users to read or interpret page content. When titles appear in site maps or lists of search results, users can more quickly identify the content they need. User agents make the title of the page easily available to the user for identifying the page. For instance, a user agent may display the page title in the window title bar or as the name of the tab containing the page. 

In cases where the page is a document or a web application, the name of the document or web application would be sufficient to describe the purpose of the page. Note that it is not required to use the name of the document or web application; other things may also describe the purpose or the topic of the page. 

[Success Criteria 2.4.4](link-purpose-in-context) and [2.4.9](link-purpose-link-only) deal with the purpose of links, many of which are links to web pages. Here also, the name of a document or web application being linked to would be sufficient to describe the purpose of the link. Having the link and the title agree, or be very similar, is good practice and provides continuity between the link 'clicked on' and the web page that the user lands on. 
## Benefits

-  This criterion benefits all users in allowing users to quickly and easily identify whether the information contained in the Web page is relevant to their needs. 
-  People with visual disabilities will benefit from being able to differentiate content when multiple Web pages are open. 
-  People with cognitive disabilities, limited short-term memory and reading disabilities also benefit from the ability to identify content by its title. 
-  This criterion also benefits people with severe mobility impairments whose mode of operation relies on audio when navigating between Web pages. 

## Examples

- 

**An HTML Web page**

The descriptive title of an HTML Web page is marked up with the <title> element so that it will be displayed in the title bar of the user agent. 
- 

**A document collection.**

The title of [Understanding WCAG 2.1 ](https://www.w3.org/WAI/WCAG21/Understanding/) is "Understanding WCAG 2.1." 

  - The introduction page has the title "Introduction to Understanding WCAG 2.0."
  - Major sections of the document are pages titled "Understanding Guideline X" and "Understanding Success Criterion X." 
  - Appendix A has the title "Glossary."
  - Appendix B has the title "Acknowledgements."
  - Appendix C has the title "References."

- 

**A Web application.**

 A banking application lets a user inspect his bank accounts, view past statements, and perform transactions. The Web application dynamically generates titles for each Web page, e.g., "Bank XYZ, accounts for John Smith" "Bank XYZ, December 2005 statement for Account 1234-5678". 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Writing Better Web Page Titles](http://www.socialpatterns.com/search-engine-optimization/writing-better-web-page-titles/) How to write titles for Web pages that will enhance search engine effectiveness. 
- [Guidelines for Accessible and Usable Web Sites: Observing Users Who Work With Screen Readers ](http://redish.net/images/stories/PDF/interactions.html). Theofanos, M.F., and Redish, J. (2003). Interactions, Volume X, Issue 6, November-December 2003, pages 38-51, [http://dl.acm.org/citation.cfm?doid=947226.947227](http://dl.acm.org/citation.cfm?doid=947226.947227)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. 

[G88: Providing descriptive titles for Web pages](https://www.w3.org/WAI/WCAG21/Techniques/general/G88)**AND** associating a title with a Web page using one of the following techniques: 

  - [H25: Providing a title using the title element](https://www.w3.org/WAI/WCAG21/Techniques/html/H25)
  - [PDF18: Specifying the document title using the Title entry in the document information dictionary of a PDF document](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF18)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [G127: Identifying a Web page's relationship to a larger collection of Web pages](https://www.w3.org/WAI/WCAG21/Techniques/general/G127)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F25: Failure of Success Criterion 2.4.2 due to the title of a Web page not identifying the contents](https://www.w3.org/WAI/WCAG21/Techniques/failures/F25)

## ACT Rules

Each numbered item in this section represents an ACT Rule that the WCAG Working Group deems appropriate for testing certain aspects of this Success Criterion. However, it is not necessary to use these particular ACT Rules to check for conformance with WCAG. For information on using ACT Rules, see [Understanding ACT Rules for WCAG Success Criteria](understanding-act-rules.html).

1. [HTML page has title](https://www.w3.org/WAI/standards-guidelines/act/rules/html-page-has-title-2779a5/)

## Key Terms

**web page**
: a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a [user agent](#dfn-user-agent)Note

Although any "other resources" would be rendered together with the primary resource, they would not necessarily be rendered simultaneously with each other. Note

For the purposes of conformance with these guidelines, a resource must be "non-embedded" within the scope of conformance to be considered a Web page. 

A Web resource including all embedded images and media.

A Web mail program built using Asynchronous JavaScript and XML (AJAX). The program lives entirely at http://example.com/mail, but includes an inbox, a contacts area and a calendar. Links or buttons are provided that cause the inbox, contacts, or calendar to display, but do not change the URI of the page as a whole. 

A customizable portal site, where users can choose content to display from a set of different content modules. 

When you enter "http://shopping.example.com/" in your browser, you enter a movie-like interactive shopping environment where you visually move around in a store dragging products off of the shelves around you and into a visual shopping cart in front of you. Clicking on a product causes it to be demonstrated with a specification sheet floating alongside. This might be a single-page Web site or just one page within a Web site.