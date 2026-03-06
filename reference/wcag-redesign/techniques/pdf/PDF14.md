---
source: wcag-redesign
path: techniques/pdf/PDF14.html
type: general
---

PDF14: Providing running headers and footers in PDF documents | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique PDF14:Providing running headers and footers in PDF documents

This technique is **Advisory** for [2.4.8: Location](/understanding/location) and **Advisory** for [3.2.3: Consistent Navigation](/understanding/consistent-navigation) .
## Applicability

Tagged PDF documents

This technique relates to:

- [2.4.8: Location](/understanding/location) (Advisory)
- [3.2.3: Consistent Navigation](/understanding/consistent-navigation) (Advisory)

## Description

The objective of this technique is to help users locate themselves in a document by providing running headers and footers via pagination artifacts. This is normally accomplished using a tool for authoring PDF. 

Running headers and footers help make content easier to use and understandable by providing repeated information in a consistent and predictable way. The content of headers and footers will vary widely depending on the document scope and content, the audience, and design decisions. Some examples of location information that may be used in headers and footers are listed below. Whether the information appears in a header or a footer is often a design decision; page numbers often appear in footers but they may alternatively appear in headers. 

-  Document title 
-  Current chapter and/or section in the document
-  Page numbers with location information such as, "Page 3-4" or "Page 9 of 15." 
-  Author and/or date information. 

Consistency helps users with cognitive limitations, screen-reader users and low-vision magnifier users, and users with intellectual disabilities understand content more readily. 

The easiest way to provide page headers and footers is in the authoring tool for the document. Authoring tools typically provide features for creating header and footer text and information (such as page numbers). However, if after converting your document to PDF, you need to add or modify page headers and footers, authoring or repair tools like Adobe Acrobat Pro's Header & Footer tools can be used. In all cases, the tools generate page headers and footers in consistent and predictable layout, format, and text. 
## Examples

### Example 1: Adding running headers and footers using Microsoft Word 2007

This example is shown with Microsoft Word. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

In Microsoft Word, use the Insert ribbon, which allows you to specify header, footer, and page number information and layout, as shown in the following images. Header and Footer tools on the Word Insert ribbon

You can use these tools to specify headers and footers as shown in the following images: Page headers in a Word documentPage footers in a Word document.

When converted to PDF, the page headers and footers appear in the document. Page headers converted from Word.Page footers converted from Word.

This example is shown in operation in the [working example of adding running headers using Word (Word file)](../../working-examples/pdf-headers-footers/headers-footers.docx) and [working example of adding running headers using Word (PDF file)](../../working-examples/pdf-headers-footers/headers-footers-word.pdf).
### Example 2: Adding running headers and footers using OpenOffice.org Writer 2.2

This example is shown with OpenOffice.org Writer. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

In OpenOffice.org Writer, use the Insert > Header and Insert > Footer tools, which allow you to specify header and footer information and layout, as shown in the following images. Header and Footer tools in OpenOffice.org Writer.Page headers in an OpenOffice.org Writer document.Page footers in an OpenOffice.org Writer document.

When converted to PDF, the page headers and footers appear in the document as they do in the converted Word document in Example 1. 

This example is shown in operation in the [working example of adding running headers using OpenOffice Writer (OpenOffice file)](../../working-examples/pdf-headers-footers/headers-footers.odt) and [working example of adding running headers using OpenOffice Writer (PDF file)](../../working-examples/pdf-headers-footers/headers-footers-oo.pdf).
### Example 3: Adding running headers and footers to PDF documents using Adobe Acrobat 9 Pro

This example is shown with Adobe Acrobat Pro. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

In Adobe Acrobat Pro, you can add or modify headers and footers: 

1.  Select Document > Header & Footer > Add... 
2.  In the Add Header and Footer tool, specify text and formats for headers and footers in your document. 
3.  Use the Previews to make sure the text, fonts, and layout are as you want them for your document. 

The image below shows Acrobat Pro's Add Header and Footer tool. Add Header and Footer tool in Adobe Acrobat Pro
### Example 4: Marking a running header or footer as a pagination artifact in a PDF document using an /Artifact tag or property list

The PDF specification allows running headers and footers to be marked as "pagination artifacts" as defined in section 14.8.2.2 "Real Content and Artifacts," of [PDF 1.7 (ISO 32000-1)](http://www.adobe.com/content/dam/Adobe/en/devnet/pdf/pdfs/PDF32000_2008.pdf). 

An artifact is explicitly distinguished from real content by enclosing it in a marked-content sequence with the /Artifact tag. 

```
/Artifact
BMC
...
EMC

```

or

```
/Artifact propertyList
BDC
...
EMC

```

The first is used to identify a generic artifact; the second is used for artifacts that have an associated property list. Note: to aid in text reflow, artifacts should be defined with property lists whenever possible. Artifacts lacking a specified bounding box are likely to be discarded during reflow. 

Property list entries for artifacts include Type, BBox, Attached, and Subtype. 
### Other sources

*No endorsement implied.*

-  Section 14.8.2.2 (Real Content and Artifacts) in [PDF 1.7 (ISO 32000-1)](http://www.adobe.com/content/dam/Adobe/en/devnet/pdf/pdfs/PDF32000_2008.pdf)
- [PDF and Accessibility](http://www.adobe.com/accessibility/products/acrobat.html)

## Related Techniques

- [G61](../general/G61)
- [PDF9](../pdf/PDF9)
- [PDF2](../pdf/PDF2)

## Tests

### Procedure

1.  Check that running headers and/or footers are provided and contain information to help users locate themselves within the document (such as page numbers or chapter numbers). 
2.  If section headers are used in the running header or footer, check that the section header and the running header or footer are consistent. 

### Expected Results

- #1 and #2 are true. 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)