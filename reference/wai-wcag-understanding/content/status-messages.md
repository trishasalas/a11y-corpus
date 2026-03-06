---
source: wai-wcag-understanding
path: content/status-messages.html
type: general
---

Understanding Success Criterion 4.1.3: Status Messages

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 4.1.3:Status Messages (Level AA) 

In content implemented using markup languages, [status messages](#dfn-status-message) can be [programmatically determined](#dfn-programmatically-determined) through [role](#dfn-role) or properties such that they can be presented to the user by [assistive technologies](#dfn-assistive-technology) without receiving focus. 
## Intent

The intent of this Success Criterion is to make users aware of important changes in content that are not given focus, and to do so in a way that doesn't unnecessarily interrupt their work. 

The intended beneficiaries are blind and low vision users of assistive technologies with screen reader capabilities. An additional benefit is that assistive technologies for users with cognitive disabilities may achieve an alternative means of indicating (or even delaying or supressing) status messages, as preferred by the user. 

The scope of this Success Criterion is specific to changes in content that involve status messages. A [status message](#dfn-status-message) is a defined term in WCAG. There are two main criteria that determine whether something meets the definition of a status message: 

1.  the message provides information to the user on the success or results of an action, on the waiting state of an application, on the progress of a process, or on the existence of errors;
2.  the message is not delivered via a change in context.

Information can be added to pages which does not meet the definition of a status message. For example, the list of results obtained from a search are not considered a status update and thus are not covered by this Success Criterion. However, brief text messages displayed *about* the completion or status of the search, such as "Searching...", "18 results returned" or "No results returned" would be status updates if they do not take focus. Examples of status messages are given in the section titled [Status Message Examples](#status-examples) below. 

This Success Criterion specifically addresses scenarios where new content is added to the page without changing the user's context. [Changes of context](#dfn-changes-of-context), by their nature, interrupt the user by taking focus. They are already surfaced by assistive technologies, and so have already met the goal to alert the user to new content. As such, messages that involve changes of context do not need to be considered and are not within the scope of this Success Criterion. Examples of scenarios that add new content by changing the context are given in the section titled [Examples of Changes That Are Not Status Messages](#excepted-examples) below. 
## Benefits

- When appropriate roles or properties are assigned to status messages, the new content is spoken by screen readers in such a way as to assist blind and low vision users. Most sighted users can observe text peripherally added to the viewport. Such content provides additional information without affecting the user's current point of regard. The ability of an assistive technology to announce such new important text content allows more users to benefit from an awareness of the information in an equivalent manner. 
- Assigning proper roles or properties to status messages provides possible future uses and personalization opportunities, such as the potential to be exploited by assistive technologies created for users with some cognitive disabilities. Where page authors elect to design additions to the screen which do *not* change the user's context (i.e., take focus), the information is arguably of less importance than something presented using a modal dialog, which must be acknowledged by the user. As such, depending on the user's preferences, an assistive technology may choose to delay, suppress, or transform such messages so a user is not unnecessarily interrupted; or conversely the assistive technology may highlight such messages where the user finds it optimal to do so. 

## Examples

### Status Message Examples

1. After a user presses a Search button, the page content is updated to include the results of the search, which are displayed in a section below the Search button. The change to content also includes the message "5 results returned" near the top of this new content. This text is given an appropriate role for a status message. A screen reader announces, "Five results returned". 
2. After a user presses an Add to Shopping Cart button, a section of content near the Shopping Cart icon adds the text "5 items". A screen reader announces "Five items" or "Shopping cart, five items". 
3. After a user enters incorrect text in an input called Postal Code, a message appears above the input reading "Invalid entry". The screen reader announces, "Invalid entry" or "Postal code, invalid entry". 
4. After a user activates a process, an icon symbolizing 'busy' appears on the screen. The screen reader announces "application busy". 
5. An application displays a progressbar to indicate the status of an upgrade. The element is assigned a suitable role. The screen reader provides intermittent announcements of the progress. 
6. After a user submits a form, text is added to the existing form which reads, "Your form was successfully submitted." The screen reader announces the same message. 
7. After a user unsuccessfully fills in a form because some of the data is in the incorrect format, text is added to the existing form which reads "5 errors on page". The screen reader announces the same message. 
8. After a user puts a photo in an album in an online photo app, a [snackbar ](https://material.io/design/components/snackbars.html#) displays the message "Saved in 'Wedding' album", which is also read by a screen reader. 

### Examples of Status Messages that Do Not Add New Text to the Screen

This Success Criterion was intentionally worded to apply primarily when visible text is added to (or becomes visible on) the page. The reason for this is that where new text is displayed, it is intended to be visible to all users. By providing a programmatic means of ensuring the text is also surfaced through assistive technologies, the Success Criterion provides the same information to users who cannot or may not see it. However, not all changes to content involve the addition of text to the screen. The following are all considerations relevant to this Success Criterion: 

- Non-displayed text specific to AT users;
- Modification of status text;
- Removal of status text; and
- Non-textual status content, such as images.

#### Non-displayed text specific to AT users

There may be cases where the addition of visible text does not by itself convey sufficient information to the user of assistive technology. For example, the proximity of new content to other pieces of information on the screen may provide a visual context that is lacking in the text alone. 

In such cases, authors may wish to designate additional content for inclusion in the status message, including non-displayed text which can be provided to the assistive technologies, for added context. Important considerations regarding the appropriate use of such techniques are further discussed in the Sufficient Techniques. 
#### Modification of status text

If a status message persists on the page, modifications to this text are usually equivalent to a new status message. An example would be a shopping cart which updates text from reading "0 items" to "3 items". Typical methods of writing such changes in the page content result in the entire modified text string being considered a new change, and thus read by assistive technologies. However, where only the number in this string was coded as an updated chunk of content, the resulting experience for screen reader users could be to only hear "three", which may not be sufficient information to provide context for the user. In such situations, marking the entire "3 items" string as the status text would normally be a better solution. See Sufficient Techniques for more discussion, including the use of `aria-atomic`. In this case it would also be a courtesy to add offscreen text such as "in shopping cart" to the message. 
#### Removal of status text

In situations where status text is entirely removed, its absence may itself convey information about the status. The most obvious example of this is where a message is displayed that the system is "busy" or "waiting". For a sighted user, when this text disappears, it is normally an indication that the state is now available. However non-sighted users would be unaware of this change, unless the end of the waiting state results in a change of context for the user. Where updating the visible message (e.g., to "system available") is not feasible, the use of a non-visible status message, such as "system available", ensures equivalent status information is provided. See Sufficient Techniques for more discussion. 
#### Non-textual status content

Changes in content are not restricted to text changes. Where an icon or sound indicates a status message, this information will be surfaced by the screen reader through a combination of two things: 1) existing WCAG requirements governing text alternatives (under SC 1.1.1 Non-Text Content), and 2) the requirement of this current Success Criterion to supply an appropriate role. 
### Examples of Changes That Are Not Status Messages

The following examples identify situations where no additional author action is necessary. All cases are excepted from this Success Criterion since they do not meet the definition of "status messages." 

- 

An author displays an error message in a dialog.

Since the dialog takes focus, it is defined as a change of context and does not meet the definition of a status message. As a result of taking focus, the new change of context is already announced by the screen reader, and thus does not need to be included in the scope of this Success Criterion. 
- 

Content is exposed or hidden when a user interacts with a user interface component, for example expanding components such as a menu, select, accordion or tree, or selecting a different tab item in a tablist. 

None of the resulting changes to content meet the definition of status messages. Further, all components that meet the definition of a user interface component already have requirements specified under [4.1.2 Name, Role, Value](name-role-value), including the need to make notifications of changes to values and states available to user agents, including assistive technologies. As a result, changes in state, such as "expanded" or "collapsed," would be announced by the screen reader, and thus the user would be alerted to the 'addition' or 'removal' of content. As such, such content does not need to be addressed by this Success Criterion. 
- 

After a user completes a survey question which indicates they are unhappy, a series of new questions are added to the page about customer satisfaction. 

The new inputs do not meet the definition of status message. They do not "provide information to the user on the success or results of an action, on the waiting state of an application, on the progress of a process or on the existence of errors," and so are not required to meet this Success Criterion. Note

Creating a status message about these questions being added, or notifying the user in advance that content changes may take place based on the user's response, are best practices but are not requirements in this scenario. 

### Other uses of live regions or alerts

Live regions and alerts can be usefully applied in many situations where a change of content takes place which does not constitute a status message, as defined in this Success Criterion. However, there is a risk of making an application too "chatty" for a screen reader user. User testing should be carried out to ensure the appropriate level of feedback is achieved. The Advisory Techniques provide examples of how alerts or live regions can enhance the user experience. Note

The purpose of this success criterion is not to force authors to generate new status messages. Its intent is to ensure that when status messages *are* displayed, they are programmatically identified in a way that allows assistive technologies to present them to the user. 
## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

Select the situation below that matches your content. Each situation includes techniques or combinations of techniques that are known and documented to be sufficient for that situation. 
#### Situation A: If a status message advises on the success or results of an action, or the state of an application: 

- [ARIA22: Using role=status to present status messages](/techniques/aria/ARIA22) in combination with any of the following: 

  - [G199: Providing success feedback when data is submitted successfully](/techniques/general/G199)

#### Situation B: If a status message conveys a suggestion, or a warning on the existence of an error: 

- [ARIA19: Using ARIA role=alert or Live Regions to Identify Errors](/techniques/aria/ARIA19) in combination with any of the following: 

  - [G83: Providing text descriptions to identify required fields that were not completed](/techniques/general/G83)
  - [G84: Providing a text description when the user provides information that is not in the list of allowed values](/techniques/general/G84)
  - [G85: Providing a text description when user input falls outside the required format or values](/techniques/general/G85)
  - [G177: Providing suggested correction text](/techniques/general/G177)
  - [G194: Providing spell checking and suggestions for text input](/techniques/general/G194)

Note

Not all examples in the preceding general techniques use status messages to convey warnings or errors to users. A role of "alert" is only necessary where a change of context does *not* take place. 
#### Situation C: If a status message conveys information on the progress of a process:

- [ARIA23: Using role=log to identify sequential information updates](/techniques/aria/ARIA23)
- Using `role="progressbar"` (future link) 
- [ARIA22: Using role=status to present status messages](/techniques/aria/ARIA22) in combination with [G193: Providing help by an assistant in the Web page](/techniques/general/G193)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- Using aria-live regions with chat clients (future link)
- Using aria-live regions to support [1.4.13 Content on Hover or Focus](https://www.w3.org/WAI/WCAG21/Understanding/content-on-hover-or-focus.html) (future link) 
- Using `role="marquee"` (future link) 
- Using `role="timer"` (future link) 
- Where appropriate, moving focus to new content with [ARIA18: Using aria-alertdialog to Identify Errors](/techniques/aria/ARIA18)
- Supporting personalization with [SCR14: Using scripts to make nonessential alerts optional](/techniques/client-side-script/SCR14)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F103: Failure of Success Criterion 4.1.3 due to providing status messages that cannot be programmatically determined through role or properties](/techniques/failures/F103)
- Using `role="alert"` or `aria-live="assertive"` on content which is not important and time-sensitive (future link) 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)