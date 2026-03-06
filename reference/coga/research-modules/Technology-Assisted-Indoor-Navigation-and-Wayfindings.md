---
source: coga
path: research-modules/Technology-Assisted-Indoor-Navigation-and-Wayfindings.html
type: coga
---

Cognitive Accessibility Research Modules - Technology Assisted Indoor Navigation / Wayfinding

Technology-assisted navigation through indoor spaces, also known as wayfinding, is often extremely helpful for people who require cognitive accessibility. However, it can create a number of cognitive accessibility issues for people with disabilities.

 This module explores:

-  explores cognitive accessibility issues that may arise when using indoor navigation / wayfinding, 
-  key user needs and ways to address these barriers, and 
-  suggests solutions and areas for further research. 

Research modules are **primarily intended for groups in The World Wide Web Consortium (W3C).** For example, they are used as source material for [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/).

They may also contain useful information for:

-  researchers, 
-  inclusion and research-related policy makers, 
-  designers, content creators, and developers who wish to have a more in-depth understanding of inclusion issues. 

Note that these modules focus on explaining the issues that lead to diverse user needs impacting web accessibility. For this reason, they may sometimes address a broader scope than web accessibility alone.

This document is part of a set of related informative publications from the [Cognitive and Learning Disabilities Accessibility Task Force](http://www.w3.org/WAI/PF/cognitive-a11y-tf/) (COGA TF), a joint Task Force of the [Accessible Platform Architectures Working Group](http://www.w3.org/WAI/APA/) (APA WG) and the [Accessibility Guidelines Working Group](http://www.w3.org/WAI/GL/) (AG WG) of the [Web Accessibility Initiative](http://www.w3.org/WAI/).

This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C publications and the latest revision of this technical report can be found in the [W3C technical reports index](https://www.w3.org/TR/) at [https://www.w3.org/TR/](https://www.w3.org/TR/).

This is an early draft. The Task Force intends to add more research and improved discussion.

Feedback on any aspect of the document is accepted. For this publication, the Working Groups particularly seek feedback on the following questions:

-  Are issues for the included user groups well covered? 
-  Is there additional research we should look at? 
-  Does this research module effectively bridge between research and priorities for new work? 
-  Should additional user needs be addressed? 

To comment, [file an issue in the W3C coga GitHub repository](https://github.com/w3c/coga/issues/new). If this is not feasible, send email to [public-coga-comments@w3.org](mailto:public-coga-comments@w3.org) ([comment archive](http://lists.w3.org/Archives/Public/public-aria/)). Comments are requested by **15th April 2026**. In-progress updates to the document may be viewed in the [publicly visible editors' draft](http://w3c.github.io/coga/issue-papers/).

This document was published by the [Cognitive and Learning Disabilities Accessibility Task Force](https://www.w3.org/WAI/APA/), the [Accessible Platform Architectures Working Group](https://www.w3.org/WAI/GL/), and the Accessibility Guidelines Working Group as an Editor's Draft.

This document was produced by groups operating under the [W3C Patent Policy](https://www.w3.org/Consortium/Patent-Policy/). The group does not expect this document to become a W3C Recommendation. W3C maintains a [public list of any patent disclosures (Cognitive and Learning Disabilities Accessibility Task Force)](https://www.w3.org/2004/01/pp-impl/83907/status), a [public list of any patent disclosures (Accessible Platform Architectures Working Group)](https://www.w3.org/2004/01/pp-impl/32212/status), and a public list of any patent disclosures (Accessibility Guidelines Working Group) made in connection with the deliverables of each group; these pages also include instructions for disclosing a patent. An individual who has actual knowledge of a patent which the individual believes contains [Essential Claim(s)](https://www.w3.org/Consortium/Patent-Policy/#def-essential) must disclose the information in accordance with [section 6 of the W3C Patent Policy](https://www.w3.org/Consortium/Patent-Policy/#sec-Disclosure).

This document is governed by the [1 March 2019 W3C Process Document](https://www.w3.org/2019/Process-20190301/).
## Introduction 

 This module looks at cognitive accessibility issues that may arise when using technology-assisted navigation through indoor spaces, also known as wayfinding. This paper includes discussion on geolocation and directions from place to place. Wayfinding refers to the ability to navigate to a desired location and back again. Wayfinding means people can orient themselves, explore, and navigate through buildings such as museums, hospitals, airports, and public transportation stations. Wayfinding is separate from outdoor navigation, such as via global positioning systems (GPS), primarily because GPS does not function inside buildings.

This research module addresses technology-assisted navigation, or wayfinding, within indoor environments for people with disabilities that require cognitive accessibility support. It explores concepts such as geolocation and directional guidance from one point to another.

Wayfinding, in this context, refers to the ability to successfully navigate to a desired location and return. This encompasses orienting oneself, exploring, and moving through various indoor spaces like museums, hospitals, airports, and public transportation hubs.

An example use case would be:

-  Upon entering a large hospital with multiple in-patient and out-patient departments, a user must navigate to their primary care appointment. The user enters their destination into a digital kiosk at the entrance and receives customized directions. In addition, they receive information on how to access a public webpage with an adaptive 3-D map from their smartphone. The webpage that hosts the map also contains information about different areas of the hospital and what services they provide as well as adjustable preferences [[RC-upadhyay1]] 
-  A user constructs a grocery list by identifying the aisle number and location of each item and then ordering their list to move through the store with clear directions from one item to the next [[RC-antonakos1]]. 
-  A user is planning a trip that has a short layover in a large, busy airport. The user is able to utilize the airport’s wayfinding app to plot out their connection gates with an estimated travel time [[RC-nas1]]. 

This module focuses on explaining the issues that lead to diverse user needs impacting web accessibility. For this reason, it may sometimes address a broader scope than web accessibility alone. Digitally assisted wayfinding sits at the intersection of the digital and physical environments. While there may be solutions in the physical space, our focus here is on digital approaches. 
## Challenges for people with disabilities that require cognitive accessibility support

Wayfinding can produce a wide range of challenges for people with cognitive disabilities. Not all people with cognitive abilities will have difficulties with wayfinding. Some people may experience temporary cognitive issues with wayfinding due medication side-effects, mental health status, or other factors. High demands to cognitive load, negative experiences in wayfinding, and interruptions can impact both the cognitive and physical energy a person can put towards wayfinding. Issues with wayfinding can occur for people with impairments including those that impact:

-  memory, 
-  executive function (the brain’s ability to plan, focus, remember, and manage tasks and emotions), 
-  attention, 
-  visuo-spatial function, 
-  language 
-  perception processing/interpretation, and/or 
-  knowledge acquisition, retention, or recall. 

### Memory

People with disabilities that require cognitive accessibility support that affect memory may have to:

-  recall where they have been to orient themselves to where they are (spatial awareness), 
-  review important landmarks multiple times, 
-  review the name/address/room number of the destination multiple times, 
-  review a proposed route multiple times, 
-  repeat aloud or otherwise reiterate a route multiple times, and/or 
-  return to reviewing parts of a route. 

### Executive function

People with disabilities that require cognitive accessibility support that affect executive function may have difficulty:

-  sufficiently processing/understanding proposed routes, 
-  understanding part of a route if they did not understand the part that preceded it, 
-  planning how to follow a proposed route, 
-  reorienting themselves after having their planned route interrupted, and/or 
-  having a sense of spatial visualization and awareness (where a person is and wants to go). 

### Attention

People with disabilities that require cognitive accessibility support that affect attention may:

-  miss important instructions, clues, and relevant details, 
-  be significantly distracted by stimuli occurring around them, 
-  have difficulty sorting relevant and extraneous details on a cluttered interface, and/or 
-  lose focus after interruptions, and struggle to restore context. 

### Visuo-Spatial

People with disabilities that require cognitive accessibility support that affect visuo-spatial function may have difficulty:

-  constructing a mental map, 
-  orienting or reorienting themselves, and/or 
-  wayfinding without detailed directions presented with multiple dimensions (e.g. text, landmark navigation). 

### Language

People with disabilities that require cognitive accessibility support that affect language may not understand a proposed route if it:

-  uses specialized, complex, or unfamiliar vocabulary, 
-  is presented in a non-native language, and/or 
-  is only presented using written text. 

People with cognitive disabilities may not be able to enter their desired destination on a wayfinding aid if they must write and read to do so.
### Perception Processing/Interpretation

Many people with disabilities that require cognitive accessibility support may have difficulty:

-  understanding instructions that are not literal and presented plainly, 
-  comprehending instructions sufficiently to adequately follow them, 
-  understanding abstract representations such as maps or satellite images, 
-  differentiating left and right, 
-  orienting themselves in a space, and/or 
-  estimating distances presented in meters or feet. 

### Knowledge Acquisition, Retention, or Recall

Some people with cognitive disabilities that impact knowledge acquisition, retention, and recall may not be able to understand a proposed route if it:

-  uses unfamiliar navigation symbols and terminology, and/or 
-  necessary background concepts are not explained plainly. 

## User Story and User Needs

The list of user stories and user needs is not yet done. We will add it in the next working draft

In the next version, we will cross-reference this section with the user needs in [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/). New user needs that are identified in this research module will be included in the next version of [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/). 
## Possible Solutions for Meeting User Needs

Below are some ideas that might help meet the user needs above. Note that digital solutions should also meet [[WCAG21]] and [[coga-usable]]. Also, this module focuses on explaining the issues that lead to diverse user needs impacting web accessibility. For this reason, it may sometimes address a broader scope than web accessibility alone.

**Inform user of time to destination up front**. Provide real-time information about time to travel to destinations along any available routes.

**Integrate landmark-based navigation **. Maps and directions should integrate easily recognizable landmarks that provide additional help with wayfinding. These should integrate photographs of these landmarks rather than abstract representations, birds-eye view or reliance on cardinal (north / south) or body-relative (left and right) directions. Where possible, allow users to customize routes with their own landmarks. 

**Include both digital and environmental solutions**. Include physical wayfinding aids (e.g. signs, directional arrows, color-coded pathways) as well as digital aids. 

**Provide multiple methods for accessing directions **. For example, provide step-by-step directions that are provided in text,audio/video, and a map with a directional overlay such as an arrow that also provides spoken directions. 

**Present directions in smallest steps possible **. Each step-by-step direction should be a single action (i.e. continue straight; turn left, etc). Avoid providing too much information at one time. 

**Provide real-time directions**. Provide each step in the moment it is needed with sufficient time for the user to react. 

**Provide textual information in clear, concrete language**. 

-  Use clear language for all written or verbal instructions. 
-  Avoid abstract, complex, or specialized language in directions and guidance. 

**Provide photographs of decision-points **. 

-  When a user needs to make an adjustment in their course (i.e. turning), providing a user-level photograph of that point in the route. 
-  Avoid using more than one type of visual representation (e.g. do not use both photographs *and *drawings) 

**Avoid changing routes without user approval **. Proposed route changes should only be implemented if the user is made aware and approves. Users should be made aware of differences in the proposed route such as more steps. 

**Provide methods to always access directions **. For example, instead of relying only on static kiosks, have methods for users to be able to revisit directions at any time, especially while they are moving through the route. Include ways to personalize the indication (i.e. rather than a static map, include adaptive instructions that change as the person re-orients themselves). Due to the complexity of access, QR codes are not recommended. 

**Allow personalization of interface**. Users should have control over options like color contrast, text size and font, and sound. This limits distractions and/or increases usability based on their individual needs. 

**Allow multiple modes of input**. Users should be able to input their desired destination in multiple ways, including typing, speech, and selecting on a map. 

**Allow personalization of terms including directions and measurements **. Allow users to customize key terms such as distance measurements. 

**Provide human back-up**. Allow users to contact human support when wayfinding fails. For example, an interactive map of a hospital could have an option to call the front desk integrated into its interface. An additional off-line way to reverse course is also helpful, if the wayfinding and general internet fails. Note this could also be a back up when no service is available to devices - in that case no option to call the front desk would be available. 
## Current Status of These Solutions

There has been some attention to indoor wayfinding for people with cognitive disabilities in the academic literature, and a number of prototypes assisting in wayfinding have been developed. While a small number of technologies for cognitive assistance in wayfinding are available on the market, most attention has been devoted to outdoor navigation or public transit. Determining a person’s location and obstacles indoors remains challenging, making technologies that provide accurate real-time location information difficult to develop. Some technologies currently being deployed to address these issues include Bluetooth beacons, magnetic fingerprints, WiFi fingerprints, RFID tags, ultra wideband (UWB), and ultrasound.
##  Other Sources 

This section needs cleanup.

- BlindSquare - “Pioneering accessible navigation - indoors and outdoors. Know where you are, know where you're going, travel with confidence.”
- Wayfindr Standard Issued to Address Exponentially Growing Indoor Audio Navigation Market (The Global Initiative for Inclusive ICTs, 2017) 
- Wayfinding news articles - latest research, products, etc. (John Rochford, 2011 - Now) 
- Accessible Way-Finding using Web Technologies (W3C, 2014) 
- Accessible Way-Finding Using Web Technologies Symposium Home (W3C, 2014) 
-  Accessible Way-Finding using Web Technologies Online Symposium 3 (W3C, 2014) 
- Way-finding systems (W3C, 2014) 
- Extended Abstract for the RDWG Symposium on Accessible Way-Finding Using Web Technologies, Accessible Wayfinding Ontologies for People with Disabilities (W3C, 2014) 
- Geo-fencing (to address wandering, a problem for people with dementia, autism, ID, ...) 
- Wearable trackers, e.g., LoJack (study on how to obtain insurance coverage) 
- John Sanchez, IBM Engineer - Has been working on Wayfinding for years (i.e, w/ RFID) 
- Aura Ganz, UMass Amherst Engineer - Pilot using NFC at MBTA Arlington Street Station 
- Possibility: [http://www.clickandgomaps.com/](http://www.clickandgomaps.com/)
- [https://www.w3.org/WAI/WCAG2/supplemental/patterns/o7p06-supported-wayfinding/](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o7p06-supported-wayfinding/)
- Harniss, M., Brown, P. A., & Johnson, K. L. (2015). Cognitive technologies for wayfinding. In B. O'Neill & A. Gillespie (Eds.), Assistive technology for cognition: A handbook for clinicians and developers (pp. 146–159). Psychology Press. 
- Gomez, J., Montoro, G., Torrado, J. C., and Plaza, A. (2015). An adapted wayfinding system for pedestrians with cognitive disabilities. Mobile Information Systems. [http://dx.doi.org/10.1155/2015/520572](http://dx.doi.org/10.1155/2015/520572)
- Yao-Jen Chang, Shu-Ming Peng, Tsen-Yung Wang, Shu-Fang Chen, Yan-Ru Chen, & Hung-Chi Chen. (2010). Autonomous indoor wayfinding for individuals with cognitive impairments. Journal of NeuroEngineering & Rehabilitation (JNER), 7, 45–57. [https://doi.org/10.1186/1743-0003-7-45](https://doi.org/10.1186/1743-0003-7-45)
- Zach, S., & King, A. (2022). Wayfinding and spatial perception among adolescents with mild intellectual disability. Journal of Intellectual Disability Research, 66(12), 1009–1022. [https://doi.org/10.1111/jir.12934](https://doi.org/10.1111/jir.12934)
- Martín-Barroso, E. (2022). Survey of indoor location technologies and wayfinding systems for users with cognitive disabilities in emergencies. Behaviour & Information Technology, 41(4), 879–903. [https://doi.org/10.1080/0144929X.2020.1849404](https://doi.org/10.1080/0144929X.2020.1849404)
- Volosnikova, I., Shabalina, O., Davtian, A., & Moffat, D. C. (2021). Learning Indoor Navigation Skills: A Mobile Game for People with Intellectual Disabilities. Proceedings of the European Conference on Games Based Learning, 727–736. [https://doi.org/10.34190/GBL.21.078](https://doi.org/10.34190/GBL.21.078)
- Rocha, T., Carvalho, D., Bessa, M., Reis, S., & Magalhães, L. (2017). Usability evaluation of navigation tasks by people with intellectual disabilities: a Google and SAPO comparative study regarding different interaction modalities. Universal Access in the Information Society, 16(3), 581–592. [https://doi.org/10.1007/s10209-016-0489-5](https://doi.org/10.1007/s10209-016-0489-5)
- KELLEY, K. R., TEST, D. W., & COOKE, N. L. (2013). Effects of Picture Prompts Delivered by a Video iPod on Pedestrian Navigation. Exceptional Children, 79(4), 459–474. [https://doi.org/10.1177/001440291307900405](https://doi.org/10.1177/001440291307900405)
- Gómez, J., & Ojala, T. (2015). A mobile navigation system based on visual cues for pedestrians with cognitive disabilities. In L. B. Theng (Ed.), Assistive technologies for physical and cognitive disabilities. (pp. 173–190). Medical Information Science Reference/IGI Global. [https://doi.org/10.4018/978-1-4666-7373-1.ch009](https://doi.org/10.4018/978-1-4666-7373-1.ch009)
- Yao-Jen Chang, Yan-Ru Chen, Chia Yu Chang, & Tsen-Yung Wang. (2009). Video Prompting and Indoor Wayfinding Based on Bluetooth Beacons: A Case Study in Supported Employment for People with Severe Mental Illness. 2009 WRI International Conference on Communications and Mobile Computing, Communications and Mobile Computing, 2009. CMC ’09. WRI International Conference On, 3, 137–141. [https://doi.org/10.1109/CMC.2009.134](https://doi.org/10.1109/CMC.2009.134)
- Delgrange, R., Burkhardt, J.-M., & Gyselinck, V. (2020). Difficulties and Problem-Solving Strategies in Wayfinding Among Adults With Cognitive Disabilities: A Look at the Bigger Picture. FRONTIERS IN HUMAN NEUROSCIENCE, 14, 46. [https://doi.org/10.3389/fnhum.2020.00046](https://doi.org/10.3389/fnhum.2020.00046)
- Antonakos, C., Giordani, B., Ashton-Miller, J. (2004). Wayfinding with Visuo-Spatial Impairment from Stroke and Traumatic Brain Injury, Disability Studies Quarterly, 24 (3). 
- Vikas Upadhyay, Tigmanshu Bhatnagar, Catherine Holloway, and M. Balakrishnan. 2022. A Case Study on Improving Accessibility of Healthcare Care Facility in Low-resource Settings. In CHI Conference on Human Factors in Computing Systems Proceedings (CHI 2022), April 30–May 6, New Orleans, LA, USA. ACM, New York, NY, USA, 8 pages. [https://doi.org/10.1145/3491101.3503557](https://doi.org/10.1145/3491101.3503557)
- Martins, L.B., de Melo, H.F.V. (2014). Wayfinding in Hospital: A Case Study. In: Marcus, A. (eds) Design, User Experience, and Usability. User Experience Design for Everyday Life Applications and Services. DUXU 2014. Lecture Notes in Computer Science, vol 8519. Springer, Cham. [https://doi.org/10.1007/978-3-319-07635-5_8](https://doi.org/10.1007/978-3-319-07635-5_8)
- National Academies of Sciences, Engineering, and Medicine 2017. Enhancing Airport Wayfinding for Aging Travelers and Persons with Disabilities. Washington, DC: The National Academies Press. [https://doi.org/10.17226/24930](https://doi.org/10.17226/24930).
- McLachlan F, Leng X. Colour here, there, and in-between—Placemaking and wayfinding in mental health environments. Color Res Appl. 2021; 46: 125–139. [https://doi.org/10.1002/col.22570](https://doi.org/10.1002/col.22570)
- Dalke, H., Little, J., Niemann, E., Camgoz, N., Steadman, G., Hill, S., Stott, L. Color and lighting in hospital design. Optics and Laser Technology, 38 (4-6): 343-365.

## Appendix: Acknowledgments

### Key contributors and section editors

-  Eric Hind, Invited Expert 
-  John Kirkwood, CityMouse, Inc 
-  Rebecca Monteleone, The University of Toledo 
-  John Rochford, University of Massachusetts Medical School 
-  Lisa Seeman-Horwitz, Invited Expert 
###  Participants active in the Cognitive and Learning Disabilities Task Force at the time of publication 

  -  Leonard Beasley, CVS Pharmacy, Inc. 
  -  Rachael Bradley Montgomery, Library of Congress 
  -  Rain Breaw Michaels, Google LLC 
  -  Tiffany Burtin, Invited Expert 
  -  Deborah Dahl, Conversational Technologies 
  -  Jennifer Delisi, Invited Expert 
  -  E.A. Draffan, Global Symbols 
  -  Jeanne Erickson Cooley, TPGi 
  -  Eric Hind, Invited Expert 
  -  Rashmi Katakwar, Invited Expert 
  -  John Kirkwood, CityMouse, Inc 
  -  Andy Manea, Invited Expert 
  -  Jan McSorley, Invited Expert 
  -  Rebecca Monteleone, The University of Toledo 
  -  Abigail Ofer, Evinced Inc. 
  -  Justine Pascalides, Amazon 
  -  Ruoxi Ran, W3C 
  -  Julie Rawe, Understood.org 
  -  Charlotte Riggle, Amazon 
  -  John Rochford, University of Massachusetts Medical School 
  -  Janina Sajka, Invited Expert 
  -  Lisa Seeman-Horwitz, Invited Expert 
  -  Gareth Slinn, Invited Expert 
  -  David Swallow, TPGi