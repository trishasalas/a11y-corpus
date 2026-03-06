---
source: wcag-redesign
path: techniques/pdf/PDF20.html
type: general
---

PDF20: Using Adobe Acrobat Pro's Table Editor to repair mistagged tables | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique PDF20:Using Adobe Acrobat Pro's Table Editor to repair mistagged tables

This technique is **Sufficient** to meet [1.3.1: Info and Relationships](/understanding/info-and-relationships).
## Applicability

Tagged PDF documents with tables.

This technique relates to [1.3.1: Info and Relationships](/understanding/info-and-relationships) (Sufficient when used with Making information and relationships conveyed through presentation programmatically determinable using the following techniques: ).
## Description

The purpose of this technique is to show how table cells in PDF documents can be marked up so that the logical relationships among rows and columns are preserved and recognized by assistive technology. This is typically accomplished by using a tool for authoring PDF. 

However, tables converted to PDF may have incorrectly merged or split table cells, even if they were marked up correctly in the authoring tool. Authors can ensure that table cells are structured properly by using the Table Editor in Adobe Acrobat Pro's TouchUp Reading Order tool. 
## Examples

### Example 1: Repairing table cells using the Table Editor in the TouchUp Reading Order tool in Adobe Acrobat 9 Pro

This example is shown with Adobe Acrobat Pro. There are other software tools that perform similar functions. See the list of other software tools in [](#pdf_notes_acc-sup_files_applications).

This example uses a table that was marked up correctly when it was created in Microsoft Word. Some table headers span two rows in the header row; one table header spans two columns. A correctly marked up table in Word, with complex headers, before conversion to PDF.

To check the table in the PDF document: 

1.  Advanced > Accessibility > TouchUp Reading Order... 
2.  Select the table by clicking the number in the top left hand corner of the table (3 in the reading order in the image below). 
3.  Select the Table Editor button on the TouchUp Reading Order panel. The table cells will be outlined in red and labeled with their tags. The red outlines may not exactly match up to the table cells but you should be able to determine if the cells are tagged correctly. 

The following image shows the example table in the TouchUp Reading Order tool. Note that the Results header appears to span two sub-headers and the other headers to the left span the two rows in the Results header. Table in the TouchUp Reading Order tool. As in Word, the table Results header appears to span two sub-headers and the other headers to the left span the two rows in the Results header.

The following images shows the example table in the Table Editor. The cells are outlined in red, and the tab for each cell is displayed. Upon conversion, the Results header was incorrectly split and does not span its two sub-headers. The headers to the right were incorrectly split into 2 cells each and do not span the Results headers. In addition, the incorrectly split cells were merged into one cell. Example table in the Table Editor, showing table cells and the tag for each cell. The Table Editor shows the Results header was incorrectly split and does not span its two sub-headers; and other headers were also incorrectly split and merged.

To repair the Results header: 

1.  Select the header in the table (it will be outlined in blue when selected) 
2.  Access the context menu 
3.  Select Table Cell Properties... 
4.  In the Table Cell Properties dialog, change the Column Span from 1 to 2 
5.  Press OK. You'll get a warning that the change might result in a malformed table structure. In this case, the change is correct. The cell you changed should change color to show the new span, as shown in the following image. 
The Table Cells Properties dialog showing the Column Span changed to 2 to repair a mistagged header in this example.

Similarly, to repair the incorrectly split header cells to the left of Results header: 

1.  Select the top cell in the column (it will be outlined in blue when selected) 
2.  Access the context menu 
3.  Select Table Cell Properties... 
4.  In the Table Cell Properties dialog, change the Row Span from 1 to 2 
5.  Press OK. The following image shows the correction being made to the last header cell, with the corrected header cells to its left. 
The Table Cells Properties dialog showing the Row Span changed to 2 to repair a mistagged header in this example.

The following image shows the repaired example table. The repaired example table in the Table Editor. It now has the same table structure as the original Word table.

This example is shown in operation in the [working example of repairing table structure (Word file)](../../working-examples/pdf-table/table.docx) and [working example of repairing table structure (PDF file)](../../working-examples/pdf-table/table.pdf).
### Example 2: Marking up a table using table structure elements

The following code fragment illustrates code that is typical for a simple table (header row and data row) such as shown in Examples 1-3: 

```
95 0 obj                %Structure element for a table
 << 
  /A 39 0 R
  /K[96 0 R 101 0 R 106 0 R 111 0 R]
  /P 93 0 R
  /S/Table              %standard structure type is table
 >> 
 endobj
96 0 obj                %Structure element for a table row
 << 
  /K[97 0 R 98 0 R 99 0 R 100 0 R]
  /P 95 0 R
  /S/TR                 %standard structure type is table row
 >> 
 endobj
97 0 obj                %Structure element for a table header
 <</A[23 0 R 120 0 R]
   /K 1
   /P 96 0 R
   /S/TH                 %standard structure type is table head
   /Pg 8 0 R
 >> 
endobj
104 0 obj                %Structure element for table data (cell contents)
 << 
  /A 29 0 R
  /K 7
  /P 101 0 R
  /S/TD                  %standard structure type is table data
  /Pg 8 0 R
 >> 
endobj

```

### Other sources

*No endorsement implied.*

- [PDF and Accessibility](http://www.adobe.com/accessibility/products/acrobat.html)
-  14.8.4.3.4 (Table Elements) in [PDF 1.7 (ISO 32000-1)](http://www.adobe.com/content/dam/Adobe/en/devnet/pdf/pdfs/PDF32000_2008.pdf)

## Related Techniques

- [H51](../html/H51)
- [PDF6](../pdf/PDF6)

## Tests

### Procedure

1. 

For a table that has been repaired with the Table Editor, confirm one of the following:

  -  Read the PDF document with a screen reader, listening to hear that the tabular information is presented in a way that preserves logical relationships among the table header and data cells. (Configure the screen reader to not use heuristics to read table header cells.) 
  -  Using a PDF editor, verify that the appropriate *TR*, *TH*, and *TD* tags are in the proper reading order and hierarchy in the table tree. 
  -  Use a tool which is capable of showing the table elements to open the PDF document, view the table structure, and verify that it contains the appropriate TR, TH, and TD structures. 
  -  Use a tool that exposes the document through the accessibility API, and verify that the table structure contains the appropriate TR, TH, and TD structures, and that they are in the proper reading order and hierarchy. 

### Expected Results

- #1 is true. 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)