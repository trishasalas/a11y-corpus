---
source: wcag-redesign
path: techniques/pdf/PDF17.html
type: general
---

PDF17: Specifying consistent page numbering for PDF documents | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique PDF17:Specifying consistent page numbering for PDF documents

This technique is **Sufficient** to meet [1.3.1: Info and Relationships](/understanding/info-and-relationships) and **Advisory** for [2.4.8: Location](/understanding/location) and **Advisory** for [3.2.3: Consistent Navigation](/understanding/consistent-navigation) .
## Applicability

Tagged PDF documents

This technique relates to:

- [1.3.1: Info and Relationships](/understanding/info-and-relationships) (Sufficient when used with Making information and relationships conveyed through presentation programmatically determinable using the following techniques: )
- [2.4.8: Location](/understanding/location) (Advisory)
- [3.2.3: Consistent Navigation](/understanding/consistent-navigation) (Advisory)

## Description

The objective of this technique is to help users locate themselves in a document by ensuring that the page numbering displayed in the PDF viewer page controls has the same page numbering as the document. For example, Adobe Acrobat Pro and Reader display page numbers in the Page Navigation toolbar. The page number format is specified by the /PageLabels entry in the Document Catalog.

Many documents use specific page number formats within a document. Commonly, front matter is numbered with lowercase Roman numerals. The main content, starting on the page numbered 1, may actually be the fifth or sixth page in the document. Similarly, appendices may begin with page number 1 plus a prefix of the appendix letter (e.g., "A-1").

Authors should make sure that the page numbering of their converted documents is reflected in any page number displays in their user agent. Consistency in presenting the document's page numbers will help make navigating the document more predictable and understandable.

As an example, if /PageLabels has not been provided to describe the page number formatting, the page numbering scheme will not be reflected in the Page Navigation toolbar in Adobe Acrobat Pro or Reader. This toolbar displays the page number in a text box, which users can change to move to another page. In addition, users can select the arrows to move one page up or down in the document. The toolbar also displays the relative page number location. In the image below, the default display indicates the user is on page 1 of 4 pages.Page Navigation toolbar in Adobe Acrobat Pro, displaying the page number in a text box, which users can change to move to another page. In addition, users can select the arrows to move one page up or down in the document. The toolbar also displays the relative page number location, e.g., page 1 of 4 pages.

A more direct way of going to a page is to use the shortcut for the View > Page Navigation > Page menu item. On Windows, this shortcut is "Ctrl + Shift + N"; on Mac OS, it is "Cmd + Shift + N". This brings up a dialog box to go to a specific page number.
## Examples

### Example 1: Editing PDF page number formatting specifications using Adobe Acrobat 9 Pro

This example is shown with Adobe Acrobat Pro. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

The example document converted from Microsoft Word 2007 has 4 pages, numbered i, ii, iii, 1. The image below shows the Word document with lowercase Roman numeral page numbering specified In Word using: 

-  Insert ribbon > Page number > Page Number Format 

In this document, a new section has been created with page numbering beginning with Arabic numeral 1 on the fourth page of the document. The document was then converted to PDF from Word. The Page Number Format dialog in Word, specifying lowercase Roman page numbering.

In Adobe Acrobat Pro, Select View > Navigation Panels > Pages. The following image shows the page thumbnails in the Pages panel and the Page Navigation toolbar. Both the thumbnails and the toolbar use Arabic page numbers. Page thumbnails in the Pages panel and the Page Navigation toolbar, both using Arabic page numbers.

To correct the page numbers: 

1.  Select the pages to be renumbered 
2.  Access the context menu for the selected pages and select Number Pages 
3.  In the Page Numbering dialog, select the lowercase Roman numeral style and the starting page (1 by default, which is correct in this case) 
4.  Select OK 

The following image shows the Page Numbering dialog and selections. Three pages selected on the Pages panel and the Page Numbering dialog specifying the new page styles. The starting page is specified as 1 (default), which is correct.

Follow the same process to change the fourth page number to Arabic numeral 1. 

The following image shows the correct page numbers for the 4 pages. Note that page iii is selected in the Pages panel and the Page Navigation toolbar shows iii in the text area. In addition, the relative location in the document is shown at the right of the toolbar: "(3 of 4)." The Pages panel in Adobe Acrobat Pro showing pages numbered i, ii, iii, 1. The Page Navigation toolbar shows iii for the third page. The relative page location is also displayed as '(3 of 4).'

This example is shown in operation in the [working example of specifying page numbers in a document converted from Word (Word file)](../../working-examples/pdf-page-numbers/page-numbers.docx) and [working example of specifying page numbers in a document converted from Word (PDF file)](../../working-examples/pdf-page-numbers/page-numbers.pdf).
### Example 2: Specifying page numbers using the /PageLabels entry

The following code fragment illustrates code that is typical for specifying multiple page numbering schemes in a document. 

The example below is for a document with pages labeled: 

i, ii, iii, iv, 1, 2, 3, A-8, A-9, … 

This numbering scheme requires 3 page-label dictionaries (for lowercase Roman, Arabic, and prefixed numbers) 

```
1 0 obj
    << /Type /Catalog
       /PageLabels << /Nums [ 0 << /S /r >>  % lowercase Roman numerals
                              4 << /S /D >>  % Arabic numerals
                              7 << /S /D     % Arabic numerals with ...
                      /P (A-)                % the prefix "A-"...
                      /St 8                  % starting at page 8
                                >>
                            ]
                    >>
       …
   >>
  endobj

```

Page labels are specified as follows: 

- 

 /S specifies the numbering style for page numbers:

  -  /D - Arabic numerals (1,2,3...) 
  -  /r - lowercase Roman numerals (i, ii, iii,...) 
  -  /R - uppercase Roman numerals (I, II, III,...) 
  -  /A - uppercase letters (A-Z) 
  -  /a - lowercase letters (a-z) 

-  /P (optional) - page number prefix 
-  /St (optional) - the value of the first page number in the range (default: 1) 

### Other sources

*No endorsement implied.*

-  Section 12.4.2 (Page Labels) [PDF 1.7 (ISO 32000-1)](http://www.adobe.com/content/dam/Adobe/en/devnet/pdf/pdfs/PDF32000_2008.pdf)
- [PDF and Accessibility](http://www.adobe.com/accessibility/products/acrobat.html)

## Related Techniques

- [PDF14](../pdf/PDF14)

## Tests

### Procedure

1. 

 For every section in the document that uses a different pagination format, check that the page navigation feature uses the same format used on the document pages:

  -  Select the pages that begin a new pagination format and visually verify that the same format and page number is shown in the page navigation feature. 
  -  Using a screen reader, check that the page number announced in the page navigation feature is the same as the page number announced on the document page. 
  -  Using a tool that is capable of showing the /PageLabels entries, open the PDF document and view the entries. 
  -  Use a tool that exposes the document through the accessibility API, and verify that the /PageLabels entries are specified correctly. 

### Expected Results

- #1 is true. 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)