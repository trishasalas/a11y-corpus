---
source: wcag-eo
path: wcag20/Techniques/ua-notes/flash.html
type: general
---

User Agent Support Notes for for Flash Techniques
# User Agent Support Notes for Flash Techniques

This page documents user agent support notes for [Flash Techniques](/TR/WCAG20-TECHS/flash).

- [Setting the name property for a non-text object](#FLASH1)
- [Setting the description property for a non-text object in Flash](#FLASH2)
- [Marking objects in Flash so that they can be ignored by AT](#FLASH3)
- [Providing submit buttons in Flash](#FLASH4)
- [Combining adjacent image and text buttons for the same resource](#FLASH5)
- [Creating accessible hotspots using invisible buttons](#FLASH6)
- [Using scripting to change control labels](#FLASH7)
- [Adding a group name to the accessible name of a form control](#FLASH8)
- [Applying captions to prerecorded synchronized media](#FLASH9)
- [Indicating required form controls in Flash](#FLASH10)
- [Providing a longer text description of an object](#FLASH11)
- [Providing client-side validation and adding error text via the accessible description](#FLASH12)
- [Using HTML language attributes to specify language in Flash content](#FLASH13)
- [Using redundant keyboard and mouse event handlers in Flash](#FLASH14)
- [Using the tabIndex property to specify a logical reading order and a logical tab order in Flash](#FLASH15)
- [Making actions keyboard accessible by using the click event on standard components](#FLASH16)
- [Providing keyboard access to a Flash object and avoiding a keyboard trap](#FLASH17)
- [Providing a control to turn off sounds that play automatically in Flash](#FLASH18)
- [Providing a script that warns the user a time limit is about to expire and provides a way to extend it](#FLASH19)
- [Reskinning Flash components to provide highly visible focus indication](#FLASH20)
- [Using the DataGrid component to associate column headers with cells](#FLASH21)
- [Adding keyboard-accessible actions to static elements](#FLASH22)
- [Adding summary information to a DataGrid](#FLASH23)
- [Allowing the user to extend the default time limit](#FLASH24)
- [Labeling a form control by setting its accessible name](#FLASH25)
- [Applying audio descriptions to Flash video](#FLASH26)
- [Providing button labels that describe the purpose of a button](#FLASH27)
- [Providing text alternatives for ASCII art, emoticons, and leetspeak in Flash](#FLASH28)
- [Setting the label property for form components](#FLASH29)
- [Specifying accessible names for image buttons](#FLASH30)
- [Specifying caption text for a DataGrid](#FLASH31)
- [Using auto labeling to associate text labels with form controls](#FLASH32)
- [Using relative values for Flash object dimensions](#FLASH33)
- [Turning off sounds that play automatically when an assistive technology is detected](#FLASH34)
- [Using script to scroll Flash content, and providing a mechanism to pause it](#FLASH35)
- [Using scripts to control blinking and stop it in five seconds or less](#FLASH36)
[-]()
### []()Flash Technology Notes

Adobe Flash Player is a cross-platform browser plug-in. Authors creating content for display by the Flash Player may choose to do so for a variety of factors, including video support, authoring preference, vector-based graphics capabilities, or to take advantage of available components. The motivation of the author notwithstanding, it is equally important to ensure that content playing in the Flash Player meets the accessibility criteria in WCAG 2.0 as it is for other web content. 
### []()User Agent Support for Flash

The Flash Player provides a combination of built-in support for accessibility and capabilities that authors and authoring tools can take advantage of in order to enable support for accessible content. Flash authors may use any of a few tools for authoring accessible Flash content, including but not limited to: 

- 

 Flash MX, MX2004, 8, CS3, CS4, CS5 
- 

 Flex 1.5 and newer 
- 

 Flex Builder 2, Flex Builder 3, Flash Builder 4 
- 

 Flash Catalyst 4 
- 

 Other tools, including Adobe Presenter and Adobe Captivate 

For blind, low-vision, and other assistive technology users the Flash Player introduced support for an accessibility API in 2001 with Flash Player 6. Flash accessibility support for assistive technology relies on the Microsoft Active Accessibility (MSAA) interface and a Flash Player-specific interface to properly convey information about Flash content for assistive technologies. Support for assistive technologies is provided for users viewing content using combinations of: 

- 

 Microsoft Internet Explorer 6 or later, in combination with Flash Player 6 or newer on Windows. 
- 

 Mozilla Firefox 3 or later, in combination with Flash Player 9 or later on Windows. 

Assistive technology support for MSAA is provided in several assistive technologies, including but not limited to: 

- 

 JAWS (4.5 and newer) 
- 

 Window-Eyes (4.2 and newer) 
- 

 NVDA 
- 

 ZoomText (8 and newer) 

### []()Flash Accessibility Support

Flash Player also supports keyboard access for users who are unable to use a mouse. Keyboard support is best within the ActiveX version of the player used in Internet Explorer, but techniques to provide support within Mozilla Firefox are also available. Flash authors can control the tab order of content within published Flash content, as is demonstrated in the WCAG 2.0 techniques for Flash. 

Flash Player is often used to display video, and it provides support for text tracks which can be used to provide closed captions or subtitles in any language, and it also supports multiple tracks of audio, thereby enabling support for video description, and it supports multiple video tracks, enabling the delivery of sign language interpretation for audio-visual content. 

The Flash Player does not currently support high-contrast mode or text resizing via the Windows operating system. However, Flash authors may take advantage of Flash's support for Cascading Stylesheets (CSS), other built-in style support, or Flash's display filter features to offer alternative views of a Flash-based interface with larger text, alternative fonts, or alternative or high-contrast color schemes. 

Flash accessibility support for assistive technology relies on use in Windows operating systems, using Internet Explorer 6 or later (with Flash Player 6 or later) or Mozilla Firefox 3 or later (with Flash Player 9 or later).

For additional general information about the Flash Player, visit the [Flash Player FAQ](http://www.adobe.com/products/flashplayer/faq.html). 
### []() Special Considerations for WCAG 2.0 Compliance 

- 

[2.4.2 Page Titled](http://www.w3.org/WAI/GL/2010/WD-WCAG20-20100617/#navigation-mechanisms-title) - In order to meet 2.4.2, Flash content must be embedded within an HTML page that has a page title in the HTML title element. See [H25: Providing a title using the title element](http://www.w3.org/TR/2014/NOTE-WCAG20-TECHS-20140311/H25) (HTML) .
- 

[3.1.1 Language of Page](http://www.w3.org/WAI/GL/2010/WD-WCAG20-20100617/#meaning-doc-lang-id) - The language of Flash content is established by the lang attribute of the containing object element in HTML, not within the Flash SWF file itself. Authors may include more than one Flash SWF in a single web page, each with a different language indicated in the object element's lang attribute. See [*FLASH13: Using HTML language attributes to specify language in Flash content*](http://www.w3.org/TR/WCAG20-TECHS/FLASH13.html).
- 

[3.1.2 Language of Parts](http://www.w3.org/WAI/GL/2010/WD-WCAG20-20100617/#meaning-other-lang-id) - Since the language of Flash content is not established within the Flash SWF file, it is not currently possible to indicate changes of language within a single SWF file. 

## [FLASH1](http://www.w3.org/TR/WCAG20-TECHS/FLASH1.html): Setting the name property for a non-text object

See [User Agent Support for Flash](http://www.w3.org/TR/WCAG20-TECHS/flash_notes.html#flash_ua_support) for general information on user agent support.
## [FLASH2](http://www.w3.org/TR/WCAG20-TECHS/FLASH2.html): Setting the description property for a non-text object in Flash

## [FLASH3](http://www.w3.org/TR/WCAG20-TECHS/FLASH3.html): Marking objects in Flash so that they can be ignored by AT

## [FLASH4](http://www.w3.org/TR/WCAG20-TECHS/FLASH4.html): Providing submit buttons in Flash

## [FLASH5](http://www.w3.org/TR/WCAG20-TECHS/FLASH5.html): Combining adjacent image and text buttons for the same resource

## [FLASH6](http://www.w3.org/TR/WCAG20-TECHS/FLASH6.html): Creating accessible hotspots using invisible buttons

## [FLASH7](http://www.w3.org/TR/WCAG20-TECHS/FLASH7.html): Using scripting to change control labels

## [FLASH8](http://www.w3.org/TR/WCAG20-TECHS/FLASH8.html): Adding a group name to the accessible name of a form control

## [FLASH9](http://www.w3.org/TR/WCAG20-TECHS/FLASH9.html): Applying captions to prerecorded synchronized media

## [FLASH10](http://www.w3.org/TR/WCAG20-TECHS/FLASH10.html): Indicating required form controls in Flash

## [FLASH11](http://www.w3.org/TR/WCAG20-TECHS/FLASH11.html): Providing a longer text description of an object

## [FLASH12](http://www.w3.org/TR/WCAG20-TECHS/FLASH12.html): Providing client-side validation and adding error text via the accessible description

## [FLASH13](http://www.w3.org/TR/WCAG20-TECHS/FLASH13.html): Using HTML language attributes to specify language in Flash content

JAWS 8.0 or later can be configured to change language automatically on the basis of the lang attribute. However, it only switches amongst major languages as indicated by the primary code. If a regional language variant is indicated with a language subcode, JAWS will use the default variant for which it is configured. 
## [FLASH14](http://www.w3.org/TR/WCAG20-TECHS/FLASH14.html): Using redundant keyboard and mouse event handlers in Flash

## [FLASH15](http://www.w3.org/TR/WCAG20-TECHS/FLASH15.html): Using the tabIndex property to specify a logical reading order and a logical tab order in Flash

## [FLASH16](http://www.w3.org/TR/WCAG20-TECHS/FLASH16.html): Making actions keyboard accessible by using the click event on standard components

## [FLASH17](http://www.w3.org/TR/WCAG20-TECHS/FLASH17.html): Providing keyboard access to a Flash object and avoiding a keyboard trap

The problem targeted by this technique only occurs in browsers other than Internet Explorer. Currently however, this technique works in Firefox on Windows and OSX, and for Google Chrome and Safari 5 on OSX. The Windows versions of Chrome and Safari do not currently shift focus to and from plug-ins correctly. Additionally, JavaScript needs to be enabled for this technique to work. 
## [FLASH18](http://www.w3.org/TR/WCAG20-TECHS/FLASH18.html): Providing a control to turn off sounds that play automatically in Flash

## [FLASH19](http://www.w3.org/TR/WCAG20-TECHS/FLASH19.html): Providing a script that warns the user a time limit is about to expire and provides a way to extend it

## [FLASH20](http://www.w3.org/TR/WCAG20-TECHS/FLASH20.html): Reskinning Flash components to provide highly visible focus indication

## [FLASH21](http://www.w3.org/TR/WCAG20-TECHS/FLASH21.html): Using the DataGrid component to associate column headers with cells

## [FLASH22](http://www.w3.org/TR/WCAG20-TECHS/FLASH22.html): Adding keyboard-accessible actions to static elements

## [FLASH23](http://www.w3.org/TR/WCAG20-TECHS/FLASH23.html): Adding summary information to a DataGrid

## [FLASH24](http://www.w3.org/TR/WCAG20-TECHS/FLASH24.html): Allowing the user to extend the default time limit

## [FLASH25](http://www.w3.org/TR/WCAG20-TECHS/FLASH25.html): Labeling a form control by setting its accessible name

## [FLASH26](http://www.w3.org/TR/WCAG20-TECHS/FLASH26.html): Applying audio descriptions to Flash video

## [FLASH27](http://www.w3.org/TR/WCAG20-TECHS/FLASH27.html): Providing button labels that describe the purpose of a button

## [FLASH28](http://www.w3.org/TR/WCAG20-TECHS/FLASH28.html): Providing text alternatives for ASCII art, emoticons, and leetspeak in Flash

## [FLASH29](http://www.w3.org/TR/WCAG20-TECHS/FLASH29.html): Setting the label property for form components

## [FLASH30](http://www.w3.org/TR/WCAG20-TECHS/FLASH30.html): Specifying accessible names for image buttons

## [FLASH31](http://www.w3.org/TR/WCAG20-TECHS/FLASH31.html): Specifying caption text for a DataGrid

## [FLASH32](http://www.w3.org/TR/WCAG20-TECHS/FLASH32.html): Using auto labeling to associate text labels with form controls

## [FLASH33](http://www.w3.org/TR/WCAG20-TECHS/FLASH33.html): Using relative values for Flash object dimensions

## [FLASH34](http://www.w3.org/TR/WCAG20-TECHS/FLASH34.html): Turning off sounds that play automatically when an assistive technology is detected

## [FLASH35](http://www.w3.org/TR/WCAG20-TECHS/FLASH35.html): Using script to scroll Flash content, and providing a mechanism to pause it

## [FLASH36](http://www.w3.org/TR/WCAG20-TECHS/FLASH36.html): Using scripts to control blinking and stop it in five seconds or less