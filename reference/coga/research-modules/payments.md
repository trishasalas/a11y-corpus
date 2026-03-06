---
source: coga
path: research-modules/payments.html
type: coga
---

# Online Payments

**This draft is out of date, there may be new research and new technologies that are relevant to this topic.**
## Introduction

Online payment systems collect information necessary to enable electronic money movements used for but not limited to the purposes of e-commerce purchases, bill payments, person-to-person payments, transferring funds between account holder accounts, and wire transfers. The typical source of funds includes demand deposit accounts (also known as debit accounts) such as a checking or savings account, or a credit account such as a credit card or home equity line of credit. These systems function as a fast and secure electronic alternative to traditional money movement or payment methods such as checks and money orders. 

Providers of online payment systems include financial institutions, e-commerce vendors, billers such as utility companies, government agencies, and online payment companies like PayPal, Official Payments, or Visa. A secure online account may or may not be required to use these systems. In addition to functionality, online payment systems provide access to transactions, and in some cases bills as well. 

The terms "online payments", "web payments", "online bill payments", and "online transfers" all involve use of a web-based or mobile app interface for the purpose of consumer to business, person to person, or account to account money movements. Although some differences exist, the learning and cognitive disability challenges presented by all of these payment systems are very similar. Therefor, the terms are used synonymously in this paper.

Online payments provide opportunities for people with disabilities to live more independently, however interfaces poorly designed or not designed at all for learning and cognitive disabilities can lead to errant payments and the possibility of significant personal financial hardships. Full accessibility is a necessary part of the solution to prevent unintended, potentially financially burdensome consequences associated with using online payments.
## Use Case

### A person wants to pay for an online purchase during check-out 

This use case assumes the person understands the 'shopping cart' concept and has successfully navigated to the payment starting point. The vendor payment system was developed with HTML.

Challenges for people with cognitive disabilities in online payments: 

- Distractions cause by ancillary content designed to grab attention which pulls the persons attention away from the elements for providing payment information.
- Confusion due to complicated layout for address information, making it difficult to comprehend which fields are related to the payment and which are for the shipping address
- Loss of task focus caused by requests for optional information unrelated to the payment, such as presenting user name and password fields for establishing an account with the merchant, field for a promotional code, or checkboxes for opting in to email announcements along with fields for gathering payment information.
- Confirming the credit card number due to a design which does not group the account numbers the same way they are grouped on the credit card.
- Difficulty associating credit card expiration month numbers with correct word or acronym for months in a select list.
- Comprehending acronyms used for labeling security code field and options in a select list for months of the year.
- Uncontrollable session timeouts preventing ability to read and comprehend instructions.
- Perceiving required fields located outside the primary flow of text and form elements for payment information.
- Comprehending the need to reenter previously correctly supplied information such as a credit card number, as well as errant information when a page redisplays with an error.

## Challenges of web payments for people with cognitive disabilities

While the use of computer technologies could be effective in helping individuals with cognitive disabilities make online payments, the diversity of ability, conditions, and experience of users with cognitive disabilities can create problems in many online payment situations. The sheer number of different types of cognitive disabilities and effects that they can have on users adds to an already complex issue. 

Designing accessible web payment systems for users with cognitive disabilities can present some interesting challenges. Certain individuals may have trouble processing language and numbers, deciphering auditory input, and with comprehending spatial orientation. To understand material regarding web payments, a person must be able to identify information and integrate it into meaningful “pieces” or “components”. A person with a brain injury (or other cognitive impairments) may take longer to think and respond to online stimuli. In a web payment system, multiple windows as well as complex or cluttered displays can create distractions and cognitive processing problems. Extended sequential operations can be likewise distracting to those with memory deficit problems. The use of right and left click buttons on a mouse can create difficulties for users with memory, perception or reflex problems. 

Individuals with lower literacy may have different reading patterns than high literacy readers when it comes to understanding web payment material; while high literacy readers scan text, people with low literacy may read the text “word for word”. This reading style can create a narrow field of view. Objects and information essential for successfully completing online payments may be missed when they are not directly in the flow of text a person is reading.

Effect of Memory Impairments: Individuals with working memory issues and short term/long term memory issues can have difficulty with navigation and interacting with the basic functionality of an online payment system. They may have trouble remembering information such as a street address or Zip Code, forget to enter required information, or not know where to go next. 

Effect of impaired executive function: Individuals with emotional control/self-monitoring issues, task flexibility limitations, planning/organization/execution difficulties, and impaired judgment may find it hard to progress properly through a myriad of tasks in web payments. They may become easily frustrated or give up. 

Effect of impaired reasoning: Those having issues with fluid reasoning, mathematical intelligence limitations, seriation/behavioral/comprehension knowledge, and abstraction difficulties may find it hard to recognize patterns and compute numbers in web payment systems. 

Effect of attention-related limitations: Persons with selective attention/divided attention issues may have difficulty separating out the important aspects from the irrelevant ones in a web payment transaction. Persons with a limit on sustained attention may not be able to successfully complete all the steps in a web payment transaction. 

Effect of impaired language related functions: Individuals with speech perception or speech issues may not be able to recognize or respond intelligently to spoken commands in a web payments system. Those with literacy difficulties may not be able to properly read the instructions for a web payments system, and thus not know what to do. 

Effect of impaired literacy related functions: With difficulties in speech perception and/or visual perception, individuals may not be able to read or understand written or spoken commands regarding web payment information. Issues with phoneme processing may make it hard to properly process auditory cues, and cross-model association difficulties may hinder associations of symbols with meanings in a web payment transaction. 

Effect of perception-processing limitations: Visual perception (e.g., object recognition, pattern recognition) issues for certain persons may make it difficult to properly perceive the relative locations and meanings of symbols related to web payment. In addition, auditory/speech, motor, and/or tactile perception limitations may hinder use of web payment systems displayed via those modalities. 

Effect of reduced knowledge: People with grammar, metaphorical, and/or lexical knowledge limitations could find it hard to interact correctly with web payment systems using those capabilities to provide critical information for understanding the process. Issues in cultural knowledge and base language knowledge (including the use of jargon, idioms, icons, etc.) may also figure into making a web payment properly as intended. 

Effect of impaired understanding of behaviors or consciousness: Improper understanding of behavioral norms, social cues, that may be important in successfully completing a web payment may introduce difficulties for certain persons. 
## Proposed solutions

It is important in any proposed solutions to make operational tasks (interacting with a web payment system) as transparent as possible in order for people to focus their attentions on the content related functional aspects of the process. The following solutions support general usability of online payment systems for everyone, in addition to assisting those with cognitive disabilities. 
### Navigation

-  Since improper or ambiguous navigation and labeling can create confusion, it is important to standardize controls, features, and navigation within a web payment system – consistency will greatly aid users with short-term memory difficulties. 
-  It is important whenever possible to keep menus short and easy to understand, and to use clear labels and signs. 
-  It is essential to provide ways to backtrack or start over in navigation. For example, the use of breadcrumbs can help to provide confirmation of navigation and reinforce objectives. 
-  It is desirable to provide site-maps for larger online payment systems, such as those used for bill payments. 
-  It is essential to provide prompts and feedback to let users know if they made the correct choice and to help them get back on track when they encounter an error. 
-  It is desirable to increase the size of "clickable" areas to aid persons who have visual processing or mobility challenges. 
-  In a web payment system, it is important to limit the number of options to prevent cognitive overload, and to offer a shallow or narrow decision structure. 
-  A web payment system should be designed so as to avoid the need for simultaneous tasks. 

### Functionality

It is desirable to allow the user control of as many aspects of the web payment system as possible. For example, CSS (Cascading Style Sheets) can be used to provide control of how information is presented. A user interface component can be used to change the CSS definitions for font and font size; change the line height or space between lines of text; increase the size of "clickable" areas; allow for mouse over highlighting of text for easier reading; change the background color of a page; and invert colors and increase contrast on the page. This approach can allow a designer to maintain higher level control over design families while allowing a person to control the presentation to suit their individual needs. 

-  It is desirable to provide external lists for complex operations for those with memory problems. 
-  It is important to identify pre-knowledge necessary for a user to successfully utilize a web payment system. 
-  It is desirable to provide definitions and explanations for unusual or technical terms presented in a web payment system (for example, by utilizing the ABBR and ACRONYM tags in HTML as appropriate). 
-  In a web payment system, it should be ensured that alerts and feedback remain on a screen until a user explicitly removes them. 
-  It is important to optimize search facilities, and to include tolerance for misspellings and typos. 
-  It is essential to ensure that web payment systems are compatible with screen readers and other assistive technologies. 
-  In a web payment system, it is important to include speaking text/narration for users with low-literacy or processing impairments 

### Content and text

Proposed solutions should address the three categories of human perception: 

**Active**
: Conditioned by a person's knowledge and expectations

**Patterned**
: As the brain attempts to organize information into meaningful patterns

**Selective**
: Picking out the information that stands out to the learner

In particular, 

-  Since complex text can create difficulties for users with cognitive impairments, appropriate graphics should be used to help reduce cognitive load and enhance understanding. 
-  It is important to use plain language in short, concise sentences (keep it simple) in a web payment system. 
-  It is desirable to reiterate information for users with memory problems. 
-  A technique may be to use the “newspaper style of writing” – start with a summary then provide the material in an order from most important to least important. It is important to avoid lengthy text or audio, and to prioritize information to ensure that all critical material is at the top half of the page or"above the fold", as well as to avoid the need for scrolling to complete the payment task(s) on a screen, if possible. 
-  It is desirable to "chunk" materials in a web payment system – one idea per paragraph. 
-  It is desirable to use bulleted lists whenever possible. 
-  It is important to use meaningful headings. 
-  In a web payment system, line length should ideally not exceed 70-80 characters. 
-  It is desirable to include plenty of white space on the page while not creating "rivers of white" caused by full justification. 
-  It is desirable to avoid or provide alternatives for non-literal text and colloquialisms in a web payment system. 
-  It is good to offer individuals a choice of "long" or "short" content so they can determine and control the level of detail they require when interacting with a web payment system. 
-  It may be good to design for working memory limitations (2; 1), and to reduce the standard 7 ± 2 maximum elements guideline for short-term memory to 4 ± 2. 
-  A possible technique is to allow the use of unexpected events to possibly help a person retain information. 
-  A possible technique is to investigate the use of readability tests, while not all-inclusive, readability tests can provide assistance in maintaining an appropriate level of simplicity for text. 

### Layout

Making a web payment system visually interesting and easy to read can make "listening" to that system difficult (due to the use of graphical spacers and tables, which can disrupt the reading order of related text). The use of database driven text and Cascading Style Sheets (CSS) can create web payment systems that satisfy the needs of both visual and aural users, while still making it easy to change information and textual data. Additionally, style sheets help to convey context, allow for graceful degradation, and make it available for a greater number of possible browsers to read the code properly. 

-  Consistency is a design goal for most web payment systems. All of the pages in a web payment system should remain as consistent as possible. It is important to ensure that material is well organized on all pages of a web payment system. 
-  It is desirable to streamline page design in a web payment system. 
-  It is beneficial to highlight urgent or key information in a web payment system. For example, color, highlighting, and HTML or ARIA semantics can be used to aid in selective perception. 
-  In web payment system design, it is good to avoid using menus or other text that appears and disappears when the mouse moves over it, and to avoid the use of text that moves or changes. 
-  It is extremely desirable to use high contrast between text and background. 
-  Reducing clutter and extra material in a web payment system can improve usability and accessibility for those with visual and cognitive disabilities. 

### Multimedia

Access techniques (where necessary) involving using multimedia for interacting with web payment systems should include (at a minimum): captioning, audio description, subtitling, and dubbing. However, a variety of new options for multimedia on the internet have presented themselves. 

-  It is desirable, since sound and vision may be "complementary modes of information", to use accompanying sounds to help cue a user as to what to do or to enhance a point. It is also desirable to use audio prompts to signal any change of state. 
-  It is desirable to present online payment materials in multiple modes, such as including captions to audio and screen readers to enhance text; this can help increase comprehension. It is essential to provide alternate formats for material so that users can choose the format that best suits their needs 
-  It may be important in a web payments systems to use fully accessible graphics and recognizable icons as navigation aids. 
-  The use of appropriate and clear graphics can help to enhance understanding of materials on a web payments site. However, it is important to not overuse graphics and to avoid animated graphics, as they can be distracting and increase cognitive load. If animations or dynamic displays are being used, it is desirable to include controls that allow a user to adjust the speed and motion. 
-  It is desirable to use familiar imagery to aid in memory retention, since there may be a lot of steps involved in progressing through a web payments system. 

## Reference Used:

[Cognitive Disabilities and the Web: Where Accessibility and Usability Meet?](http://ncdae.org/resources/articles/cognitive/) by The National Center on Disability and Access to Education 

Definitions of online payments are at: 

- [Definition of Online Payment Systems](http://on-linepayments.blogspot.com/2007/10/definition-of-online-payment-systems.html) by OnlinePayments.Blogspot.com 
- [What is Online Bill Pay](http://financialsoft.about.com/od/glossaryindexo/f/What-Is-Online-Bill-Pay.htm) by About.com 
- [Web Payments Service](http://encyclopedia2.thefreedictionary.com/online+payments) by TheFreeDictionary.com