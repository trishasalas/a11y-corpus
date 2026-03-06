---
source: wai-wcag-understanding
path: content/meaningful-sequence.html
type: general
---

Understanding Success Criterion 1.3.2: Meaningful Sequence

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.3.2:Meaningful Sequence (Level A) 

When the sequence in which content is presented affects its meaning, a [correct reading sequence](#dfn-correct-reading-sequence) can be [programmatically determined](#dfn-programmatically-determined). 
## Intent

The intent of this Success Criterion is to enable a user agent to provide an alternative presentation of content while preserving the reading order needed to understand the meaning. It is important that it be possible to programmatically determine at least one sequence of the content that makes sense. Content that does not meet this Success Criterion may confuse or disorient users when assistive technology reads the content in the wrong order, or when alternate style sheets or other formatting changes are applied. 

A sequence is *meaningful* if the order of content in the sequence cannot be changed without affecting its meaning. For example, if a page contains two independent articles, the relative order of the articles may not affect their meaning, as long as they are not interleaved. In such a situation, the articles themselves may have meaningful sequence, but the container that contains the articles may not have a meaningful sequence. 

The semantics of some elements define whether or not their content is a meaningful sequence. For instance, in HTML, text is always a meaningful sequence. Tables and ordered lists are meaningful sequences, but unordered lists are not. 

The order of content in a sequence is not always meaningful. For example, the relative order of the main section of a Web page and a navigation section does not affect their meaning. They could occur in either order in the programmatically determined reading sequence. As another example, a magazine article contains several callout sidebars. The order of the article and the sidebars does not affect their meaning. In these cases there are a number of different reading orders for a Web page that can satisfy the Success Criterion. 

For clarity:

1. Providing a particular linear order is only required where it affects meaning.
2. There may be more than one order that is "correct" (according to the WCAG 2.0 definition).
3. Only one correct order needs to be provided.

## Benefits

- This Success Criterion may help people who rely on assistive technologies that read content aloud. The meaning evident in the sequencing of the information in the default presentation will be the same when the content is presented in spoken form. 

## Examples

- **Example 1:** In a multi-column document, the linear presentation of the content flows from the top of a column to the bottom of the column, then to the top of the next column. 
- **Example 2:** CSS is used to position a navigation bar, the main story on a page, and a side story. The visual presentation of the sections does not match the programmatically determined order, but the meaning of the page does not depend on the order of the sections. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G57: Ordering the content in a meaningful sequence](/techniques/general/G57) for all the content in the Web page 
2. 

Marking sequences in the content as meaningful using one of the following techniques **AND**[G57: Ordering the content in a meaningful sequence](/techniques/general/G57) for those sequences 

  - [H34: Using a Unicode right-to-left mark (RLM) or left-to-right mark (LRM) to mix text direction inline](/techniques/html/H34)
  - [H56: Using the dir attribute on an inline element to resolve problems with nested directional runs](/techniques/html/H56)
  - [C6: Positioning content based on structural markup](/techniques/css/C6)
  - [C8: Using CSS letter-spacing to control spacing within a word](/techniques/css/C8)

3. [C27: Making the DOM order match the visual order](/techniques/css/C27)
4. [PDF3: Ensuring correct tab and reading order in PDF documents](/techniques/pdf/PDF3)
5. [SL34: Using the Silverlight Default Tab Sequence and Altering Tab Sequences With Properties](/techniques/silverlight/SL34)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F34: Failure of Success Criterion 1.3.1 and 1.3.2 due to using white space characters to format tables in plain text content](/techniques/failures/F34)
- [F33: Failure of Success Criterion 1.3.1 and 1.3.2 due to using white space characters to create multiple columns in plain text content](/techniques/failures/F33)
- [F32: Failure of Success Criterion 1.3.2 due to using white space characters to control spacing within a word](/techniques/failures/F32)
- [F49: Failure of Success Criterion 1.3.2 due to using an HTML layout table that does not make sense when linearized ](/techniques/failures/F49)
- [F1: Failure of Success Criterion 1.3.2 due to changing the meaning of content by positioning information with CSS](/techniques/failures/F1)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)