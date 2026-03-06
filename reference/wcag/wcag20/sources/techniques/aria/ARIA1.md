---
source: wcag
path: wcag20/sources/techniques/aria/ARIA1.xml
type: technique
---

Using the aria-describedby property to provide a descriptive label for user interface controls

Technologies that support Accessible Rich Internet Applications (WAI-ARIA). 

See  for general information on user agent support.

IE 8 only supports aria-labelledby with a single id value and it partially supports aria-describedby.

The purpose of this technique is to demonstrate how to use the WAI-ARIA aria-describedby property to provide programmatically determined, descriptive information about a user interface element. The aria-describedby property may be used to attach descriptive information to one or more elements through the use of an id reference list. The id reference list contains one or more unique element ids. 

Refer to Supporting ARIA in XHTML and HTML 4.01 for information on how to provide WAI-ARIA States and Properties with XHTML and HTML. WAI-ARIA States and Properties is compatible with other languages as well; refer to documentation in those languages. 

The aria-describedby property is not designed to reference descriptions on an external resource — since it is an ID, it must reference an element in the same DOM document.Using aria-describedby property to describe a Close button's action

A button that functions as a 'close' button on a dialog is described elsewhere in the document. The aria-describedby property is used to associate the description with the link.X ... Closing this window will discard any information entered and return you back to the main page

Working example: Example 1Using aria-describedby to associate instructions with form fields

Sample form field using aria-describedby to associate instructions with form fields while there is a form label.First name

A bit of instructions for this field linked with aria-describedby. Using aria-describedby property to provide more detailed information about the button

Select the font faces and sizes to be used on this pageFonts

Select the colors to be used on this pageColors

Customize the layout and styles used on this pageCustomizeUsing aria-describedby to associate tooltips with form fields

The following code snippet shows how to use aria-describedby and the onfocus="tooltipShow() function to display the tooltip when focus is placed on an element.inline: Tooltip Example 1 ... 
# Tooltip Example 1

## Create Account
First Name:Your first name is optional. XHTML

This example is coded in XHTML with a MIME type of application/xhtml+xml. This MIME type is not supported in all user agents. The aria-describedby property is added directly into the XHTML markup, and no additional scripting is needed. `Demonstration of aria-describedby property

The buttons on this page use the Accessible Rich Internet Applications aria-describedby property to provide more detailed information about the button action

Select the font faces and sizes to be used on this page Fonts 

Select the colors to be used on this page Colors 

Customize the layout and styles used on this page Customize `HTML

This example uses scripting to add an aria-describedby property to buttons on a page. The example creates a buttonIds array variable to hold the ids of the elements that contain description text. The setDescribedBy() function is called from the onload event of the window object. 

The setDescribedBy() function loops through all of the button elements and calls setAttribute() on each button element to set the aria-describedby property. Each button's aria-describedby property is set to the id of the element containing its descriptive text. 

Using a user agent and/or assistive technology which supports WAI-ARIA, the description will be provided when the user interface controls receive focus. `Demonstration of aria-describedby property

The buttons on this page use the Accessible Rich Internet Applications aria-describedby property to provide more detailed information about the button action. 

Select the font faces and sizes to be used on this page Fonts 

Select the colors to be used on this page Colors 

Customize the layout and styles used on this page Customize `

WAI-ARIA Overview

WAI-ARIA Authoring Practices Guide

HTML to Platform Accessibility APIs Implementation Guide: Accessible Name and Description Calculation

Using the aria-describedby attribute (MDN)

Using WAI-ARIA in HTML

Check that there is a user interface control having an aria-describedby attribute that references one or more elements via unique id.

Check that the referenced element or elements provide additional information about the user interface control.

Checks #1 and #2 are true.