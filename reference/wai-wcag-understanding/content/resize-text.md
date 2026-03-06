---
source: wai-wcag-understanding
path: content/resize-text.html
type: general
---

Understanding Success Criterion 1.4.4: Resize text

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.4.4:Resize text (Level AA) 

Except for [captions](#dfn-captions) and [images of text](#dfn-image-of-text), [text](#dfn-text) can be resized without [assistive technology](#dfn-assistive-technology) up to 200 percent without loss of content or functionality. 
## Intent

The intent of this Success Criterion is to ensure that visually rendered text, including text-based controls (text characters that have been displayed so that they can be seen [vs. text characters that are still in data form such as ASCII]) can be scaled successfully so that it can be read directly by people with mild visual disabilities, without requiring the use of assistive technology such as a screen magnifier. Users may benefit from scaling all content on the Web page, but text is most critical. 

The scaling of content is primarily a user agent responsibility. User agents that satisfy [UAAG 1.0 Checkpoint 4.1](https://www.w3.org/TR/WAI-USERAGENT/guidelines.html#tech-configure-text-scale) allow users to configure text scale. The author's responsibility is to create Web content that does not prevent the user agent from scaling the content effectively. Authors may satisfy this Success Criterion by verifying that content does not interfere with user agent support for resizing text, including text-based controls, or by providing direct support for resizing text or changing the layout. An example of direct support might be via server-side script that can be used to assign different style sheets. 

The author cannot rely on the user agent to satisfy this Success Criterion for HTML content if users do not have access to a user agent with zoom support. For example, if they work in an environment that requires them to use IE 6. 

If the author is using a technology whose user agents do not provide zoom support, the author is responsible to provide this type of functionality directly or to provide content that works with the type of functionality provided by the user agent. If the user agent doesn't provide zoom functionality but does let the the user change the text size, the author is responsible for ensuring that the content remains usable when the text is resized. 

Some user interface components that function as a label and require activation by the user to access content are not wide enough to accommodate the label's content. For example, in Web mail applications the subject column may not be wide enough to accommodate every possible subject header, but activating the subject header takes the user to the full message with the full subject header. In Web-based spreadsheets, cell content that is too long to be displayed in a column can be truncated, and the full content of the cell is available to the user when the cell receives focus. The content of a user interface component may also become too wide in user interfaces where the user can resize the column width. In this type of user interface component, line wrapping is not required; truncation is acceptable if the component's full content is available on focus or after user activation and an indication that this information can be accessed, is provided to the user in some way besides the fact that it is truncated. 

Content satisfies the Success Criterion if it can be scaled up to 200%, that is, up to twice the width and height. Authors may support scaling beyond that limit, however, as scaling becomes more extreme, adaptive layouts may introduce usability problems. For example, words may be too wide to fit into the horizontal space available to them, causing them to be truncated; layout constraints may cause text to overlap with other content when it is scaled larger; or only one word of a sentence may fit on each line, causing the sentence to be displayed as a vertical column of text that is difficult to read. 

The working group feels that 200% is a reasonable accommodation that can support a wide range of designs and layouts, and complements older screen magnifiers that provide a minimum magnification of 200%. Above 200%, zoom (which resizes text, images, and layout regions and creates a larger canvas that may require both horizontal and vertical scrolling) may be more effective than text resizing. Assistive technology dedicated to zoom support would usually be used in such a situation and may provide better accessibility than attempts by the author to support the user directly. Note

Images of text do not scale as well as text because they tend to pixelate, and therefore we suggest using text wherever possible. It is also harder to change foreground and background contrast and color combinations for images of text, which are necessary for some users. 

See also [1.4.3: Visual Presentation](visual-presentation). 
## Benefits

-  This Success Criterion helps people with low vision by letting them increase text size in content so that they can read it. 

## Examples

-  A user with vision impairments increases the text size on a Web page in a browser from 1 em to 1.2 ems. While the user could not read the text at the smaller size, she can read the larger text. All the information on the page is still displayed when the larger font is used for the text. 
-  A Web page contains a control for changing the scale of the page. Selecting different settings changes the layout of the page to use the best design for that scale. 
-  A user uses a zoom function in his user agent to change the scale of the content. All the content scales uniformly, and the user agent provides scroll bars, if necessary. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [CSS 2 Box Model](https://www.w3.org/TR/CSS2/box.html)
- [CSS 2 Visual formatting Model](https://www.w3.org/TR/CSS2/visuren.html)
- [CSS 2 Visual formatting Model Details](https://www.w3.org/TR/CSS2/visudet.html)
- [About fluid and fixed width layouts](http://www.456bereastreet.com/archive/200504/about_fluid_and_fixed_width_layouts/)
- [Accessible CSS](http://cookiecrook.com/AIR/2003/train/accessiblecss.php)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G142: Using a technology that has commonly-available user agents that support zoom](/techniques/general/G142)
2. [SL22: Supporting Browser Zoom in Silverlight](/techniques/silverlight/SL22)
3. [SL23: Using A Style Switcher to Increase Font Size of Silverlight Text Elements](/techniques/silverlight/SL23)
4. 

 Ensuring that text containers resize when the text resizes **AND** using measurements that are relative to other measurements in the content by using one or more of the following techniques: 

  - [C28: Specifying the size of text containers using em units](/techniques/css/C28)
  - 

Techniques for relative measurements

    - [C12: Using percent for font sizes](/techniques/css/C12)
    - [C13: Using named font sizes](/techniques/css/C13)
    - [C14: Using em units for font sizes](/techniques/css/C14)

  - 

Techniques for text container resizing

    - [SCR34: Calculating size and position in a way that scales with text size](/techniques/client-side-script/SCR34)
    - [G146: Using liquid layout](/techniques/general/G146)

5. [G178: Providing controls on the Web page that allow users to incrementally change the size of all text on the page up to 200 percent](/techniques/general/G178)
6. [G179: Ensuring that there is no loss of content or functionality when the text resizes and text containers do not change their width](/techniques/general/G179)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [C17: Scaling form elements which contain text](/techniques/css/C17)
- [C20: Using relative measurements to set column widths so that lines can average 80 characters or less when the browser is resized](/techniques/css/C20)
- [C22: Using CSS to control visual presentation of text](/techniques/css/C22)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F69: Failure of Success Criterion 1.4.4 when resizing visually rendered text up to 200 percent causes the text, image or controls to be clipped, truncated or obscured](/techniques/failures/F69)
- [F80: Failure of Success Criterion 1.4.4 when text-based form controls do not resize when visually rendered text is resized up to 200%](/techniques/failures/F80)
- [F94: Failure of Success Criterion 1.4.4 due to incorrect use of viewport units to resize text](/techniques/failures/F94)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)