---
source: wai-wcag-understanding
path: content/change-on-request.html
type: general
---

Understanding Success Criterion 3.2.5: Change on Request

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.2.5:Change on Request (Level AAA) 

[Changes of context](#dfn-changes-of-context) are initiated only by user request or a [mechanism](#dfn-mechanism) is available to turn off such changes. 
## Intent

The intent of this Success Criterion is to encourage design of Web content that gives users full control of changes of context. This Success Criterion aims to eliminate potential confusion that may be caused by unexpected changes of context such as automatic launching of new windows, automatic submission of forms after selecting an item from a list, etcetera. Such unexpected changes of context may cause difficulties for people with motor impairments, people with low vision, people who are blind, and people with certain cognitive limitations. 

Some types of change of context are not disruptive to some users, or actively benefit some users. For example, single-switch users rely on context changes that are animated by the system, and the preferences of low-vision users may vary depending on how much of the content they can see at once and how much of the session structure they can retain in working memory. Some types of content, such as slide shows, require the ability to change context in order to provide the intended user experience. Content that initiates changes of context automatically only when user preferences allow can conform to this Success Criterion. Note

It is possible for more than one change of context to occur simultaneously. For example, clicking on a link which automatically opens a new window is an example of two separate changes of context related to the change in content and to the change in the viewport (window). The change in the content in this case is initiated by user request when they click on the link, but unless the user can be aware that the link will open in a new window then that change of context cannot be regarded as user-initiated. 
## Benefits

- 

Individuals who are unable to detect changes of context or may not realize that the context has changed are less likely to become disoriented while navigating a site. For example: 

  - individuals who are blind or have low vision may have difficulty knowing when a visual context change has occurred, such as a new window popping up. In this case, warning users of context changes in advance minimizes confusion when the user discovers that the back button no longer behaves as expected. 

- Some individuals with low vision, with reading and intellectual disabilities, and who have difficulty interpreting visual cues may benefit from additional cues in order to detect changes of context. 
- People with certain **cognitive limitations** do not get confused if automatic redirects are performed by the Web server instead of the browser. 

## Examples

- 

**an "update now" button**

 Instead of automatically updating the content, the author provides an "Update now" button that requests a refresh of the content. 
- 

**An automatic redirection**

A user is automatically redirected from an old page to a new page in such a way that he or she never realizes the redirect has occurred. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Use standard redirects: don't break the back button!](https://www.w3.org/QA/Tips/reback) (W3C QA Tip). 
- [HTTP/1.1 Status Code Definitions: Redirection 3xx](https://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html#sec10.3). 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

Select the situation below that matches your content. Each situation includes techniques or combinations of techniques that are known and documented to be sufficient for that situation. 
#### Situation A: If the Web page allows automatic updates:

1. [G76: Providing a mechanism to request an update of the content instead of updating automatically](/techniques/general/G76)

#### Situation B: If automatic redirects are possible:

1. [SVR1: Implementing automatic redirects on the server side instead of on the client side](/techniques/server-side-script/SVR1)
2. 

[G110: Using an instant client-side redirect](/techniques/general/G110) using one of the following techniques: 

  - [H76: Using meta refresh to create an instant client-side redirect](/techniques/html/H76)

#### Situation C: If the Web page uses pop-up windows:

1. 

Including pop-up windows using one of the following techniques: 

  - [H83: Using the target attribute to open a new window on user request and indicating this in link text](/techniques/html/H83)
  - [SCR24: Using progressive enhancement to open new windows on user request](/techniques/client-side-script/SCR24)

#### Situation D: If using an onchange event on a select element:

1. [SCR19: Using an onchange event on a select element without causing a change of context](/techniques/client-side-script/SCR19)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [G200: Opening new windows and tabs from a link only when necessary](/techniques/general/G200)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F60: Failure of Success Criterion 3.2.5 due to launching a new window when a user enters text into an input field](/techniques/failures/F60)
- [F61: Failure of Success Criterion 3.2.5 due to complete change of main content through an automatic update that the user cannot disable from within the content](/techniques/failures/F61)
- [F9: Failure of Success Criterion 3.2.5 due to changing the context when the user removes focus from a form element](/techniques/failures/F9)
- [F22: Failure of Success Criterion 3.2.5 due to opening windows that are not requested by the user](/techniques/failures/F22)
- [F52: Failure of Success Criterion 3.2.1 and 3.2.5 due to opening a new window as soon as a new page is loaded](/techniques/failures/F52)
- [F40: Failure due to using meta redirect with a time limit ](/techniques/failures/F40)
- [F41: Failure of Success Criterion 2.2.1, 2.2.4, and 3.2.5 due to using meta refresh to reload the page](/techniques/failures/F41)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)