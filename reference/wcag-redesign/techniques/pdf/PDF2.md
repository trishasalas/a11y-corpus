---
source: wcag-redesign
path: techniques/pdf/PDF2.html
type: general
---

PDF2: Creating bookmarks in PDF documents | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique PDF2:Creating bookmarks in PDF documents

This technique is **Advisory** for [2.4.5: Multiple Ways](/understanding/multiple-ways).
## Applicability

Tagged PDF documents

This technique relates to [2.4.5: Multiple Ways](/understanding/multiple-ways) (Advisory).
## Description

The intent of this technique is to make it possible for users to locate content using bookmarks (*outline entries* in an Outline dictionary) in long documents. 

A person with cognitive disabilities may prefer a hierarchical outline that provides an overview of the document rather than reading and traversing through many pages. This is also a conventional means of navigating a document that benefits all users. 
## Examples

### Example 1: Converting a table of contents created with Microsoft Word 2007 and creating bookmarks for Adobe Reader 9 and Acrobat 9 Pro

This example is shown with Microsoft Word and Adobe Acrobat Pro. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

1. 

 Create a table of contents at the beginning of the Word document. Reference tab on Word ribbon, showing Table of Contents tool.
2. 

 Use Save as... > Adobe PDF to convert the Word document to PDF, specifying both of the following:

  -  Enable Accessibility and Reflow with Tagged Adobe PDF 
  -  Convert Word Headings into Bookmarks 

The table-of-contents entries in the converted document will be linked to the headings in the document. 

In addition, the headings will appear as PDF Bookmarks in the left-hand Navigation pane. PDF document showing the Table of Contents and Bookmarks created from the headings in a Word document.

If the document provides a glossary and/or index, these sections should have headings that appear in the table of contents (and thus as bookmarks in the Navigation pane). The table of contents also should be marked up with a heading so it is bookmarked as well. 

If this markup has not been done in the authoring tool, Adobe Acrobat Pro can be used to provide the tags. See [](#PDF9) if you need to modify converted headings or add new ones. 

This example is shown in operation in the [working example of creating bookmarks with Word 2007](../../working-examples/pdf-bookmarks/bookmarks.docx).
### Example 2: Converting a table of contents created with OpenOffice.org Writer 2.2 and creating bookmarks for Adobe Reader 9 and Acrobat 9 Pro

This example is shown with OpenOffice.org Writer and Adobe Acrobat Pro and Reader. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

1. 

 Create a table of contents at the beginning of the OpenOffice.org Writer document:

  -  Insert > Indexes and Tables... > Indexes and Tables > Insert Index/Table 

2.  Use File > Export as PDF... to convert the document to PDF, specifying Tagged PDF in the Options dialog. 
Image of the Insert Index/Table dialog in OpenOffice.org Writer.

The table-of-contents entries in the converted document will be linked to the headings in the document, and will appear as PDF Bookmarks in the left-hand Navigation pane. The OpenOffice.org Table of Contents and Bookmarks look the same as they appeared in Example 1. 

This example is shown in operation in the [working example of creating bookmarks with OpenOffice Writer](../../working-examples/pdf-bookmarks/bookmarks.odt).
### Example 3: Adding bookmarks using Adobe Acrobat 9 Pro after conversion

This example is shown with Adobe Acrobat Pro. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

After conversion to tagged PDF, you may decide to add bookmarks that were not automatically generated. Like the converted bookmarks, tagged bookmarks use the underlying structural information in the document. 

1.  In the Bookmarks panel, choose the options menu, then choose New Bookmarks From Structure... 
2.  From the Structure Elements dialog, select the elements you want specified as tagged bookmarks. 

The image below shows the Bookmarks options menu. The Bookmarks options menu.

The next image shows the selection of links in the document for bookmarking. The tagged elements that can be used for bookmarking, with 'links' selected.

The tagged bookmarks are nested under a new, untitled bookmark. Access the context menu for the new bookmark and select the Rename option to rename the new bookmark, as shown in the following image. The bookmarks for the hyperlink in the document.

This example is shown in operation in the [working example of creating bookmarks with Acrobat Pro](../../working-examples/pdf-bookmarks/bookmarks.pdf).
### Example 4: Creating bookmarks with the outline hierarchy

The following code fragment illustrates part of an outline hierarchy used to create bookmarks This is typically accomplished by an authoring tool. 

```
121 0 obj
 << /Type /Outlines
    /First 22 0 R
    /Last 29 0 R
    /Count 6
 >>
endobj
22 0 obj
 << /Title (Applying Guerrilla Tactics to Usability Testing by People with Disabilities)
    /Parent 21 0 R
    /Next 29 0 R
    /First 25 0 R
    /Last 28 0 R
    /Count 4
    /Dest [3 0 R /XYZ 0 792 0]
 >>
endobj
25 0 obj
 << /Title (Getting started)
    /Parent 22 0 R
    /Next 26 0 R
    /Dest [3 0 R /XYZ null 701 null]
 >>
endobj

```

### Other sources

*No endorsement implied.*

-  Section 12.3.3 (Document Outline) in [PDF 1.7 (ISO 32000-1)](http://www.adobe.com/content/dam/Adobe/en/devnet/pdf/pdfs/PDF32000_2008.pdf)
- [PDF and Accessibility](http://www.adobe.com/accessibility/products/acrobat.html)

## Related Techniques

- [G64](../general/G64)

## Tests

### Procedure

1.  Check that the Bookmarks panel displays bookmarks. 
2.  Check that the bookmarks link to the correct sections in the document. 

### Expected Results

- Check #1 and Check #2 are true. 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)