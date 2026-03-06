---
source: wcag-eo
path: wcag20/Techniques/ua-notes/failures.html
type: general
---

User Agent Support Notes for for Common Failures
# User Agent Support Notes for Common Failures

This page documents user agent support notes for [Common Failures](/TR/WCAG20-TECHS/failures).

- [Failure of Success Criterion 2.2.2 due to using text-decoration:blink without a mechanism to stop it in less than five seconds](#F4)
- [Failure of Success Criterion 3.2.2 due to launching a new window without prior warning when the status of a radio button, check box or select list is changed](#F37)
- [Failure of Success Criterion 2.2.2 due to using the blink element](#F47)
- [ Failure of Success Criterion 1.3.2 due to using an HTML layout table that does not make sense when linearized ](#F49)
- [Failure of Success Criterion 2.2.1 due to using server-side techniques to automatically redirect pages after a time-out](#F58)
- [Failure of Success Criterion 1.3.1 due to inserting non-decorative content by using :before and :after pseudo-elements and the 'content' property in CSS](#F87)
- [Failure of Success Criterion 1.3.1 for not correctly marking up table headers](#F91)

## [F4](http://www.w3.org/TR/WCAG20-TECHS/F4.html): Failure of Success Criterion 2.2.2 due to using text-decoration:blink without a mechanism to stop it in less than five seconds

The `blink` value of the `text-decoration` property is not supported by Internet Explorer. It is supported in Netscape/Mozilla family browsers. Not tested in others (e.g., Safari, Opera).
## [F37](http://www.w3.org/TR/WCAG20-TECHS/F37.html): Failure of Success Criterion 3.2.2 due to launching a new window without prior warning when the status of a radio button, check box or select list is changed

Internet Explorer 6 also triggers the onclick event when a radio button with onclick receives focus; adding other event handlers (onxxx attributes) to prevent this does not work. 
## [F47](http://www.w3.org/TR/WCAG20-TECHS/F47.html): Failure of Success Criterion 2.2.2 due to using the blink element

The `blink` element is not supported by Internet Explorer 6 on Windows. It is supported in Netscape/Mozilla family of user agents and Opera on Windows. 
## [F49](http://www.w3.org/TR/WCAG20-TECHS/F49.html): Failure of Success Criterion 1.3.2 due to using an HTML layout table that does not make sense when linearized 

Early screen readers literally read Web content from the screen, which lead to problems when tables were used for layout where one table cell was meant to be read in its entirety before reading the next table cell. Today's screen readers work with the underlying markup, which means that they do read a table cell in its entirety before moving on to the next cell, but layout tables may still inadvertently introduce problems with the natural reading order of the content.
## [F58](http://www.w3.org/TR/WCAG20-TECHS/F58.html): Failure of Success Criterion 2.2.1 due to using server-side techniques to automatically redirect pages after a time-out

 The Refresh header is not defined in HTTP/1.1 or HTTP/1.0, but it is widely supported by browsers (tested in Firefox 1.0 and IE 6 on Windows).
## [F87](http://www.w3.org/TR/WCAG20-TECHS/F87.html): Failure of Success Criterion 1.3.1 due to inserting non-decorative content by using :before and :after pseudo-elements and the 'content' property in CSS

`:before` and `:after` are not supported by IE7 and lower
## [F91](http://www.w3.org/TR/WCAG20-TECHS/F91.html): Failure of Success Criterion 1.3.1 for not correctly marking up table headers

Screen reader support for navigating data tables with and without correct header mark-up varies.

- 

 JAWS has many keyboard shortcuts to navigate between data cells and read associated header information. The default behavior for JAWS with version 12 and later is to read only headers that have been properly marked as headers by the author of a table. 
- 

 Window-Eyes has different customization options for row and column announcement: both column and row headers, just column or just row headers, just the header that changes, and even defining a specific row or column to compensate for missing markup. For example, "R 1, C 1" would be the first row and column of the table. 
- 

 VoiceOver announces column headers when traversing a table horizontally. It does not currently read row headers even when they are marked up, though it will identify the row number. 
- 

 NVDA has shortcuts for moving between table cells horizontally or vertically, reading the header that changes when navigating. When moving through data cells vertically, NVDA (2011.3 with Firefox 11) will read the first cell of a row even when it is not marked up as header. However, when moving through data cells horizontally, it will only read out the cells in the first row as column headers if they are correctly marked up.