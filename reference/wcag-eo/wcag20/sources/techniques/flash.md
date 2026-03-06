---
source: wcag-eo
path: wcag20/sources/techniques/flash.xml
type: general
---

Flash TechniquesFlash Technology Notes

Adobe Flash Player is a cross-platform browser plug-in. Authors creating content for display by the Flash Player may choose to do so for a variety of factors, including video support, authoring preference, vector-based graphics capabilities, or to take advantage of available components. The motivation of the author notwithstanding, it is equally important to ensure that content playing in the Flash Player meets the accessibility criteria in WCAG 2.0 as it is for other web content. User Agent Support for Flash

The Flash Player provides a combination of built-in support for accessibility and capabilities that authors and authoring tools can take advantage of in order to enable support for accessible content. Flash authors may use any of a few tools for authoring accessible Flash content, including but not limited to: 

 Flash MX, MX2004, 8, CS3, CS4, CS5 

 Flex 1.5 and newer 

 Flex Builder 2, Flex Builder 3, Flash Builder 4 

 Flash Catalyst 4 

 Other tools, including Adobe Presenter and Adobe Captivate 

For blind, low-vision, and other assistive technology users the Flash Player introduced support for an accessibility API in 2001 with Flash Player 6. Flash accessibility support for assistive technology relies on the Microsoft Active Accessibility (MSAA) interface and a Flash Player-specific interface to properly convey information about Flash content for assistive technologies. Support for assistive technologies is provided for users viewing content using combinations of: 

 Microsoft Internet Explorer 6 or later, in combination with Flash Player 6 or newer on Windows. 

 Mozilla Firefox 3 or later, in combination with Flash Player 9 or later on Windows. 

Assistive technology support for MSAA is provided in several assistive technologies, including but not limited to: 

 JAWS (4.5 and newer) 

 Window-Eyes (4.2 and newer) 

 NVDA 

 ZoomText (8 and newer) Flash Accessibility Support

Flash Player also supports keyboard access for users who are unable to use a mouse. Keyboard support is best within the ActiveX version of the player used in Internet Explorer, but techniques to provide support within Mozilla Firefox are also available. Flash authors can control the tab order of content within published Flash content, as is demonstrated in the WCAG 2.0 techniques for Flash. 

Flash Player is often used to display video, and it provides support for text tracks which can be used to provide closed captions or subtitles in any language, and it also supports multiple tracks of audio, thereby enabling support for video description, and it supports multiple video tracks, enabling the delivery of sign language interpretation for audio-visual content. 

The Flash Player does not currently support high-contrast mode or text resizing via the Windows operating system. However, Flash authors may take advantage of Flash's support for Cascading Stylesheets (CSS), other built-in style support, or Flash's display filter features to offer alternative views of a Flash-based interface with larger text, alternative fonts, or alternative or high-contrast color schemes. 

Flash accessibility support for assistive technology relies on use in Windows operating systems, using Internet Explorer 6 or later (with Flash Player 6 or later) or Mozilla Firefox 3 or later (with Flash Player 9 or later).

For additional general information about the Flash Player, visit the Flash Player FAQ.  Special Considerations for WCAG 2.0 Compliance 

2.4.2 Page Titled - In order to meet 2.4.2, Flash content must be embedded within an HTML page that has a page title in the HTML title element. See H25.

3.1.1 Language of Page - The language of Flash content is established by the lang attribute of the containing object element in HTML, not within the Flash SWF file itself. Authors may include more than one Flash SWF in a single web page, each with a different language indicated in the object element's lang attribute. See .

3.1.2 Language of Parts - Since the language of Flash content is not established within the Flash SWF file, it is not currently possible to indicate changes of language within a single SWF file. 

place holder for idref

placeholder for cc1

placeholder for cc2

placeholder for cc3

placeholder for cc4

placeholder for cc5

placeholder for text-equiv

placeholder for text-equiv-all

placeholder for media-equiv

placeholder for media-equiv-av-only-alt

placeholder for media-equiv-captions

placeholder for media-equiv-audio-desc

placeholder for media-equiv-real-time-captions

placeholder for media-equiv-audio-desc-only

placeholder for media-equiv-sign

placeholder for media-equiv-extended-ad

placeholder for media-equiv-text-doc

placeholder for media-equiv-live-audio-only

placeholder for content-structure-separation

placeholder for content-structure-separation-programmatic

placeholder for content-structure-separation-sequence

placeholder for content-structure-separation-understanding

placeholder for visual-audio-contrast

placeholder for visual-audio-contrast-without-color

placeholder for visual-audio-contrast-dis-audio

placeholder for visual-audio-contrast-contrast

placeholder for visual-audio-contrast-scale

placeholder for visual-audio-contrast-text-presentation

placeholder for visual-audio-contrast7

placeholder for visual-audio-contrast-noaudio

placeholder for visual-audio-contrast-visual-presentation

placeholder for visual-audio-contrast-text-images

placeholder for keyboard-operation

placeholder for keyboard-operation-keyboard-operable

placeholder for keyboard-operation-trapping

placeholder for keyboard-operation-all-funcs

placeholder for time-limits

placeholder for time-limits-required-behaviors

placeholder for time-limits-pause

placeholder for time-limits-no-exceptions

placeholder for time-limits-postponed

placeholder for time-limits-server-timeout

placeholder for seizure

placeholder for seizure-does-not-violate

placeholder for seizure-three-times

placeholder for navigation-mechanisms

placeholder for navigation-mechanisms-skip

placeholder for navigation-mechanisms-title

placeholder for navigation-mechanisms-focus-order

placeholder for navigation-mechanisms-refs

placeholder for navigation-mechanisms-mult-loc

placeholder for navigation-mechanisms-descriptive

placeholder for navigation-mechanisms-focus-visible

placeholder for navigation-mechanisms-location

placeholder for navigation-mechanisms-link

placeholder for navigation-mechanisms-headings

placeholder for meaning

placeholder for meaning-doc-lang-id

placeholder for meaning-other-lang-id

placeholder for meaning-idioms

placeholder for meaning-located

placeholder for meaning-supplements

placeholder for meaning-pronunciation

placeholder for consistent-behavior

placeholder for consistent-behavior-receive-focus

placeholder for consistent-behavior-unpredictable-change

placeholder for consistent-behavior-consistent-locations

placeholder for consistent-behavior-consistent-functionality

placeholder for consistent-behavior-no-extreme-changes-context

placeholder for minimize-error

placeholder for minimize-error-identified

placeholder for minimize-error-cues

placeholder for minimize-error-suggestions

placeholder for minimize-error-reversible

placeholder for minimize-error-context-help

placeholder for minimize-error-reversible-all

placeholder for ensure-compat

placeholder for ensure-compat-parses

placeholder for ensure-compat-rsv

placeholder for G1

placeholder for G4

placeholder for G5

placeholder for G8

placeholder for G9

placeholder for G10

placeholder for G11

placeholder for G13

placeholder for G14

placeholder for G15

placeholder for G17

placeholder for G18

placeholder for G19

placeholder for G21

placeholder for G53

placeholder for G54

placeholder for G55

placeholder for G56

placeholder for G57

placeholder for G58

placeholder for G59

placeholder for G60

placeholder for G61

placeholder for G62

placeholder for G63

placeholder for G64

placeholder for G65

placeholder for G68

placeholder for G69

placeholder for G70

placeholder for G71

placeholder for G73

placeholder for G74

placeholder for G75

placeholder for G76

placeholder for G78

placeholder for G79

placeholder for G80

placeholder for G81

placeholder for G82

placeholder for G83

placeholder for G84

placeholder for G85

placeholder for G86

placeholder for G87

placeholder for G88

placeholder for G89

placeholder for G90

placeholder for G91

placeholder for G92

placeholder for G93

placeholder for G94

placeholder for G95

placeholder for G96

placeholder for G97

placeholder for G98

placeholder for G99

placeholder for G100

placeholder for G101

placeholder for G102

placeholder for G103

placeholder for G105

placeholder for G107

placeholder for G108

placeholder for G110

placeholder for G111

placeholder for G112

placeholder for G115

placeholder for G117

placeholder for G120

placeholder for G121

placeholder for G122

placeholder for G123

placeholder for G124

placeholder for G125

placeholder for G126

placeholder for G127

placeholder for G128

placeholder for G130

placeholder for G131

placeholder for G133

placeholder for G134

placeholder for G135

placeholder for G136

placeholder for G138

placeholder for G139

placeholder for G140

placeholder for G141

placeholder for G142

placeholder for G143

placeholder for G144

placeholder for G145

placeholder for G146

placeholder for G147

placeholder for G148

placeholder for G149

placeholder for G150

placeholder for G151

placeholder for G152

placeholder for G153

placeholder for G155

placeholder for G156

placeholder for G157

placeholder for G158

placeholder for G159

placeholder for G160

placeholder for G161

placeholder for G162

placeholder for G163

placeholder for G164

placeholder for G165

placeholder for G166

placeholder for G167

placeholder for G168

placeholder for G169

placeholder for G170

placeholder for G171

placeholder for G172

placeholder for G173

placeholder for G174

placeholder for G175

placeholder for G176

placeholder for G177

placeholder for G178

placeholder for G179

placeholder for G180

placeholder for G181

placeholder for G182

placeholder for G183

placeholder for G184

placeholder for G185

placeholder for G186

placeholder for G187

placeholder for G188

placeholder for G189

placeholder for G190

placeholder for G191

placeholder for G192

placeholder for G193

placeholder for G194

placeholder for G195

placeholder for G196

placeholder for G197

placeholder for G198

placeholder for G204

placeholder for G206

placeholder for H2

placeholder for H4

placeholder for H24

placeholder for H25

placeholder for H28

placeholder for H30

placeholder for H32

placeholder for H33

placeholder for H34

placeholder for H35

placeholder for H36

placeholder for H37

placeholder for H39

placeholder for H40

placeholder for H42

placeholder for H43

placeholder for H44

placeholder for H45

placeholder for H46

placeholder for H48

placeholder for H49

placeholder for H50

placeholder for H51

placeholder for H53

placeholder for H54

placeholder for H56

placeholder for H57

placeholder for H58

placeholder for H59

placeholder for H60

placeholder for H62

placeholder for H63

placeholder for H64

placeholder for H65

placeholder for H67

placeholder for H69

placeholder for H70

placeholder for H71

placeholder for H73

placeholder for H74

placeholder for H75

placeholder for H76

placeholder for H77

placeholder for H78

placeholder for H79

placeholder for H80

placeholder for H81

placeholder for H82

placeholder for H83

placeholder for H84

placeholder for H85

placeholder for H86

placeholder for H88

placeholder for H89

placeholder for H90

placeholder for H91

placeholder for C6

placeholder for C7

placeholder for C8

placeholder for C9

placeholder for C12

placeholder for C13

placeholder for C14

placeholder for C15

placeholder for C16

placeholder for C17

placeholder for C18

placeholder for C19

placeholder for C20

placeholder for C21

placeholder for C22

placeholder for C23

placeholder for C24

placeholder for C25

placeholder for C27

placeholder for C28

placeholder for C29

placeholder for C30

placeholder for SCR1

placeholder for SCR2

placeholder for SCR14

placeholder for SCR16

placeholder for SCR18

placeholder for SCR19

placeholder for SCR20

placeholder for SCR21

placeholder for SCR22

placeholder for SCR24

placeholder for SCR26

placeholder for SCR27

placeholder for SCR28

placeholder for SCR29

placeholder for SCR30

placeholder for SCR31

placeholder for SCR32

placeholder for SCR33

placeholder for SCR34

placeholder for SCR35

placeholder for SCR36

placeholder for SCR37

placeholder for SCR38

placeholder for SVR1

placeholder for SVR2

placeholder for SVR3

placeholder for SVR4

placeholder for SM1

placeholder for SM2

placeholder for SM6

placeholder for SM7

placeholder for SM11

placeholder for SM12

placeholder for SM13

placeholder for SM14

placeholder for T1

placeholder for T2

placeholder for T3

placeholder for ARIA1

placeholder for ARIA2

placeholder for ARIA3

placeholder for ARIA4

placeholder for F1

placeholder for F2

placeholder for F3

placeholder for F4

placeholder for F7

placeholder for F8

placeholder for F9

placeholder for F10

placeholder for F12

placeholder for F13

placeholder for F14

placeholder for F15

placeholder for F16

placeholder for F19

placeholder for F20

placeholder for F22

placeholder for F23

placeholder for F24

placeholder for F25

placeholder for F26

placeholder for F30

placeholder for F31

placeholder for F32

placeholder for F33

placeholder for F34

placeholder for F36

placeholder for F37

placeholder for F38

placeholder for F39

placeholder for F40

placeholder for F41

placeholder for F42

placeholder for F43

placeholder for F44

placeholder for F46

placeholder for F47

placeholder for F48

placeholder for F49

placeholder for F50

placeholder for F52

placeholder for F54

placeholder for F55

placeholder for F58

placeholder for F59

placeholder for F60

placeholder for F61

placeholder for F63

placeholder for F65

placeholder for F66

placeholder for F67

placeholder for F68

placeholder for F69

placeholder for F70

placeholder for F71

placeholder for F72

placeholder for F73

placeholder for F74

placeholder for F75

placeholder for F77

placeholder for F78

placeholder for F79

placeholder for F80

placeholder for F81

placeholder for F82

placeholder for F83

placeholder for F84

placeholder for F85

placeholder for F86

placeholder for F87

placeholder for F88

placeholder for F89References"Cascading Style Sheets, level 1," B. Bos, H. Wium Lie, eds., W3C Recommendation 17 Dec 1996, revised 11 Jan 1999. Available at http://www.w3.org/TR/REC-CSS1/."Cascading Style Sheets, level 2," B. Bos, H. Wium Lie, C. Lilley, and I. Jacobs, eds., W3C Recommendation 12 May 1998. Available at http://www.w3.org/TR/CSS2/."Cascading Style Sheets, level 2 revision 1," B. Bos, T. Çelik, I. Hickson, H. Wium Lie, eds., W3C Candidate Recommendation 25 February 2004. Available at: http://www.w3.org/TR/CSS21/[CSS 2.1 and CSS 3] Roadmap, CSS WG's table of modules and publication dates."Flash", Adobe Systems. Available at http://www.adobe.com/devnet/swf.html."HTML 4.01 Specification," D. Raggett, A. Le Hors, I. Jacobs, eds., W3C Recommendation 24 December 1999. Available at http://www.w3.org/TR/html401/"Web Content Accessibility Guidelines 2.0," B. Caldwell, M. Cooper, L. Guarino Reid, and G. Vanderheiden, eds., W3C Working Draft 11 December 2007. This W3C Working Draft is available at http://www.w3.org/TR/2007/WD-WCAG20-20071211/. The latest version of WCAG 2.0 is available at http://www.w3.org/TR/WCAG20/"XHTML 1.0 The Extensible HyperText Markup Language (Second Edition)," S. Pemberton, et al., W3C Recommendation 26 January 2000, revised 1 August 2002. Available at: http://www.w3.org/TR/xhtml1/.