---
source: wai-website
path: pages/about/projects/wai-coop/paper102.html
type: general
---

Are Best Practices Best? Making Technical PDFs More Accessible - Submission for the WAI-CooP Project and the W3C APA symposium on Research and Development Questions in Digital AccessibilityThis position paper is a contribution to the symposium ["Shape the Future: Research and Development Questions in Digital Accessibility"](https://www.w3.org/WAI/about/projects/wai-coop/symposium1/). The content of this paper was not developed by the W3C Web Accessibility Initiative and does not necessarily represent the consensus view of its membership.
# Are Best Practices Best? Making Technical PDFs More Accessible

- Seth Polsley. Texas A&M University, [spolsley@tamu.edu](mailto:spolsley@tamu.edu)
- Amanda Lacy. Texas A&M University, [aklacy@tamu.edu](mailto:aklacy@tamu.edu)
- Tracy Hammond. Texas A&M University, [hammond@tamu.edu](mailto:hammond@tamu.edu)

## Keywords

accessible PDFs, conference guidelines, machine learning
## 1. Problem Addressed

Accessing technical information can be a significant challenge for those who have visual impairments. The Royal National Institute for the Blind identifies several key barriers for those who are blind, including access to technical notation and visual resources, difficulty interpreting visual concepts, exclusionary teaching methods, and more ([6](#cryer)). While some of these barriers may be unintentional, their impact is worsened by alarming rates of Braille illiteracy, since that is an important skill for comprehension of words and notation-based concepts like math ([1](#argyropoulos), [10](#massof), [15](#sauer)).

Inaccessible technical content continues to thrive in the most ubiquitous component of academia: research papers. One of the authors of this work is a blind graduate student with an advanced technical degree. A recent experience of writing and submitting a research paper to a top conference uncovered several issues in the way the academic community is approaching accessibility. Most major conferences have guidelines for creating accessible materials, but we followed those guidelines, which required a paid version of [Adobe Acrobat Pro](https://www.adobe.com/acrobat/acrobat-pro.html), only to find the resulting file was very difficult to use.

There were a couple reasons for this. First, the file was compiled using [Overleaf](https://www.overleaf.com/project), which does not produce a properly tagged PDF. Second, even though Acrobat Pro can add tagging after the fact, our preferred reader is Preview in Mac OS. As Preview does not fully support tagging, the requirement to produce a PDF with line numbers made the resulting file unreadable using Apple's VoiceOver software.

It led us to ask the questions: why should a blind researcher be unable to use their preferred reader for technical papers? Sighted researchers generally use any PDF tool they wish. More generally, we ask if the best practices are always best? Given that those with disability continue to be underrepresented in technical fields ([3](#bellman)), there seems to be a problem. We believe that practices, standards, and software limitations contribute to this problem, and we outline three key issues around these points.
## 2. Relevant background

A recent study found that a significant gap remains in employment rates between those with visual impairments or other disabilities as opposed to those who report having no disability ([12](#mcdonnall)). While schools and companies have been making strides to be more inclusive and promote diverse voices, underlying issues remain ([17](#swenor-2019)). One study suggested that young students who are blind are just as likely to want to pursue a technical degree as their peers, but a lack of access to resources and non-inclusive teaching methods can reduce their confidence and ultimately diminish their future prospects for such careers ([2](#beck-winchatz), [20](#villanueva)). Others point to the lack of developing Braille skills at a young age as negatively impacting literacy and learning ([15](#sauer), [16](#schroeder)).

Those who have a disability continue to fight barriers in technical fields. This includes lack of teacher awareness for providing materials and a general lack of access to resources ([20](#villanueva)), although a move to better teaching practices and universal design may help address this issue ([7](#elliot)). Studies have found a disparity in the awarding of grant funding for research by those with disability ([18](swenor-2020)). Combined with our own observations of attempting to navigate academic websites, it is understandable how individuals with a disability remain underrepresented in the scientific workforce ([3](#bellman), [8](#greenberg)).
## 3. Challenges

This is a complex topic with many associated challenges. The authors of this paper have encountered many issues with inaccessible websites and requirements that are accidentally exclusive. For this paper we focus specifically on access to technical materials in the form of research papers as PDFs. We break the problem down to address three key aspects based on our experiences:

1. Policy and practice regarding accessible research papers
2. Limitations in PDF authoring and reading software
3. The need for novel software tools to reduce clutter and improve access to resources

It is important to recognize that the landscape of accessible technologies is constantly changing, so while we hope these issues will mostly be resolved in the future, we focus on more immediate outcomes in the form of practical suggestions for updates to conference and journal policies. We then discuss the future aspects on limitations of current software and the need for better approaches.
## 4. Outcomes

Many guidelines for accessible PDFs rely on tagging ([4](#brady), [5](#caldwell)). Tagged PDFs are desirable, but in light of software limitations, it would be ideal if PDFs emphasized having a clear document structure instead of relying entirely on tagging. For example, two column layouts are more complex than single column layouts and may be difficult for screen readers to follow without tagging.

Figure 1 demonstrates these simple attributes on an axis of accessibility. It shows three sample PDF layouts with generic filler text, and they are aligned left to right, from inherently less accessible to more. The first sample uses a two column layout with line numbers. While it might be the most efficient for quick reviewing by sighted readers, it is likely to require tagging and need specific software for a blind reviewer. The second sample show a one column layout with line numbers, which makes scrolling easier for everyone but still must be tagged due to line numbers. The third sample shows a single column paper with no line numbers. We believe it to be the simplest and inherently most readable of the three.

 Figure 1: A sample of three PDF layouts sorted from left-to-right in terms of ease and accessibility. 

We recommend that conferences observe a few simple changes to their policies to reduce the risk of undermining their accessibility goals. First, embrace single column and non-numbered layouts. Alternatively, submission sites could provide a separate upload for this version of the paper. Second, in addition to collecting alternative text as submissions fields, encourage the use of more descriptive captions and in-text references. In our experience, many images would be more accessible if the authors focused on making the text description and caption more clear, rather than relying only on alt text. For example, authors should be encouraged to state numbers from tables and graphs where appropriate in text. Third, authors should try to explain their algorithms descriptively instead of only using technical notation.
## 5. Future perspectives

In an ideal case, everyone could use Adobe Acrobat Pro to create and read PDFs. Unfortunately, the software is only available as a paid solution, which is inherently inaccessible for those who have monetary constraints, and it may not be everyone's preferred PDF viewer. We use Apple's Preview. The lack of proper tagging support is an important accessibility issue and must be addressed by Apple, but this is not unique to Preview since many PDF viewers have limited tagging support.

Additionally, few alternatives exist to Adobe's software for creating tagged PDFs. Microsoft Word can, but LaTeX, which is widely used in technical fields, continues to create inaccessible PDFs, although there are efforts underway to address this limitation ( [13](#mittelbach)). Post-processors don't have access to the sophisticated algorithm Adobe uses for analyzing layout and assigning tags, and they usually only identify when tags and alt text are missing.

Even if all software supported taggingg, does it address every issue? We argue no. A tagged PDF can still have inaccessible math equations, distracting in-text citations, poor alt text, or other issues associated with the PDF format ([19](#turro)). Sighted individuals often skim over content, having trained themselves to ignore the visual clutter of details like line numbers unless needed. We propose leveraging intelligent interfaces and machine learning to create software to provide blind researchers more of these capabilities.

Researchers are already developing some of these ideas, including software to create audio representations of visual spaces ([9](#kruger)) and pushing for adoption of more extensible tagging in PDFs ([14](#moore)). Microsoft Word provides an option to automatically recommend alt text. We are working to develop a PDF post-processor to integrate several such features. First, our emphasis is on creating a published tagging algorithm. Second, we seek to reduce clutter by giving the option to remove attributes like line numbers. Third, we wish to provide a summary of text and, potentially, charts. Our goal is to promote the use of machine learning in assistive interfaces to make content more accessible for everyone.

In the meantime, we believe great progress can be made through practice. The Easy to Read and Plain Language criteria may be used as guidance for writing descriptions of figures and equations ([11](#matausch)). Standards should be extended to cover more technical material, as recommended by contemporary research ([21](#white)); for instance, sonification could be used as an alternative presentation of graphics. File uploads could encourage alternate versions of the same file, and conferences should request paper sources to generate custom outputs, such as HTML and MathML hybrids.
## References

1. V. S. Argyropoulos and A. C. Martos (2006) Braille Literacy Skills: An Analysis Of The Concept Of Spelling. Journal Of Visual Impairment And Blindness, 100(11), 676–686.
2. B. Beck-Winchatz and M. A. Riccobono (2008) Advancing Participation Of Blind Students In Science, Technology, Engineering, And Math. Advances In Space Research, 42(11), 1855–1858.
3. S. Bellman, S. Burgstahler, and E. H. Chudler (2018) Broadening Participation By Including More Individuals With Disabilities In Stem: Promising Practices From An Engineering Research Center. American Behavioral Scientist, 62 (5), 645–656.
4. E. Brady, Y. Zhong, and J. P. Bigham (2015) Creating Accessible Pdfs For Conference Proceedings. Proceedings Of The 12th International Web For All Conference, 1–4.
5. B. Caldwell, M. Cooper, L. Guarino-Reid, and G. Vanderheiden (2008) Techniques For Wcag 2.0. World Wide Web Consortium.
6. H. Cryer (2013) Teaching Stem Subjects To Blind And Partially Sighted Students: Literature Review And Resources. RNIB Centre For Accessible Information.
7. S. N. Elliott, R. J. Kettler, P. A. Beddow, and A. Kurz (2018) Handbook Of Accessible Instruction And Testing Practices: Issues, Innovations, And Applications. Springer.
8. E. E. Greenberg (2012) Overcoming Our Global Disability In The Workforce: Mediating The Dream. St. John's Law Review, 86, 579.
9. R. Kruger and L. Van Zijl (2014) Rendering Virtual Worlds In Audio And Text. Proceedings Of International Workshop On Massively Multiuser Virtual Environments, 1–2.
10. R. W. Massof (2009) The Role Of Braille In The Literacy Of Blind And Visually Impaired Children. Archives Of Ophthalmology, 127 (11), 1530–1531.
11. K. Matausch and A. Nietzio (2012) Easy-To-Read And Plain Language: Defining Criteria And Refining Rules. W3C WAI Symposium on Easy-to-Read on the Web.
12. M. C. McDonnall and Z. Sui (2019) Employment And Unemployment Rates Of People Who Are Blind Or Visually Impaired: Estimates From Multiple Sources. Journal Of Visual Impairment And Blindness, 113 (6), 481–492.
13. F. Mittelbach and C. Rowley (2020) Latex Tagged Pdf — A Blueprint For A Large Project. TUGBoat 41 (3), 292
14. R. Moore (2014) Pdf/a-3u As An Archival Format For Accessible Mathematics. In International Conference on Intelligent Computer Mathematics (pp. 184-199). Springer, Cham.
15. L. Sauer (2020) Mathematics For Visually Impaired Students: Increasing Accessibility Of Mathematics Resources With Latex And Nemeth Mathspeak.
16. F. Schroeder (1989) Literacy: The Key To Opportunity. Journal Of Visual Impairment And Blindness, 83(6), 290–293.
17. B. Swenor and L. M. Meeks (2019) Disability Inclusion—moving Beyond Mission Statements. New England Journal Of Medicine, 380 (22), 2089–2091.
18. B. Swenor, B. Munoz, and L. M. Meeks, (2020) A Decade Of Decline: Grant Funding For Researchers With Disabilities 2008 To 2018. Plos One, 15 (3), E0228686.
19. M. R. Turro (2008) Are Pdf Documents Accessible? Information Technology And Libraries, 27(3), 25–43.
20. I. Villanueva and M. Di Stefano (2017) Narrative Inquiry On The Teaching Of Stem To Blind High School Students. Education Sciences, 7(4), 89.
21. J. J. White (2021) Making Scientific And Technical Materials Pervasively Accessible. Journal of Science Education for Students with Disabilities, 24(1), 1-19.