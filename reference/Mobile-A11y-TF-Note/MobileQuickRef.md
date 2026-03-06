---
source: Mobile-A11y-TF-Note
path: MobileQuickRef.html
type: general
---

WCAG 2.0 Techniques that Apply to Mobile 

- [ Skip to Content ](#skip)
- [ | Change text size or colors ](http://www.w3.org/WAI/changedesign.html)

[](http://www.w3.org/)[](http://www.w3.org/WAI/)

WAI: Strategies, guidelines, resources to make the Web accessible to people with disabilities

**Site Navigation: [W3C Home](http://www.w3.org/) > [WAI Home](http://www.w3.org/WAI/) > [Mobile Accessibility Task Force](http://www.w3.org/WAI/GL/mobile-a11y-tf/)**[-]()
# []()WCAG 2.0 Techniques that Apply to Mobile 

Updated: 11 February, 2015

**NOTE:** This information is intended as a temporary reference and may have been superseded; please check [WAI Mobile Accessibility Overview](http://www.w3.org/WAI/mobile/) for the latest information. 
## Introduction

This list is a compilation of existing WCAG 2.0 Techniques that apply to mobile, as identified by the WAI Mobile Accessibility Task Force. It only includes existing techniques published by the WCAG Working Group. WAI expects this page to become obsolete when either: 

- new mobile techniques are accepted as WCAG 2.0 Techniques
- [How to Meet WCAG 2.0](http://www.w3.org/WAI/WCAG20/quickref/) is updated with an option to filter for techniques that apply to mobile

Since this list only provides existing WCAG Techniques, a more comprehensive coverage of relevant accessibility information for mobile developers also includes:

- [Mobile Accessibility: How WCAG 2.0 and Other W3C/WAI Guidelines Apply to Mobile](http://w3c.github.io/Mobile-A11y-TF-Note/) which includes information that may become approved WCAG 2.0 Techniques in the future. 
- 
[UAAG Mobile Examples](http://www.w3.org/TR/IMPLEMENTING-UAAG20/mobile.html) which provides guidance on the accessibility of the mobile user interface for developers of mobile HTML apps, hybrid apps, and native mobile apps. 

### About the Techniques

**For important information about the techniques, please see the [Understanding Techniques for WCAG Success Criteria](http://www.w3.org/TR/2013/NOTE-UNDERSTANDING-WCAG20-20130905/understanding-techniques.html#understanding-techniques) section of Understanding WCAG 2.0.**

**Note: **The basis for determining conformance to WCAG 2.0 is the success criteria, not the techniques. (The success criteria have 3-level numbering (0.0.0) and in this page they are followed by a link "Understanding Success Criterion".) All techniques are informative; that means they are not required. There may be [other techniques](http://www.w3.org/TR/2013/NOTE-UNDERSTANDING-WCAG20-20130905/understanding-techniques.html#ut-understanding-techniques-othertechs-head) besides the ones listed here.
## []()Table of Contents

- 1.1 [**Text Alternatives:** Provide text alternatives for any non-text content so that it can be changed into other forms people need, such as large print, braille, speech, symbols or simpler language.](#text-equiv)
- 1.2 [**Time-based Media:** Provide alternatives for time-based media.](#media-equiv)
- 1.3 [**Adaptable:** Create content that can be presented in different ways (for example simpler layout) without losing information or structure.](#content-structure-separation)
- 1.4 [**Distinguishable:** Make it easier for users to see and hear content including separating foreground from background. ](#visual-audio-contrast)
- 2.1 [**Keyboard Accessible:** Make all functionality available from a keyboard. ](#keyboard-operation)
- 2.2 [**Enough Time:** Provide users enough time to read and use content. ](#time-limits)
- 2.3 [**Seizures:** Do not design content in a way that is known to cause seizures.](#seizure)
- 2.4 [**Navigable:** Provide ways to help users navigate, find content, and determine where they are. ](#navigation-mechanisms)
- 3.1 [**Readable:** Make text content readable and understandable. ](#meaning)
- 3.2 [**Predictable:** Make Web pages appear and operate in predictable ways. ](#consistent-behavior)
- 3.3 [**Input Assistance:** Help users avoid and correct mistakes. ](#minimize-error)
- 4.1 [**Compatible:** Maximize compatibility with current and future user agents, including assistive technologies.](#ensure-compat)

### Text Alternatives:

[Guideline 1.1](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#text-equiv) Provide text alternatives for any non-text content so that it can be changed into other forms people need, such as large print, braille, speech, symbols or simpler language.[Understanding Guideline 1.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/text-equiv.html)
#### Advisory Techniques for Guideline 1.1

- 

Providing sign language videos for audio-only files (future link) 

[top of page](#toc)
#### Non-text Content:

[1.1.1](http://www.w3.org/TR/WCAG20/#text-equiv-all) All [non-text content](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#non-text-contentdef) that is presented to the user has a [text alternative](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#text-altdef) that serves the equivalent purpose, except for the situations listed below. *(Level A)*[Understanding Success Criterion 1.1.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/text-equiv-all.html)

- 

**Controls, Input: ** If non-text content is a control or accepts user input, then it has a [name](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#namedef) that describes its purpose. (Refer to *[Guideline 4.1](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#ensure-compat)* for additional requirements for controls and content that accepts user input.) 
- 

**Time-Based Media: ** If non-text content is time-based media, then text alternatives at least provide descriptive identification of the non-text content. (Refer to *[Guideline 1.2](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#media-equiv)* for additional requirements for media.) 
- 

**Test: ** If non-text content is a test or exercise that would be invalid if presented in [text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#textdef), then text alternatives at least provide descriptive identification of the non-text content. 
- 

**Sensory: ** If non-text content is primarily intended to create a [specific sensory experience](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#sensoryexpdef), then text alternatives at least provide descriptive identification of the non-text content. 
- 

**[CAPTCHA](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#CAPTCHAdef): **If the purpose of non-text content is to confirm that content is being accessed by a person rather than a computer, then text alternatives that identify and describe the purpose of the non-text content are provided, and alternative forms of CAPTCHA using output modes for different types of sensory perception are provided to accommodate different disabilities.
- 

**Decoration, Formatting, Invisible: **If non-text content is [pure decoration](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#puredecdef), is used only for visual formatting, or is not presented to users, then it is implemented in a way that it can be ignored by [assistive technology](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#atdef).

##### Sufficient Techniques for 1.1.1 - Non-text Content 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If a short description can serve the same purpose and present the same information as the non-text content:

1. 

[G94: Providing short text alternative for non-text content that serves the same purpose and presents the same information as the non-text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G94) using one of the following **[Short text alternative techniques for Situation A](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-a-shorttext)**:

**Short text alternative techniques for Situation A**:

- 

[G196: Using a text alternative on one item within a group of images that describes all items in the group](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G196)
- 

[H2: Combining adjacent image and text links for the same resource](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H2) (HTML) 
- 

[H37: Using alt attributes on img elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H37) (HTML) 
- [H86: Providing text alternatives for ASCII art, emoticons, and leetspeak](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H86) (HTML) 

###### Situation B: If a short description can **not** serve the same purpose and present the same information as the non-text content (e.g., a chart or diagram):

1. 

[G95: Providing short text alternatives that provide a brief description of the non-text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G95) using one of the following **[Short text alternative techniques for Situation B](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-b-shorttext)****AND** one of the following **[Long text alternative techniques for Situation B](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-b-longtext)**:

**Short text alternative techniques for Situation B**:

- 

[G196: Using a text alternative on one item within a group of images that describes all items in the group](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G196)
- 

[H2: Combining adjacent image and text links for the same resource](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H2) (HTML) 
- 

[H37: Using alt attributes on img elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H37) (HTML) 
- [H86: Providing text alternatives for ASCII art, emoticons, and leetspeak](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H86) (HTML) 

**Long text alternative techniques for Situation B**:

- 

[G73: Providing a long description in another location with a link to it that is immediately adjacent to the non-text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G73)
- 

[G74: Providing a long description in text near the non-text content, with a reference to the location of the long description in the short description](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G74)

###### Situation C: If non-text content is a control or accepts user input:

1. 

[G82: Providing a text alternative that identifies the purpose of the non-text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G82) using one of the following **[Text alternative techniques for controls and input for Situation C](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-c-controls)**:

**Text alternative techniques for controls and input for Situation C**:

- [H30: Providing link text that describes the purpose of a link for anchor elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H30) (HTML) 
- 

[H36: Using alt attributes on images used as submit buttons](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H36) (HTML) 
- 

[H44: Using label elements to associate text labels with form controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H44) (HTML) 
- 

[H65: Using the title attribute to identify form controls when the label element cannot be used](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H65) (HTML) 

###### Situation D: If non-text content is time-based media (including live video-only and live audio-only); a test or exercise that would be invalid if presented in text; or primarily intended to create a specific sensory experience:

1. 

Providing a descriptive label using one of the following **[Short text alternative techniques for Situation D](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-d-shorttext)**:
2. 

[G68: Providing a short text alternative that describes the purpose of live audio-only and live video-only content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G68) using one of the following **[Short text alternative techniques for Situation D](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-d-shorttext)**:
3. 

[G100: Providing a short text alternative which is the accepted name or a descriptive name of the non-text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G100) using one of the following **[Short text alternative techniques for Situation D](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-d-shorttext)**:

**Short text alternative techniques for Situation D**:

- 

[G196: Using a text alternative on one item within a group of images that describes all items in the group](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G196)
- 

[H2: Combining adjacent image and text links for the same resource](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H2) (HTML) 
- 

[H35: Providing text alternatives on applet elements ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H35) (HTML) 
- 

[H37: Using alt attributes on img elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H37) (HTML) 
- 

[H53: Using the body of the object element](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H53) (HTML) 
- 

[H86: Providing text alternatives for ASCII art, emoticons, and leetspeak](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H86) (HTML) 

###### Situation E: If non-text content is a CAPTCHA:

1. 

[G143: Providing a text alternative that describes the purpose of the CAPTCHA](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G143)**AND**[G144: Ensuring that the Web Page contains another CAPTCHA serving the same purpose using a different modality](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G144)

###### Situation F: If the non-text content should be ignored by assistive technology:

1. 

Implementing or marking the non-text content so that it will be ignored by assistive technology using one of the following **[Techniques to indicate that text alternatives are not required for Situation F](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#text-equiv-all-situation-f-notrequired)**:

**Techniques to indicate that text alternatives are not required for Situation F**:

- 

[C9: Using CSS to include decorative images](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C9) (CSS) 
- 

[H67: Using null alt text and no title attribute on img elements for images that AT should ignore](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H67) (HTML) 

##### Advisory Techniques for 1.1.1 - Non-text Content 

###### General Techniques for Informative Non-Text Content (Advisory)

- 

Identifying informative non-text content (future link)
- 

Keeping short descriptions short (future link)
- 

Describing images that include text (future link)
- 

Providing a longer description of the non-text content where only a descriptive label is required using a technology-specific technique (for an accessibility-supported content technology) for long description listed above (future link)
- 

Providing different sizes for non-text content when it cannot have an equivalent accessible alternative (future link)
- 

Using server-side scripts to resize images of text (future link)

###### General Techniques for Live Non-Text Content (Advisory)

- 

Linking to textual information that provides comparable information (e.g., for a traffic Webcam, a municipality could provide a link to the text traffic report.) (future link)

###### General techniques to minimize the barrier of CAPTCHAs

- 

Providing more than two modalities of CAPTCHAs (future link)
- 

Providing access to a human customer service representative who can bypass CAPTCHA (future link)
- 

Not requiring CAPTCHAs for authorized users (future link)

###### HTML Techniques (Advisory)

- Writing for browsers that do not support frame (future link) 
- 

 Providing alternative content for iframe (future link) 
- 

Providing redundant text links for client-side image maps (future link) 

###### CSS Techniques (Advisory)

- 

[C18: Using CSS margin and padding rules instead of spacer images for layout design](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C18) (CSS) 
- Displaying empty table cells (future link)

###### WAI-ARIA Techniques (Advisory)

- 

Using the ARIA presentation role to indicate elements are purely presentational (future link) 

###### Metadata Techniques (Advisory)

- 

 Using metadata to associate text transcriptions with a video (future link) 
- 

 Using metadata to associate text transcriptions with audio-only content (future link)

  - 

 EXAMPLE: Providing, in metadata, URI(s) that points to an audio description and a text transcript of a video. 
  - 

 EXAMPLE: Providing, in metadata, URI(s) that point to several text transcripts (English, French, Dutch) of an audio file. 

##### Failures for SC 1.1.1 - Non-text Content 

- 

[F3: Failure of Success Criterion 1.1.1 due to using CSS to include images that convey important information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F3)
- 

[F13: Failure of Success Criterion 1.1.1 and 1.4.1 due to having a text alternative that does not include information that is conveyed by color differences in the image](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F13)
- 

[F20: Failure of Success Criterion 1.1.1 and 4.1.2 due to not updating text alternatives when changes to non-text content occur](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F20)
- 

[F30: Failure of Success Criterion 1.1.1 and 1.2.1 due to using text alternatives that are not alternatives (e.g., filenames or placeholder text)](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F30)
- 

[F38: Failure of Success Criterion 1.1.1 due to omitting the alt-attribute for non-text content used for decorative purposes only in HTML](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F38)
- 

[F39: Failure of Success Criterion 1.1.1 due to providing a text alternative that is not null (e.g., alt="spacer" or alt="image") for images that should be ignored by assistive technology](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F39)
- 

[F65: Failure of Success Criterion 1.1.1 due to omitting the alt attribute on img elements, area elements, and input elements of type "image"](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F65)
- 

[F67: Failure of Success Criterion 1.1.1 and 1.2.1 due to providing long descriptions for non-text content that does not serve the same purpose or does not present the same information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F67)
- 

[F71: Failure of Success Criterion 1.1.1 due to using text look-alikes to represent text without providing a text alternative](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F71)
- 

[F72: Failure of Success Criterion 1.1.1 due to using ASCII art without providing a text alternative](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F72)

### Time-based Media:

[Guideline 1.2](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#media-equiv) Provide alternatives for time-based media.[Understanding Guideline 1.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv.html)

[top of page](#toc)
#### Audio-only and Video-only (Prerecorded):

[1.2.1](http://www.w3.org/TR/WCAG20/#media-equiv-av-only-alt) For [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[audio-only](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audio-onlydef) and prerecorded [video-only](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#video-onlydef) media, the following are true, except when the audio or video is a [media alternative for text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#multimedia-alt-textdef) and is clearly labeled as such: *(Level A)*[Understanding Success Criterion 1.2.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-av-only-alt.html)

- 

**Prerecorded Audio-only: **An [alternative for time-based media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#alt-time-based-mediadef) is provided that presents equivalent information for prerecorded audio-only content.
- 

**Prerecorded Video-only: **Either an alternative for time-based media or an audio track is provided that presents equivalent information for prerecorded video-only content.

##### Sufficient Techniques for 1.2.1 - Audio-only and Video-only (Prerecorded) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If the content is prerecorded audio-only:

1. 

[G158: Providing an alternative for time-based media for audio-only content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G158)

###### Situation B: If the content is prerecorded video-only:

1. 

[G159: Providing an alternative for time-based media for video-only content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G159)
2. 

[G166: Providing audio that describes the important video content and describing it as such](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G166)

##### Advisory Techniques for 1.2.1 - Audio-only and Video-only (Prerecorded) 

- 

Providing a transcript of a live audio only presentation after the fact (future link)
- 

Linking to textual information that provides comparable information (e.g., for a traffic Webcam, a municipality could provide a link to the text traffic report.) (future link)

##### Failures for SC 1.2.1 - Audio-only and Video-only (Prerecorded) 

- 

[F30: Failure of Success Criterion 1.1.1 and 1.2.1 due to using text alternatives that are not alternatives (e.g., filenames or placeholder text)](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F30)
- 

[F67: Failure of Success Criterion 1.1.1 and 1.2.1 due to providing long descriptions for non-text content that does not serve the same purpose or does not present the same information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F67)

[top of page](#toc)
#### Captions (Prerecorded):

[1.2.2](http://www.w3.org/TR/WCAG20/#media-equiv-captions)[Captions](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#captionsdef) are provided for all [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[audio](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audiodef) content in [synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef), except when the media is a [media alternative for text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#multimedia-alt-textdef) and is clearly labeled as such. *(Level A)*[Understanding Success Criterion 1.2.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-captions.html)
##### Sufficient Techniques for 1.2.2 - Captions (Prerecorded) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G93: Providing open (always visible) captions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G93)
2. 

[G87: Providing closed captions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G87) using any readily available media format that has a video player that supports closed captioning 
3. 

[G87: Providing closed captions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G87) using any of the technology-specific techniques below 

##### Advisory Techniques for 1.2.2 - Captions (Prerecorded) 

- 

 Providing a note saying "No sound is used in this clip" for video-only clips (future link) 

##### Failures for SC 1.2.2 - Captions (Prerecorded) 

- 

[F8: Failure of Success Criterion 1.2.2 due to captions omitting some dialogue or important sound effects](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F8)
- 

[F75: Failure of Success Criterion 1.2.2 by providing synchronized media without captions when the synchronized media presents more information than is presented on the page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F75)
- 

[F74: Failure of Success Criterion 1.2.2 and 1.2.8 due to not labeling a synchronized media alternative to text as an alternative](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F74)

[top of page](#toc)
#### Audio Description or Media Alternative (Prerecorded):

[1.2.3](http://www.w3.org/TR/WCAG20/#media-equiv-audio-desc) An [alternative for time-based media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#alt-time-based-mediadef) or [audio description](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audiodescdef) of the [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[video](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#videodef) content is provided for [synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef), except when the media is a [media alternative for text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#multimedia-alt-textdef) and is clearly labeled as such. *(Level A)*[Understanding Success Criterion 1.2.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-audio-desc.html)
##### Sufficient Techniques for 1.2.3 - Audio Description or Media Alternative (Prerecorded) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G69: Providing an alternative for time based media](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G69) using one of the following techniques

  - 

[G58: Placing a link to the alternative for time-based media immediately next to the non-text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G58)

2. 

Linking to the alternative for time-based media (HTML) 
3. 

[G78: Providing a second, user-selectable, audio track that includes audio descriptions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G78)
4. 

[G173: Providing a version of a movie with audio descriptions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G173) using one of the following:

  - 

Using any player that supports audio and video

5. 

[G8: Providing a movie with extended audio descriptions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G8) using one of the following: 

  - 

Using any player that supports audio and video

6. 

[G203: Using a static text alternative to describe a talking head video](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G203)

[top of page](#toc)
#### Captions (Live):

[1.2.4](http://www.w3.org/TR/WCAG20/#media-equiv-real-time-captions)[Captions](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#captionsdef) are provided for all [live](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#livedef)[audio](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audiodef) content in [synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef). *(Level AA)*[Understanding Success Criterion 1.2.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-real-time-captions.html)
##### Sufficient Techniques for 1.2.4 - Captions (Live) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G9: Creating captions for live synchronized media](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G9)**AND**[G93: Providing open (always visible) captions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G93)
2. 

[G9: Creating captions for live synchronized media](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G9)**AND**[G87: Providing closed captions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G87) using any readily available media format that has a video player that supports closed captioning 

*Note: *Captions may be generated using real-time text translation service. 

[top of page](#toc)
#### Audio Description (Prerecorded):

[1.2.5](http://www.w3.org/TR/WCAG20/#media-equiv-audio-desc-only)[Audio description](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audiodescdef) is provided for all [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[video](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#videodef) content in [synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef). *(Level AA)*[Understanding Success Criterion 1.2.5](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-audio-desc-only.html)
##### Sufficient Techniques for 1.2.5 - Audio Description (Prerecorded) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G78: Providing a second, user-selectable, audio track that includes audio descriptions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G78)
2. 

[G173: Providing a version of a movie with audio descriptions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G173) using one of the following:

  - 

Using any player that supports audio and video

3. 

[G8: Providing a movie with extended audio descriptions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G8) using one of the following: 

  - 

Using any player that supports audio and video

4. 

[G203: Using a static text alternative to describe a talking head video](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G203)

##### Advisory Techniques for 1.2.5 - Audio Description (Prerecorded) 

- 

Providing audio description for live synchronized media (future link) 

[top of page](#toc)
#### Sign Language (Prerecorded):

[1.2.6](http://www.w3.org/TR/WCAG20/#media-equiv-sign)[Sign language interpretation](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#sign-languageinterpdef) is provided for all [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[audio](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audiodef) content in [synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef). *(Level AAA)*[Understanding Success Criterion 1.2.6](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-sign.html)
##### Sufficient Techniques for 1.2.6 - Sign Language (Prerecorded) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G54: Including a sign language interpreter in the video stream](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G54)

##### Advisory Techniques for 1.2.6 - Sign Language (Prerecorded) 

###### Metadata Techniques

- 

 Using metadata to associate sign language alternatives of a video to enable choice of sign language (future link)

  - 

EXAMPLE: Providing, in metadata, URI(s) that point to several English sign language translations (ASL, SASL, BSL, Auslan, ISL, NZSL) of a Web page. 

[top of page](#toc)
#### Extended Audio Description (Prerecorded):

[1.2.7](http://www.w3.org/TR/WCAG20/#media-equiv-extended-ad) Where pauses in foreground audio are insufficient to allow [audio descriptions](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audiodescdef) to convey the sense of the video, [extended audio description](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#extended-addef) is provided for all [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[video](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#videodef) content in [synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef). *(Level AAA)*[Understanding Success Criterion 1.2.7](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-extended-ad.html)
##### Sufficient Techniques for 1.2.7 - Extended Audio Description (Prerecorded) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G8: Providing a movie with extended audio descriptions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G8) using one of the following: 

  - 

Using any player that supports audio and video

[top of page](#toc)
#### Media Alternative (Prerecorded):

[1.2.8](http://www.w3.org/TR/WCAG20/#media-equiv-text-doc) An [alternative for time-based media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#alt-time-based-mediadef) is provided for all [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef) and for all prerecorded [video-only](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#video-onlydef) media. *(Level AAA)*[Understanding Success Criterion 1.2.8](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-text-doc.html)
##### Sufficient Techniques for 1.2.8 - Media Alternative (Prerecorded) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If the content is prerecorded synchronized media:

1. 

[G69: Providing an alternative for time based media](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G69) using one of the following techniques

  - 

[G58: Placing a link to the alternative for time-based media immediately next to the non-text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G58)

2. 

Linking to the alternative for time-based media (HTML)

###### Situation B: If the content is prerecorded video-only:

1. 

[G159: Providing an alternative for time-based media for video-only content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G159)

##### Advisory Techniques for 1.2.8 - Media Alternative (Prerecorded) 

- 

Providing a corrected script (future link)
- 

Adding detail to audio description (future link)

##### Failures for SC 1.2.8 - Media Alternative (Prerecorded) 

- 

[F74: Failure of Success Criterion 1.2.2 and 1.2.8 due to not labeling a synchronized media alternative to text as an alternative](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F74)

[top of page](#toc)
#### Audio-only (Live):

[1.2.9](http://www.w3.org/TR/WCAG20/#media-equiv-live-audio-only) An [alternative for time-based media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#alt-time-based-mediadef) that presents equivalent information for [live](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#livedef)[audio-only](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audio-onlydef) content is provided. *(Level AAA)*[Understanding Success Criterion 1.2.9](http://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-live-audio-only.html)
##### Sufficient Techniques for 1.2.9 - Audio-only (Live) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G151: Providing a link to a text transcript of a prepared statement or script if the script is followed](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G151)
2. 

[G150: Providing text based alternatives for live audio-only content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G150)
3. 

[G157: Incorporating a live audio captioning service into a Web page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G157)

##### Advisory Techniques for 1.2.9 - Audio-only (Live) 

- 

 Using metadata to associate text transcriptions with audio-only content (future link)

*Example: *Providing, in metadata, URI(s) that point to several text transcripts (English, French, Dutch) of an audio file.

### Adaptable:

[Guideline 1.3](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#content-structure-separation) Create content that can be presented in different ways (for example simpler layout) without losing information or structure.[Understanding Guideline 1.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/content-structure-separation.html)

[top of page](#toc)
#### Info and Relationships:

[1.3.1](http://www.w3.org/TR/WCAG20/#content-structure-separation-programmatic) Information, [structure](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#structuredef), and [relationships](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#relationshipsdef) conveyed through [presentation](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#presentationdef) can be [programmatically determined](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#programmaticallydetermineddef) or are available in text. *(Level A)*[Understanding Success Criterion 1.3.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/content-structure-separation-programmatic.html)
##### Sufficient Techniques for 1.3.1 - Info and Relationships 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: The technology provides semantic structure to make information and relationships conveyed through presentation programmatically determinable:

1. 

[G115: Using semantic elements to mark up structure](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G115)**AND**[H49: Using semantic markup to mark emphasized or special text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H49) (HTML) 
2. 

[G117: Using text to convey information that is conveyed by variations in presentation of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G117)
3. 

[G140: Separating information and structure from presentation to enable different presentations](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G140)
4. 

Making information and relationships conveyed through presentation programmatically determinable using the following techniques:

  - 

[G138: Using semantic markup whenever color cues are used](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G138)
  - 

[H51: Using table markup to present tabular information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H51) (HTML) 
  - 

[H39: Using caption elements to associate data table captions with data tables](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H39) (HTML) 
  - 

[H63: Using the scope attribute to associate header cells and data cells in data tables](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H63) (HTML) 
  - 

[H43: Using id and headers attributes to associate data cells with header cells in data tables](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H43) (HTML) 
  - 

[H44: Using label elements to associate text labels with form controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H44) (HTML) 
  - 

[H65: Using the title attribute to identify form controls when the label element cannot be used](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H65) (HTML) 
  - 

[H71: Providing a description for groups of form controls using fieldset and legend elements ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H71) (HTML) 
  - [H48: Using ol, ul and dl for lists or groups of links](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H48) (HTML) 
  - 

[H42: Using h1-h6 to identify headings](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H42) (HTML) 
  - 

[SCR21: Using functions of the Document Object Model (DOM) to add content to a page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR21) (Scripting) 

######  Situation B: The technology in use does NOT provide the semantic structure to make the information and relationships conveyed through presentation programmatically determinable:

1. 

[G117: Using text to convey information that is conveyed by variations in presentation of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G117)
2. 

Making information and relationships conveyed through presentation programmatically determinable or available in text using the following techniques:

  - 

[T1: Using standard text formatting conventions for paragraphs](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/T1) (Text) 
  - 

[T2: Using standard text formatting conventions for lists](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/T2) (Text) 
  - 

[T3: Using standard text formatting conventions for headings](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/T3) (Text) 

##### Advisory Techniques for 1.3.1 - Info and Relationships 

- 

[C22: Using CSS to control visual presentation of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C22) (CSS) 
- 

Using CSS rather than tables for page layout (future link)
- 

[G162: Positioning labels to maximize predictability of relationships](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G162)
- 

[ARIA1: Using the aria-describedby property to provide a descriptive label for input controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA1) (ARIA) 
- 

[ARIA2: Identifying required fields with the aria-required property](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA2) (ARIA) 
- 

Providing labels for all form controls that do not have implicit labels (future link) 
- 

[G141: Organizing a page using headings](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G141)

##### Failures for SC 1.3.1 - Info and Relationships 

- 

[F2: Failure of Success Criterion 1.3.1 due to using changes in text presentation to convey information without using the appropriate markup or text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F2)
- 

[F17: Failure of Success Criterion 1.3.1 and 4.1.1 due to insufficient information in DOM to determine one-to-one relationships (e.g., between labels with same id) in HTML](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F17)
- 

[F33: Failure of Success Criterion 1.3.1 and 1.3.2 due to using white space characters to create multiple columns in plain text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F33)
- 

[F34: Failure of Success Criterion 1.3.1 and 1.3.2 due to using white space characters to format tables in plain text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F34)
- 

[F42: Failure of Success Criterion 1.3.1 and 2.1.1 due to using scripting events to emulate links in a way that is not programmatically determinable](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F42)
- 

[F43: Failure of Success Criterion 1.3.1 due to using structural markup in a way that does not represent relationships in the content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F43)
- 

[F46: Failure of Success Criterion 1.3.1 due to using th elements, caption elements, or non-empty summary attributes in layout tables](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F46)
- 

[F48: Failure of Success Criterion 1.3.1 due to using the pre element to markup tabular information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F48)
- 

[F62: Failure of Success Criterion 1.3.1 and 4.1.1 due to insufficient information in DOM to determine specific relationships in XML](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F62)
- 

[F68: Failure of Success Criterion 1.3.1 and 4.1.2 due to the association of label and user interface controls not being programmatically determinable](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F68)
- 

[F87: Failure of Success Criterion 1.3.1 due to inserting non-decorative content by using :before and :after pseudo-elements and the 'content' property in CSS](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F87)
- 

[F90: Failure of Success Criterion 1.3.1 for incorrectly associating table headers and content via the headers and id attributes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F90)
- 

[F91: Failure of Success Criterion 1.3.1 for not correctly marking up table headers](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F91)

[top of page](#toc)
#### Meaningful Sequence:

[1.3.2](http://www.w3.org/TR/WCAG20/#content-structure-separation-sequence) When the sequence in which content is presented affects its meaning, a [correct reading sequence](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#correct-reading-sequencedef) can be [programmatically determined](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#programmaticallydetermineddef). *(Level A)*[Understanding Success Criterion 1.3.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/content-structure-separation-sequence.html)
##### Sufficient Techniques for 1.3.2 - Meaningful Sequence 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G57: Ordering the content in a meaningful sequence](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G57) for all the content in the Web page 
2. 

Marking sequences in the content as meaningful using one of the following techniques **AND**[G57: Ordering the content in a meaningful sequence](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G57) for those sequences 

  - 

[C6: Positioning content based on structural markup](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C6) (CSS) 
  - 

[C8: Using CSS letter-spacing to control spacing within a word](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C8) (CSS) 

3. 

[C27: Making the DOM order match the visual order](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C27) (CSS) 

##### Advisory Techniques for 1.3.2 - Meaningful Sequence 

- 

Using left-justified text for languages that are written left to right and right-justified text for languages that are written right-to-left (future link) 
- 

 Providing a link to linearized rendering (future link) 
- 

 Providing a style switcher between style sheets that affect presentation order (future link) 

##### Failures for SC 1.3.2 - Meaningful Sequence 

- 

[F34: Failure of Success Criterion 1.3.1 and 1.3.2 due to using white space characters to format tables in plain text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F34)
- 

[F33: Failure of Success Criterion 1.3.1 and 1.3.2 due to using white space characters to create multiple columns in plain text content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F33)
- 

[F32: Failure of Success Criterion 1.3.2 due to using white space characters to control spacing within a word](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F32)
- 

[F49: Failure of Success Criterion 1.3.2 due to using an HTML layout table that does not make sense when linearized ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F49)
- 

[F1: Failure of Success Criterion 1.3.2 due to changing the meaning of content by positioning information with CSS](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F1)

[top of page](#toc)
#### Sensory Characteristics:

[1.3.3](http://www.w3.org/TR/WCAG20/#content-structure-separation-understanding) Instructions provided for understanding and operating content do not rely solely on sensory characteristics of components such as shape, size, visual location, orientation, or sound. *(Level A)*[Understanding Success Criterion 1.3.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/content-structure-separation-understanding.html)

*Note: *For requirements related to color, refer to *[Guideline 1.4](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#visual-audio-contrast)*.
##### Sufficient Techniques for 1.3.3 - Sensory Characteristics 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G96: Providing textual identification of items that otherwise rely only on sensory information to be understood](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G96)

##### Advisory Techniques for 1.3.3 - Sensory Characteristics 

- 

Using an image with a text alternative for graphical symbols instead of a Unicode font glyph with the desired graphical appearance but different meaning (future link) 

##### Failures for SC 1.3.3 - Sensory Characteristics 

- 

[F14: Failure of Success Criterion 1.3.3 due to identifying content only by its shape or location](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F14)
- 

[F26: Failure of Success Criterion 1.3.3 due to using a graphical symbol alone to convey information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F26)

### Distinguishable:

[Guideline 1.4](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#visual-audio-contrast) Make it easier for users to see and hear content including separating foreground from background. [Understanding Guideline 1.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast.html)
#### Advisory Techniques for Guideline 1.4

- 

Using readable fonts (future link)
- 

Making sure any text in images of text is at least 14 points and has good contrast (future link) 
- 

Providing a highly visible highlighting mechanism for links or controls when they receive keyboard focus (future link) 

[top of page](#toc)
#### Use of Color:

[1.4.1](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-without-color) Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element. *(Level A)*[Understanding Success Criterion 1.4.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-without-color.html)

*Note: *This success criterion addresses color perception specifically. Other forms of perception are covered in *[Guideline 1.3](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#content-structure-separation)* including programmatic access to color and other visual presentation coding.
##### Sufficient Techniques for 1.4.1 - Use of Color 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If the color of particular words, backgrounds, or other content is used to indicate information:

1. 

[G14: Ensuring that information conveyed by color differences is also available in text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G14)
2. 

[H92: Including a text cue for colored form control labels](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H92) (HTML) 
3. 

[G182: Ensuring that additional visual cues are available when text color differences are used to convey information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G182)
4. 

[G183: Using a contrast ratio of 3:1 with surrounding text and providing additional visual cues on focus for links or controls where color alone is used to identify them](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G183)

###### Situation B: If color is used within an image to convey information:

1. 

[G111: Using color and pattern](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G111)
2. 

[G14: Ensuring that information conveyed by color differences is also available in text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G14)

##### Advisory Techniques for 1.4.1 - Use of Color 

- 

 Conveying information redundantly using color (future link) 
- 

[C15: Using CSS to change the presentation of a user interface component when it receives focus](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C15) (CSS) 

##### Failures for SC 1.4.1 - Use of Color 

- 

[F13: Failure of Success Criterion 1.1.1 and 1.4.1 due to having a text alternative that does not include information that is conveyed by color differences in the image](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F13)
- 

[F73: Failure of Success Criterion 1.4.1 due to creating links that are not visually evident without color vision](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F73)
- 

[F81: Failure of Success Criterion 1.4.1 due to identifying required or error fields using color differences only](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F81)

[top of page](#toc)
#### Audio Control:

[1.4.2](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-dis-audio) If any audio on a Web page plays automatically for more than 3 seconds, either a [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available to pause or stop the audio, or a mechanism is available to control audio volume independently from the overall system volume level. *(Level A)*[Understanding Success Criterion 1.4.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-dis-audio.html)

*Note: *Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the Web page (whether or not it is used to meet other success criteria) must meet this success criterion. See *[Conformance Requirement 5: Non-Interference](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#cc5)*.
##### Sufficient Techniques for 1.4.2 - Audio Control 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G60: Playing a sound that turns off automatically within three seconds](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G60)
2. 

[G170: Providing a control near the beginning of the Web page that turns off sounds that play automatically](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G170)
3. 

[G171: Playing sounds only on user request](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G171)

##### Advisory Techniques for 1.4.2 - Audio Control 

- 

 Providing a site-wide preference to turn off audio in addition to providing a control near the top of the Web page that turns off sounds that play automatically (future link) 

##### Failures for SC 1.4.2 - Audio Control 

- 

[F23: Failure of 1.4.2 due to playing a sound longer than 3 seconds where there is no mechanism to turn it off](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F23)

[top of page](#toc)
#### Contrast (Minimum):

[1.4.3](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-contrast)The visual presentation of [text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#textdef) and [images of text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#images-of-textdef) has a [contrast ratio](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef) of at least 4.5:1, except for the following: *(Level AA)*[Understanding Success Criterion 1.4.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-contrast.html)

- 

**Large Text: **[Large-scale](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#larger-scaledef) text and images of large-scale text have a contrast ratio of at least 3:1;
- 

**Incidental: ** Text or images of text that are part of an inactive [user interface component](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#user-interface-componentdef), that are [pure decoration](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#puredecdef), that are not visible to anyone, or that are part of a picture that contains significant other visual content, have no contrast requirement.
- 

**Logotypes: ** Text that is part of a logo or brand name has no minimum contrast requirement.

##### Sufficient Techniques for 1.4.3 - Contrast (Minimum) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: text is less than 18 point if not bold and less than 14 point if bold

1. 

[G18: Ensuring that a contrast ratio of at least 4.5:1 exists between text (and images of text) and background behind the text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G18)
2. 

[G148: Not specifying background color, not specifying text color, and not using technology features that change those defaults](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G148)
3. 

[G174: Providing a control with a sufficient contrast ratio that allows users to switch to a presentation that uses sufficient contrast](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G174)

###### Situation B: text is at least 18 point if not bold and at least 14 point if bold

1. 

[G145: Ensuring that a contrast ratio of at least 3:1 exists between text (and images of text) and background behind the text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G145)
2. 

[G148: Not specifying background color, not specifying text color, and not using technology features that change those defaults](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G148)
3. 

[G174: Providing a control with a sufficient contrast ratio that allows users to switch to a presentation that uses sufficient contrast](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G174)

##### Advisory Techniques for 1.4.3 - Contrast (Minimum) 

- 

[G156: Using a technology that has commonly-available user agents that can change the foreground and background of blocks of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G156)
- 

 Using a higher contrast value for text that is over a patterned background (future link) 
- 

Using Unicode text and style sheets instead of images of text (future link) 
- 

Using a higher contrast values for lines in diagrams (future link)
- 

Using greater contrast level for red-black text/background combinations (future link)
- 

Using colors that are composed predominantly of mid spectral components for the light and spectral extremes (blue and red wavelengths) for the dark
- 

Using a light pastel background rather than a white background behind black text to create sufficient but not extreme contrast (future link)
- 

Making icons using simple line drawings that meet the contrast provisions for text (future link) 
- 

Providing sufficient color contrast in graphs and charts (future link) 
- 

Using a 3:1 contrast ratio or higher as the default presentation (future link) 
- 

Providing sufficient color contrast for empty text fields (future link) 

##### Failures for SC 1.4.3 - Contrast (Minimum) 

- 

[F24: Failure of Success Criterion 1.4.3, 1.4.6 and 1.4.8 due to specifying foreground colors without specifying background colors or vice versa](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F24)
- 

[F83: Failure of Success Criterion 1.4.3 and 1.4.6 due to using background images that do not provide sufficient contrast with foreground text (or images of text)](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F83)

[top of page](#toc)
#### Resize text:

[1.4.4](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-scale) Except for [captions](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#captionsdef) and [images of text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#images-of-textdef), [text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#textdef) can be resized without [assistive technology](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#atdef) up to 200 percent without loss of content or functionality. *(Level AA)*[Understanding Success Criterion 1.4.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-scale.html)
##### Sufficient Techniques for 1.4.4 - Resize text 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G142: Using a technology that has commonly-available user agents that support zoom](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G142)
2. 

 Ensuring that text containers resize when the text resizes **AND** using measurements that are relative to other measurements in the content by using one or more of the following techniques:

  - 

[C28: Specifying the size of text containers using em units](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C28) (CSS) 
  - 

Techniques for relative measurements

    - 

[C12: Using percent for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C12) (CSS) 
    - 

[C13: Using named font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C13) (CSS) 
    - 

[C14: Using em units for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C14) (CSS) 

  - 

Techniques for text container resizing

    - 

[SCR34: Calculating size and position in a way that scales with text size](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR34) (Scripting) 
    - 

[G146: Using liquid layout](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G146)

3. 

[G178: Providing controls on the Web page that allow users to incrementally change the size of all text on the page up to 200 percent](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G178)
4. 

[G179: Ensuring that there is no loss of content or functionality when the text resizes and text containers do not change their width](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G179)

##### Advisory Techniques for 1.4.4 - Resize text 

- 

Providing large fonts by default (future link)
- 

Using page-percent for container sizes (future link)
- 

Avoiding scaling font sizes smaller than the user-agent default (future link)

*Note: *The author won't actually know the font size, but should avoid percentage scaling that results in less than 100%
- 

Avoiding justified text (future link)
- 

Providing sufficient inter-line and inter-column spacing (future link)
- 

Providing different sizes for non-text content when it cannot have an equivalent accessible alternative (future link) 
- 

Avoiding the use of text in raster images (future link) 
- 

Using server-side scripts to resize images of text (future link) 
- 

[C17: Scaling form elements which contain text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C17) (CSS) 
- 

Ensuring that text in raster images is at least 18pt (future link) 
- 

Scaling text down to 50% (future link) 
- 

[C20: Using relative measurements to set column widths so that lines can average 80 characters or less when the browser is resized](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C20) (CSS) 
- 

[C22: Using CSS to control visual presentation of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C22) (CSS) 
- 

Providing a mechanism to allow captions to be enlarged (future link)

##### Failures for SC 1.4.4 - Resize text 

- 

[F69: Failure of Success Criterion 1.4.4 when resizing visually rendered text up to 200 percent causes the text, image or controls to be clipped, truncated or obscured](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F69)
- 

[F80: Failure of Success Criterion 1.4.4 when text-based form controls do not resize when visually rendered text is resized up to 200%](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F80)

[top of page](#toc)
#### Images of Text:

[1.4.5](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-text-presentation) If the technologies being used can achieve the visual presentation, [text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#textdef) is used to convey information rather than [images of text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#images-of-textdef) except for the following: *(Level AA)*[Understanding Success Criterion 1.4.5](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-text-presentation.html)

- 

**Customizable:** The image of text can be [visually customized](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#visually-customizeddef) to the user's requirements;
- 

**Essential:** A particular presentation of text is [essential](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#essentialdef) to the information being conveyed.

*Note: *Logotypes (text that is part of a logo or brand name) are considered essential.
##### Sufficient Techniques for 1.4.5 - Images of Text 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[C22: Using CSS to control visual presentation of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C22) (CSS) 
2. 

[C30: Using CSS to replace text with images of text and providing user interface controls to switch](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C30) (CSS) 

##### Advisory Techniques for 1.4.5 - Images of Text 

###### General techniques for non-text content

1. 

Identifying informative non-text content (future link)

###### CSS Techniques

1. 

[C12: Using percent for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C12) (CSS) 
2. 

[C13: Using named font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C13) (CSS) 
3. 

[C14: Using em units for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C14) (CSS) 
4. 

[C8: Using CSS letter-spacing to control spacing within a word](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C8) (CSS) 
5. 

[C6: Positioning content based on structural markup](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C6) (CSS) 
6. 

Avoid applying text styling to text characters within a word (future link)

[top of page](#toc)
#### Contrast (Enhanced):

[1.4.6](http://www.w3.org/TR/WCAG20/#visual-audio-contrast7)The visual presentation of [text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#textdef) and [images of text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#images-of-textdef) has a [contrast ratio](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#contrast-ratiodef) of at least 7:1, except for the following: *(Level AAA)*[Understanding Success Criterion 1.4.6](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast7.html)

- 

**Large Text: **[Large-scale](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#larger-scaledef) text and images of large-scale text have a contrast ratio of at least 4.5:1;
- 

**Incidental: ** Text or images of text that are part of an inactive [user interface component](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#user-interface-componentdef), that are [pure decoration](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#puredecdef), that are not visible to anyone, or that are part of a picture that contains significant other visual content, have no contrast requirement.
- 

**Logotypes: ** Text that is part of a logo or brand name has no minimum contrast requirement.

##### Sufficient Techniques for 1.4.6 - Contrast (Enhanced) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: text is less than 18 point if not bold and less than 14 point if bold

1. 

[G17: Ensuring that a contrast ratio of at least 7:1 exists between text (and images of text) and background behind the text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G17)
2. 

[G148: Not specifying background color, not specifying text color, and not using technology features that change those defaults](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G148)
3. 

[G174: Providing a control with a sufficient contrast ratio that allows users to switch to a presentation that uses sufficient contrast](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G174)

###### Situation B: text is as least 18 point if not bold and at least 14 point if bold

1. 

[G18: Ensuring that a contrast ratio of at least 4.5:1 exists between text (and images of text) and background behind the text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G18)
2. 

[G148: Not specifying background color, not specifying text color, and not using technology features that change those defaults](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G148)
3. 

[G174: Providing a control with a sufficient contrast ratio that allows users to switch to a presentation that uses sufficient contrast](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G174)

##### Advisory Techniques for 1.4.6 - Contrast (Enhanced) 

- 

[G156: Using a technology that has commonly-available user agents that can change the foreground and background of blocks of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G156)
- 

 Using a higher contrast value for text that is over a patterned background (future link) 
- 

Using Unicode text and style sheets instead of images of text (future link) 
- 

Using a higher contrast values for lines in diagrams (future link)
- 

Using greater contrast level for red-black text/background combinations (future link)
- 

Using colors that are composed predominantly of mid spectral components for the light and spectral extremes (blue and red wavelengths) for the dark (future link)
- 

Using a light pastel background rather than a white background behind black text to create sufficient but not extreme contrast (future link)
- 

Making icons using simple line drawings that meet the contrast provisions for text (future link) 
- 

Providing sufficient color contrast in graphs and charts (future link) 
- 

Using a 3:1 contrast ratio or higher as the default presentation (future link) 
- 

Providing sufficient color contrast for empty text fields (future link) 

##### Failures for SC 1.4.6 - Contrast (Enhanced) 

- 

[F24: Failure of Success Criterion 1.4.3, 1.4.6 and 1.4.8 due to specifying foreground colors without specifying background colors or vice versa](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F24)
- 

[F83: Failure of Success Criterion 1.4.3 and 1.4.6 due to using background images that do not provide sufficient contrast with foreground text (or images of text)](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F83)

[top of page](#toc)
#### Low or No Background Audio:

[1.4.7](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-noaudio) For [prerecorded](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#prerecordeddef)[audio-only](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#audio-onlydef) content that (1) contains primarily speech in the foreground, (2) is not an audio [CAPTCHA](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#CAPTCHAdef) or audio logo, and (3) is not vocalization intended to be primarily musical expression such as singing or rapping, at least one of the following is true: *(Level AAA)*[Understanding Success Criterion 1.4.7](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-noaudio.html)

- 

**No Background: **The audio does not contain background sounds.
- 

**Turn Off: **The background sounds can be turned off.
- 

**20 dB: ** The background sounds are at least 20 decibels lower than the foreground speech content, with the exception of occasional sounds that last for only one or two seconds.

*Note: *Per the definition of "decibel," background sound that meets this requirement will be approximately four times quieter than the foreground speech content. 

##### Sufficient Techniques for 1.4.7 - Low or No Background Audio 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G56: Mixing audio files so that non-speech sounds are at least 20 decibels lower than the speech audio content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G56)

##### Advisory Techniques for 1.4.7 - Low or No Background Audio 

- 

 Providing a way for users to adjust auditory levels of foreground and background sound independently (future link) 
- 

Providing an audio track for synchronized media that includes background sounds that are at least 20 decibels lower than speech (future link)

[top of page](#toc)
#### Visual Presentation:

[1.4.8](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-visual-presentation) For the visual presentation of [blocks of text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#blockstextdef), a [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available to achieve the following: *(Level AAA)*[Understanding Success Criterion 1.4.8](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-visual-presentation.html)

1. 

Foreground and background colors can be selected by the user.
2. 

Width is no more than 80 characters or glyphs (40 if CJK).
3. 

Text is not justified (aligned to both the left and the right margins).
4. 

Line spacing (leading) is at least space-and-a-half within paragraphs, and paragraph spacing is at least 1.5 times larger than the line spacing.
5. 

Text can be resized without assistive technology up to 200 percent in a way that does not require the user to scroll horizontally to read a line of text [on a full-screen window](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#fullscreenwindowdef).

##### Sufficient Techniques for 1.4.8 - Visual Presentation 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

**Instructions: ** Since this is a multi-part success criterion, you must satisfy one of the numbered items for each of the requirements below. 
###### First Requirement: Techniques to ensure foreground and background colors can be selected by the user

1. 

[C23: Specifying text and background colors of secondary content such as banners, features and navigation in CSS while not specifying text and background colors of the main content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C23) (CSS) OR 
2. 

[C25: Specifying borders and layout in CSS to delineate areas of a Web page while not specifying text and text-background colors](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C25) (CSS) OR 
3. 

[G156: Using a technology that has commonly-available user agents that can change the foreground and background of blocks of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G156) OR 
4. 

[G148: Not specifying background color, not specifying text color, and not using technology features that change those defaults](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G148) OR 
5. 

[G175: Providing a multi color selection tool on the page for foreground and background colors](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G175)

###### Second Requirement: Techniques to ensure width is no more than 80 characters or glyphs (40 if CJK)

1. 

[H87: Not interfering with the user agent's reflow of text as the viewing window is narrowed](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H87) (HTML) OR
2. 

[C20: Using relative measurements to set column widths so that lines can average 80 characters or less when the browser is resized](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C20) (CSS) 

###### Third Requirement: Techniques to ensure text is not justified (aligned to both the left and the right margins)

1. 

[C19: Specifying alignment either to the left OR right in CSS](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C19) (CSS) OR
2. 

[G172: Providing a mechanism to remove full justification of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G172) OR 
3. 

[G169: Aligning text on only one side](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G169)

###### Fourth Requirement: Techniques to ensure line spacing (leading) is at least space-and-a-half within paragraphs, and paragraph spacing is at least 1.5 times larger than the line spacing

1. 

[G188: Providing a button on the page to increase line spaces and paragraph spaces](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G188) OR
2. 

[C21: Specifying line spacing in CSS](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C21) (CSS) 

###### Fifth Requirement: Techniques to ensure text can be resized without assistive technology up to 200 percent in a way that does not require the user to scroll horizontally to read a line of text on a full-screen window

1. 

 Not interfering with the user agent's reflow of text as the viewing window is narrowed (General, Future Link) OR 
2. 

[G146: Using liquid layout](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G146)*AND* using measurements that are relative to other measurements in the content by using one or more of the following techniques:

  - 

[C12: Using percent for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C12) (CSS) OR 
  - 

[C13: Using named font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C13) (CSS) OR 
  - 

[C14: Using em units for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C14) (CSS) OR 
  - 

[C24: Using percentage values in CSS for container sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C24) (CSS) OR 
  - 

[SCR34: Calculating size and position in a way that scales with text size](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR34) (Scripting) OR 

3. 

[C26: Providing options within the content to switch to a layout that does not require the user to scroll horizontally to read a line of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C26) (CSS) 

##### Advisory Techniques for 1.4.8 - Visual Presentation 

- 

 Using a hover effect to highlight a paragraph, list items, or table cells (CSS) (future link) 
- 

 Presenting text in sans serif font or providing a mechanism to achieve this (CSS) (future link)
- 

 Using vertical (bulleted or numbered) lists rather than inline lists (future link)
- 

 Using upper and lower case according to the spelling conventions of the text language (future link)
- 

 Providing large fonts by default (future link)
- 

 Avoiding the use of text in raster images (future link)
- 

 Avoiding scaling font sizes smaller than the user-agent default (future link)
- 

 Providing sufficient inter-column spacing (future link)
- 

 Avoiding centrally aligned text (future link)
- 

 Avoiding chunks of italic text (future link) 
- 

 Avoiding overuse of different styles on individual pages and in sites (future link)
- 

 Making links visually distinct (future link)
- 

 Providing expandable bullets (future link) 
- 

 Show/hide bullet points (future link) 
- 

 Putting an em-space or two spaces after sentences (future link)

##### Failures for SC 1.4.8 - Visual Presentation 

- 

[F24: Failure of Success Criterion 1.4.3, 1.4.6 and 1.4.8 due to specifying foreground colors without specifying background colors or vice versa](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F24)
- 

[F88: Failure of Success Criterion 1.4.8 due to using text that is justified (aligned to both the left and the right margins)](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F88)

[top of page](#toc)
#### Images of Text (No Exception):

[1.4.9](http://www.w3.org/TR/WCAG20/#visual-audio-contrast-text-images)[Images of text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#images-of-textdef) are only used for [pure decoration](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#puredecdef) or where a particular presentation of [text](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#textdef) is [essential](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#essentialdef) to the information being conveyed. *(Level AAA)*[Understanding Success Criterion 1.4.9](http://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-text-images.html)

*Note: *Logotypes (text that is part of a logo or brand name) are considered essential.
##### Sufficient Techniques for 1.4.9 - Images of Text (No Exception) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[C22: Using CSS to control visual presentation of text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C22) (CSS) 
2. 

[C30: Using CSS to replace text with images of text and providing user interface controls to switch](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C30) (CSS) 
3. 

[G140: Separating information and structure from presentation to enable different presentations](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G140)

##### Advisory Techniques for 1.4.9 - Images of Text (No Exception) 

###### General Techniques for Non-Decorative Content

- 

Using server-side scripts to resize images of text (future link)

###### CSS Techniques

- 

[C12: Using percent for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C12) (CSS) 
- 

[C13: Using named font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C13) (CSS) 
- 

[C14: Using em units for font sizes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C14) (CSS) 
- 

[C8: Using CSS letter-spacing to control spacing within a word](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C8) (CSS) 
- 

[C6: Positioning content based on structural markup](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C6) (CSS) 
- 

Avoid applying text styling to text characters within a word (future link)

### Keyboard Accessible:

[Guideline 2.1](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#keyboard-operation) Make all functionality available from a keyboard. [Understanding Guideline 2.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/keyboard-operation.html)

[top of page](#toc)
#### Keyboard:

[2.1.1](http://www.w3.org/TR/WCAG20/#keyboard-operation-keyboard-operable) All [functionality](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#functiondef) of the content is operable through a [keyboard interface](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#keybrd-interfacedef) without requiring specific timings for individual keystrokes, except where the underlying function requires input that depends on the path of the user's movement and not just the endpoints. *(Level A)*[Understanding Success Criterion 2.1.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/keyboard-operation-keyboard-operable.html)

*Note 1: *This exception relates to the underlying function, not the input technique. For example, if using handwriting to enter text, the input technique (handwriting) requires path-dependent input but the underlying function (text input) does not.

*Note 2: *This does not forbid and should not discourage providing mouse input or other input methods in addition to keyboard operation.
##### Sufficient Techniques for 2.1.1 - Keyboard 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G202: Ensuring keyboard control for all functionality](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G202)
2. 

Ensuring keyboard control by using one of the following techniques.

  - 

[H91: Using HTML form controls and links](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H91) (HTML) 

3. 

[G90: Providing keyboard-triggered event handlers](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G90) using one of the following techniques: 

  - 

[SCR20: Using both keyboard and other device-specific functions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR20) (Scripting) 
  - 

[SCR35: Making actions keyboard accessible by using the onclick event of anchors and buttons](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR35) (Scripting) 
  - 

[SCR2: Using redundant keyboard and mouse event handlers](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR2) (Scripting) 

##### Advisory Techniques for 2.1.1 - Keyboard 

- 

Using XHTML role, state, and value attributes if repurposing static elements as interactive user interface components (future link) AND [SCR29: Adding keyboard-accessible actions to static HTML elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR29) (Scripting) 
- 

Providing keyboard shortcuts to important links and form controls (future link)
- 

Using unique letter combinations to begin each item of a list (future link)
- 

Choosing the most abstract event handler (future link) (Scripting)
- 

Using the onactivate event (future link) (Scripting)
- 

Avoiding use of common user-agent keyboard commands for other purposes (future link) 

##### Failures for SC 2.1.1 - Keyboard 

- 

[F54: Failure of Success Criterion 2.1.1 due to using only pointing-device-specific event handlers (including gesture) for a function](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F54)
- 

[F55: Failure of Success Criteria 2.1.1, 2.4.7, and 3.2.1 due to using script to remove focus when focus is received](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F55)
- 

[F42: Failure of Success Criterion 1.3.1 and 2.1.1 due to using scripting events to emulate links in a way that is not programmatically determinable](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F42)

[top of page](#toc)
#### No Keyboard Trap:

[2.1.2](http://www.w3.org/TR/WCAG20/#keyboard-operation-trapping) If keyboard focus can be moved to a component of the page using a [keyboard interface](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#keybrd-interfacedef), then focus can be moved away from that component using only a keyboard interface, and, if it requires more than unmodified arrow or tab keys or other standard exit methods, the user is advised of the method for moving focus away. *(Level A)*[Understanding Success Criterion 2.1.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/keyboard-operation-trapping.html)

*Note: *Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the Web page (whether it is used to meet other success criteria or not) must meet this success criterion. See *[Conformance Requirement 5: Non-Interference](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#cc5)*.
##### Sufficient Techniques for 2.1.2 - No Keyboard Trap 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G21: Ensuring that users are not trapped in content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G21)

##### Failures for SC 2.1.2 - No Keyboard Trap 

- 

[F10: Failure of Success Criterion 2.1.2 and Conformance Requirement 5 due to combining multiple content formats in a way that traps users inside one format type](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F10)

[top of page](#toc)
#### Keyboard (No Exception):

[2.1.3](http://www.w3.org/TR/WCAG20/#keyboard-operation-all-funcs) All [functionality](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#functiondef) of the content is operable through a [keyboard interface](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#keybrd-interfacedef) without requiring specific timings for individual keystrokes. *(Level AAA)*[Understanding Success Criterion 2.1.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/keyboard-operation-all-funcs.html)
##### Sufficient Techniques for 2.1.3 - Keyboard (No Exception) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

No additional techniques exist for this Success Criterion. Follow [techniques for Success Criterion 2.1.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/keyboard-operation-keyboard-operable.html#keyboard-operation-keyboard-operable-techniques-head). If that is not possible because there is a requirement for path-dependent input, then it is not possible to meet this Level AAA Success Criterion.
### Enough Time:

[Guideline 2.2](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#time-limits) Provide users enough time to read and use content. [Understanding Guideline 2.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits.html)

[top of page](#toc)
#### Timing Adjustable:

[2.2.1](http://www.w3.org/TR/WCAG20/#time-limits-required-behaviors) For each time limit that is set by the content, at least one of the following is true: *(Level A)*[Understanding Success Criterion 2.2.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-required-behaviors.html)

- 

**Turn off: **The user is allowed to turn off the time limit before encountering it; or 
- 

**Adjust: **The user is allowed to adjust the time limit before encountering it over a wide range that is at least ten times the length of the default setting; or
- 

**Extend: **The user is warned before time expires and given at least 20 seconds to extend the time limit with a simple action (for example, "press the space bar"), and the user is allowed to extend the time limit at least ten times; or
- 

**Real-time Exception: **The time limit is a required part of a real-time event (for example, an auction), and no alternative to the time limit is possible; or
- 

**Essential Exception: **The time limit is [essential](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#essentialdef) and extending it would invalidate the activity; or 
- 

**20 Hour Exception: **The time limit is longer than 20 hours. 

*Note: *This success criterion helps ensure that users can complete tasks without unexpected changes in content or context that are a result of a time limit. This success criterion should be considered in conjunction with [ Success Criterion 3.2.1](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#consistent-behavior-receive-focus), which puts limits on changes of content or context as a result of user action.
##### Sufficient Techniques for 2.2.1 - Timing Adjustable 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If there are session time limits:

1. 

[G133: Providing a checkbox on the first page of a multipart form that allows users to ask for longer session time limit or no session time limit](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G133)
2. 

[G198: Providing a way for the user to turn the time limit off](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G198)

###### Situation B: If a time limit is controlled by a script on the page:

1. 

[G198: Providing a way for the user to turn the time limit off](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G198)
2. 

[G180: Providing the user with a means to set the time limit to 10 times the default time limit](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G180)
3. 

[SCR16: Providing a script that warns the user a time limit is about to expire](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR16) (Scripting) **AND**[SCR1: Allowing the user to extend the default time limit ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR1) (Scripting) 

###### Situation C: If there are time limits on reading:

1. 

[G4: Allowing the content to be paused and restarted from where it was paused](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G4)
2. 

[G198: Providing a way for the user to turn the time limit off](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G198)
3. 

[SCR33: Using script to scroll content, and providing a mechanism to pause it](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR33) (Scripting) 
4. 

[SCR36: Providing a mechanism to allow users to display moving, scrolling, or auto-updating text in a static window or area](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR36) (Scripting) 

##### Advisory Techniques for 2.2.1 - Timing Adjustable 

- 

 Using a script to poll the server and notify a user if a time limit is present (future link) (Scripting) 
- 

Using sounds to focus user's attention (future link)

##### Failures for SC 2.2.1 - Timing Adjustable 

- 

[F40: Failure of Success Criterion 2.2.1 and 2.2.4 due to using meta redirect with a time limit ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F40)
- 

[F41: Failure of Success Criterion 2.2.1, 2.2.4, and 3.2.5 due to using meta refresh with a time-out](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F41)
- 

[F58: Failure of Success Criterion 2.2.1 due to using server-side techniques to automatically redirect pages after a time-out](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F58)

[top of page](#toc)
#### Pause, Stop, Hide:

[2.2.2](http://www.w3.org/TR/WCAG20/#time-limits-pause) For moving, [blinking](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#blinksdef), scrolling, or auto-updating information, all of the following are true: *(Level A)*[Understanding Success Criterion 2.2.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-pause.html)

- 

**Moving, blinking, scrolling: **For any moving, blinking or scrolling information that (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a mechanism for the user to [pause](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#pauseddef), stop, or hide it unless the movement, blinking, or scrolling is part of an activity where it is [essential](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#essentialdef); and
- 

**Auto-updating: **For any auto-updating information that (1) starts automatically and (2) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it or to control the frequency of the update unless the auto-updating is part of an activity where it is essential.

*Note 1: *For requirements related to flickering or flashing content, refer to *[Guideline 2.3](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#seizure)*.

*Note 2: *Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the Web page (whether it is used to meet other success criteria or not) must meet this success criterion. See *[Conformance Requirement 5: Non-Interference](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#cc5)*.

*Note 3: *Content that is updated periodically by software or that is streamed to the user agent is not required to preserve or present information that is generated or received between the initiation of the pause and resuming presentation, as this may not be technically possible, and in many situations could be misleading to do so. 

*Note 4: *An animation that occurs as part of a preload phase or similar situation can be considered essential if interaction cannot occur during that phase for all users and if not indicating progress could confuse users or cause them to think that content was frozen or broken.
##### Sufficient Techniques for 2.2.2 - Pause, Stop, Hide 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G4: Allowing the content to be paused and restarted from where it was paused](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G4)
2. 

[SCR33: Using script to scroll content, and providing a mechanism to pause it](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR33) (Scripting) 
3. 

[G11: Creating content that blinks for less than 5 seconds](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G11)
4. 

[G187: Using a technology to include blinking content that can be turned off via the user agent](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G187)
5. 

[G152: Setting animated gif images to stop blinking after n cycles (within 5 seconds)](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G152)
6. 

[SCR22: Using scripts to control blinking and stop it in five seconds or less](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR22) (Scripting) 
7. 

[G186: Using a control in the Web page that stops moving, blinking, or auto-updating content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G186)
8. 

[G191: Providing a link, button, or other mechanism that reloads the page without any blinking content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G191)

##### Advisory Techniques for 2.2.2 - Pause, Stop, Hide 

- 

 Providing a mechanism to stop all content that blinks within a Web page (future link) 
- 

 Providing the user with a means to stop moving content even if it stops automatically within 5 seconds (future link) 

##### Failures for SC 2.2.2 - Pause, Stop, Hide 

- 

[F16: Failure of Success Criterion 2.2.2 due to including scrolling content where movement is not essential to the activity without also including a mechanism to pause and restart the content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F16)
- 

[F47: Failure of Success Criterion 2.2.2 due to using the blink element](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F47)
- 

[F4: Failure of Success Criterion 2.2.2 due to using text-decoration:blink without a mechanism to stop it in less than five seconds](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F4)
- 

[F50: Failure of Success Criterion 2.2.2 due to a script that causes a blink effect without a mechanism to stop the blinking at 5 seconds or less](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F50)
- 

[F7: Failure of Success Criterion 2.2.2 due to an object or applet, such as Java or Flash, that has blinking content without a mechanism to pause the content that blinks for more than five seconds](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F7)

[top of page](#toc)
#### No Timing:

[2.2.3](http://www.w3.org/TR/WCAG20/#time-limits-no-exceptions) Timing is not an [essential](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#essentialdef) part of the event or activity presented by the content, except for non-interactive [synchronized media](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#synchronizedmediadef) and [real-time events](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#real-time-eventsdef). *(Level AAA)*[Understanding Success Criterion 2.2.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-no-exceptions.html)
##### Sufficient Techniques for 2.2.3 - No Timing 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G5: Allowing users to complete an activity without any time limit](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G5)

[top of page](#toc)
#### Interruptions:

[2.2.4](http://www.w3.org/TR/WCAG20/#time-limits-postponed) Interruptions can be postponed or suppressed by the user, except interruptions involving an [emergency](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#emergencydef). *(Level AAA)*[Understanding Success Criterion 2.2.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-postponed.html)
##### Sufficient Techniques for 2.2.4 - Interruptions 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G75: Providing a mechanism to postpone any updating of content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G75)
2. 

[G76: Providing a mechanism to request an update of the content instead of updating automatically](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G76)
3. 

[SCR14: Using scripts to make nonessential alerts optional](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR14) (Scripting) 

##### Failures for SC 2.2.4 - Interruptions 

- 

[F40: Failure of Success Criterion 2.2.1 and 2.2.4 due to using meta redirect with a time limit ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F40)
- 

[F41: Failure of Success Criterion 2.2.1, 2.2.4, and 3.2.5 due to using meta refresh with a time-out](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F41)

[top of page](#toc)
#### Re-authenticating:

[2.2.5](http://www.w3.org/TR/WCAG20/#time-limits-server-timeout) When an authenticated session expires, the user can continue the activity without loss of data after re-authenticating. *(Level AAA)*[Understanding Success Criterion 2.2.5](http://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-server-timeout.html)
##### Sufficient Techniques for 2.2.5 - Re-authenticating 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

 Providing options to continue without loss of data using one of the following techniques:

  - 

[G105: Saving data so that it can be used after a user re-authenticates](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G105)
  - 

[G181: Encoding user data as hidden or encrypted data in a re-authorization page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G181)

*Note: *Refer to [Techniques for Addressing Success Criterion 2.2.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-required-behaviors.html#time-limits-required-behaviors-techniques-head) for techniques related to providing notifications about time limits. 
##### Failures for SC 2.2.5 - Re-authenticating 

- 

[F12: Failure of Success Criterion 2.2.5 due to having a session time limit without a mechanism for saving user's input and re-establishing that information upon re-authentication](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F12)

### Seizures:

[Guideline 2.3](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#seizure) Do not design content in a way that is known to cause seizures.[Understanding Guideline 2.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/seizure.html)
#### Advisory Techniques for Guideline 2.3

- 

 Ensuring that content does not violate spatial pattern thresholds (future link) 

[top of page](#toc)
#### Three Flashes or Below Threshold:

[2.3.1](http://www.w3.org/TR/WCAG20/#seizure-does-not-violate)[Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) do not contain anything that flashes more than three times in any one second period, or the [flash](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#flash-def) is below the [general flash and red flash thresholds](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#general-thresholddef). *(Level A)*[Understanding Success Criterion 2.3.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/seizure-does-not-violate.html)

*Note: *Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the Web page (whether it is used to meet other success criteria or not) must meet this success criterion. See *[Conformance Requirement 5: Non-Interference](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#cc5)*.
##### Sufficient Techniques for 2.3.1 - Three Flashes or Below Threshold 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G19: Ensuring that no component of the content flashes more than three times in any 1-second period](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G19)
2. 

[G176: Keeping the flashing area small enough](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G176)
3. 

[G15: Using a tool to ensure that content does not violate the general flash threshold or red flash threshold](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G15)

##### Advisory Techniques for 2.3.1 - Three Flashes or Below Threshold 

- 

Reducing contrast for any flashing content (future link) 
- 

Avoiding fully saturated reds for any flashing content (future link) 
- 

Reducing the number of flashes even if they do not violate thresholds (future link) 
- 

Providing a mechanism to suppress any flashing content before it begins (future link) 
- 

Slowing down live material to avoid rapid flashes (as in flashbulbs) (future link)
- 

Freezing the image momentarily if 3 flashes within one second are detected (future link)
- 

Dropping the contrast ratio if 3 flashes within one second are detected (future link)
- 

Allowing users to set a custom flash rate limit (future link)

[top of page](#toc)
#### Three Flashes:

[2.3.2](http://www.w3.org/TR/WCAG20/#seizure-three-times)[Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) do not contain anything that [flashes](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#flash-def) more than three times in any one second period. *(Level AAA)*[Understanding Success Criterion 2.3.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/seizure-three-times.html)
##### Sufficient Techniques for 2.3.2 - Three Flashes 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G19: Ensuring that no component of the content flashes more than three times in any 1-second period](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G19)

##### Advisory Techniques for 2.3.2 - Three Flashes 

- 

Reducing contrast for any flashing content (future link) 
- 

Avoiding fully saturated reds for any flashing content (future link) 
- 

Reducing the number of flashes even if they don't violate thresholds (future link) 
- 

Slowing down live material to avoid rapid flashes (as in flashbulbs) (future link)
- 

Freezing the image momentarily if 3 flashes within one second are detected (future link)
- 

Dropping the contrast ratio if 3 flashes within one second are detected (future link)

### Navigable:

[Guideline 2.4](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#navigation-mechanisms) Provide ways to help users navigate, find content, and determine where they are. [Understanding Guideline 2.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms.html)
#### Advisory Techniques for Guideline 2.4

- 

Limiting the number of links per page (future link) 
- 

 Providing mechanisms to navigate to different sections of the content of a Web page (future link) 
- 

Making links visually distinct (future link) 
- 

Highlighting search terms (future link)

[top of page](#toc)
#### Bypass Blocks:

[2.4.1](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-skip) A [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available to bypass blocks of content that are repeated on multiple [Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef). *(Level A)*[Understanding Success Criterion 2.4.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-skip.html)
##### Sufficient Techniques for 2.4.1 - Bypass Blocks 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

Creating links to skip blocks of repeated material using one of the following techniques:

  - 

[G1: Adding a link at the top of each page that goes directly to the main content area](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G1)
  - 

[G123: Adding a link at the beginning of a block of repeated content to go to the end of the block](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G123)
  - 

[G124: Adding links at the top of the page to each area of the content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G124)

2. 

Grouping blocks of repeated material in a way that can be skipped, using one of the following techniques:

  - 

[H69: Providing heading elements at the beginning of each section of content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H69) (HTML) 
  - [SCR28: Using an expandable and collapsible menu to bypass block of content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR28) (Scripting) 

##### Advisory Techniques for 2.4.1 - Bypass Blocks 

- 

 Providing keyboard access to important links and form controls (future link) 
- 

 Providing skip links to enhance page navigation (future link) 
- 

 Providing access keys (future link) 
- 

Using accessibility supported technologies which allow structured navigation by user agents and assistive technologies (future link) 
- 

[C6: Positioning content based on structural markup](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C6) (CSS) 

[top of page](#toc)
#### Page Titled:

[2.4.2](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-title)[Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) have titles that describe topic or purpose. *(Level A)*[Understanding Success Criterion 2.4.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-title.html)
##### Sufficient Techniques for 2.4.2 - Page Titled 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G88: Providing descriptive titles for Web pages](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G88)**AND** associating a title with a Web page using one of the following techniques: 

  - 

[H25: Providing a title using the title element](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H25) (HTML) 

##### Advisory Techniques for 2.4.2 - Page Titled 

- 

[G127: Identifying a Web page's relationship to a larger collection of Web pages](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G127)
- 

 Identifying the subject of the Web page (future link) 
- 

[ARIA1: Using the aria-describedby property to provide a descriptive label for input controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA1) (ARIA) 
- 

Providing a meaningful name for identifying frames (future link)
- 

Using unique titles for Web pages (future link) 
- 

Providing a descriptive top-level page heading (future link) 

##### Failures for SC 2.4.2 - Page Titled 

- 

[F25: Failure of Success Criterion 2.4.2 due to the title of a Web page not identifying the contents](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F25)

[top of page](#toc)
#### Focus Order:

[2.4.3](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-focus-order) If a [Web page](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) can be [navigated sequentially](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#nav-seqdef) and the navigation sequences affect meaning or operation, focusable components receive focus in an order that preserves meaning and operability. *(Level A)*[Understanding Success Criterion 2.4.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-focus-order.html)
##### Sufficient Techniques for 2.4.3 - Focus Order 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G59: Placing the interactive elements in an order that follows sequences and relationships within the content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G59)
2. 

Giving focus to elements in an order that follows sequences and relationships within the content using one of the following techniques:

  - 

[H4: Creating a logical tab order through links, form controls, and objects](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H4) (HTML) 
  - 

[C27: Making the DOM order match the visual order](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C27) (CSS) 

3. 

Changing a Web page dynamically using one of the following techniques:

  - 

[SCR26: Inserting dynamic content into the Document Object Model immediately following its trigger element](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR26) (Scripting) 
  - 

[SCR37: Creating Custom Dialogs in a Device Independent Way](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR37) (Scripting) 
  - 

[SCR27: Reordering page sections using the Document Object Model](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR27) (Scripting) 

##### Advisory Techniques for 2.4.3 - Focus Order 

- 

Providing a highly visible highlighting mechanism for links or controls when they receive keyboard focus (future link) 
- 

Creating alternative presentation orders (future link)

##### Failures for SC 2.4.3 - Focus Order 

- 

[F44: Failure of Success Criterion 2.4.3 due to using tabindex to create a tab order that does not preserve meaning and operability](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F44)
- 

[F85: Failure of Success Criterion 2.4.3 due to using dialogs or menus that are not adjacent to their trigger control in the sequential navigation order](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F85)

[top of page](#toc)
#### Link Purpose (In Context):

[2.4.4](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-refs) The [purpose of each link](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#linkpurposedef) can be determined from the link text alone or from the link text together with its [programmatically determined link context](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#pdlinkcontextdef), except where the purpose of the link would be [ambiguous to users in general](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#ambiguouslinkdef). *(Level A)*[Understanding Success Criterion 2.4.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-refs.html)
##### Sufficient Techniques for 2.4.4 - Link Purpose (In Context) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G91: Providing link text that describes the purpose of a link](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G91)
2. 

[H30: Providing link text that describes the purpose of a link for anchor elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H30) (HTML)
3. 

Allowing the user to choose short or long link text using one of the techniques below:

  - 

[G189: Providing a control near the beginning of the Web page that changes the link text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G189)
  - 

[SCR30: Using scripts to change the link text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR30) (Scripting) 

4. 

[G53: Identifying the purpose of a link using link text combined with the text of the enclosing sentence](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G53)
5. 

Providing a supplemental description of the purpose of a link using one of the following techniques:

  - [C7: Using CSS to hide a portion of the link text ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C7) (CSS) 

6. 

 Identifying the purpose of a link using link text combined with programmatically determined link context using one of the following techniques: 

  - 

[H77: Identifying the purpose of a link using link text combined with its enclosing list item](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H77) (HTML) 
  - 

[H78: Identifying the purpose of a link using link text combined with its enclosing paragraph](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H78) (HTML) 
  - 

[H79: Identifying the purpose of a link using link text combined with its enclosing table cell and associated table headings](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H79) (HTML) 
  - 

[H81: Identifying the purpose of a link in a nested list using link text combined with the parent list item under which the list is nested](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H81) (HTML) 

##### Advisory Techniques for 2.4.4 - Link Purpose (In Context) 

- 

[H2: Combining adjacent image and text links for the same resource](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H2) (HTML) 
- 

[ARIA1: Using the aria-describedby property to provide a descriptive label for input controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA1) (ARIA) 
- 

[H80: Identifying the purpose of a link using link text combined with the preceding heading element](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H80) (HTML) 

##### Failures for SC 2.4.4 - Link Purpose (In Context) 

- 

[F63: Failure of Success Criterion 2.4.4 due to providing link context only in content that is not related to the link](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F63)
- 

[F89: Failure of Success Criteria 2.4.4, 2.4.9 and 4.1.2 due to using null alt on an image where the image is the only content in a link](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F89)

[top of page](#toc)
#### Multiple Ways:

[2.4.5](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-mult-loc) More than one way is available to locate a [Web page](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) within a [set of Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#set-of-web-pagesdef) except where the Web Page is the result of, or a step in, a [process](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#processdef). *(Level AA)*[Understanding Success Criterion 2.4.5](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-mult-loc.html)
##### Sufficient Techniques for 2.4.5 - Multiple Ways 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

Using two or more of the following techniques:

  - 

[G125: Providing links to navigate to related Web pages](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G125)
  - 

[G64: Providing a Table of Contents](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G64)
  - 

[G63: Providing a site map](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G63)
  - 

[G161: Providing a search function to help users find content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G161)
  - 

[G126: Providing a list of links to all other Web pages](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G126)
  - 

[G185: Linking to all of the pages on the site from the home page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G185)

##### Advisory Techniques for 2.4.5 - Multiple Ways 

- 

[H59: Using the link element and navigation tools](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H59) (HTML) 
- 

 Including information about presentation modes in tables of contents and concept maps (future link) 

[top of page](#toc)
#### Headings and Labels:

[2.4.6](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-descriptive) Headings and [labels](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#labeldef) describe topic or purpose. *(Level AA)*[Understanding Success Criterion 2.4.6](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-descriptive.html)
##### Sufficient Techniques for 2.4.6 - Headings and Labels 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G130: Providing descriptive headings](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G130)
2. 

[G131: Providing descriptive labels](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G131)

*Note: * Headings and labels must be programmatically determined, per [Success Criterion 1.3.1 ](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#content-structure-separation-programmatic).
##### Advisory Techniques for 2.4.6 - Headings and Labels 

- 

 Using unique section headings in a Web Page (future link) 
- 

 Starting section headings with unique information (future link) 

[top of page](#toc)
#### Focus Visible:

[2.4.7](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-focus-visible) Any keyboard operable user interface has a mode of operation where the keyboard focus indicator is visible. *(Level AA)*[Understanding Success Criterion 2.4.7](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-focus-visible.html)
##### Sufficient Techniques for 2.4.7 - Focus Visible 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G149: Using user interface components that are highlighted by the user agent when they receive focus](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G149)
2. 

[C15: Using CSS to change the presentation of a user interface component when it receives focus](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C15) (CSS) 
3. 

[G165: Using the default focus indicator for the platform so that high visibility default focus indicators will carry over](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G165)
4. 

[G195: Using an author-supplied, highly visible focus indicator](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G195)
5. 

[SCR31: Using script to change the background color or border of the element with focus](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR31) (Scripting) 

##### Advisory Techniques for 2.4.7 - Focus Visible 

- 

Highlighting a link or control when the mouse hovers over it (future link)
- 

Providing a highly visible highlighting mechanism for links or controls when they receive keyboard focus (future link) 

##### Failures for SC 2.4.7 - Focus Visible 

- 

[F55: Failure of Success Criteria 2.1.1, 2.4.7, and 3.2.1 due to using script to remove focus when focus is received](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F55)
- 

[F78: Failure of Success Criterion 2.4.7 due to styling element outlines and borders in a way that removes or renders non-visible the visual focus indicator](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F78)

[top of page](#toc)
#### Location:

[2.4.8](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-location) Information about the user's location within a [set of Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#set-of-web-pagesdef) is available. *(Level AAA)*[Understanding Success Criterion 2.4.8](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-location.html)
##### Sufficient Techniques for 2.4.8 - Location 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G65: Providing a breadcrumb trail](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G65)
2. 

[G63: Providing a site map](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G63)
3. 

[G128: Indicating current location within navigation bars](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G128)
4. 

[G127: Identifying a Web page's relationship to a larger collection of Web pages](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G127) using one of the following techniques:

  - 

[H59: Using the link element and navigation tools](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H59) (HTML) 

##### Advisory Techniques for 2.4.8 - Location 

- 

 Providing a link to the home page or main page (future link) 
- 

Providing an easy-to-read version of information about the organization of a set of Web pages (future link) 
- 

Providing a sign language version of information about the organization of a set of Web pages (future link) 
- 

Providing an easy-to-read summary at the beginning of each section of content (future link) 

[top of page](#toc)
#### Link Purpose (Link Only):

[2.4.9](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-link) A [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available to allow the purpose of each link to be identified from link text alone, except where the purpose of the link would be [ambiguous to users in general](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#ambiguouslinkdef). *(Level AAA)*[Understanding Success Criterion 2.4.9](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-link.html)
##### Sufficient Techniques for 2.4.9 - Link Purpose (Link Only) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G91: Providing link text that describes the purpose of a link](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G91)
2. 

[H30: Providing link text that describes the purpose of a link for anchor elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H30) (HTML) 
3. 

[H24: Providing text alternatives for the area elements of image maps ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H24) (HTML) 
4. 

Allowing the user to choose short or long link text using one of the techniques below:

  - 

[G189: Providing a control near the beginning of the Web page that changes the link text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G189)
  - 

[SCR30: Using scripts to change the link text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR30) (Scripting) 

5. 

Providing a supplemental description of the purpose of a link using one of the following techniques: 

  - 

[C7: Using CSS to hide a portion of the link text ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/C7) (CSS) 

##### Advisory Techniques for 2.4.9 - Link Purpose (Link Only) 

- 

[H2: Combining adjacent image and text links for the same resource](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H2) (HTML) 
- 

[H33: Supplementing link text with the title attribute](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H33) (HTML) 

##### Failures for SC 2.4.9 - Link Purpose (Link Only) 

- 

[F84: Failure of Success Criterion 2.4.9 due to using a non-specific link such as "click here" or "more" without a mechanism to change the link text to specific text.](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F84)
- 

[F89: Failure of Success Criteria 2.4.4, 2.4.9 and 4.1.2 due to using null alt on an image where the image is the only content in a link](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F89)

[top of page](#toc)
#### Section Headings:

[2.4.10](http://www.w3.org/TR/WCAG20/#navigation-mechanisms-headings)[Section](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#sectiondef) headings are used to organize the content. *(Level AAA)*[Understanding Success Criterion 2.4.10](http://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-headings.html)

*Note 1: *"Heading" is used in its general sense and includes titles and other ways to add a heading to different types of content. 

*Note 2: *This success criterion covers sections within writing, not [user interface components](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#user-interface-componentdef). User Interface components are covered under [Success Criterion 4.1.2](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#ensure-compat-rsv).
##### Sufficient Techniques for 2.4.10 - Section Headings 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G141: Organizing a page using headings](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G141)

##### Advisory Techniques for 2.4.10 - Section Headings 

- 

Using the 'live' property to mark live regions (future link) (ARIA)
- 

 Providing mechanisms to navigate to different sections of the content of a Web page (future link) 

### Readable:

[Guideline 3.1](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#meaning) Make text content readable and understandable. [Understanding Guideline 3.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/meaning.html)
#### Advisory Techniques for Guideline 3.1

- 

 Setting expectations about content in the page from uncontrolled sources (future link) 
- 

 Providing sign language interpretation for all content (future link) 
- 

Using the clearest and simplest language appropriate for the content (future link) 
- 

Avoiding centrally aligned text (future link) 
- 

Avoiding text that is fully justified (to both left and right margins) in a way that causes poor spacing between words or characters (future link) 
- 

Using left-justified text for languages that are written left to right and right-justified text for languages that are written right-to-left (future link) 
- 

Limiting text column width (future link)
- 

Avoiding chunks of italic text (future link) 
- 

Avoiding overuse of different styles on individual pages and in sites (future link) 
- 

Making links visually distinct (future link) 
- 

Using images, illustrations, video, audio, or symbols to clarify meaning (future link)
- 

Providing practical examples to clarify content (future link)
- 

Using a light pastel background rather than a white background behind black text (future link)
- 

Avoiding the use of unique interface controls unnecessarily (future link)
- 

Using upper and lower case according to the spelling rules of the text language (future link)
- 

Avoiding unusual foreign words (future link)
- 

 Providing sign language versions of information, ideas, and processes that must be understood in order to use the content (future link) 
- 

Making any reference to a location in a Web page into a link to that location (future link) 
- 

Making references to a heading or title include the full text of the title (future link) 
- 

Providing easy-to-read versions of basic information about a set of Web pages, including information about how to contact the Webmaster (future link) 
- 

Providing a sign language version of basic information about a set of Web pages, including information about how to contact the Webmaster (future link) 

[top of page](#toc)
#### Language of Page:

[3.1.1](http://www.w3.org/TR/WCAG20/#meaning-doc-lang-id) The default [human language](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#human-langdef) of each [Web page](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) can be [programmatically determined](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#programmaticallydetermineddef). *(Level A)*[Understanding Success Criterion 3.1.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/meaning-doc-lang-id.html)
##### Sufficient Techniques for 3.1.1 - Language of Page 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[H57: Using language attributes on the html element ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H57) (HTML) 

##### Advisory Techniques for 3.1.1 - Language of Page 

- 

[SVR5: Specifying the default language in the HTTP header](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SVR5) (SERVER) 
- 

Using http or the Content-Language meta tag for metadata (future link) 

[top of page](#toc)
#### Language of Parts:

[3.1.2](http://www.w3.org/TR/WCAG20/#meaning-other-lang-id) The [human language](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#human-langdef) of each passage or phrase in the content can be [programmatically determined](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#programmaticallydetermineddef) except for proper names, technical terms, words of indeterminate language, and words or phrases that have become part of the vernacular of the immediately surrounding text. *(Level AA)*[Understanding Success Criterion 3.1.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/meaning-other-lang-id.html)
##### Sufficient Techniques for 3.1.2 - Language of Parts 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[H58: Using language attributes to identify changes in the human language ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H58) (HTML) 

##### Advisory Techniques for 3.1.2 - Language of Parts 

- 

 Making text that is not in the default human language of the Web page visually distinct (future link) 
- 

 Giving the names of any languages used in foreign passages or phrases (future link) 
- 

Providing language markup on proper names to facilitate correct pronunciation by screen readers (future link) 

[top of page](#toc)
#### Unusual Words:

[3.1.3](http://www.w3.org/TR/WCAG20/#meaning-idioms) A [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available for identifying specific definitions of words or phrases [used in an unusual or restricted way](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#unusual-restricteddef), including [idioms](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#idiomsdef) and [jargon](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#jargondef). *(Level AAA)*[Understanding Success Criterion 3.1.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/meaning-idioms.html)
##### Sufficient Techniques for 3.1.3 - Unusual Words 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If the word or phrase has a unique meaning within the Web page:

1. 

[G101: Providing the definition of a word or phrase used in an unusual or restricted way](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G101) for the first occurrence of the word or phrase in a Web page using one of the following techniques: 

  - 

[G55: Linking to definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G55)

    - 

[H40: Using definition lists](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H40) (HTML) 
    - 

[H60: Using the link element to link to a glossary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H60) (HTML) 

  - 

[G112: Using inline definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G112)

    - 

[H54: Using the dfn element to identify the defining instance of a word](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H54) (HTML) 

2. 

[G101: Providing the definition of a word or phrase used in an unusual or restricted way](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G101) for each occurrence of the word or phrase in a Web page using one of the following techniques: 

  - 

[G55: Linking to definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G55)

    - 

[H40: Using definition lists](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H40) (HTML) 
    - 

[H60: Using the link element to link to a glossary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H60) (HTML) 

  - 

[G62: Providing a glossary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G62)
  - 

[G70: Providing a function to search an online dictionary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G70)

###### Situation B: If the word or phrase means different things within the same Web page:

1. 

[G101: Providing the definition of a word or phrase used in an unusual or restricted way](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G101) for each occurrence of the word or phrase in a Web page using one of the following techniques: 

  - 

[G55: Linking to definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G55)

    - 

[H40: Using definition lists](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H40) (HTML) 
    - 

[H60: Using the link element to link to a glossary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H60) (HTML) 

  - 

[G112: Using inline definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G112)

    - 

[H54: Using the dfn element to identify the defining instance of a word](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H54) (HTML) 

##### Advisory Techniques for 3.1.3 - Unusual Words 

- 

Using markup and visual formatting to help users recognize words that have special meaning (future link)
- 

Providing a voice-enabled dictionary search so that users who have difficulty typing or spelling can speak the word whose definition they need (future link)
- 

Providing a sign language dictionary to help users who are deaf find the necessary definitions (future link)
- 

Providing a mechanism for finding definitions for all words in text content (future link)
- 

Providing a mechanism to determine the meaning of each word or phrase in text content (future link)
- 

Avoiding unusual foreign words (future link) 
- 

Using a series of dictionaries in cascading fashion to provide meanings (future link) 

[top of page](#toc)
#### Abbreviations:

[3.1.4](http://www.w3.org/TR/WCAG20/#meaning-located) A [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) for identifying the expanded form or meaning of [abbreviations](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#abbreviationsdef) is available. *(Level AAA)*[Understanding Success Criterion 3.1.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/meaning-located.html)
##### Sufficient Techniques for 3.1.4 - Abbreviations 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If the abbreviation has only one meaning within the Web page: 

1. 

[G102: Providing the expansion or explanation of an abbreviation](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G102) for the first occurrence of the abbreviation in a Web page using one of the following techniques: 

  - 

[G97: Providing the first use of an abbreviation immediately before or after the expanded form](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G97)
  - 

[G55: Linking to definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G55)
  - 

[H28: Providing definitions for abbreviations by using the abbr and acronym elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H28) (HTML) 

2. 

[G102: Providing the expansion or explanation of an abbreviation](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G102) for all occurrences of the abbreviation in a Web page using one of the following techniques: 

  - 

[G55: Linking to definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G55)
  - 

[G62: Providing a glossary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G62)
  - 

[H60: Using the link element to link to a glossary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H60) (HTML) 
  - 

[G70: Providing a function to search an online dictionary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G70)
  - 

[H28: Providing definitions for abbreviations by using the abbr and acronym elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H28) (HTML) 

###### Situation B: If the abbreviation means different things within the same Web page: 

1. 

[G102: Providing the expansion or explanation of an abbreviation](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G102) for all occurrences of abbreviations in a Web page using one of the following techniques: 

  - 

[G55: Linking to definitions](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G55)
  - 

[H28: Providing definitions for abbreviations by using the abbr and acronym elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H28) (HTML) 

##### Advisory Techniques for 3.1.4 - Abbreviations 

- 

 Using unique abbreviations in a Web page (future link) 
- 

 Using visual formatting to help users recognize abbreviations (future link) 
- 

 Providing access to a talking dictionary to support users who might have difficulty decoding written definitions (future link) 
- 

 Providing a voice-enabled dictionary search so that users who have difficulty typing or spelling can speak the word whose definition they need (future link) 

[top of page](#toc)
#### Reading Level:

[3.1.5](http://www.w3.org/TR/WCAG20/#meaning-supplements) When text requires reading ability more advanced than the [lower secondary education level](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#lowseceddef) after removal of proper names and titles, [supplemental content](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#suppcontentdef), or a version that does not require reading ability more advanced than the lower secondary education level, is available. *(Level AAA)*[Understanding Success Criterion 3.1.5](http://www.w3.org/TR/UNDERSTANDING-WCAG20/meaning-supplements.html)
##### Sufficient Techniques for 3.1.5 - Reading Level 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G86: Providing a text summary that requires reading ability less advanced than the upper secondary education level](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G86)
2. 

[G103: Providing visual illustrations, pictures, and symbols to help explain ideas, events, and processes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G103)
3. 

[G79: Providing a spoken version of the text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G79)
4. 

[G153: Making the text easier to read](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G153)
5. 

[G160: Providing sign language versions of information, ideas, and processes that must be understood in order to use the content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G160)

*Note: *Different sites may address this Success Criterion in different ways. An audio version of the content may be helpful to some users. For some people who are deaf, a sign language version of the page may be easier to understand than a written language version since sign language may be their first language. Some sites may decide to do both or other combinations. No technique will help all users who have difficulty. So different techniques are provided as sufficient techniques here for authors trying to make their sites more accessible. Any numbered technique or combination above can be used by a particular site and it is considered sufficient by the Working Group.
##### Advisory Techniques for 3.1.5 - Reading Level 

- 

 Providing text for navigational and landing pages that requires reading ability that is less advanced than the lower secondary education level (future link) 
- 

 Providing text for interior pages that requires reading ability at the lower secondary education level (future link) 
- 

 Including content summaries in metadata (future link) 
- 

Using the clearest and simplest language appropriate for the content (future link) 
- 

 Using RDF to associate supplements with primary content (future link) 
- 

 Providing a clear representational image on the site's home page (future link) 
- 

Clearly marking, by use of text or icon, content which has been optimized for easy reading (future link) 
- 

 Using sentences that contain no redundant words, that is, words that do not change the meaning of the sentence (future link) 
- 

 Using sentences that contain no more than two conjunctions (future link) 
- 

 Using sentences that are no longer than the typical accepted length for secondary education (Note: In English that is 25 words) (future link) 
- 

 Using sentences that do not contain complex words or phrases that could be replaced with more commonly used words without changing the meaning of the sentence (future link) 
- 

 Providing summaries for different sections of text (future link) 
- 

Using metadata to associate alternatives at different reading levels. (future link) 
- 

Using the Dublin Core accessibility element to associate text content with text, graphical, or spoken supplements (future link) 
- 

Using the ISO AfA accessibility element to associate text content with text, graphical, or spoken supplements (future link) 
- 

Using the IMS accessibility element to associate text content with text, graphical, or spoken supplements (future link) 
- 

Making metadata viewable by humans (future link)

  - 

EXAMPLE: Providing, in metadata, URI(s) that point to a pre-primary-reading-level and a primary-reading-level text transcript of a new scientific discovery advanced-reading-level article. 

- 

Providing progressive complexity for site and page content (future link) 

[top of page](#toc)
#### Pronunciation:

[3.1.6](http://www.w3.org/TR/WCAG20/#meaning-pronunciation) A [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available for identifying specific pronunciation of words where meaning of the words, in context, is ambiguous without knowing the pronunciation. *(Level AAA)*[Understanding Success Criterion 3.1.6](http://www.w3.org/TR/UNDERSTANDING-WCAG20/meaning-pronunciation.html)
##### Sufficient Techniques for 3.1.6 - Pronunciation 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G120: Providing the pronunciation immediately following the word](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G120)
2. 

[G121: Linking to pronunciations](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G121)
3. 

[G62: Providing a glossary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G62) that includes pronunciation information for words that have a unique pronunciation in the content and have meaning that depends on pronunciation 
4. 

[G163: Using standard diacritical marks that can be turned off](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G163)
5. 

[H62: Using the ruby element](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H62) (HTML) (XHTML 1.1) 

##### Advisory Techniques for 3.1.6 - Pronunciation 

- 

 Providing pronunciations in a sound file, so that users can listen to the pronunciations of the word (future link) 
- 

 Providing a mechanism for finding pronunciations for all foreign words in text content (future link) 
- 

 Providing a mechanism to determine the pronunciations of each word or phrase in text content (future link) 

### Predictable:

[Guideline 3.2](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#consistent-behavior) Make Web pages appear and operate in predictable ways. [Understanding Guideline 3.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/consistent-behavior.html)
#### Advisory Techniques for Guideline 3.2

- 

 Positioning labels to maximize predictability of relationships 

[top of page](#toc)
#### On Focus:

[3.2.1](http://www.w3.org/TR/WCAG20/#consistent-behavior-receive-focus) When any component receives focus, it does not initiate a [change of context](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#context-changedef). *(Level A)*[Understanding Success Criterion 3.2.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/consistent-behavior-receive-focus.html)
##### Sufficient Techniques for 3.2.1 - On Focus 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G107: Using "activate" rather than "focus" as a trigger for changes of context](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G107)

*Note: *A change of content is not always a [change of context](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#context-changedef). This success criterion is automatically met if changes in content are not also changes of context.
##### Advisory Techniques for 3.2.1 - On Focus 

- 

Not causing persistent changes of state or value when a component receives focus, or providing an alternate means to reset any changes (future link)
- 

[G200: Opening new windows and tabs from a link only when necessary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G200)
- 

[G201: Giving users advanced warning when opening a new window](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G201)

##### Failures for SC 3.2.1 - On Focus 

- 

[F52: Failure of Success Criterion 3.2.1 and 3.2.5 due to opening a new window as soon as a new page is loaded](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F52)
- 

[F55: Failure of Success Criteria 2.1.1, 2.4.7, and 3.2.1 due to using script to remove focus when focus is received](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F55)

[top of page](#toc)
#### On Input:

[3.2.2](http://www.w3.org/TR/WCAG20/#consistent-behavior-unpredictable-change) Changing the setting of any [user interface component](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#user-interface-componentdef) does not automatically cause a [change of context](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#context-changedef) unless the user has been advised of the behavior before using the component. *(Level A)*[Understanding Success Criterion 3.2.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/consistent-behavior-unpredictable-change.html)
##### Sufficient Techniques for 3.2.2 - On Input 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G80: Providing a submit button to initiate a change of context](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G80) using a technology-specific technique listed below

  - 

[H32: Providing submit buttons](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H32) (HTML) 
  - 

[H84: Using a button with a select element to perform an action](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H84) (HTML) 

2. 

[G13: Describing what will happen before a change to a form control that causes a change of context to occur is made](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G13)
3. 

[SCR19: Using an onchange event on a select element without causing a change of context](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR19) (Scripting) 

*Note: *A change of content is not always a [change of context](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#context-changedef). This success criterion is automatically met if changes in content are not also changes of context.
##### Advisory Techniques for 3.2.2 - On Input 

- 

[G201: Giving users advanced warning when opening a new window](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G201)

##### Failures for SC 3.2.2 - On Input 

- 

[F36: Failure of Success Criterion 3.2.2 due to automatically submitting a form and presenting new content without prior warning when the last field in the form is given a value](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F36)
- 

[F37: Failure of Success Criterion 3.2.2 due to launching a new window without prior warning when the status of a radio button, check box or select list is changed](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F37)
- 

[F76: Failure of Success Criterion 3.2.2 due to providing instruction material about the change of context by change of setting in a user interface element at a location that users may bypass](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F76)

[top of page](#toc)
#### Consistent Navigation:

[3.2.3](http://www.w3.org/TR/WCAG20/#consistent-behavior-consistent-locations) Navigational mechanisms that are repeated on multiple [Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) within a [set of Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#set-of-web-pagesdef) occur in the [same relative order](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#samerelorderdef) each time they are repeated, unless a change is initiated by the user. *(Level AA)*[Understanding Success Criterion 3.2.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/consistent-behavior-consistent-locations.html)
##### Sufficient Techniques for 3.2.3 - Consistent Navigation 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G61: Presenting repeated components in the same relative order each time they appear](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G61)

##### Advisory Techniques for 3.2.3 - Consistent Navigation 

- 

 Using templates to ensure consistency across multiple Web pages (future link) 
- 

 Creating layout, positioning, layering, and alignment (future link) 

##### Failures for SC 3.2.3 - Consistent Navigation 

- 

[F66: Failure of Success Criterion 3.2.3 due to presenting navigation links in a different relative order on different pages](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F66)

[top of page](#toc)
#### Consistent Identification:

[3.2.4](http://www.w3.org/TR/WCAG20/#consistent-behavior-consistent-functionality) Components that have the [same functionality](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#samefunctionalitydef) within a set of [Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) are identified consistently. *(Level AA)*[Understanding Success Criterion 3.2.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/consistent-behavior-consistent-functionality.html)
##### Sufficient Techniques for 3.2.4 - Consistent Identification 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G197: Using labels, names, and text alternatives consistently for content that has the same functionality](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G197)**AND** following the [sufficient techniques for Success Criterion 1.1.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/text-equiv-all.html#text-equiv-all-techniques-head) and [sufficient techniques for Success Criterion 4.1.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/ensure-compat-rsv.html#ensure-compat-rsv-techniques-head) for providing labels, names, and text alternatives.

*Note 1: *Text alternatives that are "consistent" are not always "identical." For instance, you may have an graphical arrow at the bottom of a Web page that links to the next Web page. The text alternative may say "Go to page 4." Naturally, it would not be appropriate to repeat this exact text alternative on the next Web page. It would be more appropriate to say "Go to page 5". Although these text alternatives would not be identical, they would be consistent, and therefore would satisfy this Success Criterion.

*Note 2: * A single non-text-content-item may be used to serve different functions. In such cases, different text alternatives are necessary and should be used. Examples can be commonly found with the use of icons such as check marks, cross marks, and traffic signs. Their functions can be different depending on the context of the Web page. A check mark icon may function as "approved", "completed", or "included", to name a few, depending on the situation. Using "check mark" as text alternative across all Web pages does not help users understand the function of the icon. Different text alternatives can be used when the same non-text content serves multiple functions.
##### Advisory Techniques for 3.2.4 - Consistent Identification 

- 

 Ensuring that the text alternative conveys the function of the component and what will happen when the user activates it (future link) 
- 

 Using the same non-text content for a given function whenever possible (future link) 

##### Failures for SC 3.2.4 - Consistent Identification 

- 

[F31: Failure of Success Criterion 3.2.4 due to using two different labels for the same function on different Web pages within a set of Web pages ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F31)

[top of page](#toc)
#### Change on Request:

[3.2.5](http://www.w3.org/TR/WCAG20/#consistent-behavior-no-extreme-changes-context)[Changes of context](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#context-changedef) are initiated only by user request or a [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available to turn off such changes. *(Level AAA)*[Understanding Success Criterion 3.2.5](http://www.w3.org/TR/UNDERSTANDING-WCAG20/consistent-behavior-no-extreme-changes-context.html)
##### Sufficient Techniques for 3.2.5 - Change on Request 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If the Web page allows automatic updates:

1. 

[G76: Providing a mechanism to request an update of the content instead of updating automatically](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G76)

###### Situation B: If automatic redirects are possible:

1. 

[SVR1: Implementing automatic redirects on the server side instead of on the client side](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SVR1) (SERVER) 
2. 

[G110: Using an instant client-side redirect](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G110) using one of the following techniques: 

  - 

[H76: Using meta refresh to create an instant client-side redirect](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H76) (HTML) 

###### Situation C: If the Web page uses pop-up windows:

1. 

Including pop-up windows using one of the following techniques: 

  - 

[H83: Using the target attribute to open a new window on user request and indicating this in link text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H83) (HTML) 
  - 

[SCR24: Using progressive enhancement to open new windows on user request](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR24) (Scripting) 

###### Situation D: If using an onchange event on a select element:

1. 

[SCR19: Using an onchange event on a select element without causing a change of context](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR19) (Scripting) 

##### Advisory Techniques for 3.2.5 - Change on Request 

- 

 Opening new windows by providing normal hyperlinks without the target attribute (future link), because many user agents allow users to open links in another window or tab. 
- 

[G200: Opening new windows and tabs from a link only when necessary](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G200)

##### Failures for SC 3.2.5 - Change on Request 

- 

[F60: Failure of Success Criterion 3.2.5 due to launching a new window when a user enters text into an input field](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F60)
- 

[F61: Failure of Success Criterion 3.2.5 due to complete change of main content through an automatic update that the user cannot disable from within the content](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F61)
- 

[F9: Failure of Success Criterion 3.2.5 due to changing the context when the user removes focus from a form element](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F9)
- 

[F22: Failure of Success Criterion 3.2.5 due to opening windows that are not requested by the user](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F22)
- 

[F52: Failure of Success Criterion 3.2.1 and 3.2.5 due to opening a new window as soon as a new page is loaded](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F52)
- 

[F41: Failure of Success Criterion 2.2.1, 2.2.4, and 3.2.5 due to using meta refresh with a time-out](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F41)

### Input Assistance:

[Guideline 3.3](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#minimize-error) Help users avoid and correct mistakes. [Understanding Guideline 3.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error.html)
#### Advisory Techniques for Guideline 3.3

- 

Hiding optional form fields (future link)

[top of page](#toc)
#### Error Identification:

[3.3.1](http://www.w3.org/TR/WCAG20/#minimize-error-identified) If an [input error](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#input-errordef) is automatically detected, the item that is in error is identified and the error is described to the user in text. *(Level A)*[Understanding Success Criterion 3.3.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-identified.html)
##### Sufficient Techniques for 3.3.1 - Error Identification 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If a form contains fields for which information from the user is mandatory.

1. 

[G83: Providing text descriptions to identify required fields that were not completed](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G83)
2. 

[SCR18: Providing client-side validation and alert](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR18) (Scripting) 

###### Situation B: If information provided by the user is required to be in a specific data format or of certain values.

1. 

[G84: Providing a text description when the user provides information that is not in the list of allowed values](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G84)
2. 

[G85: Providing a text description when user input falls outside the required format or values](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G85)
3. 

[SCR18: Providing client-side validation and alert](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR18) (Scripting) 
4. 

[SCR32: Providing client-side validation and adding error text via the DOM](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR32) (Scripting) 

##### Advisory Techniques for 3.3.1 - Error Identification 

- 

[G139: Creating a mechanism that allows users to jump to errors](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G139)
- 

Validating form submissions on the server (future link)
- 

Re-displaying a form with a summary of errors (future link)
- 

Providing error notification as the user enters information (future link)
- 

Including error notification information in the page title (future link)
- 

Highlighting or visually emphasizing errors where they occur (future link)
- 

Supplementing text with non-text content when reporting errors (future link) 
- 

[G199: Providing success feedback when data is submitted successfully](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G199)
- 

Using sounds to focus user's attention (future link)

[top of page](#toc)
#### Labels or Instructions:

[3.3.2](http://www.w3.org/TR/WCAG20/#minimize-error-cues)[Labels](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#labeldef) or instructions are provided when content requires user input. *(Level A)*[Understanding Success Criterion 3.3.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-cues.html)
##### Sufficient Techniques for 3.3.2 - Labels or Instructions 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G131: Providing descriptive labels](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G131)**AND** one of the following:

  - 

[G89: Providing expected data format and example](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G89)
  - 

[G184: Providing text instructions at the beginning of a form or set of fields that describes the necessary input](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G184)
  - 

[G162: Positioning labels to maximize predictability of relationships](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G162)
  - 

[G83: Providing text descriptions to identify required fields that were not completed](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G83)
  - 

[H90: Indicating required form controls using label or legend](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H90) (HTML) 

2. 

[H44: Using label elements to associate text labels with form controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H44) (HTML) 
3. 

[H71: Providing a description for groups of form controls using fieldset and legend elements ](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H71) (HTML) 
4. 

[H65: Using the title attribute to identify form controls when the label element cannot be used](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H65) (HTML) 
5. 

[G167: Using an adjacent button to label the purpose of a field](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G167)

*Note: *The techniques at the end of the above list should be considered "last resort" and only used when the other techniques cannot be applied to the page. The earlier techniques are preferred because they increase accessibility to a wider user group. 
##### Advisory Techniques for 3.3.2 - Labels or Instructions 

- 

[G13: Describing what will happen before a change to a form control that causes a change of context to occur is made](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G13)
- 

[ARIA1: Using the aria-describedby property to provide a descriptive label for input controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA1) (ARIA) 
- 

[ARIA2: Identifying required fields with the aria-required property](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA2) (ARIA) 
- 

Providing linear form design and grouping similar items (future link)

##### Failures for SC 3.3.2 - Labels or Instructions 

- 

[F82: Failure of Success Criterion 3.3.2 by visually formatting a set of phone number fields but not including a text label](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F82)

[top of page](#toc)
#### Error Suggestion:

[3.3.3](http://www.w3.org/TR/WCAG20/#minimize-error-suggestions) If an [input error](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#input-errordef) is automatically detected and suggestions for correction are known, then the suggestions are provided to the user, unless it would jeopardize the security or purpose of the content. *(Level AA)*[Understanding Success Criterion 3.3.3](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-suggestions.html)
##### Sufficient Techniques for 3.3.3 - Error Suggestion 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If a mandatory field contains no information:

1. 

[G83: Providing text descriptions to identify required fields that were not completed](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G83)

###### Situation B: If information for a field is required to be in a specific data format:

1. 

[G85: Providing a text description when user input falls outside the required format or values](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G85)
2. 

[G177: Providing suggested correction text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G177)
3. 

[SCR18: Providing client-side validation and alert](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR18) (Scripting) 
4. 

[SCR32: Providing client-side validation and adding error text via the DOM](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR32) (Scripting) 

###### Situation C: Information provided by the user is required to be one of a limited set of values:

1. 

[G84: Providing a text description when the user provides information that is not in the list of allowed values](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G84)
2. 

[G177: Providing suggested correction text](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G177)
3. 

[SCR18: Providing client-side validation and alert](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR18) (Scripting) 
4. 

[SCR32: Providing client-side validation and adding error text via the DOM](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR32) (Scripting) 

##### Advisory Techniques for 3.3.3 - Error Suggestion 

- 

[G139: Creating a mechanism that allows users to jump to errors](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G139)
- 

 Making error messages easy to understand and distinguishable from other text in the Web page (future link) 
- 

 Validating form submissions on the server (future link) 
- 

 When mandatory information has not been provided, including descriptions or examples of correct information in addition to identifying the field as mandatory (future link) 
- 

 Repeating and emphasizing suggestions for correcting each input error in the context of its form field (future link) 
- 

 Providing a way for the user to skip from each item in a list of suggestions to its corresponding form field (future link) 
- 

 Providing additional contextual help for the form field requiring change (future link) 
- 

Accepting input data in a variety of formats (future link) 
- 

[G199: Providing success feedback when data is submitted successfully](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G199)

###### Techniques for providing suggestions to the user (Advisory)

- 

 Providing a text description that contains information about the number of input errors, suggestions for corrections to each item, and instructions on how to proceed (future link) 
- 

 Providing a text description that contains suggestions for correction as the first item (or one of the first items) of content, or emphasizing this information in the content (future link) 
- 

 Displaying errors and suggestions in the context of the original form (for example, re-displaying a form where input errors and suggestions for correction are highlighted and displayed in the context of the original form) (future link) 

###### HTML Techniques (Advisory)

- 

Providing "correct examples" for data and data formats as initial text in mandatory form fields (future link) 
- 

Providing links to suggested correction text "close to" form fields, or providing the suggested correction text itself directly on the Web page "next to" form fields (future link) 

###### Client-Side Scripting Techniques (Advisory)

- 

[SCR18: Providing client-side validation and alert](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR18) (Scripting) 
- 

 Providing client-side validation and adding error text via the DOM (future link) 
- 

 Calling a function from the submit action of a form to perform client side validation (future link) 

###### WAI-ARIA Techniques (Advisory)

- 

[ARIA2: Identifying required fields with the aria-required property](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA2) (ARIA) 
- 

[ARIA3: Identifying valid range information with the aria-valuemin and aria-valuemax properties](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/ARIA3) (ARIA) 

[top of page](#toc)
#### Error Prevention (Legal, Financial, Data):

[3.3.4](http://www.w3.org/TR/WCAG20/#minimize-error-reversible) For [Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) that cause [legal commitments](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#legalcommitmentsdef) or financial transactions for the user to occur, that modify or delete [user-controllable](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#user-controllabledef) data in data storage systems, or that submit user test responses, at least one of the following is true: *(Level AA)*[Understanding Success Criterion 3.3.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-reversible.html)

1. 

**Reversible: ** Submissions are reversible.
2. 

**Checked: ** Data entered by the user is checked for [input errors](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#input-errordef) and the user is provided an opportunity to correct them.
3. 

**Confirmed: ** A [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available for reviewing, confirming, and correcting information before finalizing the submission.

##### Sufficient Techniques for 3.3.4 - Error Prevention (Legal, Financial, Data) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If an application causes a legal transaction to occur, such as making a purchase or submitting an income tax return:

1. 

[G164: Providing a stated time within which an online request (or transaction) may be amended or canceled by the user after making the request](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G164)
2. 

[G98: Providing the ability for the user to review and correct answers before submitting](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G98)
3. 

[G155: Providing a checkbox in addition to a submit button](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G155)

###### Situation B: If an action causes information to be deleted:

1. 

[G99: Providing the ability to recover deleted information](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G99)
2. 

[G168: Requesting confirmation to continue with selected action](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G168)
3. 

[G155: Providing a checkbox in addition to a submit button](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G155)

###### Situation C: If the Web page includes a testing application:

1. 

[G98: Providing the ability for the user to review and correct answers before submitting](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G98)
2. 

[G168: Requesting confirmation to continue with selected action](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G168)

##### Advisory Techniques for 3.3.4 - Error Prevention (Legal, Financial, Data) 

- 

 Informing the user what irreversible action is about to happen (future link) 
- 

[SCR18: Providing client-side validation and alert](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/SCR18) (Scripting) 
- 

 Placing focus in the field containing the error (future link) 
- 

 Avoiding use of the same words or letter combinations to begin each item of a drop-down list (future link) 
- 

[G199: Providing success feedback when data is submitted successfully](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G199)

[top of page](#toc)
#### Help:

[3.3.5](http://www.w3.org/TR/WCAG20/#minimize-error-context-help)[Context-sensitive help](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#context-sensitivehelpdef) is available. *(Level AAA)*[Understanding Success Criterion 3.3.5](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-context-help.html)
##### Sufficient Techniques for 3.3.5 - Help 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If a form requires text input:

1. 

[G71: Providing a help link on every Web page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G71)
2. 

[G193: Providing help by an assistant in the Web page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G193)
3. 

[G194: Providing spell checking and suggestions for text input](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G194)
4. 

[G184: Providing text instructions at the beginning of a form or set of fields that describes the necessary input](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G184)

###### Situation B: If a form requires text input in an expected data format:

1. 

[G89: Providing expected data format and example](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G89)
2. 

[G184: Providing text instructions at the beginning of a form or set of fields that describes the necessary input](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G184)

##### Advisory Techniques for 3.3.5 - Help 

- 

[H89: Using the title attribute to provide context-sensitive help](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H89) (HTML) 
- 

 Checking byte of character and auto-converting to expected byte for text input if applicable (future link) 

[top of page](#toc)
#### Error Prevention (All):

[3.3.6](http://www.w3.org/TR/WCAG20/#minimize-error-reversible-all) For [Web pages](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#webpagedef) that require the user to submit information, at least one of the following is true: *(Level AAA)*[Understanding Success Criterion 3.3.6](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-reversible-all.html)

1. 

**Reversible: ** Submissions are reversible.
2. 

**Checked: ** Data entered by the user is checked for [input errors](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#input-errordef) and the user is provided an opportunity to correct them.
3. 

**Confirmed: ** A [mechanism](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#mechanismdef) is available for reviewing, confirming, and correcting information before finalizing the submission.

##### Sufficient Techniques for 3.3.6 - Error Prevention (All) 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

 Following the [sufficient techniques for Success Criterion 3.3.4](http://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-reversible.html#minimize-error-reversible-techniques-head) for all forms that require the user to submit information.

### Compatible:

[Guideline 4.1](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#ensure-compat) Maximize compatibility with current and future user agents, including assistive technologies.[Understanding Guideline 4.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/ensure-compat.html)
#### Advisory Techniques for Guideline 4.1

- 

Avoiding deprecated features of W3C technologies (future link)
- 

Not displaying content that relies on technologies that are not accessibility-supported when the technology is turned off or not supported.

[top of page](#toc)
#### Parsing:

[4.1.1](http://www.w3.org/TR/WCAG20/#ensure-compat-parses) In content implemented using markup languages, elements have complete start and end tags, elements are nested according to their specifications, elements do not contain duplicate attributes, and any IDs are unique, except where the specifications allow these features. *(Level A)*[Understanding Success Criterion 4.1.1](http://www.w3.org/TR/UNDERSTANDING-WCAG20/ensure-compat-parses.html)

*Note: *Start and end tags that are missing a critical character in their formation, such as a closing angle bracket or a mismatched attribute value quotation mark are not complete.
##### Sufficient Techniques for 4.1.1 - Parsing 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).

1. 

[G134: Validating Web pages](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G134)
2. 

[G192: Fully conforming to specifications](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G192)
3. 

[H88: Using HTML according to spec](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H88) (HTML) 
4. 

Ensuring that Web pages can be parsed by using one of the following techniques:

  - 

[H74: Ensuring that opening and closing tags are used according to specification](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H74) (HTML) **AND**[H93: Ensuring that id attributes are unique on a Web page](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H93) (HTML) **AND**[H94: Ensuring that elements do not contain duplicate attributes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H94) (HTML) 
  - 

[H75: Ensuring that Web pages are well-formed](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H75) (HTML) 

##### Failures for SC 4.1.1 - Parsing 

- 

[F70: Failure of Success Criterion 4.1.1 due to incorrect use of start and end tags or attribute markup](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F70)
- 

[F77: Failure of Success Criterion 4.1.1 due to duplicate values of type ID](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F77)
- 

[F17: Failure of Success Criterion 1.3.1 and 4.1.1 due to insufficient information in DOM to determine one-to-one relationships (e.g., between labels with same id) in HTML](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F17)
- 

[F62: Failure of Success Criterion 1.3.1 and 4.1.1 due to insufficient information in DOM to determine specific relationships in XML](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F62)

[top of page](#toc)
#### Name, Role, Value:

[4.1.2](http://www.w3.org/TR/WCAG20/#ensure-compat-rsv) For all [user interface components](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#user-interface-componentdef) (including but not limited to: form elements, links and components generated by scripts), the [name](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#namedef) and [role](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#roledef) can be [programmatically determined](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#programmaticallydetermineddef); states, properties, and values that can be set by the user can be [programmatically set](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#programmaticallysetdef); and notification of changes to these items is available to [user agents](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#useragentdef), including [assistive technologies](http://www.w3.org/TR/2008/REC-WCAG20-20081211/#atdef). *(Level A)*[Understanding Success Criterion 4.1.2](http://www.w3.org/TR/UNDERSTANDING-WCAG20/ensure-compat-rsv.html)

*Note: *This success criterion is primarily for Web authors who develop or script their own user interface components. For example, standard HTML controls already meet this success criterion when used according to specification.
##### Sufficient Techniques for 4.1.2 - Name, Role, Value 

Note: [Other techniques may also be sufficient if they meet the success criterion](http://www.w3.org/WAI/WCAG20/quickref/Overview.php#about-techs).
###### Situation A: If using a standard user interface component in a markup language (e.g., HTML):

1. 

[G108: Using markup features to expose the name and role, allow user-settable properties to be directly set, and provide notification of changes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G108) using technology-specific techniques below:

  - 

[H91: Using HTML form controls and links](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H91) (HTML) 
  - 

[H44: Using label elements to associate text labels with form controls](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H44) (HTML) 
  - 

[H64: Using the title attribute of the frame and iframe elements](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H64) (HTML) 
  - 

[H65: Using the title attribute to identify form controls when the label element cannot be used](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H65) (HTML) 
  - 

[H88: Using HTML according to spec](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/H88) (HTML) 

###### Situation B: If using script or code to re-purpose a standard user interface component in a markup language:

1. 

Exposing the names and roles, allowing user-settable properties to be directly set, and providing notification of changes 

###### Situation C: If using a standard user interface component in a programming technology:

1. 

[G135: Using the accessibility API features of a technology to expose names and roles, to allow user-settable properties to be directly set, and to provide notification of changes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G135)

###### Situation D: If creating your own user interface component in a programming language:

1. 

[G10: Creating components using a technology that supports the accessibility API features of the platforms on which the user agents will be run to expose the names and roles, allow user-settable properties to be directly set, and provide notification of changes](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/G10)

##### Advisory Techniques for 4.1.2 - Name, Role, Value 

- 

Providing labels for all form controls that do not have implicit labels (future link) 

##### Failures for SC 4.1.2 - Name, Role, Value 

- 

[F59: Failure of Success Criterion 4.1.2 due to using script to make div or span a user interface control in HTML](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F59)

*Note: *This failure may be solved in the future using DHTML roadmap techniques. 
- 

[F15: Failure of Success Criterion 4.1.2 due to implementing custom controls that do not use an accessibility API for the technology, or do so incompletely](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F15)
- 

[F20: Failure of Success Criterion 1.1.1 and 4.1.2 due to not updating text alternatives when changes to non-text content occur](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F20)
- 

[F68: Failure of Success Criterion 1.3.1 and 4.1.2 due to the association of label and user interface controls not being programmatically determinable](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F68)
- 

[F79: Failure of Success Criterion 4.1.2 due to the focus state of a user interface component not being programmatically determinable or no notification of change of focus state available](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F79)
- 

[F86: Failure of Success Criterion 4.1.2 due to not providing names for each part of a multi-part form field, such as a US telephone number](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F86)
- 

[F89: Failure of Success Criteria 2.4.4, 2.4.9 and 4.1.2 due to using null alt on an image where the image is the only content in a link](http://www.w3.org/TR/2013/NOTE-WCAG20-TECHS-20130905/F89)

## Document Information

**Status:** Updated $Date: 2015-02-12 04:09:15 $

[[WAI Site Map](http://www.w3.org/WAI/sitemap.html)] [[Help with WAI Website](http://www.w3.org/WAI/sitehelp.html)] [[Search](http://www.w3.org/WAI/search.php)] [[Contacting WAI](/WAI/contacts)]**Feedback welcome to [public-mobile-a11y-tf@w3.org](mailto:public-mobile-a11y-tf@w3.org)** (a publicly archived list).

[Copyright](http://www.w3.org/Consortium/Legal/ipr-notice#Copyright) © 2015 [W3C](http://www.w3.org/)® ([MIT](http://www.csail.mit.edu/), [ERCIM](http://www.ercim.eu/), [Keio](http://www.keio.ac.jp/), [Beihang](http://ev.buaa.edu.cn/)), All Rights Reserved. W3C[liability](http://www.w3.org/Consortium/Legal/ipr-notice#Legal_Disclaimer), [trademark](http://www.w3.org/Consortium/Legal/ipr-notice#W3C_Trademarks) and [document use](http://www.w3.org/Consortium/Legal/copyright-documents) rules apply. Your interactions with this site are in accordance with our [public](/Consortium/Legal/privacy-statement#Public) and [Member](/Consortium/Legal/privacy-statement#Members) privacy statements.