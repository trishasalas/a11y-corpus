---
source: wcag
path: wcag20/sources/techniques/aria/ARIA16.xml
type: technique
---

Using aria-labelledby to provide a name for user interface controls

Technologies that support Accessible Rich Internet Applications (WAI-ARIA). 

See  for general information on user agent support.

Jaws V.11 and greater has complete support. 

ChromeVox V.1 and greater has complete support 

VoiceOver V.3 and greater supports ??? 

NVDA 2 supports Aria Describedby ??? 

Window Eyes as of V.7 ???. 

The purpose of this technique is to provide names for user interface controls that can be read by assistive technology. WAI-ARIA provides a way to associate text with a section, drawing, form element, picture, and so on, using the aria-labelledby property. This techniques uses the aria-labelledby attribute to associate a user interface control, such as a form field, with text on the page that labels it. 

Like aria-describedby, aria-labelledby can accept multiple ids to point to other elements of the page using a space separated list. This capability makes aria-labelledby especially useful in situations where sighted users use information from the surrounding context to identify a control. Using aria-labelledby to concatenate a label from several text nodes contains more examples of situations where names are created from several other text elements on the page. 

While the function of aria-labelledby appears similar to the native HTML label element, there are some differences: 

aria-labelledby can reference more than one text element; label can only reference one.

aria-labelledby can be used for a variety of elements while the label element can only be used on form elements.

 Clicking on a label focuses the associated form field. This does not occur with aria-labelledby. If this behaviour is required then use label or implement this functionality using scripting. 

Note that as of December 2013, label has better support than aria-labelledby, especially in older browsers and assistive technologies. Labelling a simple text field

The following is an example of aria-labelledby used on a simple text field to provide a label in a situation where there is no text available for a dedicated label but there is other text on the page that can be used to accurately label the control.Labelling a slider

Below is an example of aria-labelledby used to provide a label for a slider control. In this case the label text is selected from within a longer adjacent text string. Please note that this example is simplified to show only the labeling relationship; authors implementing custom controls also need to ensure that controls meet other success criteria.

Please select the number of days for your tripA label from multiple sources

The following example of aria-labelledby with multiple references uses the label element. For additional detail on concatenating multiple sources of information into a label with aria-labelledby, please view the technique Using ARIA labelledby to concatenate a label from several text nodes. Notify me12days in advance

Note: The use of the label element is included for a number of reasons. If the user clicks on the text of the label element, the corresponding form field will receive focus, which makes the clicking target larger for people with dexterity problems. Also the label element will always be exposed via the accessibility API. A span could have been used (but if so, it should receive a `tabindex="-1"` so that it will be exposed via the accessibility API in all versions of Internet Explorer). However, a span would lose the advantage of the larger clickable region. 

WAI-ARIA Authoring Practices Guide

HTML to Platform Accessibility APIs Implementation Guide: Accessible Name and Description Calculation

For each user interface control element where an aria-labelledby attribute is present: 

Check that the value of the aria-labelledby attribute is the id of an element or a space separated list of ids on the web page. 

Check that the text of the referenced element or elements accurately labels the user interface control. 

#1 and #2 are true.