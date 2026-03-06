---
source: Mobile-A11y-TF-Note
path: TouchProposal.html
type: general
---

Mobile Accessibility: How WCAG 2.0 and Other W3C/WAI Guidelines Apply to Mobile
# Mobile Accessibility Proposal

## Note: this is an internal rough proposal to the mobile task force, not for re-use outside of the Mobile TF

Proposed discussion and reorganization of [Mobile Accessibility: How WCAG 2.0 and Other W3C/WAI Guidelines Apply to Mobile](http://www.w3.org/TR/mobile-accessibility-mapping/). The original wording is kept intact wherever possible, with small adjustments for grammar on proposed new Success Criteria. The new SCs are only slightly tweaked and will need more work. The purpose of this is reorganization is to:

1.  Tease out the advice that can be turned into WCAG Guidelines, Success Criteria, and Techniques
2.  Document which advice cannot become Success Criteria or suffient techniques in the current wording 
3. Begin discussion about whether we can adapt this non SC advisory recommendations into Success Criteria format, or leave them as advisory (or best practices), or Sufficient Techniques for an existing Success Criteria. ***We understanding that almost no one follows advisory or best practice advice.*******
4. Recommend moving all prose that is not a Success Criteria, Guideline or Technique to the Understanding Doc for these new Success Criteria, Guidelines, etc.
5. Turn the information into a form digestible as an Normative Extension Spec. for WCAG 2

The two core prerequisites that allow advice to become a Success Criteria for WCAG 2 are:

1. The Success Criteria is testable. That means that it is objectively measurable either by automation or expert opinion where most knowledgeable people in the field could determine from the language of the SC whether a particular piece of content fails or passes the SC.
2. The Success Criteria is applicable in all circumstances. There are no mobile web sites or applications to which it could not apply.

## Summary and conclusions

- The big take away is the introduction of a new Guideline 2.5 under which about 5 new Success Criterion where Touch advice would fall. 
- There are 11 new Success Criteria. (Some could be demoted to techniques)
- There are 17 New Advisory techniques (some may be reworked to SCs, or allocated to sufficient techniques)
- There are 10 new techniques
- Some of the advice in the document is not testable, or does not apply in all circumstances, which turns them into best practices or advisory under current WCAG formulation. 

**Original (published) version:**
: [http://www.w3.org/TR/2015/WD-mobile-accessibility-mapping-20150226/](http://www.w3.org/TR/2015/WD-mobile-accessibility-mapping-20150226/)

**Latest published version:**
: [http://www.w3.org/TR/mobile-accessibility-mapping/](http://www.w3.org/TR/mobile-accessibility-mapping/)

**Latest editor's draft:**
: [http://w3c.github.io/Mobile-A11y-TF-Note/](http://w3c.github.io/Mobile-A11y-TF-Note/)

**Editors:**
: Kim Patch, Redstart Systems
:  Jeanne Spellman, W3C
: Kathy Wahlbin, Interactive Accessibility[](http://www.davidmacd.com/)
## Table of Contents

- [1. Introduction](#introduction)

  - [1.1 WCAG 2.0 and Mobile Content/Applications](#wcag-2.0-and-mobile-content-applications)
  - [1.2 Other W3C-WAI Guidelines Related to Mobile](#other-w3c-wai-guidelines-related-to-mobile)

    - [1.2.1 UAAG 2.0 and Accessible Mobile Browsers](#uaag-2.0-and-accessible-mobile-browsers)
    - [1.2.2 ATAG 2.0 and Accessible Mobile Authoring Tools](#atag-2.0-and-accessible-mobile-authoring-tools)

- [2. Mobile accessibility considerations primarily related to Principle 1: Perceivable](#mobile-accessibility-considerations-primarily-related-to-principle-1-perceivable)

  - [2.1 Small Screen Size](#small-screen-size)
  - [2.2 Zoom/Magnification](#zoom-magnification)
  - [2.3 Contrast](#contrast)

- [3. Mobile accessibility considerations primarily related to Principle 2: Operable](#mobile-accessibility-considerations-primarily-related-to-principle-2-operable)

  - [3.1 Keyboard Control for Touchscreen Devices](#keyboard-control-for-touchscreen-devices)
  - [3.2 Touch Target Size and Spacing](#touch-target-size-and-spacing)
  - [3.3 Touchscreen Gestures](#touchscreen-gestures)
  - [3.4 Device Manipulation Gestures](#device-manipulation-gestures)
  - [3.5 Placing buttons where they are easy to access](#placing-buttons-where-they-are-easy-to-access)

- [4. Mobile accessibility considerations related primarily to Principle 3: Understandable](#mobile-accessibility-considerations-related-primarily-to-principle-3-understandable)

  - [4.1 Changing Screen Orientation (Portrait/Landscape)](#changing-screen-orientation-portrait-landscape)
  - [4.2 Consistent Layout](#consistent-layout)
  - [4.3 Positioning important page elements before the page scroll](#positioning-important-page-elements-before-the-page-scroll)
  - [4.4 Grouping operable elements that perform the same action](#grouping-operable-elements-that-perform-the-same-action)
  - [4.5 Provide clear indication that elements are actionable](#provide-clear-indication-that-elements-are-actionable)
  - [4.6 Provide instructions for custom touchscreen and device manipulation gestures](#provide-instructions-for-custom-touchscreen-and-device-manipulation-gestures)

- [5. Mobile accessibility considerations related primarily to Principle 4: Robust](#mobile-accessibility-considerations-related-primarily-to-principle-4-robust)

  - [5.1 Set the virtual keyboard to the type of data entry required](#set-the-virtual-keyboard-to-the-type-of-data-entry-required)
  - [5.2 Provide easy methods for data entry](#provide-easy-methods-for-data-entry)
  - [5.3 Support the characteristic properties of the platform](#support-the-characteristic-properties-of-the-platform)

- [A. WCAG Techniques that apply to mobile](#wcag-techniques-that-apply-to-mobile)
- [B. UAAG 2.0 Success Criteria that apply to mobile](#uaag-2.0-success-criteria-that-apply-to-mobile)
- [C. Acknowledgments](#acknowledgments)
- [D. References](#references)

  - [D.1 Informative references](#informative-references)

## 1. Introduction
 (David's comment: This prose would move to the Understanding Doc) 

This document provides informative guidance (but does not set requirements) with regard to interpreting and applying Web Content Accessibility Guidelines (WCAG) 2.0 [WCAG20] to web and non-web mobile content and applications. 

While the World Wide Web Consortium (W3C)'s W3C Web Accessibility Initiative (WAI) is primarily concerned with web technologies, it's guidance is also relevant to non-web technologies. The W3C-WAI has published the Note [Guidance on Applying WCAG 2.0 to Non-Web Information and Communications Technologies (WCAG2ICT)](http://www.w3.org/TR/wcag2ict/) to provide authoritative guidance on how to apply WCAG to non-web technologies such as mobile native applications. The current document is a mobile-specific extension of this effort. 

W3C[Mobile Web Initiative](http://www.w3.org/Mobile/) Recommendations and Notes pertaining to mobile technologies also include the [Mobile Web Best Practices](http://www.w3.org/TR/mobile-bp/) and the [Mobile Web Application Best Practices](http://www.w3.org/TR/mwabp/). These offer general guidance to developers on how to create content and applications that work well on mobile devices. The current document is focused on the accessibility of mobile web and applications to people with disabilities and is not intended to supplant any other W3C work. 
### 
WCAG 2.0 and Mobile Content/Applications
 (David's comment: This prose would move to the Understanding Doc) 

*"Mobile"* is a generic term for a broad range of wireless devices and applications that are easy to carry and use in a wide variety of settings, including outdoors. Mobile devices range from small handheld devices (e.g. feature phones, smartphones) to somewhat larger tablet devices. The term also applies to *"wearables"* such as "smart"-glasses, "smart"-watches and fitness bands, and is relevant to other small computing devices such as those embedded into car dashboards, airplane seatbacks, and household appliances. 

While mobile is viewed by some as separate from *"desktop/laptop"*, and thus perhaps requiring new and different accessibility guidance, in reality there is no absolute divide between the categories. For example: 

- many desktop/laptop devices now include touchscreen gesture control, 
- many mobile devices can be connected to an external keyboard and mouse, 
- web pages utilizing responsive design can transition into various screen sizes even on a desktop/laptop, when thenbrowser is zoomed in, and 
- mobile operating systems have been used for laptop devices. 

Furthermore, the vast majority of user interface patterns from desktop/laptop systems (e.g. text, hyperlinks, tables, buttons, pop-up menus, etc.) are equally applicable to mobile. Therefore, it's not surprising that a large number of existing WCAG 2.0 techniques can be applied to mobile content and applications (see Appendix A). Overall, **WCAG 2.0 is highly relevant to both web and non-web mobile content and applications**. 

That said, mobile devices do present a mix of accessibility issues that are different from the typical desktop/laptop. The "Discussion of Mobile-Related Issues" section that follows, explains how these issues can be addressed in the context of WCAG 2.0 as it exists or with additional best practices. All of the advice in this document can be applied to mobile web sites, mobile web applications, and hybrid web-native applications. Most of the advice also applies to native applications (also known as "mobile apps"). 

*Note:* WCAG 2.0 does not provide testable success criteria for some of the mobile-related issues. The work of the Mobile Accessibility Task Force has been to develop techniques and best practices in these areas. When the techniques or best practices don't map to specific WCAG success criteria, they aren't given a sufficient, advisory or failure designation. This doesn't mean that they are optional for creating accessible web content on a mobile platform, but rather that they cannot currently be assigned a designation. The Task Force anticipates that some of these techniques will be included as sufficient or advisory in a potential future iteration of WCAG. 

The current document references existing WCAG 2.0 Techniques that apply to mobile platform (see Appendix A) and provides new best practices, which may in the future become WCAG 2.0 Techniques that directly address emerging mobile accessibility challenges such as small screens, touch and gesture interface, and changing screen orientation. 
### 
Other W3C-WAI Guidelines Related to Mobile
(David's comment: This prose would move to the Understanding Doc) 
#### 
UAAG 2.0 and Accessible Mobile Browsers

The User Agent Accessibility Guidelines (UAAG) 2.0 [[UAAG2](http://www.w3.org/TR/UAAG20/)] is meant for the developers of user agents (e.g. web browsers and media players), whether for desktop/laptop or mobile operating systems. A user agent that follows UAAG 2.0 will improve accessibility through its own user interface, through options it provides for rendering and interacting with ​content, and through its ability to communicate with other technologies, including assistive technologies.

To assist developers of mobile browsers, the [UAAG 2.0 Reference](http://www.w3.org/TR/UAAG20-Reference/) support document contains numerous mobile examples. These examples are also available in a separate list of [mobile-related examples](http://www.w3.org/TR/IMPLEMENTING-UAAG20/mobile), maintained by the [User Agent Accessibility Guidelines Working Group (UAWG)](http://www.w3.org/WAI/UA/). 
#### 
ATAG 2.0 and Accessible Mobile Authoring Tools

The Authoring Tool Accessibility Guidelines (ATAG) 2.0 [[ATAG2](http://www.w3.org/TR/ATAG20/)] provides guidelines for the developers of authoring tools, whether for desktop/laptop or mobile operating systems. An authoring tool that follows ATAG 2.0 will be both more accessible to authors with disabilities (Part A) and designed to enable, support, and promote the production of more accessible web content by all authors (Part B). 

To assist developers of mobile authoring tools, the [Implementing ATAG 2.0](http://www.w3.org/TR/IMPLEMENTING-ATAG20/) support document contains numerous mobile authoring tool examples. 
## Discussion of Mobile-Related Issues

## 1. Mobile accessibility considerations primarily related to Principle 1: Perceivable

### 
1.1 Small Screen Size
(David Comment: Move prose to Understanding Doc). I don't think I agree with this 2nd paragraph. Many WCAG Success Criteria rely on assistive technology to work. i.e., programmatically associated labels don't do anything without assistive technology. I think we can strike this paragraph)***

One of the most common characteristics of mobile devices is the small size of their screens. This limited size places practical constraints on the amount of information that can be effectively perceived by users at any one time, even when high screen resolution might enable large amounts of information to be rendered. The amount of information that can be displayed is even further limited when magnification is used, for example by people with low vision. See [2.2 Zoom/Magnification](http://w3c.github.io/Mobile-A11y-TF-Note/#zoom).

magnification is used by people with low vision. 

Accessibility features geared toward specific populations of people with disabilities fall under the definition of assistive technology adopted by WCAG and thus cannot be relied upon to meet the success criteria. For example, a platform-level zoom feature that magnifies all platform content and has features to specifically support people with low vision is likely considered an assistive technology. 
### Advisory techniques:

Consider mobile when initially designing the layout and relevancy of content.***(Rational for not being a sufficient technique yet: the word "minimizing" is not testable, can we quantify it somehow?)*****Where necessary, adapt the information provided on mobile compared to desktop/laptop versions with a dedicated mobile version or a responsive design 

- a dedicated mobile version contains content tailored for mobile use. For example, the content may contain fewer content modules, fewer images, or focus on important mobile usage scenarios. 
- a responsive design contains content that stays the same, but CSS stylesheets are used to render it differently depending on the viewport width. For example, on narrow screens the navigation menus may be hidden until the user taps a menu button

*** (Rational for not being a sufficient technique yet: the word "necessary" is not testable, can we quantify it somehow?)*****Minimizing the amount of information that is put on each page compared to desktop/laptop versions by providing a dedicated mobile version or a responsive design: *** (Rational for not being a sufficient technique yet: the words "minimizing" and "important" are not testable can we quantify it somehow?)***Providing a reasonable default size for content and touch controls. See [B.2 Touch Target Size and Spacing](http://w3c.github.io/Mobile-A11y-TF-Note/#targetSize) to minimize the need to zoom in and out for users with low vision. *** (Rational for not being a sufficient technique yet: it may not apply in ALL circumstances)*****Adapting the length of link text to the viewport width.  (***Rational for not being a sufficient technique yet: ******Can we provide specific link lengths to specific viewport sizes, probably not?)***Adapting the length of link text to the viewport width.  (***Rational for not being a sufficient technique yet: ******It's not applicable in all instances, is it?)***Positioning form fields below, rather than beside, their labels (in portrait layout) 
### 
1.2 Zoom/Magnification
(David Comment: Move prose to Understanding Doc)

A variety of methods allow users to control content size on mobile devices with small screens. Some of these features are targeted at all users (e.g. browser “pinch zoom” features), while others tend to be made available as "accessibility features" targeted at people with visual or cognitive disabilities.

*Note on reflow*: There are important accessibility differences between zoom/magnification features that horizontally reflow content, especially text, and those that do not. When text content is not reflowed, users must pan back and forth as they read each line.

Zoom/Magnification features include the following: 

- OS-level features 

  -  Set default text size (typically controlled from the display settings) *Note*: System text size is often not supported by mobile browsers. 
  -  Magnify entire screen (typically controlled from the accessibility settings). *Note*: Using this setting requires the user to pan vertically and horizontally. 
  -  Magnifying lens view under user's finger (typically controlled from the accessibility settings) 

- Browser-level features 

  -  Set default text size of text rendered in the browser's viewport
  -  Reader modes that render the main content without certain types of extraneous content and at a user-specified text size 
  -  Magnify browser's viewport (typically "pinch-zoom"). *Note*: Using this setting typically requires the user to pan vertically and horizontally, although some browsers have features that re-flow the content at the new magnification level, overriding author attempts to prevent pinch-zoom). 

The WCAG 2.0 success criterion that is most related to zoom/magnification is **1.4.4 Resize text** (Level AA) 

SC 1.4.4 requires text to be resizable without assistive technology up to 200 percent. To meet this requirement content must not prevent text magnification by the user.
### **New proposed Success Criteria** for zoom under the new 2.5 Touch Guideline
**2.5.5 Pinch Zoom: **Ensure that the browser pinch zoom is not blocked by the page's viewport meta element so that it can be used to zoom the page to 200%. Restrictive values for user-scalable and maximum-scale attributes of this meta element should be avoided. 

*Note:* Relying on full viewport zooming (e.g. not blocking the browser's pinch zoom feature) requires the user to pan horizontally as well as vertically. While this technique meets the success criteria it is less usable than supporting text resizing features that reflow content to the user's chosen viewport size. It is best practice to use techniques that support text resizing without requiring horizontal panning. 
#### Advisory techniques:

Use techniques that support text resizing without requiring horizontal panning. Relying on full viewport zooming (e.g. not blocking the browser's pinch zoom feature) requires the user to pan horizontally as well as vertically.  (***Rational for not being sufficient technique: ***can this be done?)Ensure that the browser pinch zoom is not blocked by the page's viewport meta element so that it can be used to zoom the page to at least 200%. Restrictive values for user-scalable and maximum-scale attributes of this meta element should be avoided. While this technique meets the success criteria it is less usable than supporting text resizing features that reflow content to the user's chosen viewport size.  (***Rational for not being sufficient technique: ***best practice but usually not big enough, redundant with other zooming, extra work) Support for OS text size settings. For web content this will depend on browser support. Provide on-page controls to change the text size. 

Accessibility features geared toward specific populations of people with disabilities fall under the definition of assistive technology adopted by WCAG and thus cannot be relied upon to meet success criterion 1.4.4. For example, an OS-level zoom feature that magnifies all platform content and has features to specifically support people with low vision is likely considered an assistive technology. 
### 
1.3 Contrast
(David Comment: Move prose to Understanding Doc)

Mobile devices are more likely than desktop/laptop devices to be used in varied environments including outdoors, where glare from the sun or other strong lighting sources is more likely. This scenario heightens the importance of use of good contrast for all users and may compound the challenges that users with low vision have accessing content with poor contrast on mobile devices. 

The WCAG 2.0 success criteria related to the issue of contrast are: 

- **1.4.3 Contrast (Minimum)** (Level AA) which requires a contrast of at least 4.5:1 (or 3:1 for large-scale text) and 
- **1.4.6 Contrast (Enhanced)** (Level AAA) which requires a contrast of at least 7:1 (or 4.5:1 for large-scale text). 

SC 1.4.3. allows for different contrast ratios for large text. Allowing different contrast ratios for larger text is useful because larger text with wider character strokes is easier to read at a lower contrast. This allows designers more leeway for contrast of larger text, which is helpful for content such as titles. The ratio of 18-point text or 14-point bold text described in the SC 1.4.3 was judged to be large enough to enable a lower contrast ratio for web pages displayed on a 15-inch monitor at 1024x768 resolution with a 24-inch viewing distance. Mobile device content is viewed on smaller screens and in different conditions so this allowance for lessened contrast on large text must be considered carefully for mobile apps. 

For instance, the default text size for mobile platforms might be larger than the default text size used on non-mobile devices. When determining which contrast ratio to follow, developers should strive to make sure to apply the lessened contrast ratio only when text is roughly equivalent to 1.2 times bold or 1.5 times (120% bold or 150%) that of the default platform size. Note, however, that the use of text that is 1.5 times the default on mobile platforms does not imply that the text will be readable by a person with low vision. People with low vision will likely need and use additional platform level accessibility features and assistive technology such as increased text size and zoom features to access mobile content. 
### Advisory technique, which could perhaps be morphed into a Success Criteria

The default text size for mobile platforms might be larger than the default text size used on non-mobile devices. When determining which contrast ratio to follow, developers should strive to make sure to apply the lessened contrast ratio only when text is roughly equivalent to 1.2 times bold or 1.5 times (120% bold or 150%) that of the default platform size.  (***Rational for not being SC: ***"roughly equivalent" is not testable. Can we settle on something determinable and testable?

*Note*: The use of text that is 1.5 times the default on mobile platforms does not imply that the text will be readable by a person with low vision. People with low vision will likely need and use additional platform level accessibility features and assistive technology such as increased text size and zoom features to access mobile content. 
### 1.4 Non-Linear Screen Layouts

With limited screen “real estate” but a variety of gesture options available, mobile developers have experimented with a variety of screen layouts beyond the conventional web paradigm in which the user begins at the “top” and generally works down. Some mobile layouts start the user somewhere in the “middle” and provide highly dynamic visual experiences in which new content may be pulled in from any direction or the user’s point of regard may shift in various directions as previously off-screen content is brought on-screen.

Such user interfaces can be disorienting when the only indicators of the state of the user interface and what is happening in response to user actions are visual. 

The WCAG 2.0 success criterion related to the issue of non-linear layouts is: 

- **1.3.1 Info and Relationships ** (Level A)
- **1.3.2 Meaningful Sequence** (Level A)

## 2. Mobile accessibility considerations primarily related to Principle 2: Operable

### 
2.1 Keyboard Control for Touchscreen Devices
(David Comment: Move prose to Understanding Doc)

Mobile device design has evolved away from built-in physical keyboards (e.g. fixed, slide-out) towards devices that maximize touchscreen area and display an on-screen keyboard only when the user has selected a user interface control that accepts text input (e.g. a textbox). 

However, keyboard accessibility remains as important as ever and most major mobile operating systems do include keyboard interfaces, allowing mobile devices to be operated by external physical keyboards (e.g. keyboards connected via Bluetooth, USB On-The-Go) or alternative on-screen keyboards (e.g. scanning on-screen keyboards). 

Supporting these keyboard interfaces benefits several groups with disabilities: 

-  People with visual disabilities who can benefit from some characteristics of physical keyboards over touchscreen keyboards (e.g. clearly separated keys, key nibs and more predictable key layouts). 
-  People with dexterity or mobility disabilities, who can benefit from keyboards optimized to minimize inadvertent presses (e.g. differently shaped, spaced and guarded keys) or from specialized input methods that emulate keyboard input. 
-  People who can be confused by the dynamic nature of onscreen keyboards and who can benefit from the consistency of a physical keyboard. 

Several WCAG 2.0 success criteria are relevant to effective keyboard control: 

- **2.1.1 Keyboard** (Level A) 
- **2.1.2 No Keyboard Trap** (Level A) 
- **2.4.3 Focus Order** (Level A) 
- **2.4.7 Focus Visible** (Level AA) 

### 
2.2 Touch Target Size and Spacing
(David Comment: Move prose to Understanding Doc)

The high resolution of mobile devices means that many interactive elements can be shown together on a small screen. But these elements must be big enough and have enough distance from each other so that users can safely target them by touch. 
### New proposed Guideline

**Note:** All proposed new guidelines and Success Criteria are numbered as to where they are proposed in WCAG 2 (that's why their numbers don't have 3.x as per this section)Guideline 2.5 Touch Accessible: Make all functionality available via touch.
### New Proposed **Success Criteria** under this proposed Guideline

**2.5.1 Touch:****All functionality of the content is operable through touch gestures. (Level A)Note: There has been much discussion about whether this can be required. We must address all objections if this is to proceed.**2.5.2 Touch Target Size:****Touch targets are at least 9 mm high by 9 mm wide, independent of the screen size, device or resolution. (Level AA)**2.5.4 Modified Touch:**** When touch input behavior is modified by built-in assistive technology, all functionality of the content is still operable through touch gestures. (Level A)**2.5.5 Touch Target Clearance: **The center of each touch target has a distance of at least 9 mm from the center of any other touch target, except when the user has reduced the default scale of content. (Level AA)***Note****: Isn't this the same as 2.5.2 *above (9 mm distance)** 2.5.6 No Swipe Trap: **When touch input behavior is modified by built-in assistive technology so that touch focus can be moved to a component of the page using swipe gestures, then focus can be moved away from that component using swipe gestures or the user is advised of the method for moving focus away. (Level A)
#### Advisory Technique

 Ensuring that touch targets close to the minimum size are surrounded by a small amount of inactive space. **Rational for not being a Success Criteria: **Cannot measure "Small amount". Can we quantify it? 

*Note:* Screen magnification should not need to be used to obtain this size, because magnifying the screen often introduces the need to pan horizontally as well as vertically, which can decrease usability. 
### 
2.3 Touchscreen Gestures
(David Comment: Move prose to Understanding Doc)

Many mobile devices are designed to be primarily operated via gestures made on a touchscreen. These gestures can be simple, such as a tap with one finger, or very complex, involving multiple fingers, multiple taps and drawn shapes.

Gestures in apps should be as easy as possible to carry out. This is especially important for screen reader interaction modes that replace direct touch manipulation by a two-step process of focusing and activating elements. It is also a challenge for users with motor or dexterity impairments or people who rely on head pointers or a stylus where multi-touch gestures may be difficult or impossible to perform. Often, interface designers have different options for how to implement an action. Widgets requiring complex gestures can be difficult or impossible to use for screen reader users. Usually, design alternatives exist to allow changes to settings via simple tap or swipe gestures. 

- 
 Activating elements via the click event. Using the mouseup or touchend event to trigger actions helps prevent unintentional actions during touch and mouse interaction. Mouse users clicking on actionable elements (links, buttons, submit inputs) should have the opportunity to move the cursor outside the element to prevent the event from being triggered. This allows users to change their minds without being forced to commit to an action. In the same way, elements accessed via touch interaction should generally trigger an event (e.g. navigation, submits) only when the touchend event is fired (i.e. when all of the following are true: the user has lifted the finger off the screen, the last position of the finger is inside the actionable element, and the last position of the finger equals the position at touchstart). [Technique M003 - Activating elements via the click event](http://w3c.github.io/Mobile-A11y-TF-Note/Techniques/M003.html)

#### Advisory Techniques

Gestures in apps should be as easy as possible to carry out. **Rational for not being a Success Criteria: **Cannot measure "easy as possible". Can we do rework it?  Some (but not all) mobile operating systems provide work-around features that let the user simulate complex gestures with simpler ones using an onscreen menu. **Rational for not being a Success Criteria: **Cannot measure this or apply it in all circumstances. Can we do rework it?  Usually, design alternatives exist to allow changes to settings via simple tap or swipe gestures. **Rational for not being a Success Criteria: **Cannot measure this or apply it in all circumstances. Can we do rework it?
### New Proposed Success Criteria

**Note:** The proposed new Success Criteria are numbered as to where they are proposed in WCAG 2 (that's why their numbers don't have 3.x as per this section)**2.5.3 Single Taps and Long Presses Revocable:** Interface elements that require a single tap or a long press as input will only trigger the corresponding event when the finger is lifted inside that element. (Level A)(David Comment: Move prose to Understanding Doc)

Activating elements via the mouseup or touchend event. Using the mouseup or touchend event to trigger actions helps prevent unintentional actions during touch and mouse interaction. Mouse users clicking on actionable elements (links, buttons, submit inputs) should have the opportunity to move the cursor outside the element to prevent the event from being triggered. This allows users to change their minds without being forced to commit to an action. In the same way, elements accessed via touch interaction should generally trigger an event (e.g. navigation, submits) only when the touchend event is fired (i.e. when all of the following are true: the user has lifted the finger off the screen, the last position of the finger is inside the actionable element, and the last position of the finger equals the position at touchstart). 

Another issue with touchscreen gestures is that they might lack onscreen indicators that remind people how and when to use them. For example, a swipe in from the left side of the screen gesture to open a menu is not discoverable without an indicator or advisement of the gesture. See [4.6 Provide instructions for custom touchscreen and device manipulation gestures](http://w3c.github.io/Mobile-A11y-TF-Note/#customTouchscreen).
### 
2.4 Device Manipulation Gestures
(David Comment: Move prose to Understanding Doc)

In addition to touchscreen gestures, many mobile operating systems provide developers with control options that are triggered by physically manipulating the device (e.g. shaking or tilting). While device manipulation gestures can help developers create innovative user interfaces, they can also be a challenge for people who have difficulty holding or are unable to hold a mobile device. 
#### Advisory technique

Some (but not all) mobile operating systems provide work-around features that let the user simulate device shakes, tilts, etc. from an onscreen menu. **Rational for it not being a Success Criteria:** It doesn't apply to all situations. Can we quantify it? 

Therefore, even when device manipulation gestures are provided, developers should still provide touch and keyboard operable alternative control options. See 3.1 Keyboard Control for Touchscreen Devices.
#### New Success Criteria under the new 2.5 touch Success Criteria
**2.5.8 Device manipulation: **When device manipulation gestures are provided, touch and keyboard operable alternative control options are available. 

WCAG 2 Success Criteria which apply:**2.1.1 Keyboard** (Level A) 

Another issue with control via device manipulation gestures is that they might lack onscreen indicators that remind people how and when to use them. See [Touchscreen gesture instructions](http://w3c.github.io/Mobile-A11y-TF-Note/#customTouchscreen). See [4.6 Provide instructions for custom touchscreen and device manipulation gestures](http://w3c.github.io/Mobile-A11y-TF-Note/#customTouchscreen).
### 2.5 Placing buttons where they are easy to access 
(David Comment: Move prose to Understanding Doc)

Mobile sites and applications should position interactive elements where they can be easily reached when the device is held in different positions. 

When designing mobile web content and applications many developers attempt to optimize use with one hand. This can benefit people with disabilities who may only have one hand available
#### Advisory technique

 Developers should also consider that an easy-to-use button placement for some users might cause difficulties for others (e.g. left- vs. right-handed use, assumptions about thumb range of motion). Therefore, flexible use should always be the goal.**Rational for it not being a Success Criteria:** It doesn't apply to all situations. Can we quantify it?

Some (but not all) mobile operating systems provide work-around features that let the user temporarily shift the display downwards or sideways to facilitate one-handed operation.
## 3. Mobile accessibility considerations related primarily to Principle 3: Understandable

### 
3.1 Changing Screen Orientation (Portrait/Landscape)
(David Comment: Move prose to Understanding Doc)

Some mobile applications automatically set the screen to a particular display orientation (landscape or portrait) and expect that users will respond by rotating the mobile device to match. However, some users have their mobile devices mounted in a fixed orientation (e.g. on the arm of a power wheelchair). 

Also, if a screen reader user is unaware that the orientation has changed the user might perform incorrect navigation commands. Therefore, mobile application developers should try to support both orientations. If it is not possible to support both orientations, developers should ensure that it is easy for all users to change the orientation to return to a point at which their device orientation is supported.
#### Proposed new Guideline

**Note:** The proposed new Success Criteria are numbered as to where they are proposed in WCAG 2 (that's why their numbers don't have 4.x as per this section)**3.4 Flexible Orientation:**** Ensure users can use the content in the orientation that suits their circumstances
#### New Success Criteria 

**3.4.1 Expose Orientation: **Changes in orientation are programmatically exposed to ensure detection by assistive technology such as screen readers. 
### 
3.2 Consistent Layout
(David Comment: Move prose to Understanding Doc)

Components that are repeated across multiple pages should be presented in a consistent layout. In responsive web design, where components are arranged based on device size and screen orientation, web pages within a particular view (set size and orientation) should be consistent in placement of repeated components and navigational components. Consistency between the different screen sizes and screen orientations is not a requirement under WCAG 2.0. 

For example: 

-  A Web site has a logo, a title, a search form and a navigation bar at the top of each page; these appear in the same relative order on each page where they are repeated. On one page the search form is missing but the other items are still in the same order. When the Web site is viewed on a small screen in portrait mode,

#### Possible technique for Success Criteria 3.2.3
 If the navigation bar is collapsed into a single icon, the entries in the drop-down list that appear when activating the icon are still in the same relative order as the full navigation menu.  A Web site, when viewed on the different screen sizes and in different orientations, has some components that are hidden or appear in a different order. The components that show, however, remain consistent for any screen size and orientation. 

The WCAG 2.0 success criteria that are most related to the issue of consistency are: 

- **3.2.3 Consistent Navigation** (Level AA) 
- **3.2.4 Consistent Identification** (Level AA) 

### 3.3 Positioning important page elements before the page scroll

The small screen size on many mobile devices limits the amount of content that can be displayed without scrolling. 
#### Advisory technique

Positioning important page information so it is visible without requiring scrolling can assist users with low vision and users with cognitive impairments. **Rational for it not being a Success Criteria:** It doesn't apply to all situations. Can we quantify it? 
#### Understanding the technique

If a user with low vision has the screen magnified only a small portion of the page might be viewable at a given time. Placing important elements before the page scroll allows those who use screen magnifiers to locate important information without having to scroll the view to move the magnified area. Placing important elements before the page scroll also makes it possible to locate content without performing an interaction. This assists users that have cognitive impairments such as short-term memory disabilities. Placing important elements before the page scroll also helps ensure that elements are placed in a consistent location. Consistent and predictable location of elements assists people with cognitive impairments and low vision. 
### 3.4 Grouping operable elements that perform the same action

#### Sufficient technique for 2.4.4 link destination. It could be included in [H2](http://www.w3.org/TR/WCAG20-TECHS/H2.html).

For more information on grouping operable elements, see [H2: Combining adjacent image and text links for the same resource](http://www.w3.org/WAI/GL/WCAG20-TECHS/H2.html) technique. When multiple elements perform the same action or go to the same destination (e.g. link icon with link text), these should be contained within the same actionable element. This increases the touch target size for all users and benefits people with dexterity impairments. It also reduces the number of redundant focus targets, which benefits people using screen readers and keyboard/switch control. 

The WCAG 2.0 success criterion that is most related to grouping of actionable elements is: 

- **2.4.4 Link Purpose (In Context) **(Level A) 
- **2.4.9 Link Purpose (Link Only)** (Level AA) 

### 3.5 Provide clear indication that elements are actionable
(David comments: we may want to coordinate with low vision and cognitive group on this)
#### New Guideline
1.6 Make interactive elements distinguishable
#### New Success Criteria
**1.6.1 Triggers Distinguishable:** Elements that trigger changes should be sufficiently distinct to be clearly distinguishable from non-actionable elements (content, status information, etc). David Comments: Move prose to Understanding Doc

Providing a clear indication that elements are actionable is relevant for web and native mobile applications that have actionable elements like buttons or links, especially in interaction modes where actionable elements are commonly detected visually (touch and mouse use). Interactive elements must also be detectable by users who rely on a programmatically determined accessible name (e.g. screen reader users). 

Visual users who interact with content using touch or visual cursors (e.g. mice, touchpads, joysticks) should be able to clearly distinguish actionable elements such as links or buttons. Existing interface design conventions are aimed at indicating that these visual elements are actionable. The principle of redundant coding ensures that elements are indicated as actionable by more than one distinguishing visual feature. Following these conventions benefits all users, but especially users with vision impairments. 

Visual features that can set an actionable element apart include shape, color, style, positioning, text label for an action, and conventional iconography. 
#### New Sufficient Techniques for 1.6.1 
**Conventional shape:** Button shape (rounded corners, drop shadows), checkbox, select rectangle with arrow pointing downwards **Iconography:** conventional visual icons (question mark, home icon, burger icon for menu, floppy disk for save, back arrow, etc) **Color offset:** shape with different background color to distinguish the element from the page background, different text color **Conventional style: **Underlined text for links, color for links **Conventional positioning:** Commonly used position such as a top left position for back button (iOS), position of menu items within left-aligned lists in drop-down menus for navigation 

The WCAG 2.0 success criteria do not directly address issue of clear visual indication that elements are actionable but are related to the following success criteria: 

- **3.2.3 Consistent Navigation** (Level AA) 
- **3.2.4 Consistent Identification** (Level AA) 

### 3.6 Provide instructions for custom touchscreen and device manipulation gestures

#### New Techniques for 3.3.2 Labels or Instructions
Therefore, instructions (e.g. overlays, tooltips, tutorials, etc.) should be provided to explain what gestures can be used to control a given interface and whether there are alternatives. David Comments: Move prose to Understanding Doc

The ability to provide control via custom touchscreen and device manipulation gestures can help developers create efficient new interfaces. However, for many people, custom gestures can be a challenge to discover, perform and remember.

 To be effective, the instructions should, themselves, be easily discoverable and accessible. The instructions should also be available anytime the user needs them, not just on first use, though on first use they may be made more apparent through highlighting or some other mechanism. 

These WCAG 2.0 success criteria are relevant to providing instructions for gestures: 

- **3.3.2 Labels or Instructions** (Level A) 
- **3.3.5 Help** (Level AAA) 

## 4. Mobile accessibility considerations related primarily to Principle 4: Robust

### 4.1 Set the virtual keyboard to the type of data entry required

#### New technique under 1.3.1 Info and Relationships
Set the virtual keyboard to the type of data entry requiredDavid Comment: Move prose to Understanding doc

On some mobile devices, the standard keyboard can be customized in the device settings and additional custom keyboards can be installed. Some mobile devices also provide different virtual keyboards depending on the type of data entry. This can be set by the user or can be set to a specific keyboard. For example, using the different HTML5 form field controls (see [Method Editor API](http://www.w3.org/TR/ime-api/)) on a website will show different keyboards automatically when users are entering in information into that field. Setting the type of keyboard helps prevent errors and ensures formats are correct but can be confusing for people who are using a screen reader when there are subtle changes in the keyboard. 
### 4.2 Provide easy methods for data entry

#### Advisory technique
David comment: Move prose to understanding

Users can enter information on mobile devices in multiple ways such as on-screen keyboard, Bluetooth keyboard, touch, and speech. Text entry can be time-consuming and difficult in certain circumstances. Reduce the amount of text entry needed by providing select menus, radio buttons, check boxes or by automatically entering known information (e.g. date, time, location). **Rational for it not being a Success Criteria:** It doesn't apply to all situations. Can we quantify it?
### 4.3 Support the characteristic properties of the platform

Mobile devices provide many features to help users with disabilities interact with content. These include platform characteristics such as zoom, larger fonts, and captions. The features and functions available differ depending on the device and operating system version. For example, most platforms have the ability to set large fonts, but not all applications honor it for all text. Also, some applications might increase font size but not wrap text, causing horizontal scrolling. 
#### New Success Criteria under 4.1
**4.1.4 Non-interference of AT: **Content does not interfere with default functionality of platform level assistive technology
## A. WCAG Techniques that apply to mobile

[WCAG 2.0 Techniques that Apply to Mobile](http://www.w3.org/WAI/GL/mobile-a11y-tf/MobileTechniques/)
## B. UAAG 2.0 Success Criteria that apply to mobile

[UAAG Mobile Accessibility Examples](http://www.w3.org/TR/IMPLEMENTING-UAAG20/mobile.html)
## C. Acknowledgments

**Participants in the Mobile Accessibility Task Force: **
: Kathleen Anderson
: Jonathan Avila
: Tom Babinszki
: Matthew Brough
: Michael Cooper (WCAG WG Staff Contact)
: Gavin Evans
: Detlev Fischer
: Alistair Garrison
: Marc Johlic
: David MacDonald
: Kim Patch (TF Facilitator - UAAG WG)
: Jan Richards
: Mike Shebanek
: Brent Shiver
: Alan Smith
: Jeanne Spellman (UAAG WG Staff Contact)
: Henny Swan
: Peter Thiessen
 : : Kathleen Wahlbin (TF Facilitator - WCAG WG)

**Chairs of the WCAG WG and the UAAG WG: **
: Jim Allan (UAAG WG), Texas School for the Blind and Visually Impaired
: Andrew Kirkpatrick (WCAG WG), Adobe Systems
: Joshue O Connor (WCAG WG), NCBI Centre of Inclusive Technology

## D. References

### D.1 Informative references

**[UAAG20]**
: James Allan; Kelly Ford; Kimberly Patch; Jeanne F Spellman. [User Agent Accessibility Guidelines (UAAG) 2.0](http://www.w3.org/TR/UAAG20/). 25 September 2014. W3C Working Draft. URL: [http://www.w3.org/TR/UAAG20/](http://www.w3.org/TR/UAAG20/)

**[WCAG20]**
: Ben Caldwell; Michael Cooper; Loretta Guarino Reid; Gregg Vanderheiden et al. [Web Content Accessibility Guidelines (WCAG) 2.0](http://www.w3.org/TR/WCAG20/). 11 December 2008. W3C Recommendation. URL: [http://www.w3.org/TR/WCAG20/](http://www.w3.org/TR/WCAG20/)