---
source: wcag-eo
path: wcag20/sources/techniques/client-side-script/SCR32.xml
type: general
---

Providing client-side validation and adding error text via the DOM

Script used with HTML or XHTML.

The objective of this technique is to demonstrate the display of an error message when client side validation of a form field has failed. Anchor elements are used to display the error messages in a list and are inserted above the fields to be validated. Anchor elements are used in the error messages so that focus can be placed on the error message(s), drawing the user's attention to it. The href of the anchor elements contain an in-page link which references the fields where error(s) have been found. 

In a deployed application, if Javascript is turned off, client side validation will not occur. Therefore, this technique would only be sufficient in situations where scripting is relied upon for conformance or when server side validation techniques are also used to catch any errors and return the page with information about the fields with errors. 

This example validates required fields as well as fields where a specific format is required. When an error is identified, the script inserts a list of error messages into the DOM and moves focus to them.

HTML and Javascript code 

Here is the HTML for the example form: `Form Validation
# Form Validation

The following form is validated before being submitted if scripting is available, otherwise the form is validated on the server. All fields are required, except those marked optional. If errors are found in the submission, the form is cancelled and a list of errors is displayed at the top of the form.

 Please enter your details below. 
## Validating Form
Personal Details

Please enter your forename

Please enter your age

Please enter your email address

## Second Form
Second Form Details

Enter a suggestion

Please enter your email address (optional)

Please rate this suggestion

Enter some jibberish (optional)

`

Here is the Javascript which performs the validation and inserts the error messages: ` window.onload = initialise; function initialise() { var objForms = document.getElementsByTagName('form'); var iCounter; // Attach an event handler for each form for (iCounter=0; iCounter 0) { // If not valid, display error messages objError = objForm.getElementsByTagName('div'); // Look for existing errors for (iCounter=0; iCounter 0) { objAnchor.id = strErrorID; } // Use the label prompt for the error message objAnchor.appendChild(document.createTextNode(strError)); // Add keyboard and mouse events to set focus to the form control objAnchor.onclick = function(event){return focusFormField(this, event);}; objAnchor.onkeypress = function(event){return focusFormField(this, event);}; objListItem.appendChild(objAnchor); objList.appendChild(objListItem); } function focusFormField(objAnchor, objEvent) { var strFormField, objForm; // Allow keyboard navigation over links if (objEvent && objEvent.type == 'keypress') { if (objEvent.keyCode != 13 && objEvent.keyCode != 32) { return true; } } // set focus to the form control strFormField = objAnchor.href.match(/[^#]\w*$/); objForm = getForm(strFormField); objForm[strFormField].focus(); return false; } // Function to return the form element from a given form field name function getForm(strField) { var objElement = document.getElementById(strField); // Find the appropriate form do { objElement = objElement.parentNode; } while (!objElement.tagName.match(/form/i) && objElement.parentNode); return objElement; } // Function to log the error in a list function logError(objField, objLabel, objList, strErrorID) { var iCounter, strError; // Search the label for the error prompt for (iCounter=0; iCounter

Working example of this technique implemented using PHP, Javascript, CSS and XHTML: Form Validation Example.

Create error messages using anchor tags and appropriate scripting via the technique above. 

Load the page.

Enter a valid value in the field(s) associated with an error message and verify that no error messages are displayed. 

Enter an invalid value in the field(s) associated with an error message and verify that the correct error message for the field is displayed. 

Verify that the error messages receive focus.

Enter a valid value in the field(s) associated with the displayed error message and verify that the error message is removed. 

Repeat for all fields with associated error messages created via anchor tags. 

It is recommended that you also run the above procedure using an assistive technology. 

Checks #2, #3, #4, and #5 are all true.