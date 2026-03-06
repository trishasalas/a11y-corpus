---
source: wai-wcag-understanding
path: content/consistent-navigation.html
type: general
---

Understanding Success Criterion 3.2.3: Consistent Navigation

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.2.3:Consistent Navigation (Level AA) 

Navigational mechanisms that are repeated on multiple [Web pages](#dfn-web-page) within a [set of Web pages](#dfn-set-of-web-pages) occur in the [same relative order](#dfn-same-relative-order) each time they are repeated, unless a change is initiated by the user. 
## Intent

The intent of this Success Criterion is to encourage the use of consistent presentation and layout for users who interact with repeated content within a set of Web pages and need to locate specific information or functionality more than once. Individuals with low vision who use screen magnification to display a small portion of the screen at a time often use visual cues and page boundaries to quickly locate repeated content. Presenting repeated content in the same order is also important for visual users who use spatial memory or visual cues within the design to locate repeated content. 

It is important to note that the use of the phrase "same order" in this section is not meant to imply that subnavigation menus cannot be used or that blocks of secondary navigation or page structure cannot be used. Instead, this Success Criterion is intended to assist users who interact with repeated content across Web pages to be able to predict the location of the content they are looking for and find it more quickly when they encounter it again. 

Users may initiate a change in the order by using adaptive user agents or by setting preferences so that the information is presented in a way that is most useful to them. 
## Benefits

- Ensuring that repeated components occur in the same order on each page of a site helps users become comfortable that they will able to predict where they can find things on each page. This helps users with **cognitive limitations**, users with **low vision**, users with **intellectual disabilities**, and also those who are **blind**. 

## Examples

- 

**A consistently located control**

A search field is the last item on every Web page in a site. Users can quickly locate the search function. 
- 

**An expanding navigation menu**

A navigation menu includes a list of seven items with links to the main sections of a site. When a user selects one of these items, a list of subnavigation items is inserted into the top-level navigation menu. 
- 

**Consistently positioned skip navigation controls**

A "skip navigation" (or "skip to main content") link is included as the first link on every page in a Web site. The link allows users to quickly bypass heading information and navigational content and begin interacting with the main content of a page. 
- 

**Skip to navigation link**

Navigational content is consistently located at the end of each page in a set of Web pages. A "skip to navigation" link is consistently located at the beginning of each page so that keyboard users can easily locate it when needed. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- Detweiler, M.C. and Omanson, R.C. (1996), Ameritech Web Page User Interface Standards and Design Guidelines. 
- [Understanding disability issues when designing Web sites](http://www-03.ibm.com/able/access_ibm/disability.html). 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G61: Presenting repeated components in the same relative order each time they appear](/techniques/general/G61)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [PDF14: Providing running headers and footers in PDF documents](/techniques/pdf/PDF14)
- [PDF17: Specifying consistent page numbering for PDF documents](/techniques/pdf/PDF17)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F66: Failure of Success Criterion 3.2.3 due to presenting navigation links in a different relative order on different pages](/techniques/failures/F66)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)