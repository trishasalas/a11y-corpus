---
source: wai-wcag-understanding
path: content/accessible-authentication-no-exception.html
type: general
---

Understanding Success Criterion 3.3.8: Accessible Authentication (No Exception)

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.3.8:Accessible Authentication (No Exception) (Level AAA) 

For each step in an authentication process that relies on a [cognitive function test](#dfn-cognitive-function-test), at least one other authentication method is available that does not rely on a cognitive function test, or a mechanism is available to assist the user in completing the cognitive function test. 
## Status

This understanding document is part of the [**draft** WCAG 2.2 content](https://w3c.github.io/wcag/guidelines/22/). It may change or be removed before the final WCAG 2.2 is published. 
## Intent

The purpose of this success criterion is to ensure there is an accessible, easy-to-use, and secure method to log in and access content. This criterion is the same as [Accessible Authentication](accessible-authentication) but without the exceptions for common objects and user-provided content. 

The scenarios where the two exceptions might apply are authentication mechanisms which:

- display a selection of images, and the user must choose which image they provided;
- display a selection of items as text, and the user must choose which they had provided;
- display a selection of images, and the user must choose the images which contain a common object such as a car. 

## Benefits

The benefits of this success criterion are similar to Accessible Authentication.

People with cognitive issues relating to memory, reading (e.g. dyslexia), numbers (e.g. dyscalculia), or perception-processing limitations will be able to authenticate irrespective of the level of their cognitive abilities. 
## Examples

The examples of this success criterion are similar to Accessible Authentication.

- A web site uses a properly marked up username (or email) and password fields as the login authentication (meeting [Success Criterion 1.3.5 Input Purpose](identify-input-purpose) and [Success Criterion 4.1.2: Name, Role, Value](name-role-value)). The user's browser or integrated 3rd party password manager extension can identify the purpose of the inputs and automatically fill in the username and password. 
- A web site does not block paste functionality. The user is able to use a 3rd party password manager to store credentials, copy them, and paste them directly into a login form. 
- A web site uses WebAuthn so the user can authenticate with their device instead of username/password. The user's device could use any available modality. Common methods on laptops and phones are facial-scan, fingerprint, and pin number. The web site is not enforcing any particular use, it is assumed a user will setup a method that suits them. 
- A web site offers the ability to login with a 3rd party provider using the OAuth method.
- A web site that requires 2-factor authentication allows for multiple options for the 2nd factor, including a USB-based method where the user simply presses a button to enter a time-based token. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G218: Email link authentication](/techniques/general/G218)
2.  @@ Providing a properly marked up email and password inputs. 
3.  @@ Providing WebAuthn as an alternative to username/password. 
4.  @@ Providing a 3rd party login using oAuth. 
5.  @@ Using two techniques to provide 2 factor authentication. 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)