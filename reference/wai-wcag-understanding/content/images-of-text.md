---
source: wai-wcag-understanding
path: content/images-of-text.html
type: general
---

Understanding Success Criterion 1.4.5: Images of Text

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.4.5:Images of Text (Level AA) 

If the technologies being used can achieve the visual presentation, [text](#dfn-text) is used to convey information rather than [images of text](#dfn-image-of-text) except for the following: 

**Customizable**
: The image of text can be [visually customized](#dfn-visually-customized) to the user's requirements; 

**Essential**
: A particular presentation of text is [essential](#dfn-essential) to the information being conveyed. Note

Logotypes (text that is part of a logo or brand name) are considered essential.
## Intent

The intent of this Success Criterion is to encourage authors, who are using technologies which are capable of achieving their desired default visual presentation, to enable people who require a particular visual presentation of text to be able to adjust the text presentation as needed. This includes people who require the text in a particular font size, foreground and background color, font family, line spacing or alignment. 

If an author can use text to achieve the same visual effect, he or she should present the information as text rather than using an image. If for any reason, the author cannot format the text to get the same effect, the effect won't be reliably presented on the commonly available user agents, or using a technology to meet this criterion would interfere with meeting other criteria such as 1.4.4, then an image of text can be used. This includes instances where a particular presentation of text is essential to the information being conveyed, such as type samples, logotypes, branding, etc. Images of text may also be used in order to use a particular font that is either not widely deployed or which the author doesn't have the right to redistribute, or to ensure that the text would be anti-aliased on all user agents. 

Images of text can also be used where it is possible for users to customize the image of text to match their requirements. 

The definition of image of text contains the note: Note: This does not include text that is part of a picture that contains significant other visual content. Examples of such pictures include graphs, screenshots, and diagrams which visually convey important information through more than just text. 

Techniques for satisfying this Success Criterion are the same as those for Success Criterion 1.4.9, except that they only need to apply if the visual presentation can be achieved with the technologies that the author is using. For Success Criterion 1.4.9, the sufficient techniques would be applied only when the user can customize the output. 

See also [1.4.9: Images of Text (No Exception)](images-of-text-no-exception). 
## Benefits

- People with low vision (who may have trouble reading the text with the authored font family, size and/or color). 
- People with visual tracking problems (who may have trouble reading the text with the authored line spacing and/or alignment). 
- People with cognitive disabilities that affect reading.

## Examples

- 

**Styled Headings **

Rather than using bitmap images to present headings in a specific font and size, an author uses CSS to achieve the same result. 
- 

**Dynamically Generated Images **

A Web page uses server-side scripting to present text as an an image. The page includes controls that allow the user to adjust the font size and foreground and background colors of the generated image. 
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
- 

**Customizable font settings in images of text**

A Web site allows users to specify font settings and all images of text on the site are then provided based on those settings. 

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
#### CSS Techniques

1. [C12: Using percent for font sizes](/techniques/css/C12)
2. [C13: Using named font sizes](/techniques/css/C13)
3. [C14: Using em units for font sizes](/techniques/css/C14)
4. [C8: Using CSS letter-spacing to control spacing within a word](/techniques/css/C8)
5. [C6: Positioning content based on structural markup](/techniques/css/C6)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)