---
source: wcag-eo
path: understanding/20/images-of-text.html
type: general
---

Understanding Images of Text
# Understanding Images of Text

## Intent of Images of Text

The intent of this Success Criterion is to encourage authors, who are using technologies which are capable of achieving their desired default visual presentation, to enable people who require a particular visual presentation of text to be able to adjust the text presentation as needed. This includes people who require the text in a particular font size, foreground and background color, font family, line spacing or alignment. 

If an author can use text to achieve the same visual effect, he or she should present the information as text rather than using an image. If for any reason, the author cannot format the text to get the same effect, the effect won't be reliably presented on the commonly available user agents, or using a technology to meet this criterion would interfere with meeting other criteria such as 1.4.4, then an image of text can be used. This includes instances where a particular presentation of text is essential to the information being conveyed, such as type samples, logotypes, branding, etc. Images of text may also be used in order to use a particular font that is either not widely deployed or which the author doesn't have the right to redistribute, or to ensure that the text would be anti-aliased on all user agents. 

Images of text can also be used where it is possible for users to customize the image of text to match their requirements. 

The definition of image of text contains the note: Note: This does not include text that is part of a picture that contains significant other visual content. Examples of such pictures include graphs, screenshots, and diagrams which visually convey important information through more than just text. 

Techniques for satisfying this Success Criterion are the same as those for Success Criterion 1.4.9, except that they only need to apply if the visual presentation can be achieved with the technologies that the author is using. For Success Criterion 1.4.9, the sufficient techniques would be applied only when the user can customize the output. 

See also [1.4.4: Images of Text (No Exception)](images-of-text-no-exception). 
## Benefits of Images of Text

- People with low vision (who may have trouble reading the text with the authored font family, size and/or color). 
- People with visual tracking problems (who may have trouble reading the text with the authored line spacing and/or alignment). 
- People with cognitive disabilities that affect reading.

## Examples of Images of Text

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

## Resources for Images of Text

- [CSS Web fonts](http://alistapart.com/article/cssatten)
- [Weblog comments: WebKit now supports CSS @font-face rules](http://clagnut.com/blog/2042/)
- [Creating Cross Browser Compatible CSS Text Shadows](http://www.workingwith.me.uk/articles/css/cross-browser-drop-shadows)
- [CSS and text](http://www.yourhtmlsource.com/stylesheets/csstext.html)

## Techniques for Images of Text

### Sufficient Techniques for Images of Text

1. [Using CSS to control visual presentation of text](https://www.w3.org/WAI/WCAG21/Techniques/css/C22)
2. [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL31)
3. [Using CSS to replace text with images of text and providing user interface controls to switch ](https://www.w3.org/WAI/WCAG21/Techniques/css/C30)
4. [Separating information and structure from presentation so that Web pages can be presented different ways without losing information ](https://www.w3.org/WAI/WCAG21/Techniques/general/G140)
5. [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF7)

### Additional Techniques (Advisory) for Images of Text

#### CSS Techniques

1. [Using percent for font sizes](https://www.w3.org/WAI/WCAG21/Techniques/css/C12)
2. [Using named font sizes](https://www.w3.org/WAI/WCAG21/Techniques/css/C13)
3. [Using em units for font sizes](https://www.w3.org/WAI/WCAG21/Techniques/css/C14)
4. [Using CSS letter-spacing to control spacing within a word](https://www.w3.org/WAI/WCAG21/Techniques/css/C8)
5. [Positioning content based on structural markup](https://www.w3.org/WAI/WCAG21/Techniques/css/C6)

### Failures for Images of Text