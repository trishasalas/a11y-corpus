---
source: wcag-eo
path: understanding/21/text-spacing.html
type: general
---

Understanding Text Spacing
# Understanding Text Spacing

## Intent

The intent of this Success Criterion (SC) is to ensure that people can override text spacing to improve their reading experience. Each of the requirements stipulated in the SC's four bullets helps ensure text styling can be adapted by the user to suit their needs.

This SC focuses on the ability to increase spacing between lines, words, letters, and paragraphs. Any combination of these may assist a user with effectively reading text. As well, ensuring users can override author settings for spacing also signficantly increases the likelihood other style preferences can be set by the user. For example, a user may need to change to a wider font family than the author has set in order to effectively read text. 
### Author Responsibility 

This SC does not dictate that authors must set all their content to the specified metrics. Rather, it specifies that an author's content has the ability to be set to those metrics without loss of content or functionality. The author requirement is both to not interfere with a user's ability to override the author settings, and to ensure that content thus modified does not break content in the manners shown in figures 1 through 4 in Effects of Not Allowing for Spacing Override.
#### Applicability

If the markup-based technologies being used are capable of overriding text to the Success Criterion's metrics, then this SC is applicable. For instance Cascading Style Sheet/HTML technologies are quite able to allow for the specified spacing metrics. Plugin technologies would need to have a built-in ability to modify styles to the specified metrics. Currently, this SC does not apply to PDF as it is not implemented using markup.

Examples of text that are typically not affected by [style properties](https://www.w3.org/TR/WCAG21/#dfn-style-properties) and not expected to adapt are:

- Video captions embedded directly into the video frames and not provided as an associated caption file
- [Images of text](http://rawgit.com/w3c/wcag21/master/guidelines/index.html#dfn-images-of-text)

For this SC, [canvas](https://www.w3.org/TR/html5/scripting-1.html#the-canvas-element) implementations of text are considered to be [images of text]().
### User Responsibility

The ability to read and derive meaning from the overridden spacing rests with the user. If the increased spacing impacts those abilities, the user will adjust or they will return to the default view. Regardless, the user needs the flexibility to adjust spacing within the bounds set in the SC. Such changes may be acheived via user stylesheet, bookmarklet, extension, or application.
### Effects of Not Allowing for Spacing Override

The following images show some types of failures when authors do not take into consideration that users may override spacing to the metrics specified in this Success Criterion.
#### Text Cut Off

The bottom portion of the words "Your Needs" is cut off in a heading making that text unreadable in Figure 1. It should read "We Provide a Mobile Application Service to Meet Your Needs."Figure 1: Vertical text cut off is a failure.

In Figure 2 the last portion of text is cut off in 3 side-by-side headings. The 1st heading should read "A cog in the wheel." But it reads "A cog in the whe". Only half of the second "e" is visible and the letter "l" is completely missing. The 2nd heading should read "A penny for your thoughts". But it reads "A penny for your". The 3rd should read "Back to the drawing board." But it reads "Back to the drawi". Figure 2: Horizontal text cut off is a failure.
#### Text Overlap

In Figure 3 the last 3 words "Groups and Programs" of the heading "Technologists Seeking Input from Groups and Programs" overlap the following sentence. That sentence should read, "You are invited to share ideas and areas of interest related to the integration of technology from a group or program perspective." But the words "You are invited to share ideas" are obscured and unreadable.Figure 3: Overlapping text is a failure.
#### Fixed Text

Text fails the SC when it is fixed and not able to be overridden to the Success Criterion's metrics. 

Text that allows for overriding to the metrics passes. Line height must be able to adapt to 1.5 times the font size. Letter spacing must be able to adapt to 0.12 times the font size. Word spacing must be able to adapt to 0.16 times the font size. Spacing underneath paragraphs must be able to adapt to 2 times the font size.Figure 4: Absolutely fixed text is a failure. Adaptable text passes.
## Benefits

- People with low vision who require increased space between lines, words, and letters are able to read text.
- People with dyslexia may increase space between lines, words, and letters to increase reading speed.
- Although not required by this SC, white space between blocks of text can help people with cognitive disabilities discern sections and call out boxes.

## Examples

1. Spacing can be overridden to the SC's metrics.
2. Text fits within the bounds of its containing box without being cut off.
3. Text fits within the bounds of its containing box without overlapping other boxes.

## Resources

### Research

The grounds for this SC are [based on research](#resources). The metrics chosen as measures are based on the [McLeish](http://journals.sagepub.com/doi/pdf/10.1177/0264619607075995) study. She ran from .04 to .25 em tests. McLeish found an increasing curve in reading speed of actual materials up to .25, but it started to flatten at .20. Previous studies that reported no improvement started at .5em. Right at the flat point. [Wayne E. Dick, Ph.D. analyzed the McLeish study](https://lists.w3.org/Archives/Public/public-low-vision-a11y-tf/2017Jun/0047.html) and translated from points. Dr. Dick recommended the metrics that the Working Group adopted.
#### Languages and Scripts

Roughly 480 different languages and scripts [have been tested](https://lists.w3.org/Archives/Public/public-low-vision-a11y-tf/2018Feb/0001.html). Maximum spacing adjustments allowed by the SC were set on the following 3 pages:

1. [Languages in their own writing systems](http://www.geonames.de/languages.html)
2. [Online Encyclopedia of writing systems and languages – language names](https://www.omniglot.com/language/names.htm)
3. [Universal Declaration of Human Rights (Article 1)](https://www.omniglot.com/language/phrases/index.htm)

#### Results

No adverse effects occurred. The following are the specific findings:

**Character Spacing **
: Individual characters in words remained intact though they were spaced a bit further apart.

**Word Spacing **
: Words were spaced farther apart. In languages that do not have words (e.g. Japanese) applying word spacing had no effect. This is expected.

**Line Height**
: Changing line height did not separate diacritics from characters, nor did it adversely impact ascenders or descenders.

As previously discussed, the ability to read text with adjusted spacing is a [user responsibility](#userresp). This is true no matter the language. 

The SC's exception addresses cases where a text style property is not used in a language or script. In such cases, authors are only required to ensure relevant properties do not break the layout.
### Other references

- Allan, Kirkpatrick, Lawton Henry, Editors. (2017). [Accessibility Requirements for People with Low Vision (3.4 Spacing for Reading)](https://www.w3.org/TR/low-vision-needs/#spacing). World Wide Web Consortium.
- Barnabe, Jason (Firefox, Chrome, and Opera browser extension) and Sobolev, Vladimir (Safari browser extension). (2016). [Stylish](https://userstyles.org/). Userstyles.org. 
- Campbell, Alastair. (2017). [Text Adaptation Bookmarklet](https://github.com/alastc/adaptation-scripts/blob/master/scripts/text-adaptation.js). GitHub.
- Chung, Susana T. L. (2012). [Dependence of Reading Speed on Letter Spacing in Central Vision Loss](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3429790/). Optom Vis Sci.
- Chung, Susana T. L. (2002). [The Effect of Letter Spacing on Reading Speed in Central and Peripheral Vision (PDF)](http://journals.sagepub.com/doi/pdf/10.1177/0264619607075995). IOVS ARVO Journals.
- Mcleish, Eve. (2007). [A study of the effect of letter spacing on the reading speed of young readers with low vision (PDF)](http://journals.sagepub.com/doi/pdf/10.1177/0264619607075995). The British Journal of Visual Impairment 25.2: 133-43.
- Rello, L., & Baeza-Yates, R. A. (2017). [ How to present more readable text for people with dyslexia](https://link.springer.com/article/10.1007/s10209-015-0438-8). Universal Access in the Information Society, 16(1), 29-49.
-  Sjoblom, A.M., Eaton, E. and Stagg, S.D., (2016). [The effects of letter spacing and coloured overlays on reading speed and accuracy in adult dyslexia](http://onlinelibrary.wiley.com/doi/10.1111/bjep.12127/full). British Journal of Educational Psychology, 86(4), pp. 630-639). 
- Zorzi, Marco et, al. (2012). [Extra-large letter spacing improves reading in dyslexia](http://www.pnas.org/content/109/28/11455.full). Proceedings of the National Academy of Sciences.

## Techniques

### Sufficient

- [Allowing for Spacing Override (Draft) ](https://www.w3.org/WAI/GL/wiki/Allowing_for_Spacing_Override)

### Advisory

- [C8: Using CSS letter-spacing to control spacing within a word](https://www.w3.org/WAI/WCAG21/Techniques/css/C8)
- [C21: Specifying line spacing in CSS](https://www.w3.org/WAI/WCAG21/Techniques/css/C21)
- [C28: Specifying the size of text containers using em units ](https://www.w3.org/WAI/WCAG21/Techniques/css/C28)

### Failure

- Failure of Success Criterion 1.4.12 due to not allowing for spacing override. (Future technique)