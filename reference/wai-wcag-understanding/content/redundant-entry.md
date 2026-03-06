---
source: wai-wcag-understanding
path: content/redundant-entry.html
type: general
---

Understanding Success Criterion 3.3.9: Redundant Entry

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.3.9:Redundant Entry (Level A) 

Information previously entered by or provided to the user that is required to be entered again in the same [process](#dfn-process) is either: 

- auto-populated, or
- available for the user to select.

Except when:

- re-entering the information is [essential](#dfn-essential), 
- the information is required to ensure the security of the content, or
- previously entered information is no longer valid.

Are there issues storing the data so a user can access it in subsequent steps?

Are there broader exceptions needed than essential? E.g. for mandated or required information re-entry. 
## Status

This understanding document is part of the [**draft** WCAG 2.2 content](https://w3c.github.io/wcag/guidelines/22/). It may change or be removed before the final WCAG 2.2 is published. 
## Intent

The intent of this Success Criterion is to ensure that users can successfully navigate multi-step processes. It reduces cognitive effort where information is asked for more than once during steps in a process. It also reduces the need to recall information provided in a previous step. 

Information that is required to be remembered for input can pose a significant barrier to users with cognitive or memory difficulties. All users experience a natural gradual mental fatigue as they proceed through steps in a process. This fatigue is accelerated by the stress of recalling information from short-term working memory. Users with learning, and cognitive disabilities are highly susceptible to mental fatigue. 

Requiring people to recall information already entered in the previous steps can cause them to give up or enter incorrect information. The autocomplete feature of browsers is not considered sufficient because it is the content (the web site) that needs to provide the stored information for a redundant entry, or avoid asking for the same information again. 

This Success Criterion does not add a requirement to remember information between sessions. A [process](#dfn-process) is defined on the basis of an activity and is not applicable when a user returns after closing a session or navigating away. However, a process can run across different domains, so if a check-out process includes a 3rd party payment provider, that would be in scope. 

The term "available to select" is not prescriptive. The term allows authors to develop techniques where auto-population is not possible. It can include allowing the user to: 

- select and populate a field, including from a drop-down;
- select text from the page and copy it into an input;
- tick a checkbox to populate inputs with the same values as previously entered (e.g., my billing address is the same as my shipping address). 

This Success Criterion does not apply if data is provide by the user with a different method, such as uploading a resume in a document format. 

This Success Criterion does not impact [Accessible Authentication](accessible-authentication.html), for which allowing auto-filling of passwords is a sufficient technique. In that case the filling is performed by the user's browser. Redundant Entry is asking for the website content to make the previous entry available, but not between sessions or for essential purposes such as asking for a password. 

There are exceptions for:

- Essential uses of input re-entry for things like memory games which would be invalidated if the previous answers were supplied. 
- Security measures such as preventing a password string from being shown or copied. When creating a password, it should be a unique and complex string and therefore cannot be validated by the author. If the system requires the user to manually create a password that is not displayed, having users re-validate their new string is allowed as an exception. 
- When the previously entered information is no longer valid, it can be requested that the user enter that information again. 

## Benefits

- Users with cognitive disabilities experience short-term, working memory difficulty. Not having to repeatedly remember particular information reduces stress and the likelihood of mistakes. 
- Users who experience difficulty forming new memories, recalling information, and other functions related to cognition can complete processes without having to unnecessarily rely on their memory. 
- Users with mobility impairments, for example using switch control or voice input, benefit from a reduced need for text entry. 

## Examples

- A form requests the user’s corporate identification number (ID) in the first step of a process to purchase a new computer. In the 3rd step the user is asked to confirm that the computer will belong to the user (rather than a colleague), and re-shows the ID. It allows the user to change the ID, but defaults to the previously entered one. 
- A form on an e-commerce website allows the user to confirm that the billing address and delivery address are the same address. 
- A search results page pre-fills the search input with the previously entered search term in the same process. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

- [G221: Provide data from a previous step in a process](/techniques/general/G221)
- @@@ Not requesting the same information twice in multiple steps.
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)