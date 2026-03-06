---
source: ctaur
path: index.html
type: general
---

Collaboration Tools Accessibility User Requirements

This document outlines various accessibility-related user needs and requirements for both synchronous and asynchronous web-based collaboration tools based on various collaborative engagement scenarios. These tools typically include one or more specific collaborative features such as content editing by multiple authors, support for comments annotations, and revision control in real-time synchronous sessions, or asynchronously. Asynchronous tools are more commonly known as revision control systems rather than collaboration tools though their functionality is otherwise very similar. The Cloud-based office application suites from Google and Microsoft are well-known examples of synchronous, real-time collaboration tools, though they also support asynchronous collaboration. Web tools built on git are well-known examples of asynchronous collaboration tools.

The accessibility user needs and requirements described in this document may be implemented in the collaboration tool itself, or in an assistive technology application such as a screen reader or screen magnifier. Widely used desktop applications such as word processors and spread sheets also commonly support collaboration features. We take a holistic approach to give foremost priority to the user's perspective, leading to the identification of features and solutions that may be implemented by different components of the software stack involved in performing a collaborative task.

Although the user needs and requirements identified in this document *are non-normative*, they may influence the development of future accessibility guidelines, normative technical specifications, or features of collaboration tools and assistive technologies. They are relevant to software developers who contribute to the collaborative experience.
## Introduction

### What are collaboration tools?

For the purposes of this document, a collaboration tool is any software that supports features designed to facilitate the interactive creation, editing or annotation of content by multiple contributors, whether working in simultaneous collaboration or asynchronously. Examples of collaboration tools include

- A Web-based text editor or word processor that enables multiple authors to edit content simultaneously while discussing their edits during a Real Time Communications (RTC) teleconference, with each contributor's changes being integrated into the resulting text and propagated in real time to the collaborators.
- A Web-based text editor or word processor that enables multiple authors to edit content asynchronously over many days and week, with each contributor's changes being integrated into the resulting text and propagated on next load to the collaborators.
- A tool that enables Web pages to be annotated with comments that are automatically made available to other users of the annotation service who access the same pages with suitable software. The software may be included in a user agent, or it may be supplied as an extension.
- An Integrated Development Environment (IDE) that supports the collaborative editing of program source code in real time or asynchronously.
- A wiki that supports version control, for example by enabling authors to revert to prior versions of a page or to view the differences between two versions.
- A midi or audio editing application that allows real-time synchronous or asynchronous audio content editing. Collaborators hear edited content on demand during a teleconference editing session or on content refresh when editing asynchronously.

### Our scope: distinctive features of collaboration tools

This document focuses on features unique to collaboration tools, rather than features which they share with other Web applications. Most especially this document avoids discussion of features applicable to software in general. However, any software that provides one or more of the features enumerated here may benefit from the user needs and corresponding requirements elaborated in the sections that follow.

The distinctive capabilities of collaboration tools are illustrated by the examples described in the section: [](#collaboration-tools). It is important to consider how these features are manifested in the tool's user interface. From this perspective, the distinguishing features may be described as follows.

**Real-time and asynchronous co-editing**
: A feature enabling multiple authors to edit the same content simultaneously or over days, weeks, months, and years. In synchronous co-editing, the changes introduced by different authors in real-time are combined almost immediately, using algorithms such as operational transformation [[concurrency-control]]. The combined changes are then made immediately visible in all of the participating authors' editing sessions. The effect is that each author may perceive in real time 

- Edits proposed by collaborators,
- The location of other editors' focus within content.
 Asynchronous edits, on the other hand, are made visible on document reload.

**Annotation of content with comments**
: Some tools enable users to associate comments with parts of the content that is being read or edited. In systems such as word processors, replying to comments is supported, allowing threads of discussion to be associated with parts of a document.

**Comparing revisions**
: Some systems can display the differences between revisions of content for purposes of comparison.

**Suggested changes**
: Some word processors can show changes (insertions, deletions, and formatting-related modifications) made by collaborators, which an editor can choose to accept or reject. These revisions are sometimes referred to as suggested changes or tracked changes. Each change may be accompanied by metadata, for example the identity of the author who made the change, and a time stamp.

**Access controls**
: Some collaborative environments support *access controls*, allowing restrictions to be imposed on modification of part or all of the content. Permission to modify content may be granted on a granular basis to specific individuals or to groups of users. For example, in a collaborative tool for creating fillable forms, some users may only be allowed to change the values of input fields (i.e., to complete a form), whereas others may be free to edit any aspect of the document, including the addition, deletion, and rearrangement of form fields.

Collaboration tools differ widely in the nature of content that may be edited. They also differ widely in the user interfaces presented to users. For example:

- Word processors typically provide a [what you see is what you get (WYSIWYG)](https://en.wikipedia.org/wiki/WYSIWYG) interface based on a rendered view of the content.
- Editors designed for source code or markup language text development do not provide a rendered view. In these applications, indentation and syntax highlighting may be the only visual cues provided to the structure of the code or markup available in the editing environment.
- In collaborative video editors, candidate video renditions may be played in side by side windows for purposes of comparison and editing decisioning.
- By their very nature, audio alternatives presented in music or sound editing environments must be played sequentially, and their distinctions remembered by the user in the comparison and decisioning process.

As the preceding cases suggest, collaboration tools are not restricted by the kind of content that may be edited. Thus, tools that support editing of static images, mathematical notation, or other content types are also within the scope of this document. However, only collaboration-related aspects of any content editing environment are addressed here. Accessibility issues particular to creating and editing various types of content are not considered in this document.

Nevertheless it is important that collaborative tools support the full range of editing functions associated with making web content accessible. Among others this would include the ability to add headings, provide alternative text for images, and add captions to videos.

Some collaboration tools support accessibility by mapping unique keyboard commands. Some also organize their feature options in unique menus or uniquely located menus. We prefer collaboration tools that utilize standard menu organization and typical keyboard commands now well-known to users from the stand-alone desktop environment. Standard controls require far less learning from the user, whereas specific accessibility modes with custom keyboard commands and with menus that shift their location on screen pose significantly steep learning challenges to most users with disabilities, not just users with cognitive and learning disabilities.
### Defining user needs

Specific user needs are frequently defined both by task required to achieve a particular goal and also by environmental conditions. Context matters. For example, the cognitive demands imposed by interacting with the collaboration-related features of an application depend not only on the needs and capabilities of the user, including the possible presence of assistive technology, but also on the context. A collaborative task that the user can perform independently while working alone in a distraction-free environment may quickly become cognitively burdensome when performed during a working teleconference session. Working with comments and suggested changes becomes more cognitively demanding when other authors are simultaneously editing the same content, and the user needs to be aware of their activities (e.g., to avoid introducing conflicting changes) while still performing the editing task. The use of different input types and methods, such as speech input or switch-based input, can significantly affect the amount of time required to enter and edit text, as well as the user's ability to respond to potentially disruptive changes introduced by collaborators.
### Collaboration tools and accessibility

By following established guidance, notably that of Web Content Accessibility Guidelines (WCAG) [[wcag22]], designers of collaboration tools can help ensure that their user interfaces are *perceivable* to and *operable* by a wide range of users with disabilities. Following the Guidelines also enables user interfaces to be more *understandable*, and to be *robust* in their support for a range of user agents and assistive technologies. In addition, broadly applicable guidance on improving accessibility for people with cognitive and learning disabilities has been published in [[coga-usable]]. However, implementing current guidelines and suggested practices is not sufficient by itself to ensure that the user interface of a collaboration tool can be understood and used efficiently by people with disabilities. Thus, conforming to WCAG may well be insufficient for collaborative environments. For example WCAG does not inform automated interface simplification — a general web accessibility requirement being considered in APA's [WAI-Adapt Task Force](https://www.w3.org/WAI/APA/task-forces/adapt/).

The collaboration features of these tools are necessarily complex. This can impose significant cognitive demands on many users, not only users with specialized accessibility requirements. This is especially true for users of screen readers, screen magnification, and color contrast assistive technologies, as well as for persons living with various cognitive and learning disabilities. For this reason, the unique cognitive demands established by collaborative content creation applications can impose barriers to access which are addressable, in part, by making appropriate software design and implementation choices. Additional control of cognitive demands can be achieved by using the application and any assistive technologies appropriately in a collaborative setting, and by ensuring that the social context in which the collaboration occurs supports participation by contributors with disabilities (see section [](#social)).

Many users cannot track updates on multiple locations simultaneously, rather, they must view and comprehend the interactive elements of the application's features sequentially, for example in speech or braille for screen reader users. A screen reader or magnifier used in a collaborative application may well present suggested changes and comments in one section of the screen while the user is reading a document in a word processor. The user may also be expected to be communicating verbally with fellow collaborators (e.g., in an in-person or RTC meeting) while undertaking editing tasks or comparing multiple revisions of content. Moreover, in applications supporting real-time collaborative editing, incoming changes made by other contributors may alter the content that the user is reading or editing in real time. These cognitive demands can be exacerbated when one is working with an unfamiliar user interface such as a rarely used RTC client (See our RTC Accessibility User Requirements [[RAUR]] publication).

Due to the cognitive demands created by collaboration tools in the practical and social contexts in which they are used, strategies for improving accessibility are desirable that extend beyond current W3C guidance. Thus when we talk about collaborative tools we must consider accessibility burdens imposed by their associated complexity. In truth, collaborative tools are necessarily complex interfaces for all users, and not only persons with various disabilities. The salient point here is that a failure to design to accomodate persons with disabilities appropriately will inevitably prevent their participation in collaborative work. What constitutes challenging complexity for most users will inevitably become an insurmountable barrier for some persons with disabilities.

A fairly common accessibility failure is the use of arbitrary color to flag edits put forth by different collaborators. However, identifying collaborators only by colorization violates WCAG Success Criterion 1.4.1 as described below in [User Need 11](#version-control-changes).
## Social Considerations

Collaborative tools should support all identified accessibility features in order to provide comprehensive accessibility. However, it is unlikely all features will be needed by any individual collaborative team effort. We assume persons with disabilities are brought into collaborative teams because of the contributions they are expected to make in the project. Teams are encouraged to focus on accommodating the specific accessibility needs of participating team members in order to operate most efficiently and productively.
### Scope and applicability of this document

Accessibility-related guidance provided in this document is applicable to a wide variety of tools. No unnecessary restriction is placed on the types of Web-based software to which it may reasonably be applied.

If a tool implements one or more of the distinctive features described in section [](#distinctive-features), then the guidance in this document which addresses each such supported feature is relevant and applicable to the tool. Thus, the scope of the document includes any tool implemented using Web technologies that implements at least one of the distinctive features for which guidance is offered in the sections that follow.

For example, an annotation tool supporting the association of shared comments with selected text in Web pages would offer only a single feature described in this document. For this reason, only section [](#annotations) would be relevant to the tool.
## Real-time Co-editing

- **User Need 1:** Users need to be able to discover the presence of collaborators who are reading or editing the content.
- **REQ 1:** Provide a mode of operation in which *status messages* alert the user whenever a collaborator opens or closes an interactive session involving the same content that the user is accessing (e.g., the same document).

WCAG requires that status messages be made available to assistive technologies. See Web Content Accessibility Guidelines (WCAG) 2.2 [[wcag22]], success criterion 4.1.3, and the associated definition of *status message*.

- **User Need 2:** An assistive technology user needs to be informed in real time of changes to the content being made by collaborators.
- **REQ 2:** Provide a mode of operation in which status messages inform the assistive technology user of insertions, deletions, or formatting-related changes made by collaborators as they occur. Limiting these notifications to a content span currently focused by the user is also an advisable option.
- **User Need 3:** Users with learning or cognitive disabilities and assistive technology users need the ability to read or edit without being distracted or overwhelmed by status messages.
- **REQ 3:** Provide a mode of operation in which status messages informing the user of the presence or activities of collaborators are suppressed. This may be achieved by allowing the user selectively to enable and disable specific types of status messages, messages relating to a specific span of content, or all such messages.
- **User Need 4:** An assistive technology user needs the ability to track changes introduced by a specific collaborator as they are made.
- **REQ 4:** Provide a function that moves and tracks user's focus to the location where a specific collaborator is editing. If there are multiple active collaborators, then multiple such commands, or a menu of active content editors, should be available.
- **User Need 5:** Users with vision, cognitive, or physical disabilities need to be able to edit content without the distraction of contemperaneous edits being introduced by other collaborators.
- **REQ 5A:** Provide a mode of operation in which changes made by collaborators are not displayed while any individual collaborator is editing and include some notification semaphore to indicate at least one collaborator is editing, or
- **REQ 5B:** Provide a mode of operation in which the component of the content that the user is editing (e.g., the paragraph, section, semantic unit of source code, or graphical object) can only be changed by one collaborator at a time, preventing others from making simultaneous modifications to the same component and flag this status to all collaborators while the lock is active.

## Annotations

- **User Need 6:** An assistive technology user needs to be informed of the presence of annotations along with the specific part of the content being annotated, such as words, sentences, or paragraphs. This also applies to lines of code in a software development project.
- **REQ 6:** Ensure that information about annotations is conveyed to assistive technologies, together with the boundaries of the text to which the annotation applies, along with any metadata associated with the annotation and any comment text.

See Web Content Accessibility Guidelines (WCAG) 2.2 [[wcag22]], success criterion 1.3.1.

- **User Need 7:** Assistive technology users need to be able to review content without being overwhelmed or distracted by information about annotations.
- **REQ 7:** Provide a mode of operation in which information about annotations is suppressed. This mode might be activated by an application setting, such as a toggle switch controlling the presence or absence of annotations.
- **User Need 8:** An assistive technology user needs to be able to navigate between annotations (from previous to next) and to obtain a navigable list of annotations (e.g., a list of comments in a word processor document or on a Web page), in order to read and respond to annotations efficiently.
- **REQ 8:** Provide navigation and content viewing functions and a means of obtaining a navigable list of all the annotations associated with the content.
- **User Need 9:** Assistive technology users need to be able to control the amount of information presented about annotations to prevent becoming overwhelmed while they are reading, navigating, and editing content.
- **REQ 9:** Provide options for the user to limit the amount of detail presented as each annotation is encountered. For example, it should be possible to suppress presentation of metadata or replies to comments, or to alert the user only to the presence of the annotation without presenting the metadata or comment text.
- **User Need 10:** Assistive technology users and users with learning or cognitive disabilities sometimes need support in understanding and navigating annotations that represent comments organized as *threads* of conversation.
- **REQ 10A:** Ensure that the structure of comment threads is unambiguously presented in the user interface, both via visual cues such as icons and color changes, and programmatically to assistive technologies.
- **REQ 10B:** Enable threads to be expanded or collapsed by the user, and ensure the expanded or collapsed state is disclosed to assistive technologies.

REQ 8 may be valuable to users in general, and it should be considered for inclusion as a feature of collaboration tools themselves.
## Version control features

### Suggested changes

- **User Need 11:** Assistive technology users need to be able to read the text with information included about *suggested changes* (i.e., insertions, deletions, or formatting modifications proposed by collaborators). Assistive technology users and those with learning or cognitive disabilities also need to be able to read content being edited without the distraction of insertion and deletion annotations.
- **REQ 11A:** Provide a mode of operation in which details of insertions, deletions, and formatting changes are appropriately presented as collaborators read the content. These details should include time stamps and identification of who made the change together with any annotations the editor may have provided by way of explanation.
- **REQ 11B:** Provide a mode of operation in which users can read the unmodified content, or if they prefer, the revised content, with suggested changes applied, without any annotations indicating revisions.
- **User Need 12:**All users, and particularly users with color blindness need to be able to distinguish insertions, deletions, and unaltered text effectively.
- **REQ 12:** Provide distinctions over and beyond just color to identify inserted and deleted text as required by WCAG 2.2 [Success Criterion 1.4.1: Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color).

### Presenting differences between revisions

- **User Need 13:** Users need to be able to compare revisions in meaningful units (words, sentences, lines, blocks of code, a side-by-side presentation of two graphic renderings, etc.), according to the nature of the content, to maximize comprehension.
- **REQ 13:** Provide at least one mode (and preferably several) that present differences in a content appropriate manner.

### Summarizations

- **User Need 14:** Users with learning or cognitive disabilities and users of assistive technologies sometimes need support in identifying revisions and understanding their effects.
- **REQ 14A:** Provide, with timestamp and author indication, a mechanism to identify and summarize a series of changes to some portion of content.
- **REQ 14B:** Provide, with timestamp and author indication, a mechanism to identify and summarize individual comment threads.
- **REQ 14C:** Provide, if technically feasible, a mechanism allowing any user automatically to generate a summary for themselves of content or a comment thread at any time. Project editors should have the ability to revise and commit a summary to the content in collaborative development as a permanent feature of the collaborative effort.
- **REQ 14d:** Whenever AI rather than human authoring is used to generate summaries, indicate that the summary was auto-generated, but also provide the ability for an editor to edit or replace the auto-generated summary. Indicate any special circumstances, e.g. an auto-generated plain language summary.

## Notifications and Messages

Collaboration tools may send notifications to the user for a variety of reasons. For example, a user may be notified if a collaborator asynchronously submits changes to a document or project, or adds a comment. These notifications may be delivered via operating system facilities, or by a messaging service, such as e-mail or an instant message protocol. Moreover, the collaboration tool may support commenting, issue tracking, or other forms of interaction via external messaging. These optional capabilities are addressed in the following user needs and system requirements.

- **User Need 15:** Users who are easily distracted or overwhelmed need to receive only notifications that are crucially important to their collaborative activity.
- **REQ 15:** Ensure that users can choose which types of notifications are delivered, and which are suppressed, according to the nature of the information conveyed.
- **User Need 16:** Users for whom reading text is slow or difficult need information that is important to the task at hand to be clearly distinguished and prioritized.
- **REQ 16A:** Provide a mode of operation in which notifications are short, and links to more detailed information are included. In this mode, full details are not provided in the notification. For example, a user could be notified that a comment or issue has been created, with the full text being available only via a link rather than as part of the notification message itself.
- **REQ 16B:** If e-mail or a similar medium is used to deliver notifications, ensure that the *subject* of the message clearly specifies the project, document, or issue title relevant to the notification.
- **REQ 16C:** If multiple notifications are provided together (e.g., in a single message), ensure that the user can sort the notifications according to reasonable preferences, for example, most recent first or oldest first. This is applicable, for example, to a series of comments organized as threads of discussion, all delivered in a single summary message to the user.

## Access Controls

A collaborative environment may provide access controls to restrict the modification of content to specified individuals or groups of users. Moreover, access controls may be applied to the entire content, as in a document which is marked as *read-only* in a text editor or office application, or they may restrict editing to designated parts. Depending on the capabilities of the application, permissions may be changed by an authorized user during a collaborative editing session.

- **User Need 17:** Users of assistive technologies and those with cognitive or learning disabilities need to be able to ascertain whether they have permission to edit content, in whole or in part.
- **REQ 17:** Ensure that the applicable permission (e.g., read-only state) affecting content currently in focus is prominently presented in the user interface and that it is made available to assistive technologies.

- **User Need 18:** Users, including those with learning or cognitive disabilities and those with assistive technologies, need to be informed of changes made to access permissions that take effect during an editing session.
- **REQ 18:** If an access control affecting the content currently in focus is changed during an editing session, for example by a collaborator, a notification of the change is presented in the user interface and made available to assistive technologies.

Web Content Accessibility Guidelines (WCAG) 2.2 [[wcag22]] should be consulted for guidance on ensuring that the user interface for configuring access controls meets appropriate accessibility requirements.
## General Guidance on Implementing Accessibility Features of Collaborative Environments

To facilitate effective collaboration, applications should be designed to respect conventions of user interface design that are likely to be expected by users, including those who have disabilities.

- **User Need 19:** Users with learning or cognitive disabilities or who use assistive technologies need to learn and use collaboration tools efficiently. 
- **REQ 19A:** In implementing collaboration features, follow established user interface conventions and design patterns. For example, use conventional terminology, labels, or icons for functionality that may be familiar to users.
- **REQ 19B:** Support the accessibility-related features of the user's operating system, user agent, and assistive technology. For example, some assistive technologies, such as screen readers, have features designed specifically for reading comments and suggested changes in textual content, which should be supported instead of defining application-specific functionality or keyboard commands that accomplish the same purpose.
- **REQ 19C:** Make collaborative features available via an API to allow interoperability with tools with which the user may already be familiar, and which may better satisfy a person's specific accessibility-related needs. For example, a revision control system could interoperate via an API with a user's chosen text editor or integrated development environment.

Provision of an API does not diminish the importance of ensuring that user interfaces provided by the application satisfy accessibility requirements. Nor is REQ 19C applicable to all collaborative environments. For example, some applications are highly dependent on editing functions specific to the tool itself, and should not be expected to interoperate with external editors.

Note that learning an unfamiliar user interface is difficult or impossible for some people with learning or cognitive disabilities. Consequently, offering interoperability via an API with tools that are already familiar to the user can remove otherwise insurmountable barriers to access in such cases.
## Acknowledgments

The Accessible Platform Architectures Working Group gratefully acknowledges the vision and multi-year effort of our [Research Questions Task Force (RQTF)](https://www.w3.org/WAI/APA/task-forces/research-questions/wiki/Main_Page) in developing this publication. In addition we wish to acknowledge the contributions of all who provided comments and suggestions as this publication moved through multiple revisions. We especially thank our colleagues in the [Cognitive and Learning Disabilities (COGA)](https://www.w3.org/WAI/cognitive/) Task Force for their particular diligence providing comments and suggestions. Without COGA's help this publication would have been far less formidable. Lastly, we particularly acknowledge and thank David Swallow for his work coordinating issue resolution between COGA and RQTF as our officially designated liaison. He helped us hear each other's concerns more clearly, and that lead to more comprehensive and nuanced requirements above.