---
source: wcag-eo
path: understanding/20/name-role-value.html
type: general
---

Understanding Name, Role, Value
# Understanding Name, Role, Value

## Intent of Name, Role, Value

The intent of this Success Criterion is to ensure that Assistive Technologies (AT) can gather information about, activate(or set) and keep up to date on the status of user interface controls in the content. 

When standard controls from accessible technologies are used, this process is straightforward. If the user interface elements are used according to specification the conditions of this provision will be met. (See examples of Success Criterion 4.1.2 below) 

If custom controls are created, however, or interface elements are programmed (in code or script) to have a different role and/or function than usual, then additional measures need to be taken to ensure that the controls provide important information to assistive technologies and allow themselves to be controlled by assistive technologies. 

A particularly important state of a user interface control is whether or not it has focus. The focus state of a control can be programmatically determined, and notifications about change of focus are sent to user agents and assistive technology. Other examples of user interface control state are whether or not a checkbox or radio button has been selected, or whether or not a collapsible tree or list node is expanded or collapsed. 

Success Criterion 4.1.2 requires a programmatically determinable name for all user interface components. Names may be visible or invisible. Occasionally, the name must be visible, in which case it is identified as a label. Refer to the definition of name and label in the glossary for more information. 
## Benefits of Name, Role, Value

- Providing role, state, and value information on all user interface components enables compatibility with assistive technology, such as screen readers, screen magnifiers, and speech recognition software, used by people with disabilities. 

## Examples of Name, Role, Value

- 

**Accessible APIs **

A Java applet uses the accessibility API defined by the language. 

## Resources for Name, Role, Value

- [Dynamic Accessible Web Content Roadmap](https://www.w3.org/WAI/PF/roadmap/)
- [Role Taxonomy for Accessible Adaptable Applications](https://www.w3.org/WAI/PF/GUI/)
- [States and Adaptable Properties Module](https://www.w3.org/WAI/PF/adaptable/)
- [Microsoft Active Accessibility, Version 2.0](https://msdn.microsoft.com/en-us/library/ms697707.aspx)
- [Adobe Flash accessibility design guidelines](http://www.adobe.com/accessibility.htmlproducts/flash/best-practices.html)

## Techniques for Name, Role, Value

### Sufficient Techniques for Name, Role, Value

#### Situation A: If using a standard user interface component in a markup language (e.g., HTML): 

1. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA14)
2. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA16)
3. 

[Using markup features to expose the name and role, allow user-settable properties to be directly set, and provide notification of changes ](https://www.w3.org/WAI/WCAG21/Techniques/general/G108) using technology-specific techniques below: 

  - [Using HTML form controls and links](https://www.w3.org/WAI/WCAG21/Techniques/html/H91)
  - [Using label elements to associate text labels with form controls](https://www.w3.org/WAI/WCAG21/Techniques/html/H44)
  - [Using the title attribute of the frame element](https://www.w3.org/WAI/WCAG21/Techniques/html/H64)
  - [Using the title attribute to identify form controls when the label element cannot be used ](https://www.w3.org/WAI/WCAG21/Techniques/html/H65)
  - [Using (X)HTML according to spec](https://www.w3.org/WAI/WCAG21/Techniques/html/H88)

#### Situation B: If using script or code to re-purpose a standard user interface component in a markup language: 

1. 

Exposing the names and roles, allowing user-settable properties to be directly set, and providing notification of changes using one of the following techniques: 

  - [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA16)

#### Situation C: If using a standard user interface component in a programming technology:

1. 

[Using the accessibility API features of a technology to expose the names and roles, allow user-settable properties to be directly set, and provide notification of changes ](https://www.w3.org/WAI/WCAG21/Techniques/general/G135) using technology-specific techniques below: 

  - [Using auto labeling to associate text labels with form controls](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH32)
  - [Setting the label property for form components](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH29)
  - [Specifying accessible names for image buttons](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH30)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF10)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF12)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL26)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL32)

#### Situation D: If creating your own user interface component in a programming language:

1. 

[Creating components using a technology that supports the accessibility API features of the platforms on which the user agents will be run to expose the names and roles, allow user-settable properties to be directly set, and provide notification of changes ](https://www.w3.org/WAI/WCAG21/Techniques/general/G10) using technology-specific techniques below: 

  - [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA4)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA5)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA16)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL6)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL18)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL20)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL30)

### Additional Techniques (Advisory) for Name, Role, Value

### Failures for Name, Role, Value

- 

[Failure due to using script to make div or span a user interface control in HTML](https://www.w3.org/WAI/WCAG21/Techniques/failures/F59)

This failure may be solved in the future using DHTML roadmap techniques. 
- [Failure due to implementing custom controls that do not use an accessibility API](https://www.w3.org/WAI/WCAG21/Techniques/failures/F15)
- [Failure due to not updating text alternatives when changes to non-text content occur](https://www.w3.org/WAI/WCAG21/Techniques/failures/F20)
- [Failure of 1.3.1 and 4.1.2 due to the association of label and user interface controls not being programmatically determinable ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F68)
- [Failure of Success Criterion 4.1.2 due to the focus state of a user interface component not being programmatically determinable or no notification of change of focus state available ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F79)
- [Failure of Success Criterion 4.1.2 due to not providing names for each part of a multi-part form field, such as a US telephone number ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F86)
- [Failure of 2.4.4 due to using null alt on an image where the image is the only content in a link ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F89)