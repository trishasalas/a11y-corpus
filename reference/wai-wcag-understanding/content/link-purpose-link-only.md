---
source: wai-wcag-understanding
path: content/link-purpose-link-only.html
type: general
---

Understanding Success Criterion 2.4.9: Link Purpose (Link Only)

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.4.9:Link Purpose (Link Only) (Level AAA) 

A [mechanism](#dfn-mechanism) is available to allow the purpose of each link to be identified from link text alone, except where the purpose of the link would be [ambiguous to users in general](#dfn-ambiguous-to-users-in-general). 
## Intent

The intent of this Success Criterion is to help users understand the purpose of each link in the content, so they can decide whether they want to follow it. Best practice is that links with the same destination would have the same descriptions, but links with different purposes and destinations would have different descriptions (see also [Success Criterion 3.2.4](consistent-identification) which calls for consistency in identifying components that have the same functionality). Because the purpose of a link can be identified from its link text, links can be understood when they are out of context, such as when the user agent provides a list of all the links on a page. 

The text in the link is intended to describe the purpose of the link. In cases where the link takes one to a document or a web application, the name of the document or web application would be sufficient to describe the purpose of the link (which is to take you to the document or web application). Note that it is not required to use the name of the document or web application; other things may also describe the purpose of the link. 

[Success Criterion 2.4.2](page-titled) deals with the titles of pages. Here also, the name of a document or web application being presented on the page would be sufficient to describe the purpose of the page. Having the link and the title agree, or be very similar, is good practice and provides continuity between the link 'clicked on' and the web page that the user lands on. 

The Success Criterion includes an exception for links for which the purpose of the link cannot be determined from the information on the Web page. In this situation, the person with the disability is not at a disadvantage; there is no additional context available to understand the link purpose. However, whatever amount of context is available on the Web page that can be used to interpret the purpose of the link must be made available in the link text to satisfy the Success Criterion. 

The word "mechanism" is used to allow authors to either make all links fully understandable out of context by default or to provide a way to make them this way. This is done because for some pages, making the links all unambiguous by themselves makes the pages easier for some users and harder for others. Providing the ability to make the links unambiguous (by them selves) or not provides both users with disabilities with the ability to use the page in the format that best meets their needs. 

For example: A page listing 100 book titles along with links to download the books in HTML, PDF, DOC, TXT, MP3, or AAC might ordinarily be viewed as the title of the book as a link with the words "in HTML" after it. then the sentence "Also available in: " followed by a series of short links with text of "HTML", "PDF", "DOC", "TXT", "MP3", and "AAC". At Level 3, some users could opt to view the page this way - because they would find the page harder to understand or slower to use if the full title of the book were included in each of the links. Others could opt to view the page with the full title as part of each of the links so that each link was understandable in itself. Both the former and the latter groups could include people with visual or cognitive disabilities that used different techniques to browse or that had different types or severities of disability. 
## Benefits

- This Success Criterion helps people with motion impairment by letting them skip Web pages that they are not interested in, avoiding the keystrokes needed to visit the referenced content and then return to the current content. 
- People with cognitive limitations will not become disoriented by extra navigation to and from content they are not interested in. 
- People with visual disabilities will benefit from not losing their place in the content when they return to the original page. The screen reader's list of links is more useful for finding information because the target of the links are described. 

## Examples

- 

**Both an icon and text are included in the same link**

An icon of a voting machine and the text "Government of Ireland's Commission of Electronic Voting" are combined to make a single link. 
- 

**A list of book titles**

A list of books is available in three formats: HTML, PDF, and mp3 (a recording of a person reading the book). The title of the book is followed by links to the different formats. The rendered text for each link is just the format type, but the text associated with each link includes the title as well as the format; for instance, "Gulliver's Travels, MP3." 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Using Link Titles to Help Users Predict Where They Are Going](https://www.nngroup.com/articles/using-link-titles-to-help-users-predict-where-they-are-going/)
- [WebAIM Techniques for Hypertext Links](http://webaim.org/techniques/hypertext/)
- [Hidden barriers - out of sight](http://www.rnib.org.uk/blogs/expert-series?Name=Hidden%20barriers)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [ARIA8: Using aria-label for link purpose](/techniques/aria/ARIA8)
2. [G91: Providing link text that describes the purpose of a link](/techniques/general/G91)
3. [H30: Providing link text that describes the purpose of a link for anchor elements](/techniques/html/H30)
4. [H24: Providing text alternatives for the area elements of image maps ](/techniques/html/H24)
5. 

Allowing the user to choose short or long link text using one of the techniques below:

  - [G189: Providing a control near the beginning of the Web page that changes the link text](/techniques/general/G189)
  - [SCR30: Using scripts to change the link text](/techniques/client-side-script/SCR30)
  - [FLASH7: ](/techniques//FLASH7)

6. 

Providing a supplemental description of the purpose of a link using one of the following techniques: 

  - [C7: Using CSS to hide a portion of the link text](/techniques/css/C7)

7. 

Semantically indicating links using one of the following techniques:

  - [PDF11: Providing links and link text using the Link annotation and the /Link structure element in PDF documents](/techniques/pdf/PDF11)
  - [PDF13: Providing replacement text using the /Alt entry for links in PDF documents](/techniques/pdf/PDF13)
  - [SL18: Providing Text Equivalent for Nontext Silverlight Controls With AutomationProperties.Name](/techniques/silverlight/SL18)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [H2: Combining adjacent image and text links for the same resource](/techniques/html/H2)
- [FLASH5: ](/techniques//FLASH5)
- [H33: Supplementing link text with the title attribute](/techniques/html/H33)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F84: Failure of Success Criterion 2.4.9 due to using a non-specific link such as "click here" or "more" without a mechanism to change the link text to specific text.](/techniques/failures/F84)
- [F89: Failure of Success Criteria 2.4.4, 2.4.9 and 4.1.2 due to not providing an accessible name for an image which is the only content in a link](/techniques/failures/F89)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)