---
source: matf
path: index.html
type: general
---

Guidance on Applying WCAG 2.2 to Mobile Applications (WCAG2Mobile)

This document describes how Web Content Accessibility Guidelines (WCAG) 2.2 [[WCAG22]] principles, guidelines, and success criteria can be applied to mobile applications, including native mobile apps, mobile web apps and hybrid apps using web components inside native mobile apps. It provides informative guidance (guidance that is not normative and does not set requirements).

This is a W3C Group Note on "Guidance on Applying WCAG 2.2 to Mobile Applications (WCAG2Mobile)". The purpose of this work is to build upon "Mobile Accessibility: How WCAG 2.0 and Other W3C/WAI Guidelines Apply to Mobile" [mobile-accessibility-mapping], but also to have a stronger focus on mobile applications and include changes made in WCAG 2.1 and 2.2.

To comment, [file an issue in the W3C MATF GitHub repository](https://github.com/w3c/matf/issues/new). The Mobile Accessibility Task Force (MATF) requests that public comments be filed as new issues, one issue per discrete comment. It is free to create a GitHub account to file issues. If filing issues in GitHub is not feasible, email [public-agwg-comments@w3.org](mailto:public-agwg-comments@w3.org?subject=WCAG2Mobile%20public%20comment) ([comment archive](https://lists.w3.org/Archives/Public/public-agwg-comments/)).

To view in-progress updates to the guidelines, see [public editors’ draft](https://w3c.github.io/matf/).
### Background

This document is an iteration on Mobile Accessibility: How WCAG 2.0 and Other W3C/WAI Guidelines Apply to Mobile [[mobile-accessibility-mapping]], published in February 2015. The document was intended to become a [Group Note](https://www.w3.org/standards/types/#x2-5-2-group-note) but it did not move to the next maturity stage. The most recent publication was an [Editor's Draft](https://w3c.github.io/Mobile-A11y-TF-Note/) in December 2018.

After 2018, the Mobile Accessibility Task Force (MATF) ensured that mobile considerations were included in WCAG 2.1 and WCAG 2.2, such as:

- 1.3.4 Orientation (AA), to support multiple display orientations;
- 1.4.10 Reflow (AA), to improve presentation on small screens;
- 2.5.1 Pointer Gestures (A), to provide single-pointer alternatives for touch gestures;
- 2.5.4 Motion Actuation (A), to provide alternatives for device motion;
- 2.5.7 Dragging Movements (AA), to provide single-pointer alternatives for dragging;
- 2.5.8 Target Size (Minimum) (AA), to providing minimum touch target sizes;
- 3.3.7 Redundant Entry (A), to reduce the amount of repetitive typing.

In January 2024, MATF regrouped and welcomed new participants to work on updated guidance for applying WCAG 2.2 to mobile applications.

This current document, “Guidance on Applying WCAG 2.2 to Mobile Applications (WCAG2Mobile)” maps directly to the W3C supporting document, Guidance on Applying WCAG 2 to Non-Web Information and Communications Technologies (WCAG2ICT) [[wcag2ict-22]], which was published as a Group Note in October 2024, describing how WCAG 2.2 could be applied to non-web documents and software.

The intention of MATF is to publish WCAG2Mobile as a [Group Note](https://www.w3.org/standards/types/#x2-5-2-group-note), just like WCAG2ICT.

WCAG2ICT is organized to mirror the principle, guideline and success criterion structure of WCAG; this model is also used in WCAG2Mobile. WCAG2ICT clarifies when and how WCAG Level A and Level AA success criteria could be applied to non-web documents and software; WCAG2Mobile narrows the scope of this work to mobile applications.

For information on related work, see [Mobile Accessibility at W3C](https://www.w3.org/WAI/standards-guidelines/mobile/).
### Guidance in this document

This document provides informative guidance (guidance that is not [normative](https://www.w3.org/TR/WCAG22/#dfn-normative) and that does not set requirements) with regard to the interpretation and application of Web Content Accessibility Guidelines (WCAG) to mobile applications. Specifically, this document provides informative guidance on applying WCAG 2.2 Level A and AA success criteria to mobile applications, including native mobile apps, mobile web apps and hybrid apps using web components inside native mobile apps.
#### Interpretation of Web Terminology in a Mobile Context

When certain Web-specific terms or phrases like “web page(s)” were used in success criteria, those were replaced with mobile terms or phrases like “screen(s)” or “view(s)”. Additional notes were also provided to explain the terminology replacements.

A small number of success criteria are written to apply to “a set of web pages” or “multiple web pages” and depend upon all pages in the set to share some characteristic or behavior. Since the unit of conformance in WCAG 2 is a single web page, the task force agreed that the equivalent unit of conformance for mobile applications is a single screen within the application. It follows that an equivalent unit of evaluation for a “set of web pages” would be a “set of screens”, not — as previously interpreted in WCAG2ICT — as a “set of software”. These terms are defined in the [Key Terms](#key-terms) section of this document. See “set of screens” to determine when a group of screens in a mobile application are considered a set.

The glossary terms were also reviewed and most of them applied to mobile applications, as written. Some applied with additional notes or edits (largely related to phrases like “Web page(s)”), and a small number of terms were only used in Level AAA success criteria, which are not addressed by the WCAG2Mobile Note at this time.
### Excluded from scope

The following are out of scope for this document:

- This document provides guidance specifically for mobile applications on phones and tablets; it does not include guidance for other types of mobile devices such as wearables and laptops.
- This document does not propose changes to WCAG 2 or its supporting documents; it does not include interpretations for implementing WCAG 2 in web technologies.
- This document is not sufficient by itself to ensure accessibility in mobile applications — as a web standard, WCAG does not fully cover all accessibility requirements for non-user interface aspects of platforms, user-interface components as individual items, or closed product software (where there is no assistive technology to communicate programmatic information).
- This document does not comment on hardware aspects of products, because the basic constructs on which WCAG 2 is built do not apply to these.
- This document does not comment on WCAG Level AAA success criteria.
- This document does not provide supporting techniques for implementing WCAG 2 in mobile applications.
- This document is purely an informative note about mobile applications, not a standard, so it does not describe how mobile applications should conform to it.

### Document overview

This document includes text quoted from the WCAG 2.2 principles, guidelines, success criteria, and glossary definitions without any changes. This document also includes text quoted from the WCAG2ICT document. The guidance provided by this document for each principle, guideline, success criterion, and definition is preceded by a heading beginning with “Applying…”.
### Document conventions

The following stylistic conventions are used in this document:

- Quotes from WCAG 2.2 are in `<details>` elements and visually styled with a border, and immediately follow the heading for the principle, guideline, or success criterion.
- Quotes from WCAG2ICT 2.2 are in `<details>` elements and visually styled with a border, and immediately follow the WCAG quote.
- Additional guidance provided by this document begins with the phrase “Applying” and has no special visual styling.
- In headings the term “Success Criterion” has been shortened to “SC” for brevity.
- Replacement text that is presented to show how an SC would read as modified by the advice in this document are in `<ins>` elements that are visually styled as bold green text with a dotted underline.
- Notes are slightly inset and begin with the phrase “NOTE”; each note is in its own inset box styled in pale green with a darker green line on the left side of the box.
- References to glossary items from WCAG 2 are presented in `<cite>` elements that are visually styled as ordinary text with a dotted underline, and contain title attributes noting these are WCAG definitions — when mouse or keyboard focus is placed over them, they turn blue with a yellow background.
- References to glossary items in this document are presented in `<cite>` elements that are visually styled as ordinary text with a dark gray underline.
- Hereafter, the short title “WCAG2Mobile” is used to reference this document.

### Comparison with the 2015 Mobile Accessibility Working Draft Note

In this Draft Note, most of the existing sections have undergone significant review and updates. The current Draft has been restructured to align with WCAG2ICT rather than continue with the structure and format of the 2015 Mobile Accessibility Mapping document.

With this perspective in mind, the following list highlights where this current document differs from the 2015 Mobile Accessibility Mapping document to apply all success criteria of WCAG 2.0, WCAG 2.1, WCAG 2.2, and acknowledge the change to 4.1.1 Parsing to mobile applications:

- New Background section to explain the changes in scope for the current document
- Modifications to key terms introduced by WCAG2ICT: 

  - closed functionality
  - menu-driven interface
  - platform software
  - virtual keyboard

- New key terms introduced by WCAG2Mobile: 

  - 

Work In Progress. See [Key Terms](#key-terms) section.

- Inclusion of all WCAG 2.2 Level A and AA success criteria and not just those specifically affected by mobile phone usage.

The prior 2015 Mobile Working Draft Note included specific guidance on the following WCAG 2.0 success criteria for mobile, primarily for a mobile web context:

- Success Criterion 1.4.3 Contrast (Minimum) (Level AA)
- Success Criterion 1.4.4 Resize Text (Level AA)
- Success Criterion 1.4.6 Contrast (Enhanced) (Level AAA)
- Success Criterion 2.1.1 Keyboard (Level A)
- Success Criterion 2.1.2 No Keyboard Trap (Level A)
- Success Criterion 2.4.3 Focus Order (Level A)
- Success Criterion 2.4.4 Link Purpose (In Context) (Level A)
- Success Criterion 2.4.7 Focus Visible (Level AA)
- Success Criterion 2.4.9 Link Purpose (Link Only) (Level AA)
- Success Criterion 3.2.3 Consistent Navigation (Level AA)
- Success Criterion 3.2.4 Consistent Identification (Level AA)
- Success Criterion 3.3.2 Labels or Instructions (Level A)
- Success Criterion 3.3.5 Help (Level AAA)

Supporting documentation in the Mobile Mapping Appendix included [WCAG 2.0 Techniques that Apply to Mobile](https://www.w3.org/WAI/GL/mobile-a11y-tf/MobileTechniques/) to address mobile web use cases for the rest of the WCAG 2.0 success criteria at Level A, Level AA, and Level AAA, as they were available in 2015 when the webpage was published. However, most listed techniques have limited application to native mobile applications and cross-platform frameworks like Flutter and React Native.

This document includes all the relevant WCAG 2.1 Level A and AA success criteria and guidelines:

- Success Criterion 1.3.4 Orientation
- Success Criterion 1.3.5 Identify Input Purpose
- Success Criterion 1.4.10 Reflow
- Success Criterion 1.4.11 Non-text Contrast
- Success Criterion 1.4.12 Text Spacing
- Success Criterion 1.4.13 Content on Hover or Focus
- Success Criterion 2.1.4 Character Key Shortcuts
- Success Criterion 2.5.1 Pointer Gestures
- Success Criterion 2.5.2 Pointer Cancellation
- Success Criterion 2.5.3 Label in Name
- Success Criterion 2.5.4 Motion Actuation
- Success Criterion 4.1.3 Status Messages

This document includes all the relevant WCAG 2.2 Level A and AA success criteria:

- Success Criterion 2.4.11 Focus Not Obscured (Minimum)
- Success Criterion 2.5.7 Dragging Movements
- Success Criterion 2.5.8 Target Size (Minimum)
- Success Criterion 3.2.6 Consistent Help
- Success Criterion 3.3.7 Redundant Entry
- Success Criterion 3.3.8 Accessible Authentication (Minimum)
- Obsolete and Removed WCAG 2.2 success criteria that have errata for WCAG 2.0 and 2.1 — e.g., Success Criterion 4.1.1 Parsing

New terms:

- Added to Glossary from WCAG 2.1 and 2.2 (**Note:** Glossary items used only in AAA Success Criteria have not been included in this current edition): 

  - dragging movements
  - encloses
  - focus indicator
  - minimum bounding box
  - pointer input
  - process
  - single pointer
  - state
  - status message

- Added to Glossary from WCAG2ICT for any context: 

  - cognitive function test
  - css pixel
  - down event
  - keyboard shortcut
  - style property
  - target
  - up event

- Added to Glossary from WCAG2ICT for mobile context: 

  - change of context
  - dragging movements
  - keyboard interface
  - large scale
  - set of web pages
  - set of non-web documents
  - set of software programs
  - set of web pages
  - user agent
  - user interface component

- Added to Glossary specifically for WCAG2Mobile: 

  - navigational mechanisms

## Key Terms

WCAG2Mobile defines key glossary terms to refine the broader scope of WCAG2ICT for mobile applications. It introduces terms that do not exist in WCAG2ICT or WCAG but are important to define for a mobile application context.

“Content” and “user agent” are glossary terms from WCAG2ICT that need to be interpreted significantly differently when applied to mobile applications.

The glossary terms “document” and “software” in WCAG2ICT are replaced with the defined terms “screen” and “view”. The glossary terms “set of web pages”, “set of documents” and “set of software programs” are replaced with the defined term “set of screens”.

The term “accessibility services of platform software”, introduced by WCAG2ICT, has been modified to reflect its different use in mobile applications. Additionally, “closed functionality” has a different meaning in the context of mobile applications.

The remaining glossary terms from WCAG2ICT and WCAG 2 are addressed in [WCAG2ICT: Comments on Definitions in WCAG 2 Glossary](https://www.w3.org/TR/wcag2ict-22/#comments-on-definitions-in-wcag-2-glossary).

Terms defined and used in WCAG2Mobile are applicable only to the interpretation of the guidance in this document. The particular definitions should not be interpreted as having applicability to situations beyond the scope of WCAG2Mobile. Further information on usage of these terms follows.

**Work in Progress**. See [Issues labeled as 'definition' on GitHub](https://github.com/w3c/matf/issues?q=is%3Aissue%20state%3Aopen%20label%3Adefinition).
### Content

The term **content**, as used in WCAG2Mobile, has the meaning below:

**content**
:  (work in progress) 
### Change of context

The term **change of context**, as used in WCAG2Mobile, has the meaning below:

**changes of context**
:  Changes of context are major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously. Changes in context include changes of: 

- application;
- [user agent](#user-agent);
- viewport;
- focus;
- [content](#content) that changes the meaning of the page.

A change of content is not always a change of context. Changes in content, such as an expanding outline, dynamic menu, or a tab bar control do not necessarily change the context, unless they also change one of the above (e.g., focus).

Example 1

Opening a new application, moving focus to a different component, going to a new page (including anything that would look to a user as if they had moved to a new page), or significantly re-arranging the content of a page are examples of changes of context.
### Page

The term **page**, as used in WCAG2Mobile, has the meaning below:

**page**
:  A page is a distinct part of a mobile application that presents specific content or functionality and is rendered together with its associated resources. Users navigate between pages to complete actions or access different features. 

Interface elements that rely on the underlying page for context (such as dialogs, modals, navigation menus, and similar components) are typically considered part of that page rather than standalone pages. However, interface elements that significantly change the majority of screen content or function as independent navigational destinations may be considered separate pages.

Example 1

A native banking app's account overview screen that displays account balances, recent transactions and interactive charts. The screen includes native components for all interface elements, all rendered together as a single interface.

Example 2

A mobile web banking app's account overview page that displays account balances, recent transactions and interactive charts. The page includes web components for all interface elements, all rendered together in the mobile browser.

Example 3

A hybrid banking app's account overview screen that displays account balances, recent transactions and interactive charts. The screen includes native components for account balances and recent transactions, plus web components for interactive charts, all rendered together as a unified interface.
### User agent

The term **user agent**, as used in WCAG2Mobile, has the meaning below:

**user agent**
:  (work in progress) 
## Comments by Principle, Guideline and Success Criterion

The sections that follow are organized according to the principles, guidelines and success criteria from WCAG 2.2. The text of each principle, guideline and success criterion from WCAG 2.2 is provided as quoted text. Following that, the WCAG2ICT guidance is provided as quoted text. Next, the WCAG2Mobile guidance itself is provided.

**Work in Progress**. The document currently only includes guidance for success criteria. The guidance for principles and guidelines will be added at a later stage.
## Success Criterion 1.1.1 Non-text Content

(Level A)

**WCAG:** Success Criterion 1.1.1 Non-text Content 

> 

All [non-text content](https://www.w3.org/TR/WCAG22/#dfn-non-text-content) that is presented to the user has a [text alternative](https://www.w3.org/TR/WCAG22/#dfn-text-alternative) that serves the equivalent purpose, except for the situations listed below. 

**Controls, Input**
: If non-text content is a control or accepts user input, then it has a [name](https://www.w3.org/TR/WCAG22/#dfn-name) that describes its purpose. (Refer to [Success Criterion 4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value) for additional requirements for controls and content that accepts user input.) 

**Time-Based Media**
: If non-text content is time-based media, then text alternatives at least provide descriptive identification of the non-text content. (Refer to [Guideline 1.2](https://www.w3.org/TR/WCAG22/#time-based-media) for additional requirements for media.) 

**Test**
: If non-text content is a test or exercise that would be invalid if presented in [text](https://www.w3.org/TR/WCAG22/#dfn-text), then text alternatives at least provide descriptive identification of the non-text content. 

**Sensory**
: If non-text content is primarily intended to create a [specific sensory experience](https://www.w3.org/TR/WCAG22/#dfn-specific-sensory-experience), then text alternatives at least provide descriptive identification of the non-text content. 

**[CAPTCHA](https://www.w3.org/TR/WCAG22/#dfn-captcha)**
: If the purpose of non-text content is to confirm that content is being accessed by a person rather than a computer, then text alternatives that identify and describe the purpose of the non-text content are provided, and alternative forms of CAPTCHA using output modes for different types of sensory perception are provided to accommodate different disabilities. 

**Decoration, Formatting, Invisible**
: If non-text content is [pure decoration](https://www.w3.org/TR/WCAG22/#dfn-pure-decoration), is used only for visual formatting, or is not presented to users, then it is implemented in a way that it can be ignored by [assistive technology](https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies). **WCAG2ICT:** Applying SC 1.1.1 Non-text Content to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content#intent).Note 1 (Added)

CAPTCHAs do not currently appear outside of the Web. However, if they do appear, this guidance is accurate.

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content).

Not all mobile platforms provide a way to programmatically associate a [label](https://www.w3.org/TR/WCAG22/#dfn-labels) with [non-text content](https://www.w3.org/TR/WCAG22/#dfn-non-text-content).
## Success Criterion 1.2.1 Audio-only and Video-only (Prerecorded)

(Level A)

**WCAG:** Success Criterion 1.2.1 Audio-only and Video-only (Prerecorded) 

> 

For [prerecorded](https://www.w3.org/TR/WCAG22/#dfn-prerecorded)[audio-only](https://www.w3.org/TR/WCAG22/#dfn-audio-only) and prerecorded [video-only](https://www.w3.org/TR/WCAG22/#dfn-video-only) media, the following are true, except when the audio or video is a [media alternative for text](https://www.w3.org/TR/WCAG22/#dfn-media-alternative-for-text) and is clearly labeled as such: 

**Prerecorded Audio-only**
: An [alternative for time-based media](https://www.w3.org/TR/WCAG22/#dfn-alternative-for-time-based-media) is provided that presents equivalent information for prerecorded audio-only content. 

**Prerecorded Video-only**
: Either an alternative for time-based media or an audio track is provided that presents equivalent information for prerecorded video-only content. **WCAG2ICT:** Applying SC 1.2.1 Audio-only and Video-only (Prerecorded) to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.1](https://www.w3.org/WAI/WCAG22/Understanding/audio-only-and-video-only-prerecorded#intent).Note 1 (Added)

The alternative can be provided directly in the [non-web document](https://www.w3.org/TR/wcag2ict-22/#document) or [software](https://www.w3.org/TR/wcag2ict-22/#software) – or provided in an alternate version that satisfies the success criterion.

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.1](https://www.w3.org/WAI/WCAG22/Understanding/audio-only-and-video-only-prerecorded#intent).

The alternative can be provided directly on the **[page](#page)** – or provided in an alternate version that meets the success criteria.
## Success Criterion 1.2.2 Captions (Prerecorded)

(Level A)

**WCAG:** Success Criterion 1.2.2 Captions (Prerecorded) 

> 

[Captions](https://www.w3.org/TR/WCAG22/#dfn-captions) are provided for all [prerecorded](https://www.w3.org/TR/WCAG22/#dfn-prerecorded)[audio](https://www.w3.org/TR/WCAG22/#dfn-audio) content in [synchronized media](https://www.w3.org/TR/WCAG22/#dfn-synchronized-media), except when the media is a [media alternative for text](https://www.w3.org/TR/WCAG22/#dfn-media-alternative-for-text) and is clearly labeled as such. **WCAG2ICT:** Applying SC 1.2.2 Captions (Prerecorded) to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.2](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded#intent).Note (Added)

The WCAG 2 definition of “[captions](https://www.w3.org/TR/WCAG22/#dfn-captions)” notes that “in some countries, captions are called subtitles”. They are also sometimes referred to as “subtitles for the hearing impaired". Per the definition in WCAG 2, to satisfy this success criterion, whether called captions or subtitles, they would have to provide “synchronized visual and/or [text alternative](https://www.w3.org/TR/WCAG22/#dfn-text-alternative) for both speech and non-speech audio information needed to understand the media content” where non-speech information includes “sound effects, music, laughter, speaker identification and location”.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.2](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded#intent).

The WCAG 2 definition of “[captions](https://www.w3.org/TR/WCAG22/#dfn-captions)” notes that “in some countries, captions are called subtitles”. They are also sometimes referred to as “subtitles for the hearing impaired.” Per the definition in WCAG 2, to meet this success criterion, whether called captions or subtitles, they would have to provide “synchronized visual and / or text alternative for both speech and non-speech audio information needed to understand the media content” where non-speech information includes “sound effects, music, laughter, speaker identification and location”.
## Success Criterion 1.2.3 Audio Description or Media Alternative (Prerecorded)

(Level A)

**WCAG:** Success Criterion 1.2.3 Audio Description or Media Alternative (Prerecorded) 

> 

An [alternative for time-based media](https://www.w3.org/TR/WCAG22/#dfn-alternative-for-time-based-media) or [audio description](https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions) of the [prerecorded](https://www.w3.org/TR/WCAG22/#dfn-prerecorded)[video](https://www.w3.org/TR/WCAG22/#dfn-video) content is provided for [synchronized media](https://www.w3.org/TR/WCAG22/#dfn-synchronized-media), except when the media is a [media alternative for text](https://www.w3.org/TR/WCAG22/#dfn-media-alternative-for-text) and is clearly labeled as such. **WCAG2ICT:** Applying SC 1.2.3 Audio Description or Media Alternative (Prerecorded) to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.3](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-or-media-alternative-prerecorded#intent).Note 1 (Added)

The WCAG 2 definition of “[audio description](https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions)” says that “audio description” is “also called ‘video description’ and ‘descriptive narration’”.

Note 2 (Added)

Secondary or alternate audio tracks are commonly used for this purpose.

Note 3 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.3](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-or-media-alternative-prerecorded#intent).

The WCAG 2 definition of “[audio description](https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions)” says that “audio description” is “also called ‘video description’ and ‘descriptive narration’”.

Secondary or alternate audio tracks are commonly used for this purpose.
## Success Criterion 1.2.4 Captions (Live)

(Level AA)

**WCAG:** Success Criterion 1.2.4 Captions (Live) 

> 

[Captions](https://www.w3.org/TR/WCAG22/#dfn-captions) are provided for all [live](https://www.w3.org/TR/WCAG22/#dfn-live)[audio](https://www.w3.org/TR/WCAG22/#dfn-audio) content in [synchronized media](https://www.w3.org/TR/WCAG22/#dfn-synchronized-media). **WCAG2ICT:** Applying SC 1.2.4 Captions (Live) to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.4](https://www.w3.org/WAI/WCAG22/Understanding/captions-live#intent).Note (Added)

The WCAG 2 definition of “[captions](https://www.w3.org/TR/WCAG22/#dfn-captions)” notes that “In some countries, captions are called subtitles”. They are also sometimes referred to as “subtitles for the hearing impaired". Per the definition in WCAG 2, to satisfy this success criterion, whether called captions or subtitles, they would have to provide “synchronized visual and/or [text alternative](https://www.w3.org/TR/WCAG22/#dfn-text-alternative) for both speech and non-speech audio information needed to understand the media content” where non-speech information includes “sound effects, music, laughter, speaker identification and location”.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.4](https://www.w3.org/WAI/WCAG22/Understanding/captions-live#intent).

The WCAG 2 definition of “[captions](https://www.w3.org/TR/WCAG22/#dfn-captions)” notes that “In some countries, captions are called subtitles”. They are also sometimes referred to as “subtitles for the hearing impaired.” Per the definition in WCAG 2, to meet this success criterion, whether called captions or subtitles, they would have to provide “synchronized visual and / or text alternative for both speech and non-speech audio information needed to understand the media content” where non-speech information includes “sound effects, music, laughter, speaker identification and location”.
## Success Criterion 1.2.5 Audio Description (Prerecorded)

(Level AA)

**WCAG:** Success Criterion 1.2.5 Audio Description (Prerecorded) 

> 

[Audio description](https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions) is provided for all [prerecorded](https://www.w3.org/TR/WCAG22/#dfn-prerecorded)[video](https://www.w3.org/TR/WCAG22/#dfn-video) content in [synchronized media](https://www.w3.org/TR/WCAG22/#dfn-synchronized-media). **WCAG2ICT:** Applying SC 1.2.5 Audio Description (Prerecorded) to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.5](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-prerecorded#intent).Note 1 (Added)

The WCAG 2 definition of “[audio description](https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions)” says that audio description is “also called ‘video description’ and ‘descriptive narration’”.

Note 2 (Added)

Secondary or alternate audio tracks are commonly used for this purpose.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.2.5](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-prerecorded#intent).

The WCAG 2 definition of “[audio description](https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions)” says that audio description is “also called ‘video description’ and ‘descriptive narration’”.

Secondary or alternate audio tracks are commonly used for this purpose.
## Success Criterion 1.3.1 Info and Relationships

(Level A)

**WCAG:** Success Criterion 1.3.1 Info and Relationships 

> 

Information, [structure](https://www.w3.org/TR/WCAG22/#dfn-structure), and [relationships](https://www.w3.org/TR/WCAG22/#dfn-relationships) conveyed through [presentation](https://www.w3.org/TR/WCAG22/#dfn-presentation) can be [programmatically determined](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable) or are available in text. **WCAG2ICT:** Applying SC 1.3.1 Info and Relationships to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.1](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships#intent).Note 1 (Added) (for non-web documents)

Where non-web documents contain non-standard structure types (roles), it is best practice to map them to a standard structure type as a fall-back solution for the reader.

Note 2 (Added) (for non-web software)

In non-web software, programmatic determinability is best achieved by using the [accessibility services of platform software](https://www.w3.org/TR/wcag2ict-22/#accessibility-services-of-platform-software) to enable interoperability between the software and assistive technologies and accessibility features of software.

Note 3 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #1 on GitHub ](https://github.com/w3c/matf/issues/1)
## Success Criterion 1.3.2 Meaningful Sequence

(Level A)

**WCAG:** Success Criterion 1.3.2 Meaningful Sequence 

> 

When the sequence in which content is presented affects its meaning, a [correct reading sequence](https://www.w3.org/TR/WCAG22/#dfn-correct-reading-sequence) can be [programmatically determined](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable). **WCAG2ICT:** Applying SC 1.3.2 Meaningful Sequence to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.2](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence#intent).Note (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.4](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence).

Grouping related elements using semantic containers helps ensure a meaningful reading sequence.
## Success Criterion 1.3.3 Sensory Characteristics

(Level A)

**WCAG:** Success Criterion 1.3.3 Sensory Characteristics 

> 

Instructions provided for understanding and operating content do not rely solely on sensory characteristics of components such as shape, color, size, visual location, orientation, or sound. Note

For requirements related to color, refer to [Guideline 1.4](https://www.w3.org/TR/WCAG22/#distinguishable).**WCAG2ICT:** Applying SC 1.3.3 Sensory Characteristics to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.3](https://www.w3.org/WAI/WCAG22/Understanding/sensory-characteristics#intent).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.3](https://www.w3.org/WAI/WCAG22/Understanding/sensory-characteristics#intent), with the addition of “haptics” to the list of sensory characteristics.

With these substitutions, it would read:

**1.3.3 Sensory Characteristics:** Instructions provided for understanding and operating content do not rely solely on sensory characteristics of components such as shape, color, size, visual location, orientation, sound, or **haptics**.
## Success Criterion 1.3.4 Orientation

(Level AA)

**WCAG:** Success Criterion 1.3.4 Orientation 

> 

Content does not restrict its view and operation to a single display orientation, such as portrait or landscape, unless a specific display orientation is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential).Note

Examples where a particular display orientation may be essential are a bank check, a piano application, slides for a projector or television, or virtual reality content where content is not necessarily restricted to landscape or portrait display orientation.**WCAG2ICT:** Applying SC 1.3.4 Orientation to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.4](https://www.w3.org/WAI/WCAG22/Understanding/orientation#intent).Note 1 (Added)

Content that is only used on hardware with a fixed display orientation or that has no sensor to detect or change the orientation is covered under the essential exception and does not need to provide support for orientation changes.

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.4](https://www.w3.org/WAI/WCAG22/Understanding/orientation).

Content that supports orientation changes must continue to meet all applicable success criteria in each supported orientation.

It is considered a best practice to support all available orientations, such as as portrait, portrait (reversed), landscape, and landscape (reversed).
## Success Criterion 1.3.5 Identify Input Purpose

(Level AA)

**WCAG:** Success Criterion 1.3.5 Identify Input Purpose 

> 

The purpose of each input field collecting information about the user can be [programmatically determined](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable) when:

- The input field serves a purpose identified in the [Input Purposes for user interface components section](https://www.w3.org/TR/WCAG22/#input-purposes); and
- The content is implemented using technologies with support for identifying the expected meaning for form input data.
**WCAG2ICT:** Applying SC 1.3.5 Identify Input Purpose to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.3.5](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html#intent).Note 1 (Added)

[Non-web software](https://www.w3.org/TR/wcag2ict-22/#software) and [non-web document](https://www.w3.org/TR/wcag2ict-22/#document) technologies that do not provide attributes that support identifying the expected meaning for the form input data are not in scope for this success criterion.

Note 2 (Added)

For non-web software and non-web documents that present input fields, the terms for the input purposes would be the equivalent terms to those listed in the WCAG 2 section [Input Purposes for User Interface Components](https://www.w3.org/TR/WCAG22/#input-purposes) that are supported by the technology used.Note 3 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #2 on GitHub ](https://github.com/w3c/matf/issues/2)
## Success Criterion 1.4.1 Use of Color

(Level A)

**WCAG:** Success Criterion 1.4.1 Use of Color 

> 

Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element. Note

This success criterion addresses color perception specifically. Other forms of perception are covered in [Guideline 1.3](https://www.w3.org/TR/WCAG22/#adaptable) including programmatic access to color and other visual presentation coding.**WCAG2ICT:** Applying SC 1.4.1 Use of Color to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color#intent).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color).

If a mobile platform’s built-in distinction relies only on color, additional visual means must convey the information.
## Success Criterion 1.4.2 Audio Control

(Level A)

**WCAG:** Success Criterion 1.4.2 Audio Control 

> 

If any audio on a web page plays automatically for more than 3 seconds, either a [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to [pause](https://www.w3.org/TR/WCAG22/#dfn-pause) or stop the audio, or a mechanism is available to control audio volume independently from the overall system volume level. Note

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the web page (whether or not it is used to meet other success criteria) must meet this success criterion. See [Conformance Requirement 5: Non-Interference](https://www.w3.org/TR/WCAG22/#cc5). **WCAG2ICT:** Applying SC 1.4.2 Audio Control to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.2](https://www.w3.org/WAI/WCAG22/Understanding/audio-control#intent), replacing “on a web page” with “in the non-web document or software”, “whole page” with “whole non-web document or software”, and “on the web page” with “in the non-web document or software”; removing “See Conformance Requirement 5: Non-Interference”; and adjusting Note 1 to avoid the use of the normative term "must".

With these substitutions, it would read:

**1.4.2 Audio Control:** If any audio [in the **[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] plays automatically for more than 3 seconds, either a [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to pause or stop the audio, or a mechanism is available to control audio volume independently from the overall system volume level.Note 1

Since any content that does not meet this success criterion can interfere with a user's ability to use the [whole non-web document or software], [it would be necessary for] all content [in the non-web document or software] (whether or not it is used to meet other success criteria) [to] meet this success criterion.

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.2](https://www.w3.org/WAI/WCAG22/Understanding/audio-control#intent), replacing “Web page” with “page” and removing “See Conformance Requirement 5: Non-Interference”.

With these substitutions, it would read:

**1.4.2 Audio Control:** If any audio on a **[page](#page)** plays automatically for more than 3 seconds, either a mechanism is available to pause or stop the audio, or a [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to control audio volume independently from the overall system volume level.

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole **[page](#page)**, all content on the **[page](#page)** (whether it is used to meet other success criteria or not) must meet this success criterion.
## Success Criterion 1.4.3 Contrast (Minimum)

(Level AA)

**WCAG:** Success Criterion 1.4.3 Contrast (Minimum) 

> 

The visual presentation of [text](https://www.w3.org/TR/WCAG22/#dfn-text) and [images of text](https://www.w3.org/TR/WCAG22/#dfn-images-of-text) has a [contrast ratio](https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio) of at least 4.5:1, except for the following: 

**Large Text**
: [Large-scale](https://www.w3.org/TR/WCAG22/#dfn-large-scale) text and images of large-scale text have a contrast ratio of at least 3:1; 

**Incidental**
: Text or images of text that are part of an inactive [user interface component](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components), that are [pure decoration](https://www.w3.org/TR/WCAG22/#dfn-pure-decoration), that are not visible to anyone, or that are part of a picture that contains significant other visual content, have no contrast requirement. 

**Logotypes**
: Text that is part of a logo or brand name has no contrast requirement.**WCAG2ICT:** Applying SC 1.4.3 Contrast Minimum to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum#intent).Note (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #28 on GitHub ](https://github.com/w3c/matf/issues/28)
## Success Criterion 1.4.4 Resize Text

(Level AA)

**WCAG:** Success Criterion 1.4.4 Resize Text 

> 

Except for [captions](https://www.w3.org/TR/WCAG22/#dfn-captions) and [images of text](https://www.w3.org/TR/WCAG22/#dfn-images-of-text), [text](https://www.w3.org/TR/WCAG22/#dfn-text) can be resized without [assistive technology](https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies) up to 200 percent without loss of content or functionality. **WCAG2ICT:** Applying SC 1.4.4 Resize Text to Non-Web Documents and Software 

> 

This success criterion is problematic to apply directly to non-web software because not all platforms provide text enlargement features that increase all displayed text to 200%. Non-web software needs to work with platform capabilities where they exist, but when the platform has text resizing that up to 200%, but not all text types scale to 200%, it is unreasonable for all apps on a particular platform to be required to build in their own text resizing. A reasonable expectation would be for non-web software to work with the text sizing features to the extent the platform provides. Doing so would still address the user needs identified in the [Intent from Understanding Success Criterion 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text#intent). The following criterion is recommended as a substitute for the WCAG language:

Except for captions and images of text, text can be resized without loss of content or functionality and without assistive technology either up to 200 percent or, if the platform provides text resizing capabilities but it does not reach 200 percent for all text, up to the text sizing capabilities of the platform.Note 1 (Added)

It is best practice to use only fonts that allow for scaling without loss of quality (e.g. pixelized presentation). This applies in particular to embedded fonts.

Note 2 (Added) (for non-web documents)

[Content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web) for which there are viewers or editors with a 200 percent zoom feature would automatically satisfy this success criterion when used with such viewers or editors, unless the content will not work with that zoom feature.

Note 3 (Added) (for non-web software)

The [Intent section in Understanding 1.4.4 Resize Text](http://section) refers to the ability to allow users to enlarge the text on screen at least up to 200% without needing to use [assistive technologies](https://www.w3.org/TR/wcag2ict-22/#dfn-assistive-technologies). This means that the [non-web software](https://www.w3.org/TR/wcag2ict-22/#software) provides some means for enlarging the text 200% (zoom or otherwise) without loss of [content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web) or functionality, or that the non-web software works with the platform features to satisfy this success criterion.

Note 4 (Added) (for non-web software)

For non-web software, sometimes the platform provides text scaling to 200% for most, but not all text (e.g. headings, which are naturally large, may not be increased in size to 200%, but other text does increase to 200%). In such cases, authors would only need to support text scaling to the extent provided by user settings in the platform, without losing content or functionality, to satisfy this success criterion.

Note 5 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #3 on GitHub ](https://github.com/w3c/matf/issues/3)
## Success Criterion 1.4.5 Images of Text

(Level AA)

**WCAG:** Success Criterion 1.4.5 Images of Text 

> 

If the technologies being used can achieve the visual presentation, [text](https://www.w3.org/TR/WCAG22/#dfn-text) is used to convey information rather than [images of text](https://www.w3.org/TR/WCAG22/#dfn-images-of-text) except for the following: 

**Customizable**
: The image of text can be [visually customized](https://www.w3.org/TR/WCAG22/#dfn-visually-customized) to the user's requirements; 

**Essential**
: A particular presentation of text is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) to the information being conveyed. Note

Logotypes (text that is part of a logo or brand name) are considered essential.**WCAG2ICT:** Applying SC 1.4.5 Images of Text to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.5](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text#intent).Note (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.5](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text#intent).
## Success Criterion 1.4.10 Reflow

(Level AA)

**WCAG:** Success Criterion 1.4.10 Reflow 

> 

Content can be presented without loss of information or functionality, and without requiring scrolling in two dimensions for:

- Vertical scrolling content at a width equivalent to 320 [CSS pixels](https://www.w3.org/TR/WCAG22/#dfn-css-pixels);
- Horizontal scrolling content at a height equivalent to 256 [CSS pixels](https://www.w3.org/TR/WCAG22/#dfn-css-pixels).

Except for parts of the content which require two-dimensional layout for usage or meaning.Note 1

320 CSS pixels is equivalent to a starting [viewport](https://www.w3.org/TR/WCAG22/#dfn-viewport) width of 1280 CSS pixels wide at 400% zoom. For web content which is designed to scroll horizontally (e.g., with vertical text), 256 CSS pixels is equivalent to a starting viewport height of 1024 CSS pixels at 400% zoom.Note 2

Examples of content which requires two-dimensional layout are images required for understanding (such as maps and diagrams), video, games, presentations, data tables (not individual cells), and interfaces where it is necessary to keep toolbars in view while manipulating content. It is acceptable to provide two-dimensional scrolling for such parts of the content.**WCAG2ICT:** Applying SC 1.4.10 Reflow to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html#intent), replacing “web content” with “content”.

With this substitution, it would read:

**1.4.10 Reflow:** Content can be presented without loss of information or functionality, and without requiring scrolling in two dimensions for:

- Vertical scrolling content at a width equivalent to 320 [CSS pixels](https://www.w3.org/TR/wcag2ict-22/#dfn-css-pixels);
- Horizontal scrolling content at a height equivalent to 256 [CSS pixels](https://www.w3.org/TR/wcag2ict-22/#dfn-css-pixels).

Except for parts of the content which require two-dimensional layout for usage or meaning.Note 1

320 CSS pixels is equivalent to a starting viewport width of 1280 CSS pixels wide at 400% zoom. For [**[content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web)**] which is designed to scroll horizontally (e.g., with vertical text), 256 CSS pixels is equivalent to a starting viewport height of 1024 CSS pixels at 400% zoom.

Note 2

Examples of content which requires two-dimensional layout are images required for understanding (such as maps and diagrams), video, games, presentations, data tables (not individual cells), and interfaces where it is necessary to keep toolbars in view while manipulating content. It is acceptable to provide two-dimensional scrolling for such parts of the content.

Note 3 (Added)

In technologies where CSS is not used, the definition of 'CSS pixel' applies as described in [Applying “CSS pixel” to Non-Web Documents and Software](https://www.w3.org/TR/wcag2ict-22/#applying-css-pixel-to-non-web-documents-and-software).

Note 4 (Added) (for non-web documents)

If a [non-web document](https://www.w3.org/TR/wcag2ict-22/#document) type and its available [user agents](https://www.w3.org/TR/wcag2ict-22/#user-agent) do not support reflow, it may not be possible for a document of that type to satisfy this success criterion.

Note 5 (Added) (for non-web software)

The intent section refers to the ability for content to reflow (for vertical scrolling content at a width equivalent to 320 CSS pixels, or for horizontal scrolling content at a height equivalent to 256 CSS pixels) when user agent zooming is used to scale content or when the [viewport](https://www.w3.org/TR/wcag2ict-22/#dfn-viewport) changes in width. For [non-web software](https://www.w3.org/TR/wcag2ict-22/#software), this means that when users scale content, adjust the size of a window, dialog, or other resizable content area, or change the screen resolution, the content will reflow without loss of information or functionality, and without requiring scrolling in two dimensions; or that the non-web software works with platform features that satisfy this success criterion.

Note 6 (Added) (for non-web software)

Non-web software will have more frequent cases where two-dimensional layout is relied upon for usage or meaning than what occurs on the Web. For example:

- When the non-web software has a complex user interface with toolbars that need to be visible while manipulating content, as explained in the Intent from Understanding 1.4.10 Reflow.
Note 7 (Added) (for non-web software)

As written, this success criterion can only be met by non-web software where the underlying user agent or platform software can present content at a width equivalent to 320 CSS pixels for vertical scrolling content and a height equivalent to 256 CSS pixels for horizontal scrolling content.

When the underlying user agent or platform software does not support these dimensions for scrolling, reflow is encouraged as this capability is important to people with low vision. As a reasonable benchmark, evaluate at the nearest size to what the Reflow success criterion specifies.

When users modify zoom, scaling, and/or display resolution at the platform software level (e.g. Operating System), it impacts the size of all applications and the [platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software) itself. This can result in improved readability in some applications but unwanted consequences in others.

Note 8 (Added) (for non-web software)

Some non-web software applications provide a mode of operation where reflow is possible, while other modes are unable to reflow. An example is a document authoring tool, which includes both a "print preview mode" (without reflow, for users to view the spatial formatting) and a "drafting view mode" where reflow is supported. Such software would satisfy this success criterion as long as there is no loss of information or functionality in the drafting view.

Note 9 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #4 on GitHub ](https://github.com/w3c/matf/issues/4)
## Success Criterion 1.4.11 Non-text Contrast

(Level AA)

**WCAG:** Success Criterion 1.4.11 Non-text Contrast 

> 

The visual [presentation](https://www.w3.org/TR/WCAG22/#dfn-presentation) of the following have a [contrast ratio](https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio) of at least 3:1 against adjacent color(s):

**User Interface Components**
: Visual information required to identify [user interface components](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) and [states](https://www.w3.org/TR/WCAG22/#dfn-states), except for inactive components or where the appearance of the component is determined by the [user agent](https://www.w3.org/TR/WCAG22/#dfn-user-agents) and not modified by the author;

**Graphical Objects**
: Parts of graphics required to understand the content, except when a particular presentation of graphics is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) to the information being conveyed.**WCAG2ICT:** Applying SC 1.4.11 Non-text Contrast to Non-Web Documents and Software 

> 

This applies directly as written and as described in [Intent from Understanding Success Criterion 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html#intent), replacing "user agent" with "user agent or other platform software".

With this substitution, it would read:

**1.4.11 Non-text Contrast:** The visual [presentation](https://www.w3.org/TR/WCAG22/#dfn-presentation) of the following have a [contrast ratio](https://www.w3.org/TR/wcag2ict-22/#dfn-contrast-ratio) of at least 3:1 against adjacent color(s):

**User Interface Components**
: Visual information required to identify [user interface components](https://www.w3.org/TR/wcag2ict-22/#dfn-user-interface-components) and [states](https://www.w3.org/TR/WCAG22/#dfn-states), except for inactive components or where the appearance of the component is determined by the [**[user agent](https://www.w3.org/TR/wcag2ict-22/#user-agent)** or other **[platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software)**] and not modified by the author;

**Graphical Objects**
: Parts of graphics required to understand the content, except when a particular presentation of graphics is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) to the information being conveyed.Note 1 (Added)

An example of appearance modification by the author is content that sets the visual style of a control, such as a color or border, to differ from the default style for the user agent or platform.

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #49 on GitHub ](https://github.com/w3c/matf/issues/49)
## Success Criterion 1.4.12 Text Spacing

(Level AA)

**WCAG:** Success Criterion 1.4.12 Text Spacing 

> 

In content implemented using markup languages that support the following [text](https://www.w3.org/TR/WCAG22/#dfn-text)[style properties](https://www.w3.org/TR/WCAG22/#dfn-style-properties), no loss of content or functionality occurs by setting all of the following and by changing no other style property:

- Line height (line spacing) to at least 1.5 times the font size;
- Spacing following paragraphs to at least 2 times the font size;
- Letter spacing (tracking) to at least 0.12 times the font size;
- Word spacing to at least 0.16 times the font size.

Exception: [Human languages](https://www.w3.org/TR/WCAG22/#dfn-human-language-s) and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script.Note 1

Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost.Note 2

Writing systems for some languages use different text spacing settings, such as paragraph start indent. Authors are encouraged to follow locally available guidance for improving readability and legibility of text in their writing system.**WCAG2ICT:** Applying SC 1.4.12 Text Spacing to Non-Web Documents and Software 

> 

This applies directly as written and as described in [Intent from Understanding Success Criterion 1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html#intent). Note 1 (Added)

This success criterion only applies to [non-web documents](https://www.w3.org/TR/wcag2ict-22/#document) and [software](https://www.w3.org/TR/wcag2ict-22/#software) that are implemented using markup languages and allow the user to modify these text spacing properties.

Note 2 (Added) (for non-web documents)

There are several mechanisms that allow users to modify a document's text spacing properties of content implemented in markup languages. For example, an eBook technology may have an available user agent that allows users to override document text styles. When such a mechanism is available, the success criterion requires that the content responds appropriately to it.

Note 3 (Added) (for non-web software)

There are several mechanisms that allow users to modify software's text spacing properties of content implemented in markup languages. For example, a software application may provide a "user style sheet" facility to modify the appearance of the software's own user interface. This success criterion does not mean that non-web software needs to implement their own mechanisms to allow users to set text spacing; however, when such a mechanism is available, the success criterion requires that the content responds appropriately to it.

Note 4 (Added) (for non-web software)

"Content implemented using markup languages" includes parts of software that use markup internally to define a user interface. Examples of markup languages that are used internally to define a software user interface include but are not limited to: HTML (e.g., in [Electron](https://www.electronjs.org/) applications or iOS application web views), XAML, XML (e.g., in Android application layouts), and XUL.

Note 5 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing), replacing "content implemented using markup languages" with "content".

With these substitutions, it would read:

**1.4.12 Text Spacing:** In **[content](#content)** that support the following text style properties, no loss of [content](#content) or functionality occurs by setting all of the following and by changing no other style property:

- Line height (line spacing) to at least 1.5 times the font size;
- Spacing following paragraphs to at least 2 times the font size;
- Letter spacing (tracking) to at least 0.12 times the font size;
- Word spacing to at least 0.16 times the font size.

Exception: [Human languages](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing#dfn-human-language) and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script.

Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost.

Writing systems for some languages use different text spacing settings, such as paragraph start indent. Authors are encouraged to follow locally available guidance for improving readability and legibility of text in their writing system.

If a mobile platform does not include a way for users to override text style properties, this success criterion is not applicable.
## Success Criterion 1.4.13 Content on Hover or Focus

(Level AA)

**WCAG:** Success Criterion 1.4.13 Content on Hover or Focus 

> 

Where receiving and then removing pointer hover or keyboard focus triggers additional content to become visible and then hidden, the following are true:

**Dismissible**
: A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to dismiss the additional content without moving pointer hover or keyboard focus, unless the additional content communicates an [input error](https://www.w3.org/TR/WCAG22/#dfn-input-error) or does not obscure or replace other content;

**Hoverable**
: If pointer hover can trigger the additional content, then the pointer can be moved over the additional content without the additional content disappearing;

**Persistent**
: The additional content remains visible until the hover or focus trigger is removed, the user dismisses it, or its information is no longer valid.

Exception: The visual presentation of the additional content is controlled by the [user agent](https://www.w3.org/TR/WCAG22/#dfn-user-agents) and is not modified by the author.Note 1

Examples of additional content controlled by the user agent include browser tooltips created through use of the HTML[`title` attribute](https://html.spec.whatwg.org/multipage/dom.html#the-title-attribute) [[HTML](https://www.w3.org/TR/WCAG22/#bib-html)].Note 2

Custom tooltips, sub-menus, and other nonmodal popups that display on hover and focus are examples of additional content covered by this criterion.Note 3

This criterion applies to content that appears in addition to the triggering component itself. Since hidden components that are made visible on keyboard focus (such as links used to skip to another part of a page) do not present additional content they are not covered by this criterion.**WCAG2ICT:** Applying SC 1.4.13 Content on Hover or Focus to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html), replacing "user agent" with "user agent or other platform software", "browser tooltips" with "tooltips", and "the HTML title attribute" with "user interface object attributes".

With these substitutions, it would read:

**1.4.13 Content on Hover or Focus:** Where receiving and then removing pointer hover or keyboard focus triggers additional content to become visible and then hidden, the following are true:

**Dismissible**
: A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to dismiss the additional content without moving pointer hover or keyboard focus, unless the additional content communicates an [input error](https://www.w3.org/TR/wcag2ict-22/#dfn-input-error) or does not obscure or replace other content;

**Hoverable**
: If pointer hover can trigger the additional content, then the pointer can be moved over the additional content without the additional content disappearing;

**Persistent**
: The additional content remains visible until the hover or focus trigger is removed, the user dismisses it, or its information is no longer valid.

Exception: The visual presentation of the additional content is controlled by the [**[user agent](https://www.w3.org/TR/wcag2ict-22/#user-agent)** or other **[platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software)**] and is not modified by the author.Note 1

Examples of additional content controlled by the [user agent or other platform software] include [tooltips] created through use of [user interface object attributes].

Note 2Custom tooltips, sub-menus, and other nonmodal popups that display on hover and focus are examples of additional content covered by this criterion.Note 3

This criterion applies to content that appears in addition to the triggering component itself. Since hidden components that are made visible on keyboard focus (such as links used to skip to another part of a page) do not present additional content they are not covered by this criterion.

Placeholder

[ Read issue #6 on GitHub ](https://github.com/w3c/matf/issues/6)
## Success Criterion 2.1.1 Keyboard

(Level A)

**WCAG:** Success Criterion 2.1.1 Keyboard 

> 

All [functionality](https://www.w3.org/TR/WCAG22/#dfn-functionality) of the content is operable through a [keyboard interface](https://www.w3.org/TR/WCAG22/#dfn-keyboard-interface) without requiring specific timings for individual keystrokes, except where the underlying function requires input that depends on the path of the user's movement and not just the endpoints. Note 1

This exception relates to the underlying function, not the input technique. For example, if using handwriting to enter text, the input technique (handwriting) requires path-dependent input but the underlying function (text input) does not. Note 2

This does not forbid and should not discourage providing mouse input or other input methods in addition to keyboard operation. **WCAG2ICT:** Applying SC 2.1.1 Keyboard to Non-Web Software 

> 

Where ICT is or includes non-web software that can be run on a software platform that provides a device-independent keyboard interface service, this applies directly as written, and as described in [Intent from Understanding Success Criterion 2.1.1](https://www.w3.org/WAI/WCAG22/Understanding/keyboard#intent).Note 1 (Added) (for non-web software)

Keyboard interface does not refer to a physical device but to the service of [platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software) (e.g. operating system, browser, etc.) that provides the software with keystrokes from any keyboard or keyboard substitute. When the [non-web software](https://www.w3.org/TR/wcag2ict-22/#software) supports such a device-independent service of the platform software, and the non-web software functionality is made fully operable through the service, then this success criterion would be satisfied.

Note 2 (Added) (for non-web software)

A "device-independent keyboard interface service" refers to the platform service that provides keystrokes to any software running on the platform.

Note 3 (Added) (for non-web software)

Inclusion of an on-screen keyboard can be done as well but does not satisfy this requirement since it does not allow for the use of keyboard alternatives whereas support of input from the device-independent keyboard interface service does.

Note 4 (Added) (for non-web software)

This success criterion does not imply that non-web software always needs to directly support a keyboard or “keyboard interface” if one is not provided by the platform software. But if one is provided, the software needs to make all functionality available through it - unless the exception applies.

Note 5 (Added) (for non-web software)

Nor does this success criterion imply that non-web software always needs to provide its own [virtual keyboard](https://www.w3.org/TR/wcag2ict-22/#virtual-keyboard). But if it does, then the non-web software still needs to support keyboard input from any keyboard interface provided by the platform software.

Note 6 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #12 on GitHub ](https://github.com/w3c/matf/issues/12)
## Success Criterion 2.1.2 No Keyboard Trap

(Level A)

**WCAG:** Success Criterion 2.1.2 No Keyboard Trap 

> 

If keyboard focus can be moved to a component of the page using a [keyboard interface](https://www.w3.org/TR/WCAG22/#dfn-keyboard-interface), then focus can be moved away from that component using only a keyboard interface, and, if it requires more than unmodified arrow or tab keys or other standard exit methods, the user is advised of the method for moving focus away. Note

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the web page (whether it is used to meet other success criteria or not) must meet this success criterion. See [Conformance Requirement 5: Non-Interference](https://www.w3.org/TR/WCAG22/#cc5). **WCAG2ICT:** Applying SC 2.1.2 No Keyboard Trap to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.1.2](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap#intent), replacing “page” with “non-web document or software” and “on the web page” with "in the non-web document or software"; removing “See Conformance Requirement 5: Non-Interference”; and adjusting Note 1 to avoid the use of the normative term "must".

With these substitutions, it would read:

**2.1.2 No Keyboard Trap:** If keyboard focus can be moved to a component of the [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] using a [keyboard interface](https://www.w3.org/TR/wcag2ict-22/#dfn-keyboard-interface), then focus can be moved away from that component using only a keyboard interface, and, if it requires more than unmodified arrow or tab keys or other standard exit methods, the user is advised of the method for moving focus away.Note 1

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**], [it would be necessary for] all content [in the non-web document or software] (whether it is used to meet other success criteria or not) [to] meet this success criterion.

Note 2 (Added)

Standard exit methods may vary by platform. For example, on many desktop platforms, the Escape key is a standard method for exiting.

Note 3 (Added) (for non-web software)

This criterion applies when focus can be moved using a keyboard interface. Some software may accept input from a keyboard, keypad, or controller, yet not offer any mechanism for focus; for example, the keys are mapped directly to functions without moving focus between on-screen controls. In this case, there is no concept of focus, and therefore keyboard traps cannot exist and this success criterion would be satisfied.

Note 4 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #30 on GitHub ](https://github.com/w3c/matf/issues/30)
## Success Criterion 2.1.4 Character Key Shortcuts

(Level A)

**WCAG:** Success Criterion 2.1.4 Character Key Shortcuts 

> 

If a [keyboard shortcut](https://www.w3.org/TR/WCAG22/#dfn-keyboard-shortcuts) is implemented in content using only letter (including upper- and lower-case letters), punctuation, number, or symbol characters, then at least one of the following is true:

**Turn off**
: A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to turn the shortcut off;

**Remap**
: A mechanism is available to remap the shortcut to include one or more non-printable keyboard keys (e.g., Ctrl, Alt);

**Active only on focus**
: The keyboard shortcut for a [user interface component](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) is only active when that component has focus.**WCAG2ICT:** Applying SC 2.1.4 Character Key Shortcuts to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.1.4](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html).Note 1 (Added) (for non-web software)

The WCAG2ICT interpretation is that a long press of a key (2 seconds or more) and other accessibility features provided by the platform do not meet the WCAG definition of a keyboard shortcut. See the [keyboard shortcut](https://www.w3.org/TR/wcag2ict-22/#dfn-keyboard-shortcuts) definition for more details.

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.1.4](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts).

The WCAG2ICT interpretation is that a long press of a key (2 seconds or more) and other accessibility features provided by the platform do not meet the WCAG definition of a keyboard shortcut. See the [keyboard shortcut](https://www.w3.org/TR/wcag2ict-22/#dfn-keyboard-shortcuts) definition for more details.

The WCAG2Mobile interpretation aligns with WCAG2ICT, emphasizing that long presses and other accessibility features are not addressed by this success criterion.
## Success Criterion 2.2.1 Timing Adjustable

(Level A)

**WCAG:** Success Criterion 2.2.1 Timing Adjustable 

> 

For each time limit that is set by the content, at least one of the following is true:

**Turn off**
: The user is allowed to turn off the time limit before encountering it; or

**Adjust**
: The user is allowed to adjust the time limit before encountering it over a wide range that is at least ten times the length of the default setting; or 

**Extend**
: The user is warned before time expires and given at least 20 seconds to extend the time limit with a simple action (for example, "press the space bar"), and the user is allowed to extend the time limit at least ten times; or 

**Real-time Exception**
: The time limit is a required part of a [real-time event](https://www.w3.org/TR/WCAG22/#dfn-real-time-events) (for example, an auction), and no alternative to the time limit is possible; or 

**Essential Exception**
: The time limit is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) and extending it would invalidate the activity; or 

**20 Hour Exception**
: The time limit is longer than 20 hours.Note

This success criterion helps ensure that users can complete tasks without unexpected changes in content or context that are a result of a time limit. This success criterion should be considered in conjunction with [Success Criterion 3.2.1](https://www.w3.org/TR/WCAG22/#on-focus), which puts limits on changes of content or context as a result of user action. **WCAG2ICT:** Applying SC 2.2.1 Timing Adjustable to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.2.1](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable#intent), replacing “ content” with “non-web document or software”.

With this substitution, it would read:

**2.2.1 Timing Adjustable:** For each time limit that is set by the [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**], at least one of the following is true:

**Turn off**
: The user is allowed to turn off the time limit before encountering it; or

**Adjust**
: The user is allowed to adjust the time limit before encountering it over a wide range that is at least ten times the length of the default setting; or

**Extend**
: The user is warned before time expires and given at least 20 seconds to extend the time limit with a simple action (for example, “press the space bar”), and the user is allowed to extend the time limit at least ten times; or

**Real-time Exception**
: The time limit is a required part of a real-time event (for example, an auction), and no alternative to the time limit is possible; or

**Essential Exception**
: The time limit is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) and extending it would invalidate the activity; or

**20 Hour Exception**
: The time limit is longer than 20 hours.Note

This success criterion helps ensure that users can complete tasks without unexpected changes in content or context that are a result of a time limit. This success criterion should be considered in conjunction with [Success Criterion 3.2.1](https://www.w3.org/TR/WCAG22/#on-focus), which puts limits on changes of content or context as a result of user action.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.2.1](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable#intent).

With this substitution, it would read:

**2.2.1 Timing Adjustable:** For each time limit that is set by the [content](#content), at least one of the following is true:

- Turn off: The user is allowed to turn off the time limit before encountering it; or
- Adjust: The user is allowed to adjust the time limit before encountering it over a wide range that is at least ten times the length of the default setting; or
- Extend: The user is warned before time expires and given at least 20 seconds to extend the time limit with a simple action (for example, “press the space bar”), and the user is allowed to extend the time limit at least ten times; or
- Real-time Exception: The time limit is a required part of a real-time event (for example, an auction), and no alternative to the time limit is possible; or
- Essential Exception: The time limit is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) and extending it would invalidate the activity; or
- 20 Hour Exception: The time limit is longer than 20 hours.

This success criterion helps ensure that users can complete tasks without unexpected changes in content or context that are a result of a time limit. This success criterion should be considered in conjunction with [Success Criterion 3.2.1](https://www.w3.org/TR/WCAG22/#on-focus), which puts limits on changes of content or context as a result of user action.
## Success Criterion 2.2.2 Pause, Stop, Hide

(Level A)

**WCAG:** Success Criterion 2.2.2 Pause, Stop, Hide 

> 

For moving, [blinking](https://www.w3.org/TR/WCAG22/#dfn-blinking), scrolling, or auto-updating information, all of the following are true: 

**Moving, blinking, scrolling**
: For any moving, blinking or scrolling information that (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) for the user to [pause](https://www.w3.org/TR/WCAG22/#dfn-pause), stop, or hide it unless the movement, blinking, or scrolling is part of an activity where it is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential); and 

**Auto-updating**
: For any auto-updating information that (1) starts automatically and (2) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it or to control the frequency of the update unless the auto-updating is part of an activity where it is essential. Note 1

For requirements related to flickering or flashing content, refer to [Guideline 2.3](https://www.w3.org/TR/WCAG22/#seizures-and-physical-reactions). Note 2

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the web page (whether it is used to meet other success criteria or not) must meet this success criterion. See [Conformance Requirement 5: Non-Interference](https://www.w3.org/TR/WCAG22/#cc5). Note 3

Content that is updated periodically by software or that is streamed to the user agent is not required to preserve or present information that is generated or received between the initiation of the pause and resuming presentation, as this may not be technically possible, and in many situations could be misleading to do so. Note 4

An animation that occurs as part of a preload phase or similar situation can be considered essential if interaction cannot occur during that phase for all users and if not indicating progress could confuse users or cause them to think that content was frozen or broken. **WCAG2ICT:** Applying SC 2.2.2 Pause, Stop, Hide to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide#intent), replacing “page” with “non-web document or software” and “on the web page” with “in the non-web document or software”; removing “See Conformance Requirement 5: Non-Interference” in Note 2 of the success criterion; and adjusting Note 2 to avoid the use of the normative term "must".

With these substitutions, it would read:

**2.2.2 Pause, Stop, Hide:** For moving, [blinking](https://www.w3.org/TR/WCAG22/#dfn-blinking), scrolling, or auto-updating information, all of the following are true:

**Moving, blinking, scrolling**
: For any moving, blinking or scrolling information that (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a mechanism for the user to [pause](https://www.w3.org/TR/WCAG22/#dfn-pause)), stop, or hide it unless the movement, blinking, or scrolling is part of an activity where it is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential); and

**Auto-updating**
: For any auto-updating information that (1) starts automatically and (2) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it or to control the frequency of the update unless the auto-updating is part of an activity where it is essential.Note 1

For requirements related to flickering or flashing content, refer to [Guideline 2.3](https://www.w3.org/TR/WCAG22/#seizures-and-physical-reactions).

Note 2

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**], [it would be necessary for] all content [in the non-web document or software] (whether it is used to meet other success criteria or not) [to] meet this success criterion.

Note 3

Content that is updated periodically by software or that is streamed to the user agent is not required to preserve or present information that is generated or received between the initiation of the pause and resuming presentation, as this may not be technically possible, and in many situations could be misleading to do so.

Note 4

An animation that occurs as part of a preload phase or similar situation can be considered essential if interaction cannot occur during that phase for all users and if not indicating progress could confuse users or cause them to think that content was frozen or broken.

Note 5 (Added)

While the success criterion uses the term “information”, the WCAG 2 [Intent from Understanding Success Criterion 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide#intent) makes it clear that this is to be applied to all content. Any [content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web), even if just decorative, that is updated automatically, blinks, or moves may create an accessibility barrier.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide#intent), replacing “Web page” with “page” and removing “See Conformance Requirement 5: Non-Interference” in Note 2 of the success criterion.

With these substitutions, it would read:

**2.2.2 Pause, Stop, Hide:** For moving, [blinking](https://www.w3.org/TR/WCAG22/#dfn-blinking), scrolling, or auto-updating information, all of the following are true:

**Moving, blinking, scrolling**

For any moving, blinking or scrolling information that (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a mechanism for the user to [pause](https://www.w3.org/TR/WCAG22/#dfn-pause), stop, or hide it unless the movement, blinking, or scrolling is part of an activity where it is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential); and

**Auto-updating**

For any auto-updating information that (1) starts automatically and (2) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it or to control the frequency of the update unless the auto-updating is part of an activity where it is essential.

For requirements related to flickering or flashing content, refer to [Guideline 2.3](https://www.w3.org/TR/WCAG22/#seizures-and-physical-reactions).

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole **[page](#page)**, all content on the [page](#page) (whether it is used to meet other success criteria or not) must meet this success criterion.

Content that is updated periodically by software or that is streamed to the user agent is not required to preserve or present information that is generated or received between the initiation of the pause and resuming presentation, as this may not be technically possible, and in many situations could be misleading to do so.

An animation that occurs as part of a preload phase or similar situation can be considered essential if interaction cannot occur during that phase for all users and if not indicating progress could confuse users or cause them to think that content was frozen or broken.

While the success criterion uses the term “information”, the WCAG 2 Intent section makes it clear that this is to be applied to all content. Any content, whether informative or decorative, that is updated automatically, blinks, or moves may create an accessibility barrier.
## Success Criterion 2.3.1 Three Flashes or Below Threshold

(Level A)

**WCAG:** Success Criterion 2.3.1 Three Flashes or Below Threshold 

> 

[Web pages](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) do not contain anything that flashes more than three times in any one second period, or the [flash](https://www.w3.org/TR/WCAG22/#dfn-flashes) is below the [general flash and red flash thresholds](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds). Note

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the web page (whether it is used to meet other success criteria or not) must meet this success criterion. See [Conformance Requirement 5: Non-Interference](https://www.w3.org/TR/WCAG22/#cc5). **WCAG2ICT:** Applying SC 2.3.1 Three Flashes or Below Threshold to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold#intent), replacing “web pages” with “non-web documents or software” , “page” with “non-web document or software”, and “on the web page” with “in the non-web document or software”; removing “See Conformance Requirement 5: Non-Interference”; and adjusting Note 1 to avoid the use of the normative term "must".

With these substitutions, it would read:

**2.3.1 Three Flashes or Below Threshold:**[**[Non-web documents](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] do not contain anything that flashes more than three times in any one second period, or the [flash](https://www.w3.org/TR/WCAG22/#dfn-flashes) is below the [general flash and red flash thresholds](https://www.w3.org/TR/wcag2ict-22/#dfn-general-flash-and-red-flash-thresholds).Note

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**], [it would be necessary for] all content [in the non-web document or software] (whether it is used to meet other success criteria or not) [to] meet this success criterion.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold#intent), replacing “Web pages” with “pages” and “Web page” with “page”; and removing “See Conformance Requirement 5: Non-Interference”.

With these substitutions, it would read:

**2.3.1 Three Flashes or Below Threshold:****[Pages](#page)** do not contain anything that flashes more than three times in any one second period, or the [flash](https://www.w3.org/TR/WCAG22/#dfn-flashes) is below the [general flash and red flash thresholds](https://www.w3.org/TR/wcag2ict-22/#dfn-general-flash-and-red-flash-thresholds).

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole **[page](#page)**, all content on the [page](#page) (whether it is used to meet other success criteria or not) must meet this success criterion.
## Success Criterion 2.4.1 Bypass Blocks

(Level A)

**WCAG:** Success Criterion 2.4.1 Bypass Blocks 

> 

A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to bypass blocks of content that are repeated on multiple [web pages](https://www.w3.org/TR/WCAG22/#dfn-web-page-s). **WCAG2ICT:** Applying SC 2.4.1 Bypass Blocks to Non-Web Documents and Software 

> 

This applies directly as written and described in [Intent from Understanding Success Criterion 2.4.1](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks#intent), replacing “on multiple web pages” with “in multiple non-web documents in a set of non-web documents, or in multiple software programs in a set of software programs” to explicitly state that the multiple documents (or software programs) are part of a set rather than any two documents or pieces of software.

With these substitutions, this success criterion would read:

**2.4.1 Bypass Blocks:** A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to bypass blocks of content that are repeated [in multiple **[non-web documents](https://www.w3.org/TR/wcag2ict-22/#document)** in a **[set of non-web documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents)**, or in multiple **[software programs](https://www.w3.org/TR/wcag2ict-22/#software)** in a **[set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs)**].Note 1 (Added)

See [set of documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents) and [set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs) in the Key Terms section to determine when a group of documents or software programs is considered a set for this success criterion. Those implementing this document (WCAG2ICT) will need to consider if this success criterion is appropriate to apply to non-web documents and software. See the [Interpretation of Web Terminology in a Non-web Context](https://www.w3.org/TR/wcag2ict-22/#interpretation-of-web-terminology-in-a-non-web-context).

Note 2 (Added)

Individual documents or software programs (not in a set) would automatically satisfy this success criterion because this success criterion applies only to things that appear in a set.

Note 3 (Added)

Although not required by the success criterion, being able to bypass blocks of content that are repeated *within* non-web documents or software directly addresses user needs identified in the Intent section for this success criterion, and is generally considered best practice.

Note 4 (Added) (for non-web software)

Sets of software that meet this definition appear to be extremely rare.

Note 5 (Added) (for non-web software)

Many software user interface components have built-in mechanisms to navigate directly to / among them, which also have the effect of skipping over or bypassing blocks of content.

Note 6 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #8 on GitHub ](https://github.com/w3c/matf/issues/8)
## Success Criterion 2.4.2 Page Titled

(Level A)

**WCAG:** Success Criterion 2.4.2 Page Titled 

> 

[Web pages](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) have titles that describe topic or purpose. **WCAG2ICT:** Applying SC 2.4.2 Page Titled to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.4.2](https://www.w3.org/WAI/WCAG22/Understanding/page-titled#intent) replacing “web pages” with “non-web documents or software”.

With this substitution, it would read:

**2.4.2 Page Titled:**[**[Non-web documents](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] have titles that describe topic or purpose.Note 1 (Added)

As described in the WCAG intent, the name of a [non-web software application](https://www.w3.org/TR/wcag2ict-22/#software) or [non-web document](https://www.w3.org/TR/wcag2ict-22/#document) (e.g. document, media file, etc.) is a sufficient title if it describes the topic or purpose.

Note 2 (Added) (for non-web software)

Although not required by this success criterion, ensuring that individual windows or screens have a title (where that title describes the topic or purpose) addresses the user needs identified in the Understanding Success Criterion 2.4.2 Intent section, and is generally considered a best practice.

Note 3 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #9 on GitHub ](https://github.com/w3c/matf/issues/9)
## Success Criterion 2.4.3 Focus Order

(Level A)

**WCAG:** Success Criterion 2.4.3 Focus Order 

> 

If a [web page](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) can be [navigated sequentially](https://www.w3.org/TR/WCAG22/#dfn-navigated-sequentially) and the navigation sequences affect meaning or operation, focusable components receive focus in an order that preserves meaning and operability. **WCAG2ICT:** Applying SC 2.4.3 Focus Order to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.4.3](https://www.w3.org/WAI/WCAG22/Understanding/focus-order#intent) replacing “a web page” with “non-web documents or software”.

With this substitution, it would read:

**2.4.3 Focus Order:** If [**[non-web documents](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] can be [navigated sequentially](https://www.w3.org/TR/WCAG22/#dfn-navigated-sequentially) and the navigation sequences affect meaning or operation, focusable components receive focus in an order that preserves meaning and operability.

Placeholder

[ Read issue #35 on GitHub ](https://github.com/w3c/matf/issues/35)
## Success Criterion 2.4.4 Link Purpose (In Context)

(Level A)

**WCAG:** Success Criterion 2.4.4 Link Purpose (In Context) 

> 

The [purpose of each link](https://www.w3.org/TR/WCAG22/#dfn-purpose-of-each-link) can be determined from the link text alone or from the link text together with its [programmatically determined link context](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determined-link-context), except where the purpose of the link would be [ambiguous to users in general](https://www.w3.org/TR/WCAG22/#dfn-ambiguous-to-users-in-general). **WCAG2ICT:** Applying SC 2.4.4 Link Purpose (In Context) to Non-Web Documents and Software 

> 

This applies directly as written and as described in [Intent from Understanding Success Criterion 2.4.4](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context#intent).Note 1 (Added) (for non-web software)

In non-web software, a “link” is any text string or image in the user interface outside a user interface control that behaves like a hypertext link. This does not include general user interface controls or buttons. (An OK button, for example, would not be a link.)

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in Intent from [Understanding Success Criterion 2.4.4](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context#intent).

Examples of links in mobile applications include, but are not limited to: menu items, submenu lists, navigation bar items, tab bar items and text hyperlinks.

It is considered a best practice to ensure the purpose of all controls can be determined.
## Success Criterion 2.4.5 Multiple Ways

(Level AA)

**WCAG:** Success Criterion 2.4.5 Multiple Ways 

> 

More than one way is available to locate a [web page](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) within a [set of web pages](https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages) except where the web page is the result of, or a step in, a [process](https://www.w3.org/TR/WCAG22/#dfn-processes). **WCAG2ICT:** Applying SC 2.4.5 Multiple Ways to Non-Web Documents and Software 

> 

This applies directly as written and described in [Intent from Understanding Success Criterion 2.4.5](https://www.w3.org/WAI/WCAG22/Understanding/multiple-ways#intent), replacing “web page within a set of web pages” with “non-web document within a set of non-web documents, or a set of software programs within a set of software programs” and "the web page" with "the non-web document or software program**.

With these substitutions, this success criterion would read:

**2.4.5 Multiple Ways:** More than one way is available to locate a [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** within a **[set of non-web documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents)**, or a **[software program](https://www.w3.org/TR/wcag2ict-22/#software)** within a **[set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs)**] except where [the non-web document or software program] is the result of, or a step in, a [process](https://www.w3.org/TR/WCAG22/#dfn-processes).Note 1 (Added)

See [set of documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents) and [set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs) in the Key Terms section to determine when a group of documents or software programs is considered a set for this success criterion. Those implementing this document (WCAG2ICT) will need to consider if this success criterion is appropriate to apply to non-web documents and software. See the [Interpretation of Web Terminology in a Non-web Context](https://www.w3.org/TR/wcag2ict-22/#interpretation-of-web-terminology-in-a-non-web-context).

Note 2 (Added)

The definitions of “[set of documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents)” and “[set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs)” in the Key Terms section are predicated on the ability to navigate from each element of the set to each other, and navigation is a type of locating. So the mechanism used to navigate between elements of the set will be one way of locating information in the set. Non-web environments, generally major operating systems with browse and search capabilities, often provide infrastructure and tools that provide mechanisms for locating content in a set of non-web documents or a set of software programs. For example, it may be possible to browse through the files or programs that make up a set, or search within members of the set for the names of other members. A file directory would be the equivalent of a site map for documents in a set, and a search function in a file system would be equivalent to a web search function for web pages. Such facilities may provide additional ways of locating information in the set.

Note 3 (Added)

While some users may find it useful to have multiple ways to locate some groups of user interface elements within a non-web document or software program, this is not required by the success criterion (and may pose difficulties in some situations).

Note 4 (Added)

The definitions of “[set of documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents)” and “[set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs)” in WCAG2ICT require every item in the set to be independently reachable, and so nothing in such a set can be a “step in a process” that can't be reached any other way. The purpose of the exception—that items in a process are exempt from satisfying this success criterion—is achieved by the definition of set.

Note 5 (Added) (for non-web software)

Sets of software that meet this definition appear to be extremely rare.

Note 6 (Added) (for non-web software)

An example of the use of “a software program that is part of process”, that would meet the exception for this success criterion, would be one where programs are interlinked but the interlinking depends on program A being used before program B, for validation or to initialize the dataset, etc.

Note 7 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #13 on GitHub ](https://github.com/w3c/matf/issues/13)
## Success Criterion 2.4.6 Headings and Labels

(Level AA)

**WCAG:** Success Criterion 2.4.6 Headings and Labels 

> 

Headings and [labels](https://www.w3.org/TR/WCAG22/#dfn-labels) describe topic or purpose. **WCAG2ICT:** Applying SC 2.4.6 Headings and Labels to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.4.6](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels#intent).Note (Added) (for non-web software)

In non-web [software](https://www.w3.org/TR/wcag2ict-22/#software), headings and labels are used to describe sections of [content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web) and controls respectively. In some cases it may be unclear whether a piece of static text is a heading or a label. But whether treated as a label or a heading, the requirement is the same: that if they are present they describe the topic or purpose of the item(s) they are associated with.

This applies directly as written, and as described in Intent from [Understanding Success Criterion 2.4.6](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels#intent).

Examples of headings in mobile applications include, but are not limited to: screen titles, dialog titles and section headers.

Examples of labels in mobile applications include, but are not limited to: button text, tab bar items, toggle labels and input field labels.
## Success Criterion 2.4.7 Focus Visible

(Level AA)

**WCAG:** Success Criterion 2.4.7 Focus Visible 

> 

Any keyboard operable user interface has a mode of operation where the keyboard [focus indicator](https://www.w3.org/TR/WCAG22/#dfn-focus-indicator) is visible. **WCAG2ICT:** Applying SC 2.4.7 Focus Visible to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible#intent).Note (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #51 on GitHub ](https://github.com/w3c/matf/issues/51)
## Success Criterion 2.4.11 Focus Not Obscured (Minimum)

(Level AA)

**WCAG:** Success Criterion 2.4.11 Focus Not Obscured (Minimum) 

> 

New

When a [user interface component](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) receives keyboard focus, the component is not entirely hidden due to author-created content.Note 1

Where content in a configurable interface can be repositioned by the user, then only the initial positions of user-movable content are considered for testing and conformance of this success criterion.Note 2

Content opened by the *user* may obscure the component receiving focus. If the user can reveal the focused component without advancing the keyboard focus, the component with focus is not considered visually hidden due to author-created content.**WCAG2ICT:** Applying SC 2.4.11 Focus not Obscured to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum#intent).

This applies directly as written, and as described in Intent from [Understanding Success Criterion 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html#intent).

**2.4.11 Focus Not Obscured (Minimum):** When a [user interface component](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) receives keyboard focus, the component is not entirely hidden due to author-created content.

Where content in a configurable interface can be repositioned by the user, then only the initial positions of user-movable content are considered for testing and conformance of this success criterion.

Content opened by the *user* may obscure the component receiving focus. If the user can reveal the focused component without advancing the keyboard focus, the component with focus is not considered visually hidden due to author-created content.
## Success Criterion 2.5.1 Pointer Gestures

(Level A)

**WCAG:** Success Criterion 2.5.1 Pointer Gestures 

> 

All [functionality](https://www.w3.org/TR/WCAG22/#dfn-functionality) that uses multipoint or path-based gestures for operation can be operated with a [single pointer](https://www.w3.org/TR/WCAG22/#dfn-single-pointer) without a path-based gesture, unless a multipoint or path-based gesture is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential).Note

This requirement applies to web content that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).**WCAG2ICT:** Applying SC 2.5.1 Pointer Gestures to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.5.1](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures#intent), making changes to the notes for non-web documents by replacing “web content” with "content", for non-web software by replacing "web content that interprets" with "non-web software that interprets" and "user agent" with "underlying platform software".

With these substitutions, the notes would read:Note 1 (for non-web documents)

This requirement applies to [**[content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web)**] that interprets pointer actions (i.e., this does not apply to actions that are required to operate the [user agent](https://www.w3.org/TR/wcag2ict-22/#user-agent) or [assistive technology](https://www.w3.org/TR/wcag2ict-22/#dfn-assistive-technologies)).

Note 2 (Added) (for non-web documents)

Multipoint and path-based gestures are less common in non-web documents. An example where a non-web document author could add such gestures is an interactive prototype document created in a software design tool.

Note 3 (for non-web software)

This requirement applies to [non-web **[software](https://www.w3.org/TR/wcag2ict-22/#software)** that interprets] pointer actions (i.e., this does not apply to actions that are required to operate the [underlying **[platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software)**] or assistive technology).

Note 4 (Added) (for non-web software)

This requirement also applies to platform software, such as user agents, assistive technology software, and operating systems. Each layer is responsible for its own pointer actions only, not for those in an underlying layer.

This applies directly as written, and as described in Intent from [Understanding Success Criterion 2.5.1](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures#intent).

**2.5.1 Pointer Gestures:** All [functionality](https://www.w3.org/TR/WCAG22/#dfn-functionality) that uses multipoint or path-based gestures for operation can be operated with a [single pointer](https://www.w3.org/TR/WCAG22/#dfn-single-pointer) without a path-based gesture, unless a multipoint or path-based gesture is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential).

This requirement applies to mobile applications that interpret pointer actions (i.e., this does not apply to actions that are required to operate the platform software, operating system, or assistive technology). Each layer is responsible for its own pointer actions only, not for those in an underlying layer.

Example 1

Examples of multipoint gestures include pinch-to-zoom, two-finger scrolling, split-tap (where one finger rests on screen while another taps), and multi-finger swipes.

Example 2

Examples of path-based gestures include swipe gestures requiring specific directional input such as carousels and sliders, custom drawing gestures, and pull-to-refresh actions.
## Success Criterion 2.5.2 Pointer Cancellation

(Level A)

**WCAG:** Success Criterion 2.5.2 Pointer Cancellation 

> 

For [functionality](https://www.w3.org/TR/WCAG22/#dfn-functionality) that can be operated using a [single pointer](https://www.w3.org/TR/WCAG22/#dfn-single-pointer), at least one of the following is true:

**No Down-Event**
: The [down-event](https://www.w3.org/TR/WCAG22/#dfn-down-event) of the pointer is not used to execute any part of the function;

**Abort or Undo**
: Completion of the function is on the [up-event](https://www.w3.org/TR/WCAG22/#dfn-up-event), and a [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to abort the function before completion or to undo the function after completion;

**Up Reversal**
: The up-event reverses any outcome of the preceding down-event;

**Essential**
: Completing the function on the down-event is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential).Note 1

Functions that emulate a keyboard or numeric keypad key press are considered essential.Note 2

This requirement applies to web content that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).**WCAG2ICT:** Applying SC 2.5.2 Pointer Cancellation to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.5.2](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html#intent), making changes to the notes for non-web documents by replacing “web content” with "content", for non-web software by replacing "web content that interprets" with "non-web software that interprets" and "user agent" with "underlying platform software".

With these substitutions, the notes would read: Note 1 (for non-web documents)

Functions that emulate a keyboard or numeric keypad key press are considered essential.

Note 2 (for non-web documents)

This requirement applies to [**[content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web)**] that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).

Note 3 (Added) (for non-web documents)

Content that interprets pointer actions and controls which events are used for executing functionality is less common in non-web documents. An example where a non-web document author could add such functionality is an interactive prototype document created in a software design tool.

Note 4 (for non-web software)

Functions that emulate a keyboard or numeric keypad key press are considered essential.

Example (Added): Examples of essential functionality for non-web software are features for meeting environmental energy usage requirements (like waking a device from sleep, power saver mode, and low power state).

Note 5 (for non-web software)

This requirement applies to [non-web **[software](https://www.w3.org/TR/wcag2ict-22/#software)** that interprets] pointer actions (i.e., this does not apply to actions that are required to operate the [underlying **[platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software)**] or assistive technology).

Note 6 (Added) (for non-web software)

This requirement also applies to platform software, such as user agents, assistive technology software, and operating systems. Each layer is responsible for its own pointer actions only, not for those in an underlying layer.

Note 7 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.5.2](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation#intent).

**2.5.2 Pointer Cancellation:** For functionality that can be operated using a single pointer, at least one of the following is true:

**No Down-Event**
:  The down-event of the pointer is not used to execute any part of the function; 

**Abort or Undo**
:  Completion of the function is on the up-event, and a mechanism is available to abort the function before completion or to undo the function after completion; 

**Up Reversal**
:  The up-event reverses any outcome of the preceding down-event; 

**Essential**
:  Completing the function on the down-event is essential. 

This requirement applies to mobile applications that interpret pointer actions (i.e., this does not apply to actions that are required to operate the platform software, operating system, or assistive technology). Each layer is responsible for its own pointer actions only, not for those in an underlying layer.

Functions that emulate a keyboard or numeric keypad key press are considered essential.

The determination of "essential" should focus on whether the function itself requires down-event activation, rather than solely on technological constraints. However, limitations of the underlying technology platform may also constitute valid exceptions where developers cannot provide alternative implementations.**Example:** Examples of essential functionality in mobile applications include: 

- Drawing and sketching functionality where continuous pressure-sensitive input begins on the down-event.
- Keyboard emulation functionality where keys activate on down-event to match expected physical keyboard behavior.
- Musical instrument functionality where the down-event timing is essential to produce the intended sound at the correct moment.
- Gaming functionality requiring precise down-event timing such as rhythm games, sports simulations and action games. 

## Success Criterion 2.5.3 Label in Name

(Level A)

**WCAG:** Success Criterion 2.5.3 Label in Name 

> 

For [user interface components](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) with [labels](https://www.w3.org/TR/WCAG22/#dfn-labels) that include [text](https://www.w3.org/TR/WCAG22/#dfn-text) or [images of text](https://www.w3.org/TR/WCAG22/#dfn-images-of-text), the [name](https://www.w3.org/TR/WCAG22/#dfn-name) contains the text that is presented visually.Note

A best practice is to have the text of the label at the start of the name.**WCAG2ICT:** Applying SC 2.5.3 Label in Name to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.5.3](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html#intent).Note (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in Intent from [Understanding Success Criterion 2.5.3](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name#intent).
## Success Criterion 2.5.4 Motion Actuation

(Level A)

**WCAG:** Success Criterion 2.5.4 Motion Actuation 

> 

[Functionality](https://www.w3.org/TR/WCAG22/#dfn-functionality) that can be operated by device motion or user motion can also be operated by [user interface components](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) and responding to the motion can be disabled to prevent accidental actuation, except when:

**Supported Interface**
: The motion is used to operate functionality through an [accessibility supported](https://www.w3.org/TR/WCAG22/#dfn-accessibility-supported) interface;

**Essential**
: The motion is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) for the function and doing so would invalidate the activity.**WCAG2ICT:** Applying SC 2.5.4 Motion Actuation to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.5.4](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html#intent).

This applies directly as written, and as described in Intent from [Understanding Success Criterion 2.5.4](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation#intent).
## Success Criterion 2.5.7 Dragging Movements

(Level AA)

**WCAG:** Success Criterion 2.5.7 Dragging Movements 

> 

New

All [functionality](https://www.w3.org/TR/WCAG22/#dfn-functionality) that uses a [dragging movement](https://www.w3.org/TR/WCAG22/#dfn-dragging-movements) for operation can be achieved by a [single pointer](https://www.w3.org/TR/WCAG22/#dfn-single-pointer) without dragging, unless dragging is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) or the functionality is determined by the [user agent](https://www.w3.org/TR/WCAG22/#dfn-user-agents) and not modified by the author.Note

This requirement applies to web content that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).**WCAG2ICT:** Applying SC 2.5.7 Dragging Movements to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html#intent), replacing "user agent" with "user agent or other platform software" and by making changes to the notes for non-web documents by replacing “web content” with "content", and for non-web software by replacing "web content that interprets" with "non-web software that interprets" and "user agent" with "underlying platform software".

With these substitutions, it would read:

**2.5.7 Dragging Movements:** All [functionality](https://www.w3.org/TR/WCAG22/#dfn-functionality) that uses a [dragging movement](https://www.w3.org/TR/WCAG22/#dfn-dragging-movements) for operation can be achieved by a [single pointer](https://www.w3.org/TR/wcag22/#dfn-single-pointer) without dragging, unless dragging is [essential](https://www.w3.org/TR/wcag22/#dfn-essential) or the functionality is determined by the [**[user agent](https://www.w3.org/TR/wcag2ict-22/#user-agent)** or other **[platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software)**] and not modified by the author.Note 1 (for non-web documents)

This requirement applies to [**[content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web)**] that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).

Note 2 (Added) (for non-web documents)

Dragging movements for operation are less common in non-web documents. An example where a document author could add dragging functionality is an interactive prototype document created in a software design tool.

Note 3 (for non-web software)

This requirement applies to [non-web **[software](https://www.w3.org/TR/wcag2ict-22/#software)** that interprets] pointer actions (i.e., this does not apply to actions that are required to operate the [underlying platform software] or assistive technology).

Note 4 (Added) (for non-web software)

This requirement also applies to platform software, such as user agents, assistive technology software, and operating systems. Each layer is responsible for its own pointer actions only, not for those in an underlying layer.

Placeholder

[ Read issue #53 on GitHub ](https://github.com/w3c/matf/issues/53)
## Success Criterion 2.5.8 Target Size (Minimum)

(Level AA)

**WCAG:** Success Criterion 2.5.8 Target Size (Minimum) 

> 

New

The size of the [target](https://www.w3.org/TR/WCAG22/#dfn-targets) for [pointer inputs](https://www.w3.org/TR/WCAG22/#dfn-pointer-inputs) is at least 24 by 24 [CSS pixels](https://www.w3.org/TR/WCAG22/#dfn-css-pixels), except when:

**Spacing**
: Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the [bounding box](https://www.w3.org/TR/WCAG22/#dfn-bounding-boxes) of each, the circles do not intersect another target or the circle for another undersized target;

**Equivalent**
: The function can be achieved through a different control on the same page that meets this criterion;

**Inline**
: The target is in a sentence or its size is otherwise constrained by the line-height of non-target text;

**User Agent Control**
: The size of the target is determined by the [user agent](https://www.w3.org/TR/WCAG22/#dfn-user-agents) and is not modified by the author;

**Essential**
: A particular [presentation](https://www.w3.org/TR/WCAG22/#dfn-presentation) of the target is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) or is legally required for the information being conveyed.Note 1

Targets that allow for values to be selected spatially based on position within the target are considered one target for the purpose of the success criterion. Examples include sliders, color pickers displaying a gradient of colors, or editable areas where you position the cursor.Note 2

For inline targets the line-height should be interpreted as perpendicular to the flow of text. For example, in a language displayed vertically, the line-height would be horizontal.**WCAG2ICT:** Applying SC 2.5.8 Target Size (Minimum) to Non-Web Documents and Software: 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html#intent), replacing "user agent" with "user agent or other platform software" and "on the same page" with "in the same non-web document or software".

With these substitutions, it would read:

**2.5.8 Target Size (Minimum):** The size of the [target](https://www.w3.org/TR/wcag2ict-22/#dfn-targets) for [pointer inputs](https://www.w3.org/TR/WCAG22/#dfn-pointer-inputs) is at least 24 by 24 [CSS pixels](https://www.w3.org/TR/wcag2ict-22/#dfn-css-pixels), except when:

**Spacing**
: Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the [bounding box](https://www.w3.org/TR/WCAG22/#dfn-bounding-boxes) of each, the circles do not intersect another target or the circle for another undersized target;

**Equivalent**
: The function can be achieved through a different control [in the same **[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] that meets this criterion.

**Inline**
: The target is in a sentence or its size is otherwise constrained by the line-height of non-target text;

**[User agent or other platform software] control**
: The size of the target is determined by the [**[user agent](https://www.w3.org/TR/wcag2ict-22/#user-agent)** or other **[platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software)**] and is not modified by the author;

**Essential**
: A particular [presentation](https://www.w3.org/TR/WCAG22/#dfn-presentation) of the target is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential) or is legally required for the information being conveyed.Note 1

Targets that allow for values to be selected spatially based on position within the target are considered one target for the purpose of the success criterion. Examples include sliders, color pickers displaying a gradient of colors, or editable areas where you position the cursor.

Note 2

For inline targets the line-height should be interpreted as perpendicular to the flow of text. For example, in a language displayed vertically, the line-height would be horizontal.

Note 3 (Added)

In technologies where CSS is not used, the definition of 'CSS pixel' applies as described in [Applying “CSS pixel” to Non-Web Documents and Software](https://www.w3.org/TR/wcag2ict-22/#applying-css-pixel-to-non-web-documents-and-software).

Note 4 (Added) (for non-web documents)

Some non-web document formats are designed for viewing at a wide range of zoom levels provided by the user agent. However, the commonly available user agents for these formats may lack a consistent base zoom level from which to evaluate this criterion. For such documents, evaluate target sizes at a zoom level that aligns with the intended usage of the content.

Note 5 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #10 on GitHub ](https://github.com/w3c/matf/issues/10)
## Success Criterion 3.1.1 Language of Page

(Level A)

**WCAG:** Success Criterion 3.1.1 Language of Page 

> 

The default [human language](https://www.w3.org/TR/WCAG22/#dfn-human-language-s) of each [web page](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) can be [programmatically determined](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable). **WCAG2ICT:** Applying SC 3.1.1 Language of Page to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.1.1](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page#intent) replacing “each web page” with “non-web documents or software”.

With this substitution, it would read:

**3.1.1 Language of Page:** The default [human language](https://www.w3.org/TR/WCAG22/#dfn-human-language-s) of [**[non-web documents](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] can be [programmatically determined](https://www.w3.org/TR/wcag2ict-22/#dfn-programmatically-determinable).Note 1 (Added) (for non-web software)

Where software platforms provide a “locale / language” setting, applications that use that setting and render their interface in that “locale / language” would satisfy this success criterion. Applications that do not use the platform “locale / language” setting but instead use an [accessibility-supported](https://www.w3.org/TR/wcag2ict-22/#dfn-accessibility-supported) method for exposing the human language of the [non-web software](https://www.w3.org/TR/wcag2ict-22/#software) would also satisfy this success criterion. Applications implemented in technologies where [assistive technologies](https://www.w3.org/TR/wcag2ict-22/#dfn-assistive-technologies) cannot determine the human language and that do not support the platform “locale / language” setting may not be able to satisfy this success criterion in that locale / language.

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #14 on GitHub ](https://github.com/w3c/matf/issues/14)
## Success Criterion 3.1.2 Language of Parts

(Level AA)

**WCAG:** Success Criterion 3.1.2 Language of Parts 

> 

The [human language](https://www.w3.org/TR/WCAG22/#dfn-human-language-s) of each passage or phrase in the content can be [programmatically determined](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable) except for proper names, technical terms, words of indeterminate language, and words or phrases that have become part of the vernacular of the immediately surrounding [text](https://www.w3.org/TR/WCAG22/#dfn-text). **WCAG2ICT:** Applying SC 3.1.2 Language of Parts to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.1.2](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts#intent) replacing “content” with “non-web document or software”.

With this substitution, it would read:

**3.1.2 Language of Parts:** The [human language](https://www.w3.org/TR/WCAG22/#dfn-human-language-s) of each passage or phrase in the [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] can be [programmatically determined](https://www.w3.org/TR/wcag2ict-22/#dfn-programmatically-determinable) except for proper names, technical terms, words of indeterminate language, and words or phrases that have become part of the vernacular of the immediately surrounding [text](https://www.w3.org/TR/WCAG22/#dfn-text).Note 1 (Added)

Examples of programmatic identification include language metadata or markup. There are some [non-web software](https://www.w3.org/TR/wcag2ict-22/#software) and [non-web document](https://www.w3.org/TR/wcag2ict-22/#document) technologies where there is no assistive technology supported method for marking the language for the different passages or phrases in the non-web document or software, and it would not be possible to satisfy this success criterion with those technologies.

Note 2 (Added) (for non-web documents)

Inheritance is one common method. For example, where the primary language of a non-web document is programmatically determinable, it can be assumed that all of the text or user interface elements within that document will be using the same language unless it is indicated.

Note 3 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #15 on GitHub ](https://github.com/w3c/matf/issues/15)
## Success Criterion 3.2.1 On Focus

(Level A)

**WCAG:** Success Criterion 3.2.1 On Focus 

> 

When any [user interface component](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) receives focus, it does not initiate a [change of context](https://www.w3.org/TR/WCAG22/#dfn-change-of-context). **WCAG2ICT:** Applying SC 3.2.1 On Focus to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.2.1](https://www.w3.org/WAI/WCAG22/Understanding/on-focus#intent).Note (Added)

Some compound documents and their user agents are designed to provide significantly different viewing and editing functionality depending upon what portion of the compound document is being interacted with (e.g. a presentation that contains an embedded spreadsheet, where the menus and toolbars of the user agent change depending upon whether the user is interacting with the presentation content, or the embedded spreadsheet content). If the user uses a mechanism other than putting focus on that portion of the compound document with which they mean to interact (e.g. by a menu choice or special keyboard gesture), any resulting [change of context](https://www.w3.org/TR/wcag2ict-22/#dfn-change-of-context) wouldn't be subject to this success criterion because it was not caused by a change of focus.

Placeholder

[ Read issue #41 on GitHub ](https://github.com/w3c/matf/issues/41)
## Success Criterion 3.2.2 On Input

(Level A)

**WCAG:** Success Criterion 3.2.2 On Input 

> 

Changing the setting of any [user interface component](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) does not automatically cause a [change of context](https://www.w3.org/TR/WCAG22/#dfn-change-of-context) unless the user has been advised of the behavior before using the component. **WCAG2ICT:** Applying SC 3.2.2 On Input to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.2.2](https://www.w3.org/WAI/WCAG22/Understanding/on-input#intent).

Placeholder

[ Read issue #42 on GitHub ](https://github.com/w3c/matf/issues/42)
## Success Criterion 3.2.3 Consistent Navigation

(Level AA)

**WCAG:** Success Criterion 3.2.3 Consistent Navigation 

> 

Navigational mechanisms that are repeated on multiple [web pages](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) within a [set of web pages](https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages) occur in the [same relative order](https://www.w3.org/TR/WCAG22/#dfn-same-relative-order) each time they are repeated, unless a change is initiated by the user. **WCAG2ICT:** Applying SC 3.2.3 Consistent Navigation to Non-Web Documents and Software 

> 

This applies directly as written and described in [Intent from Understanding Success Criterion 3.2.3](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation#intent), replacing "on multiple web pages within a set of web pages" with "in multiple non-web documents within a set of non-web documents, or in multiple non-web software programs within a set of software programs”.

With these substitutions, it would read:

**3.2.3 Consistent Navigation:** Navigational mechanisms that are repeated [in multiple **[non-web documents](https://www.w3.org/TR/wcag2ict-22/#document)** within a **[set of non-web documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents)**, or in multiple **[software programs](https://www.w3.org/TR/wcag2ict-22/#software)** within a **[set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs)**] occur in the [same relative order](https://www.w3.org/TR/WCAG22/#dfn-same-relative-order) each time they are repeated, unless a change is initiated by the user.Note 1 (Added)

See [set of documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents) and [set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs) in the Key Terms section to determine when a group of documents or software programs is considered a set for this success criterion. Those implementing this document (WCAG2ICT) will need to consider if this success criterion is appropriate to apply to non-web documents and software. See the [Interpretation of Web Terminology in a Non-web Context](https://www.w3.org/TR/wcag2ict-22/#interpretation-of-web-terminology-in-a-non-web-context).

Note 2 (Added)

Although not required by this success criterion, ensuring that navigation elements have consistent order when repeated within non-web documents or software programs directly addresses user needs identified in the Intent section for this success criterion, and is generally considered best practice.

Note 3 (Added) (for non-web software)

Sets of software that meet this definition appear to be extremely rare.

Note 4 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #54 on GitHub ](https://github.com/w3c/matf/issues/54)
## Success Criterion 3.2.4 Consistent Identification

(Level AA)

**WCAG:** Success Criterion 3.2.4 Consistent Identification 

> 

Components that have the [same functionality](https://www.w3.org/TR/WCAG22/#dfn-same-functionality) within a [set of web pages](https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages) are identified consistently. **WCAG2ICT:** Applying SC 3.2.4 Consistent Identification to Non-Web Documents and Software 

> 

This applies directly as written and described in [Intent from Understanding Success Criterion 3.2.4](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification#intent), replacing “set of web pages” with “set of non-web documents or a set of software programs”.

With these substitutions, it would read:

**3.2.4 Consistent Identification:** Components that have the [same functionality](https://www.w3.org/TR/wcag2ict-22/#dfn-same-functionality) within a [**[set of non-web documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents)** or a **[set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs)**] are identified consistently.Note 1 (Added)

See [set of documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents) and [set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs) in the Key Terms section to determine when a group of documents or software programs is considered a set for this success criterion. Those implementing this document (WCAG2ICT) will need to consider if this success criterion is appropriate to apply to non-web documents and software. See the [Interpretation of Web Terminology in a Non-web Context](https://www.w3.org/TR/wcag2ict-22/#interpretation-of-web-terminology-in-a-non-web-context).

Note 2 (Added)

Although not required by this success criterion, ensuring that component identification be consistent when they occur more than once *within* non-web documents or software programs directly addresses user needs identified in the Intent section for this success criterion, and is generally considered best practice.

Note 3 (Added) (for non-web software)

Sets of software that meet this definition appear to be extremely rare.

Note 4 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #55 on GitHub ](https://github.com/w3c/matf/issues/55)
## Success Criterion 3.2.6 Consistent Help

(Level A)

**WCAG:** Success Criterion 3.2.6 Consistent Help 

> 

New

If a [web page](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) contains any of the following help [mechanisms](https://www.w3.org/TR/WCAG22/#dfn-mechanism), and those mechanisms are repeated on multiple web pages within a [set of web pages](https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages), they occur in the same order relative to other page content, unless a change is initiated by the user:

- Human contact details;
- Human contact mechanism;
- Self-help option;
- A fully automated contact mechanism.
Note 1

Help mechanisms may be provided directly on the page, or may be provided via a direct link to a different page containing the information.Note 2

For this success criterion, "the same order relative to other page content" can be thought of as how the content is ordered when the page is serialized. The visual position of a help mechanism is likely to be consistent across pages for the same page variation (e.g., CSS break-point). The user can initiate a change, such as changing the page's zoom or orientation, which may trigger a different page variation. This criterion is concerned with relative order across pages displayed in the same page variation (e.g., same zoom level and orientation).**WCAG2ICT:** Applying SC 3.2.6 Consistent Help to Non-Web Documents and Software 

> 

This applies directly as written and as described in [Intent from Understanding Success Criterion 3.2.6](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help#intent), replacing "web page(s)" and "page(s)" with "non-web document(s) or software program(s)", "set of web pages" with "set of non-web documents or set of software programs", "page content" with "content", "on the page" with "in the non-web document or software", "page is serialized" with "non-web document or software content is serialized", "different page" with "different non-web document, software, or web page", and "page variation" with "content layout variation".

With these substitutions, it would read:

**3.2.6 Consistent Help:** If a [**[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] contains any of the following help [mechanisms](https://www.w3.org/TR/WCAG22/#dfn-mechanism), and those mechanisms are repeated [in multiple non-web documents or software] within a [**[set of non-web documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents)** or **[set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs)**], they occur in the same order relative to other [**[content](https://www.w3.org/TR/wcag2ict-22/#content-on-and-off-the-web)**], unless a change is initiated by the user:

- Human contact details;
- Human contact mechanism;
- Self-help option;
- A fully automated contact mechanism
Note 1

Help mechanisms may be provided directly [in the non-web document or software], or may be provided via a direct link to a [different non-web document, software, or web page] containing the information.

Note 2

For this success criterion, "the same order relative to other [content]" can be thought of as how the content is ordered when the [non-web document or software content is serialized]. The visual position of a help mechanism is likely to be consistent across [non-web documents or software] for the same [content layout variation] (e.g., CSS break-point). The user can initiate a change, such as changing the [non-web document’s or software's] zoom or orientation, which may trigger a different [content layout variation]. This criterion is concerned with relative order across [non-web documents or software] displayed in the same [content layout variation] (e.g., same zoom level and orientation).

Note 3 (Added)

See [set of documents](https://www.w3.org/TR/wcag2ict-22/#set-of-documents) and [set of software programs](https://www.w3.org/TR/wcag2ict-22/#set-of-software-programs) in the Key Terms section to determine when a group of documents or software programs is considered a set for this success criterion. Those implementing this document (WCAG2ICT) will need to consider if this success criterion is appropriate to apply to non-web documents and software. See the [Interpretation of Web Terminology in a Non-web Context](https://www.w3.org/TR/wcag2ict-22/#interpretation-of-web-terminology-in-a-non-web-context).

Note 4 (Added) (for non-web software) Sets of software that meet this definition appear to be extremely rare.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.2.6](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help), replacing "web page(s)" with "page(s)" and "CSS break-point" with "break-point".

With these substitutions, it would read:

**3.2.6 Consistent Help:** If a **[page](#page)** contains any of the following help mechanisms, and those mechanisms are repeated on multiple **[pages](#page)** within a set of **[pages](#page)**, they occur in the same order relative to other **[page](#page)** content, unless a change is initiated by the user:

- Human contact details;
- Human contact mechanism;
- Self-help option;
- A fully automated contact mechanism.

Help mechanisms may be provided directly on the [page](#page), or may be provided via a direct link to a different [page](#page) containing the information.

For this success criterion, "the same order relative to other [page](#page) content" can be thought of as how the content is ordered when the [page](#page) is serialized. The visual position of a help mechanism is likely to be consistent across [pages](#page) for the same*[page](#page) variation (e.g., **break-point**). The user can initiate a change, such as changing the [page](#page)'s zoom or orientation, which may trigger a different [page](#page) variation. This criterion is concerned with relative order across [pages](#page) displayed in the same [page](#page) variation (e.g., same zoom level and orientation).
## Success Criterion 3.3.1 Error Identification

(Level A)

**WCAG:** Success Criterion 3.3.1 Error Identification 

> 

If an [input error](https://www.w3.org/TR/WCAG22/#dfn-input-error) is automatically detected, the item that is in error is identified and the error is described to the user in text. **WCAG2ICT:** Applying SC 3.3.1 Error Identification to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.1](https://www.w3.org/WAI/WCAG22/Understanding/error-identification#intent).Note (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in Intent from [Understanding Success Criterion 3.3.1](https://www.w3.org/WAI/WCAG22/Understanding/error-identification#intent).
## Success Criterion 3.3.2 Labels or Instructions

(Level A)

**WCAG:** Success Criterion 3.3.2 Labels or Instructions 

> 

[Labels](https://www.w3.org/TR/WCAG22/#dfn-labels) or instructions are provided when content requires user input. **WCAG2ICT:** Applying SC 3.3.2 Labels or Instructions to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.2](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions#intent).

Placeholder

[ Read issue #45 on GitHub ](https://github.com/w3c/matf/issues/45)
## Success Criterion 3.3.3 Error Suggestion

(Level AA)

**WCAG:** Success Criterion 3.3.3 Error Suggestion 

> 

If an [input error](https://www.w3.org/TR/WCAG22/#dfn-input-error) is automatically detected and suggestions for correction are known, then the suggestions are provided to the user, unless it would jeopardize the security or purpose of the content. **WCAG2ICT:** Applying SC 3.3.3 Error Suggestion to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.3](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion#intent).

This applies directly as written, and as described in Intent from [Understanding Success Criterion 3.3.3](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion#intent).
## Success Criterion 3.3.4 Error Prevention (Legal, Financial, Data)

(Level AA)

**WCAG:** Success Criterion 3.3.4 Error Prevention (Legal, Financial, Data) 

> 

For [web pages](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) that cause [legal commitments](https://www.w3.org/TR/WCAG22/#dfn-legal-commitments) or financial transactions for the user to occur, that modify or delete [user-controllable](https://www.w3.org/TR/WCAG22/#dfn-user-controllable) data in data storage systems, or that submit user test responses, at least one of the following is true: 

**Reversible**
: Submissions are reversible.

**Checked**
: Data entered by the user is checked for [input errors](https://www.w3.org/TR/WCAG22/#dfn-input-error) and the user is provided an opportunity to correct them.

**Confirmed**
: A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available for reviewing, confirming, and correcting information before finalizing the submission.**WCAG2ICT:** Applying SC 3.3.4 Error Prevention (Legal, Financial, Data) to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.4](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data#intent) replacing “web pages” with “non-web documents or software”.

With this substitution, it would read:

**3.3.4 Error Prevention (Legal, Financial, Data):** For [**[non-web documents](https://www.w3.org/TR/wcag2ict-22/#document)** or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**] that cause [legal commitments](https://www.w3.org/TR/WCAG22/#dfn-legal-commitments) or financial transactions for the user to occur, that modify or delete [user-controllable](https://www.w3.org/TR/WCAG22/#dfn-user-controllable) data in data storage systems, or that submit user test responses, at least one of the following is true:

**Reversible**
: Submissions are reversible.

**Checked**
: Data entered by the user is checked for input errors and the user is provided an opportunity to correct them.

**Confirmed**
: A mechanism is available for reviewing, confirming, and correcting information before finalizing the submission.

This applies directly as written, and as described in Intent from [Understanding Success Criterion 3.3.4](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data) replacing “web pages” with “pages”.

With this substitution, it would read:

3.3.4 Error Prevention (Legal, Financial, Data): For **[pages](#page)** that cause [legal commitments](https://www.w3.org/TR/WCAG22/#dfn-legal-commitments) or financial transactions for the user to occur, that modify or delete [user-controllable](https://www.w3.org/TR/WCAG22/#dfn-user-controllable) data in data storage systems, or that submit user test responses, at least one of the following is true:

1. Reversible: Submissions are reversible.
2. Checked: Data entered by the user is checked for [input errors](https://www.w3.org/TR/wcag2ict-22/#dfn-input-error) and the user is provided an opportunity to correct them.
3. Confirmed: A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available for reviewing, confirming, and correcting information before finalizing the submission.

## Success Criterion 3.3.7 Redundant Entry

(Level A)

**WCAG:** Success Criterion 3.3.7 Redundant Entry 

> 

New

Information previously entered by or provided to the user that is required to be entered again in the same [process](https://www.w3.org/TR/WCAG22/#dfn-processes) is either:

- auto-populated, or
- available for the user to select.

Except when:

- re-entering the information is [essential](https://www.w3.org/TR/WCAG22/#dfn-essential),
- the information is required to ensure the security of the content, or
- previously entered information is no longer valid.
**WCAG2ICT:** Applying SC 3.3.7 Redundant Entry to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.7](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry#intent).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.7](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry#intent).
## Success Criterion 3.3.8 Accessible Authentication (Minimum)

(Level AA)

**WCAG:** Success Criterion 3.3.8 Accessible Authentication (Minimum) 

> 

New

A [cognitive function test](https://www.w3.org/TR/WCAG22/#dfn-cognitive-function-test) (such as remembering a password or solving a puzzle) is not required for any step in an authentication [process](https://www.w3.org/TR/WCAG22/#dfn-processes) unless that step provides at least one of the following:

**Alternative**
: Another authentication method that does not rely on a cognitive function test.

**Mechanism**
: A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to assist the user in completing the cognitive function test.

**Object Recognition**
: The cognitive function test is to recognize objects.

**Personal Content**
: The cognitive function test is to identify [non-text content](https://www.w3.org/TR/WCAG22/#dfn-non-text-content) the user provided to the website.Note 1

"Object recognition" and "Personal content" may be represented by images, video, or audio.Note 2Examples of mechanisms that satisfy this criterion include: 

- support for password entry by password managers to reduce memory need, and
- copy and paste to reduce the cognitive burden of re-typing.
**WCAG2ICT:** Applying SC 3.3.8 Accessible Authentication (Minimum) to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.8](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html), replacing “the website” with “a website, non-web document, or software”.

With this substitution, it would read:

**3.3.8 Accessible Authentication (Minimum):** A [cognitive function test](https://www.w3.org/TR/wcag2ict-22/#dfn-cognitive-function-test) (such as remembering a password or solving a puzzle) is not required for any step in an authentication [process](https://www.w3.org/TR/WCAG22/#dfn-processes) unless that step provides at least one of the following:

**Alternative**
: Another authentication method that does not rely on a cognitive function test.

**Mechanism**
: A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to assist the user in completing the cognitive function test.

**Object Recognition**
: The cognitive function test is to recognize objects.

**Personal Content**
: The cognitive function test is to identify [non-text content](https://www.w3.org/TR/WCAG22/#dfn-non-text-content) the user provided to [a website, **[non-web document](https://www.w3.org/TR/wcag2ict-22/#document)**, or **[software](https://www.w3.org/TR/wcag2ict-22/#software)**].Note 1

"Object recognition" and "Personal content" may be represented by images, video, or audio.

Note 2

Examples of mechanisms that satisfy this criterion include: 

1. support for password entry by password managers to reduce memory need, and
2. copy and paste to reduce the cognitive burden of re-typing.
Note 3 (Added) (for non-web software)

Any passwords used to unlock underlying [platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software) (running below the non-web software) are out of scope for this requirement since these are not under control of the non-web software’s author.

Note 4 (Added) (for non-web software)

There are cases where non-web software has an authentication process and no alternative or assistance mechanism is feasible, for example when entering a password when starting, powering on / turning on an ICT (device or otherwise). In such situations, it may not be possible for the non-web software to satisfy this success criterion.

Note 5 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 3.3.8](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum), replacing “Web site” with “application”.

A [cognitive function test](https://www.w3.org/TR/wcag2ict-22/#dfn-cognitive-function-test) (such as remembering a password or solving a puzzle) is not required for any step in an authentication [process](https://www.w3.org/TR/WCAG22/#dfn-processes) unless that step provides at least one of the following:

**Alternative** Another authentication method that does not rely on a cognitive function test.

**Mechanism** A [mechanism](https://www.w3.org/TR/WCAG22/#dfn-mechanism) is available to assist the user in completing the cognitive function test.

**Object Recognition** The cognitive function test is to recognize objects.

**Personal Content** The cognitive function test is to identify [non-text content](https://www.w3.org/TR/WCAG22/#dfn-non-text-content) the user provided to the **application**.

“Object recognition” and “Personal content” may be represented by images, video, or audio.

Examples of mechanisms that satisfy this criterion include: support for password entry by password managers to reduce memory need, and copy and paste to reduce the cognitive burden of re-typing.

Any passwords used to unlock underlying [platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software) (running below the non-web software) are out of scope for this requirement since these are not under control of the non-web software’s author.

There are cases where non-web software has an authentication process and no alternative or assistance mechanism is feasible, for example when entering a password when starting, powering on / turning on an ICT (device or otherwise). In such situations, it may not be possible for the non-web software to satisfy this success criterion.
## Success Criterion 4.1.1 Parsing

(Level A)

**WCAG:** Success Criterion 4.1.1 Parsing (Obsolete and removed) 

> Note

This criterion was originally adopted to address problems that assistive technology had directly parsing HTML. Assistive technology no longer has any need to directly parse HTML. Consequently, these problems either no longer exist or are addressed by other criteria. This criterion no longer has utility and is removed.**WCAG2ICT:** Applying SC 4.1.1 Parsing (Obsolete and removed) (WCAG 2.2) to Non-Web Documents and Software 

> Note (Added)

WCAG 2.2 has made this success criterion obsolete and removed it as a requirement in the standard. Therefore, the interpretation of this success criterion for [non-web documents](https://www.w3.org/TR/wcag2ict-22/#document) and [software](https://www.w3.org/TR/wcag2ict-22/#software) has been removed.

This applies directly as written, and as described in [Intent from Understanding Success Criterion 4.1.1](https://www.w3.org/WAI/WCAG22/Understanding/parsing), meaning that it has been marked as **obsolete and removed**.

(Obsolete and removed)

WCAG 2.2 has made this success criterion obsolete and removed it as a requirement in the standard. Therefore, the interpretation of this success criterion for mobile applications has been removed.
## Success Criterion 4.1.2 Name, Role, Value

(Level A)

**WCAG:** Success Criterion 4.1.2 Name, Role, Value 

> 

For all [user interface components](https://www.w3.org/TR/WCAG22/#dfn-user-interface-components) (including but not limited to: form elements, links and components generated by scripts), the [name](https://www.w3.org/TR/WCAG22/#dfn-name) and [role](https://www.w3.org/TR/WCAG22/#dfn-role) can be [programmatically determined](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable); [states](https://www.w3.org/TR/WCAG22/#dfn-states), properties, and values that can be set by the user can be [programmatically set](https://www.w3.org/TR/WCAG22/#dfn-programmatically-set); and notification of changes to these items is available to [user agents](https://www.w3.org/TR/WCAG22/#dfn-user-agents), including [assistive technologies](https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies). Note

This success criterion is primarily for web authors who develop or script their own user interface components. For example, standard HTML controls already meet this success criterion when used according to specification. **WCAG2ICT:** Applying SC 4.1.2 Name, Role, Value to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value#intent), replacing “user agents, including assistive technologies", with “assistive technologies and accessibility features of underlying software” and the note with: “This success criterion is primarily for software developers who develop or use custom user interface components. For example, standard user interface components on most accessibility-supported platforms already satisfy this success criterion when used according to specification.”

With this substitution, it would read:

**4.1.2 Name, Role, Value:** For all [user interface components](https://www.w3.org/TR/wcag2ict-22/#dfn-user-interface-components) (including but not limited to: form elements, links and components generated by scripts), the [name](https://www.w3.org/TR/wcag2ict-22/#dfn-name) and [role](https://www.w3.org/TR/wcag2ict-22/#dfn-role) can be [programmatically determined](https://www.w3.org/TR/wcag2ict-22/#dfn-programmatically-determinable); [states](https://www.w3.org/TR/WCAG22/#dfn-states), properties, and values that can be set by the user can be [programmatically set](https://www.w3.org/TR/wcag2ict-22/#dfn-programmatically-set); and notification of changes to these items is available to [**[assistive technologies](https://www.w3.org/TR/wcag2ict-22/#dfn-assistive-technologies)** and accessibility features of underlying **[software](https://www.w3.org/TR/wcag2ict-22/#software)**].Note 1 (Added) (for non-web documents)

For non-web document formats that support interoperability with assistive technology, standard user interface components often satisfy this success criterion when used according to the general design and accessibility guidance for the document format.

Note 2 (Replaced) (for non-web software)

This success criterion is primarily for software developers who develop or use custom user interface components. Standard user interface components on most [accessibility-supported](https://www.w3.org/TR/wcag2ict-22/#dfn-accessibility-supported) platforms already satisfy this success criterion when used according to specification.

Note 3 (Added) (for non-web software)

For conforming to this success criterion, it is usually best practice for software user interfaces to use the [accessibility services of platform software](https://www.w3.org/TR/wcag2ict-22/#accessibility-services-of-platform-software). These accessibility services enable interoperability between software user interfaces and both assistive technologies and accessibility features of software in standardized ways. Most platform accessibility services go beyond programmatic exposure of name and role, and programmatic setting of states, properties and values (and notification of same), and specify additional information that could be exposed and / or set (for instance, a list of the available actions for a given user interface component, and a means to programmatically execute one of the listed actions).

Note 4 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

Placeholder

[ Read issue #48 on GitHub ](https://github.com/w3c/matf/issues/48)
## Success Criterion 4.1.3 Status Messages

(Level AA)

**WCAG:** Success Criterion 4.1.3 Status Messages 

> 

In content implemented using markup languages, [status messages](https://www.w3.org/TR/WCAG22/#dfn-status-messages) can be [programmatically determined](https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable) through [role](https://www.w3.org/TR/WCAG22/#dfn-role) or properties such that they can be presented to the user by [assistive technologies](https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies) without receiving focus.**WCAG2ICT:** Applying SC 4.1.3 Status Messages to Non-Web Documents and Software 

> 

This applies directly as written, and as described in [Intent from Understanding Success Criterion 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html#intent).Note 1 (Added)

For [non-web documents](https://www.w3.org/TR/wcag2ict-22/#document) and [software](https://www.w3.org/TR/wcag2ict-22/#software) where status messages are not implemented using markup languages, there is still a user need to have status messages be programmatically exposed so that they can be presented to the user by assistive technologies without receiving focus. This is typically enabled through the use of accessibility services of the [user agent](https://www.w3.org/TR/wcag2ict-22/#user-agent) or other [platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software).

Note 2 (Added) (for non-web software)

See also the [Comments on Closed Functionality](https://www.w3.org/TR/wcag2ict-22/#comments-on-closed-functionality).

This applies directly as written, and as described in [Intent from Understanding Success Criterion 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages), removing “implemented using markup languages”.

With these substitutions, it would read:

**4.1.3 Status Messages:** In [content](#content), [status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages#dfn-status-message) can be [programmatically determined](https://www.w3.org/WAI/WCAG22/Understanding/status-messages#dfn-programmatically-determined) through [role](https://www.w3.org/WAI/WCAG22/Understanding/status-messages#dfn-role) or properties such that they can be presented to the user by [assistive technologies](https://www.w3.org/WAI/WCAG22/Understanding/status-messages#dfn-assistive-technology) without receiving focus.

This is typically enabled through the use of accessibility services of the [user agent](https://www.w3.org/TR/wcag2ict-22/#user-agent) or [platform software](https://www.w3.org/TR/wcag2ict-22/#platform-software).
## Acknowledgements

Additional information about participation in the Mobile Accessibility Task Force (MATF) can be found on the [MATF home page](https://www.w3.org/groups/tf/mobile-a11y-tf/participants/).
### Contributors to the development of this document

- Aashutosh Kulkarni (Invited Expert)
- Alain Vagner (Invited Expert)
- Alastair Campbell (Nomensa)
- Audrey Maniez (Invited Expert)
- Bram Janssens (Invited Expert)
- Carolina Crespo (TPGi)
- Charles Adams (Oracle Corporation)
- Detlev Fischer (Invited Expert)
- Devanshu Chandra (Deque Systems, Inc.)
- Gert-Jan Vercauteren (Invited Expert)
- Gleidson Ramos (Invited Expert)
- Hidde de Vries (Logius)
- Illai Zeevi (Evinced Inc.)
- Jamie Herrera (Invited Expert)
- Jan Jaap de Groot (Abra)
- Jeanne Erickson Cooley (TPGi)
- Jeroen Hulscher (Logius)
- Joe Humbert (Invited Expert)
- Jon Gibbins (Invited Expert)
- Julian Kittelson-Aldred (Invited Expert)
- Karen Herr (Salesforce)
- Karla Rubiano (Invited Expert)
- Kevin White (W3C)
- Kimberly Patch (Invited Expert)
- Megan Pletzer (Deque Systems, Inc.)
- Michael (Mick) Keane (UnitedHealth Group)
- Patrick Lauke (TetraLogical Services Ltd)
- Paul J. Adam (CVS Pharmacy, Inc.)
- Quintin Balsdon (Evinced Inc.)
- Rachael Bradley Montgomery (Library of Congress)
- Rachele DiTullio (Invited Expert)
- Rob Whitaker (Invited Expert)
- Steve Faulkner (TetraLogical Services Ltd)
- Steven Hoober (Invited Expert)
- Tanya van Workum (Abra)
- Tim Gravemaker (Invited Expert)
- Victoria (Tori) Clark (Invited Expert)

### Enabling funders

This publication has been funded in part with U.S. Federal funds from the Health and Human Services, National Institute on Disability, Independent Living, and Rehabilitation Research (NIDILRR), initially under contract number ED-OSE-10-C-0067, then under contract number HHSP23301500054C, and now under HHS75P00120P00168. The content of this publication does not necessarily reflect the views or policies of the U.S. Department of Health and Human Services or the U.S. Department of Education, nor does mention of trade names, commercial products, or organizations imply endorsement by the U.S. Government.