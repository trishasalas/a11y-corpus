---
source: wai-wcag-understanding
path: content/images-of-text-no-exception.html
type: general
---

Understanding Success Criterion 1.4.9: Images of Text (No Exception)

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.4.9:Images of Text (No Exception) (Level AAA) 

[Images of text](#dfn-image-of-text) are only used for [pure decoration](#dfn-pure-decoration) or where a particular presentation of [text](#dfn-text) is [essential](#dfn-essential) to the information being conveyed. Note

Logotypes (text that is part of a logo or brand name) are considered essential.
## Intent

The intent of this Success Criterion is to enable people who require a particular visual presentation of text to be able to adjust the text presentation as required. This includes people who require the text in a particular font size, foreground and background color, font family, line spacing or alignment. 

This means implementing the text in a manner that allows its presentation to be changed or providing a mechanism by which users can select an alternate presentation. Using images of text is an example of an implementation that does not allow users to alter the presentation of the text within it. 

In some situations, a particular visual presentation of the text is essential to the information being conveyed. This means that information would be lost without that particular visual presentation. In this case implementing the text in a manner that allows its presentation to be changed is not required. This includes text that demonstrates a particular visual aspect of the text, such as a particular font family, or text that conveys an identity, such as text within a company logo. 

Text that is decorative does not require implementing the text in a manner that allows its presentation to be changed. 

The definition of image of text contains the note: Note: This does not include text that is part of a picture that contains significant other visual content. Examples of such pictures include graphs, screenshots, and diagrams which visually convey important information through more than just text. 
## Benefits

- People with low vision (who may have trouble reading the text with the authored font family, size and/or color). 
- People with visual tracking problems (who may have trouble reading the text with the authored line spacing and/or alignment). 
- People with cognitive disabilities that affect reading.

## Examples

- 

**A quote**

A Web page contains a quote. The quote itself is presented as italicized text, indented from the left margin. The name of the person to whom the quote is attributed is below the quote with 1.5x the line space and further indented from the left margin. CSS is used to position the text; set the spacing between lines; as well as display the text's font family, size, color and decoration. 
- 

**Navigation items**

A Web page contains a menu of navigation links that have both an icon and text to describe their target. CSS is used to display the text's font family, size and foreground and background colors; as well as the spacing between the navigation links. 
- 

**A logo containing text**

A Web site contains the organization's logo in the top left corner of each Web page. The logo contains logotype (text as part, or all, of the logo). The visual presentation of the text is essential to the identity of the logo and is included as a gif image which does not allow the text characteristics to be changed. The image has a text alternative. 
- 

**Representation of a font family**

A Web page contains information about a particular font family. Substituting the font family with another font would defeat the purpose of the representation. The representation is included as a jpeg image which does not allow the text characteristics to be changed. The image has a text alternative. 
- 

**A representation of a letter**

A Web page contains a representation of an original letter. The depiction of the letter in its original format is essential to information being conveyed about the time period in which it was written. The letter is included as a gif image which does not allow the text characteristics to be changed. The image has a text alternative. 
- 

**Symbolic text characters**

A form allows users to enter blocks of text. The form provides a number of buttons, including functions to style the text and check spelling. Some of the buttons use text characters that do not form a sequence that expresses something in human language. For example "B" to increase font weight, "I" to italicize the text and "ABC" to check the spelling. The symbolic text characters are included as gif images which do not allow the text characteristics to be changed. The buttons have text alternatives. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [CSS Web fonts](http://alistapart.com/article/cssatten)
- [Weblog comments: WebKit now supports CSS @font-face rules](http://clagnut.com/blog/2042/)
- [Creating Cross Browser Compatible CSS Text Shadows](http://www.workingwith.me.uk/articles/css/cross-browser-drop-shadows)
- [CSS and text](http://www.yourhtmlsource.com/stylesheets/csstext.html)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [C22: Using CSS to control visual presentation of text](/techniques/css/C22)
2. [SL31: Using Silverlight Font Properties to Control Text Presentation](/techniques/silverlight/SL31)
3. [C30: Using CSS to replace text with images of text and providing user interface controls to switch](/techniques/css/C30)
4. [G140: Separating information and structure from presentation to enable different presentations](/techniques/general/G140)
5. [PDF7: Performing OCR on a scanned PDF document to provide actual text](/techniques/pdf/PDF7)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [C12: Using percent for font sizes](/techniques/css/C12)
- [C13: Using named font sizes](/techniques/css/C13)
- [C14: Using em units for font sizes](/techniques/css/C14)
- [C8: Using CSS letter-spacing to control spacing within a word](/techniques/css/C8)
- [C6: Positioning content based on structural markup](/techniques/css/C6)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)