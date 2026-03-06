---
source: wai-wcag-understanding
path: content/bypass-blocks.html
type: general
---

Understanding Success Criterion 2.4.1: Bypass Blocks

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.4.1:Bypass Blocks (Level A) 

A [mechanism](#dfn-mechanism) is available to bypass blocks of content that are repeated on multiple [Web pages](#dfn-web-page). 
## Intent

The intent of this Success Criterion is to allow people who navigate sequentially through content more direct access to the primary content of the Web page. Web pages and applications often have content that appears on other pages or screens. Examples of repeated blocks of content include but are not limited to navigation links, heading graphics, and advertising frames. Small repeated sections such as individual words, phrases or single links are not considered blocks for the purposes of this provision. 

This is in contrast to a sighted user's ability to ignore the repeated material either by focusing on the center of the screen (where main content usually appears) or a mouse user's ability to select a link with a single mouse click rather than encountering every link or form control that comes before the item they want. 

It is not the intent of this Success Criterion to require authors to provide methods that are redundant to functionality provided by the user agent. Most web browsers provide keyboard shortcuts to move the user focus to the top of the page, so if a set of navigation links is provided at the bottom of a web page providing a "skip" link may be unnecessary. Note

Although this Success Criterion deals with blocks of content that are repeated on multiple pages, we also strongly promote structural markup on individual pages as per Success Criteria 1.3.1. 

Although the success criterion does not specifically use the term “within a set of web pages”, the concept of the pages belonging to a set is implied. An author would not be expected to avoid any possible duplication of content in any two pages that are not in some way related to each other; that are not "Web pages that share a common purpose and that are created by the same author, group or organization” (the definition of set of web pages). Note

Even for web pages that are not in a set, if a web page has blocks of text that are repeated within the page it may be helpful (but not required) to provide a means to skip over them. 
## Benefits

When this Success Criterion is not satisfied, it may be difficult for people with some disabilities to reach the main content of a Web page quickly and easily: 

- Screen reader users who visit several pages on the same site can avoid having to hear all heading graphics and dozens of navigation links on every page before the main content is spoken. 
- People who use only the keyboard or a keyboard interface can reach content with fewer keystrokes. Otherwise, they might have to make dozens of keystrokes before reaching a link in the main content area. This can take a long time and may cause severe physical pain for some users. 
- People who use screen magnifiers do not have to search through the same headings or other blocks of information to find where the content begins each time they enter a new page. 
- People with cognitive limitations as well as people who use screen readers may benefit when links are grouped into lists 

## Examples

- A news organization's home page contains a main story in the middle of the page, surrounded by many blocks and sidebars for advertising, searching, and other services. There is a link at the top of the page that jumps to the main story. Without using this link, a keyboard user needs to tab through approximately 40 links to reach the main story; the screen reader user has to listen to 200 words; and the screen magnifier user must search around for the location of the main body. 
- An e-commerce website includes a long list of filters prior to the search results listing. A link above the list enables users to skip the filters and get to the product results quickly. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [WebAIM: Semantic Structure](http://webaim.org/techniques/semanticstructure/)
- [Heading Tags](http://accessibility.psu.edu/headingshtml/)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. 

Creating links to skip blocks of repeated material using one of the following techniques:

  - [G1: Adding a link at the top of each page that goes directly to the main content area](/techniques/general/G1)
  - [G123: Adding a link at the beginning of a block of repeated content to go to the end of the block](/techniques/general/G123)
  - [G124: Adding links at the top of the page to each area of the content](/techniques/general/G124)
  - [SL25: Using Controls and Programmatic Focus to Bypass Blocks of Content in Silverlight](/techniques/silverlight/SL25)

2. 

Grouping blocks of repeated material in a way that can be skipped, using one of the following techniques: 

  - [ARIA11: Using ARIA landmarks to identify regions of a page](/techniques/aria/ARIA11)
  - [H69: Providing heading elements at the beginning of each section of content](/techniques/html/H69)
  - [PDF9: Providing headings by marking content with heading tags in PDF documents](/techniques/pdf/PDF9)
  - [H70: Using frame elements to group blocks of repeated material](/techniques/html/H70)**AND**[H64: Using the title attribute of the frame and iframe elements](/techniques/html/H64)
  - [SCR28: Using an expandable and collapsible menu to bypass block of content](/techniques/client-side-script/SCR28)
  - [SL29: Using Silverlight "List" Controls to Define Blocks that can be Bypassed](/techniques/silverlight/SL29)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [C6: Positioning content based on structural markup](/techniques/css/C6)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)