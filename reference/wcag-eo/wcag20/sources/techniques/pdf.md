---
source: wcag-eo
path: wcag20/sources/techniques/pdf.xml
type: general
---

PDF TechniquesPDF Technology NotesIntroduction

The Portable Document Format (PDF) is a file format for representing documents in a manner independent of the application software, hardware, and operating system used to create them, as well as of the output device on which they are to be displayed or printed. PDF files specify the appearance of pages in a document in a reliable, device-independent manner. The PDF specification was introduced by Adobe Systems in 1993 as a publicly available standard. In July 2008, PDF 1.7 became an ISO standard (ISO 32000-1) .

Of note for accessibility is PDF/UA (Universal Accessibility) which became an ISO Standard in July 2012, and was updated in 2014 (ISO 14289-1:2014 (See PDF/UA (ISO 14289-1:2014).) The scope of PDF/UA is not meant to be a techniques (how-to) specification, but rather a set of guidelines for creating more accessible PDF. The specification describes the required and prohibited components and the conditions governing their inclusion in or exclusion from a PDF file in order for the file to be available to the widest possible audience, including those with disabilities. The mechanisms for including the components in the PDF stream are left to the discretion of the individual developer, PDF generator, or PDF viewing agent. PDF/UA also specifies the rules governing the behavior for a conforming reader. PDF Accessibility Support

PDF includes several features in support of accessibility of documents to users with disabilities. The core of this support lies in the ability to determine the logical order of content in a PDF document, independently of the content's appearance or layout, through logical structure and Tagged PDF. Applications can extract the content of a document for presentation to users with disabilities by traversing the structure hierarchy and presenting the contents of each node. For this reason, producers of PDF files must ensure that all information in a document is reachable by means of the structure hierarchy. Logical Structure

PDF's logical structure features (introduced in PDF 1.3) provide a mechanism for incorporating structural information about a document's content into a PDF file. Such information might include, for example, the organization of the document into chapters, headings, paragraphs and sections or the identification of special elements such as figures, tables, and footnotes. The logical structure features are extensible, allowing applications that produce PDF files to choose what structural information to include and how to represent it, while enabling PDF consumers to navigate a file without knowing the producer's structural conventions. 

PDF logical structure shares basic features with standard document markup languages such as HTML, SGML, and XML. A document's logical structure is expressed as a hierarchy of structure elements, each represented by a dictionary object. Like their counterparts in other markup languages, PDF structure elements can have content and attributes. In PDF, rendered document content takes over the role occupied by text in HTML, SGML, and XML. 

A PDF document's logical structure is stored separately from its visible content, with pointers from each to the other. This separation allows the ordering and nesting of logical elements to be entirely independent of the order and location of graphics objects on the document's pages. 

The logical structure of a document is described by a hierarchy of objects called the structure hierarchy or structure tree. At the root of the hierarchy is a dictionary object called the structure tree root, located by means of the StructTreeRoot entry in the document catalog. See Section 14.7.2, ("Structure Hierarchy") in PDF 1.7 (ISO 32000-1): Table 322 shows the entries in the structure tree root dictionary. The K entry specifies the immediate children of the structure tree root, which are structure elements. Tagged PDF

Tagged PDF (PDF 1.4) is a stylized use of PDF that builds on PDF's logical structure framework. It defines a set of standard structure types and attributes that allow page content (text, graphics, and images) to be extracted and reused for other purposes. It is intended for use by tools that perform the following types of operations: 

Simple extraction of text and graphics for pasting into other applications. 

Automatic reflow of text and associated graphics to fit a page of a different size than was assumed for the original layout. 

Processing text for such purposes as searching, indexing, and spell-checking. 

Conversion to other common file formats (such as HTML, XML, and RTF) with document structure and basic styling information preserved. 

Making content accessible to people who rely on assistive technology. PDF File Production and Accessibility

PDF files may be produced either directly by application programs or indirectly by conversion from other file formats or imaging models. In addition, tools exist for inspecting, checking, and repairing PDF files for accessibility. The following sections provide representative lists of applications and tools typically used for these functions. 

These notes do not, and cannot, provide an exhaustive list, nor do they endorse particular applications and tools. Rather they provide a snapshot of tools in fairly wide use at the time the WCAG Working Group undertook to review and publish techniques for producing PDF documents. As with any software, application support for PDF accessibility will vary with different versions, with the formatting requirements of specific PDF documents, and with actual usage of the application. That is, the tools can be used properly to produce appropriate tags, etc.. 

In general, newer tools will provide greater support than earlier ones. The tools' vendors are the source of authoritative information about their support for PDF accessibility. Generating PDF Files

Many applications can generate PDF files directly, and some can import them as well. This direct approach is preferable, since it gives the application access to the full capabilities of PDF, including the imaging model and the interactive and document interchange features. Alternatively, applications that do not generate PDF directly can produce PDF output indirectly. There are two principal indirect methods: 

The application describes its printable output by making calls to an application programming interface (API) such as GDI in Microsoft® Windows® or QuickDraw in the Apple Mac OS. A software component called a printer driver intercepts these calls and interprets them to generate output in PDF form. 

The application produces printable output directly in some other file format, such as PostScript, PCL, HPGL, or DVI, which is converted to PDF by a separate translation program. 

Although these indirect strategies are often the easiest way to obtain PDF output from an existing application, the resulting PDF files may not make the best use of the high-level PDF imaging model relied upon to expose the semantics of the document. This is because the information embodied in the application's API calls or in the intermediate output file often describes the desired results at too low a level. Any higher-level information maintained by the original application has been lost and is not available to the printer driver or translator. 

For example, since the printer driver or translator targets correct visual output, information about the semantics of the document may not be sent at all or may be ignored when creating the PDF output. As a result, headings may not be tagged as such, or link text may not be associated with its link object. Check with the vendor of any PDF authoring tool in order to understand how to use the tool in a way that produces the best tagged output.PDF Authoring Tools that Provide Accessibility Support

Adobe Acrobat's PDFMaker - PDFMaker is part of Adobe Acrobat which adds macros to many business applications such as Microsoft Office, AutoCAD and Lotus Notes that support the conversion of content from the original format to tagged PDF. 

Adobe FrameMaker - Desktop publishing application from Adobe Systems that directly exports tagged PDF and provides support for alternative text descriptions. 

Adobe InDesign - Page layout and desktop publishing application from Adobe Systems that directly exports tagged PDF and provides support for alternative text descriptions. 

Adobe LiveCycle Designer - Windows-based forms design application from Adobe Systems that directly exports tagged PDF interactive forms and provides support for alternative text descriptions; can be invoked standalone or from within Acrobat Pro. 

LibreOffice - Open-source word processing software from The Document Foundation that can export tagged PDF. 

 Lotus Symphony Documents - Word-processing software from IBM that can export tagged PDF.

 Microsoft® Word - Word processing application from Microsoft Corporation that can export tagged PDF using the save as XPS or PDF utility. 

OpenOffice.org Writer - Open source word-processing software from Sun Microsystems Inc. that can export tagged PDF using the Export as PDF utility. 

CommonLook Office for Microsoft Office from Netcentric Technologies is an add-in to Microsoft® Word and PowerPoint that makes it possible to create tagged PDF documents. CommonLook Office provides tools to allow content authors to run accessibility tests in the Microsoft Word and PowerPoint environments and to remediate accessibility issues prior to conversion to PDF.

Xenos Axess™ for Accessible Statements - PDF software integrates with an organization's existing enterprise content management (ECM) infrastructure to capture high-volume print streams and automatically transform them into tagged PDFs. 

WordPerfect® Office - Word-processing software from Corel that can be used to create, mark up, and share tagged PDF documents.

Microsoft Office 10 - a suite of desktop office applications that creates tagged PDF.

Care should be taken when choosing PDF creation tools from the many available, as some may not support creation of tagged PDF files. Accessibility Checking and Repair

Adobe Acrobat Pro. Adobe Acrobat Pro is an application that creates and edits PDF files. It has a number of tools for evaluating and repairing the accessibility of PDF files, including access to the structure root through the tags panel, the ability to directly manipulate the reading order through the order panel, a built-in accessibility checker, and the Touch Up Reading Order tool which provides a graphical mechanism for assessing and repairing the accessibility of a PDF document. 

Commonlook™ PDF. Commonlook PDF. Commonlook PDF is a plug-in for Adobe Acrobat Pro from Netcentric Technologies. CommonLook PDF helps identify, report and correct the most common accessibility problems, including the proper tagging of images, tables, forms and other non-textual objects.API Inspection Tools

aDesigner - a disability simulator from the Eclipse Foundation that helps designers ensure that content is accessible and usable by visually impaired users.

inspect32 - part of the Microsoft Windows Software Development Kit (SDK) that allows developers and testers to examine the accessible properties of UI components. 

PDDOMView - part of Acrobat_Accessibility_9.1.zip which contains files that can be used by Windows clients of the accessibility interfaces described in the Accessibility API Reference document. 

UISpy - part of the Microsoft Windows Software Development Kit (SDK) that allows developers and testers to view and interact with the user interface (UI) elements of an application.User Agents

PDF User Agents with accessibility support include:

Adobe Acrobat Pro - PDF Authoring Tool, Editor, and Viewer from Adobe Systems which is compatible with MSAA devices on the Windows platform. Has a number of built in accessibility features including text to speech (Read Out Loud), high contrast display, reflow for large print display, auto scroll, accessibility full check, accessibility quick check, touch up reading order tool, and an accessibility setup assistant. 

Adobe Reader – Freely distributed PDF Viewer from Adobe Systems which is compatible with MSAA devices on the Windows platform. Has a number of built in accessibility features including text to speech (Read Out Loud), high contrast display, reflow for large print display, auto scroll, accessibility quick check, and an accessibility setup assistant. 

Kurzweil 3000™ - a comprehensive reading, writing and learning software solution from Kurzweil Educational Systems® which reads PDF files using text to speech facilities. Adobe Reader and Acrobat Support for Accessibility APIs

Adobe provides methods to make the content of a PDF file available to assistive technology such as screen readers: 

On the Microsoft® Windows® operating system, Acrobat and Adobe Reader export PDF content as Component Object Model (COM) objects. Accessibility applications such as screen readers can interface with Acrobat or Adobe Reader in two ways:

Through the Microsoft Active Accessibility (MSAA) interface, using MSAA objects that Acrobat or Adobe Reader exports 

Directly through exported COM objects that allow access to the PDF document's internal structure, called the Document Object Model (DOM). 

On UNIX® platforms, Adobe Reader supports the Gnome accessibility architecture. C-based Accessibility Toolkit (ATK) interfaces are available. 

The DOM and MSAA models are related, and developers can use either or both. Acrobat issues notifications to accessibility clients about interesting events occurring in the PDF file window and responds to requests from such clients. Recent versions of Acrobat and Reader have enhanced the support for accessibility interfaces: 

MSAA interfaces are supported in Acrobat/Reader 5.0 and later. 

In Acrobat/Reader 6.0 and later, information about the underlying PDF structure is made available through direct COM objects that represent the PDF DOM. The DOM accessibility interfaces provide somewhat more extensive access. 

In Acrobat/Reader 7.0 and later, ATK and expanded DOM support is available. 

The Linux®, Solaris™, AIX®, and HP-UX versions of Adobe Reader implement C-based ATK interfaces, allowing screen readers, screen magnifiers, and on-screen keyboards to query an Accessibility Technology - Service Providers Interface (AT-SPI) registry for applications that are accessible. 

The DOM has been expanded to provide enhanced caret, selection, and focus support, as well as the new interfaces IPDDomDocument, ISelectText, and IPDDomNodeExt. Assistive Technology Support

 JAWS 12 for Windows - screen reader from Freedom Scientific. Support for PDF started with JAWS version 4. 

 MAGic 11 - screen magnifier from Freedom Scientific 

 NVDA 2011.1 - NonVisual Desktop Access, open source screen reader distributed by NV Access. Providing feedback via synthetic speech and Braille, NVDA allows blind and vision-impaired people to access and interact with the Windows operating system and many third party applications. 

Supernova Access Suite 12.02 – full screen reader offering magnification, speech, and Braille support from Dolphin. Support for PDF started with HAL version 5.

 System Access To Go - screen reader from Serotek Corporation 

 VoiceOver - screen reader for Mac OS X v10.6 Snow Leopard 

 Window-Eyes 7.2 - screen reader from GW Micro. Window-Eyes was the first screen reader to provide support for PDF files, in Window-Eyes 4.2. 

 ZoomText 9.1 - screen magnifier and screen reader from Ai Squared, with support for Adobe Acrobat and Reader:

PDF documents can be read using both AppReader and DocReader (without special settings) 

PDF documents can be read in all Windows operating systems (without special settings) 

AppReader and DocReader start instantly in Adobe Reader 

PDF documents can be read with greater accuracy and without paging delays 

PDF documents can be read in Internet Explorer (with the Adobe Reader plug-in) 

Special Adobe Reader settings are no longer needed to obtain optimal reading Related References

Adobe Accessibility Resource Center

Adobe Acrobat Accessibility Training Resources

Accessing PDF Documents with Assistive Technology 

PDF Specification Archives

PDF 1.7 Reference: ISO approved copy of the ISO 32000-1

PDF Accessibility API Reference - How AT developers can use Acrobat MSAA and IPDDom interfaces to provide access to PDF content

PDF/UA (ISO 14289-1:2012)

PDF/UA Conformance Testing Model: The Matterhorn Protocol

WebAIM PDF Accessibility

Create accessible PDFs using Microsoft Office 10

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

placeholder for G202

placeholder for G204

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

placeholder for F89References"Cascading Style Sheets, level 1," B. Bos, H. Wium Lie, eds., W3C Recommendation 17 Dec 1996, revised 11 Jan 1999. Available at http://www.w3.org/TR/REC-CSS1/."Cascading Style Sheets, level 2," B. Bos, H. Wium Lie, C. Lilley, and I. Jacobs, eds., W3C Recommendation 12 May 1998. Available at http://www.w3.org/TR/CSS2/."Cascading Style Sheets, level 2 revision 1," B. Bos, T. Çelik, I. Hickson, H. Wium Lie, eds., W3C Candidate Recommendation 25 February 2004. Available at: http://www.w3.org/TR/CSS21/. [CSS 2.1 and CSS 3] Roadmap, CSS WG's table of modules and publication dates."HTML 4.01 Specification," D. Raggett, A. Le Hors, I. Jacobs, eds., W3C Recommendation 24 December 1999. Available at http://www.w3.org/TR/html401/. "Document management - Portable document format - Part 1: PDF 1.7", ISO/TC 171/SC 2. ISO. Available at http://www.iso.org/iso/home/store/catalogue_tc/catalogue_detail.htm?csnumber=51502. ISO-approved copy available at: http://www.adobe.com/content/dam/Adobe/en/devnet/pdf/pdfs/PDF32000_2008.pdf. "Web Content Accessibility Guidelines 2.0," B. Caldwell, M. Cooper, L. Guarino Reid, and G. Vanderheiden, eds., W3C Working Draft 11 December 2007. This W3C Working Draft is available at http://www.w3.org/TR/2007/WD-WCAG20-20071211/. The latest version of WCAG 2.0 is available at http://www.w3.org/TR/WCAG20/. "XHTML 1.0 The Extensible HyperText Markup Language (Second Edition)," S. Pemberton, et al., W3C Recommendation 26 January 2000, revised 1 August 2002. Available at: http://www.w3.org/TR/xhtml1/.