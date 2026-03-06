---
source: dpub-metadata
path: snapshots/Jan2015/Overview.html
type: general
---

DPUB IG Metadata Task Force Report 

[](http://www.w3.org/)
# DPUB IG Metadata Task Force Report

## W3C Interest Group Note 08 January 2015

**This version:**
: [http://www.w3.org/TR/2015/NOTE-dpub-metadata-20150108/](http://www.w3.org/TR/2015/NOTE-dpub-metadata-20150108/)

**Latest published version:**
: [http://www.w3.org/TR/dpub-metadata/](http://www.w3.org/TR/dpub-metadata/)

**Latest editor's draft:**
: [http://w3c.github.io/dpub-metadata/](http://w3c.github.io/dpub-metadata/)

**Editors:**
: Bill Kasdorf, [BISG](http://www.hbgusa.com), [bkasdorf@apexcovantage.com](mailto:bkasdorf@apexcovantage.com)
: Madi Solomon, [Pearson Plc.](http://www.pearson.com), [madi.solomon@pearson.com](mailto:madi.solomon@pearson.com)
: [Ivan Herman](http://www.w3.org/People/Ivan/), [W3C](http://www.w3.org), [ivan@w3.org](mailto:ivan@w3.org)

**Repository:**
: [ Github Repository ](https://github.com/w3c/dpub-metadata)

 This document is also available in this non-normative format: [EPUB](dpub-metadata.epub)

[Copyright](http://www.w3.org/Consortium/Legal/ipr-notice#Copyright) © 2014-2015 [W3C](http://www.w3.org/)® ([MIT](http://www.csail.mit.edu/), [ERCIM](http://www.ercim.eu/), [Keio](http://www.keio.ac.jp/), [Beihang](http://ev.buaa.edu.cn/)), All Rights Reserved. W3C[liability](http://www.w3.org/Consortium/Legal/ipr-notice#Legal_Disclaimer), [trademark](http://www.w3.org/Consortium/Legal/ipr-notice#W3C_Trademarks) and [document use](http://www.w3.org/Consortium/Legal/copyright-documents) rules apply. 
## Abstract

 The Metadata Task Force of the DPUB IG found, through extensive interviews with representatives of various sectors and roles within the publishing ecosystem, that there are numerous pain points for publishers with regard to metadata but that these pain points are largely not due to deficiencies in the Open Web Platform. Instead, there is a widespread lack of understanding or implementation of the technologies that the OWP already makes available for addressing most of the issues raised. However, some of the very technologies that are little used or understood in most sectors of publishing are widely used and understood in certain other sectors (e.g., scientific publishing, libraries). Priorities that have emerged are the need for better understanding of the importance of expressing identifiers as URIs; the need for much more widespread use of RDF and its various serializations throughout the publishing ecosystem; and the need to develop a truly interoperable, cross-sector specification for the conveyance of rights metadata (while remaining agnostic as to the sector-specific vocabularies for the expression of rights). This Note documents in detail the issues that were raised; provides examples of available RDF educational resources at various levels, from the very technical to non-technical and introductory; and lists important identifiers used in the publishing ecosystem, documenting which of them are expressed as URIs, and in what sectors and contexts. It recommends that while little new technology is called for, the W3C is in a unique position to bridge today's currently siloed metadata practices to help facilitate truly cross-sector exchange of interoperable metadata. This Note is thus intended to provide background and a context in which concrete work, whether by this Task Force or elsewhere within the W3C, may be undertaken. 
## Status of This Document

*This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C publications and the latest revision of this technical report can be found in the [W3C technical reports index](http://www.w3.org/TR/) at http://www.w3.org/TR/.*

*This is a work in progress. No section should be considered final, and the absence of any content does not imply that such content is out of scope, or may not appear in the future. If you feel something should be covered here, tell us!*

 This document was published by the [Digital Publishing Interest Group](http://www.w3.org/dpub/IG/) as an Interest Group Note. If you wish to make comments regarding this document, please send them to [public-digipub@w3.org](mailto:public-digipub@w3.org) ([subscribe](mailto:public-digipub-request@w3.org?subject=subscribe), [archives](http://lists.w3.org/Archives/Public/public-digipub/)). All comments are welcome. 

 Publication as an Interest Group Note does not imply endorsement by the W3C Membership. This is a draft document and may be updated, replaced or obsoleted by other documents at any time. It is inappropriate to cite this document as other than work in progress. 

 The disclosure obligations of the Participants of this group are described in the [charter](http://www.w3.org/2004/01/pp-impl/64149/status). 

This document is governed by the [1 August 2014 W3C Process Document](http://www.w3.org/2014/Process-20140801/). 
## Table of Contents

- [1.  Overview ](#overview)

  - [1.1 Recommendations for Further Work at W3C](#recommendations-for-further-work-at-w3c)

- [2.  Background: Interviews ](#background-interviews)

  - [2.1  Primary Observations ](#primary-observations)
  - [2.2  Important Themes ](#important-themes)

- [A. Acronyms and Terms Used in the Report](#acronyms-and-terms-used-in-the-report)
- [B. List of Some Identifiers for the Publishing Industry](#list_identifiers)
- [C. List of Some RDF/RDFa Outreach Documents](#list_docs)
- [D.  Footnotes ](#footnotes)
- [E.  The Interviews ](interviews.html)

## 1.  Overview 

 Publishers use metadata in three fundamentally different ways: 

-  Metadata that is incorporated within a publication (e.g., an EPUB, a website). 
-  Metadata that is separate from the publication or publications it describes (e.g., the periodic "metadata feeds" that publishers provide to the supply chain). 
-  Metadata that is incorporated in systems designed to provide information about publications (e.g., a publisher’s, retailer’s, aggregator’s, or library's website). 

 While in many cases metadata is in a system or a form outside of the Web and uses technologies outside of the Open Web Platform (OWP), such as databases, repositories, authoring and formatting software, and proprietary aggregation and dissemination platforms, OWP technologies are increasingly becoming essential to all aspects of the publishing process (including modern versions of all those mentioned). 

 The Metadata Task Force of the W3C Digital Publishing Interest Group (DPUB IG) was formed to identify ways in which the W3C could help address problems publishers currently have with regard to metadata. In its discovery phase, the TF found the following fundamental issues to be commonly regarded as "pain points" by publishers: 

- *Granularity:* The need to associate metadata with arbitrarily granular units of content, rather than simply at the publication level. 
- *Complexity:* The profusion of identifiers and metadata vocabularies is confusing and difficult to master. 
- *Difficulty:* There are few systems or tools that enable metadata to be provided at appropriate stages of the workflow by non-technical people. 
- *Futility:* Even when rich metadata is provided, it often isn't used by the systems disseminating or displaying the publications. 

 Although each sector of publishing has problems with metadata in its own ways, the causes of these problems fall into two major categories: 

-  Problems addressable by refinements to the Open Web Platform. 
-  Lack of implementation, and even understanding, of existing features of the OWP on the part of publishers and others in the publishing supply chain. 

 In its initial exploration of these issues, the [Metadata Task Force](https://www.w3.org/dpub/IG/wiki/Task_Forces/Metadata) of the [W3C Digital Publishing Interest Group](https://www.w3.org/dpub/IG/wiki/Main_Page) found that the vast majority of difficulties that publishers of all types have in implementing metadata more effectively are in the second category. In most cases, the OWP already has features that address these issues, if used properly by publishers and implemented properly in systems that create, disseminate, and display those publications (e.g., expressing identifiers as URIs, using RDF and RDFa, etc.). In other cases, ongoing work by the W3C will likely provide solutions or essential components to solutions (e.g., the work of the [Web Annotations WG](http://www.w3.org/annotation/) is closely related to the need to address arbitrarily granular units of content). Example 1[CrossRef](#dfn-crossref)—which provides (among other services) cross-publisher linking from citations to cited publications using the [DOI](#dfn-doi) (the identifier that has become fundamental to the scholarly publishing ecosystem)—has for some time recommended that DOIs always be expressed in the form of a URI. However, this is inconsistently done because of the lack of understanding of the URI by publishers and other participants in the publishing ecosystem. In addition, there are a large number of existing published DOIs that are expressed in the previously recommended format, which was not a URI. Example 2[ISBN](#dfn-isbn)s—the primary product identifier for books—can also be expressed as a URI. Better understanding of the URI and how to use it would be an important step in the improvement of metadata implementation within Web content and systems. For several years, there has been a specification known as "ISBN-A," which is an actionable ISBN built on a DOI and expressed as a URI. Nevertheless, the ISBN-A is rarely used and is little understood. The ISBN specification has recently been updated, and its new documentation describes the ISBN-A, which may serve to raise its profile. Example 3 Many publishers who lament the lack of ability to describe their content at a very granular level are unaware of, or have only a vague understanding of, RDF and RDFa, and these technologies are seldom implemented in the systems used for the discovery and dissemination of publications. Better understanding of RDF and RDFa across the publishing ecosystem could promote the use of a technology that is currently significantly underutilized. 
### 1.1 Recommendations for Further Work at W3C

 The [Metadata Task Force of the W3C Digital Publishing Interest Group](https://www.w3.org/dpub/IG/wiki/Task_Forces/Metadata) has developed the following general and specific recommendations to the W3C with regard to the use of metadata within the OWP. 

- **Focus on enabling and facilitating the use of existing vocabularies rather than creating new ones.** The vocabularies needed by different types of publishers vary tremendously, and in order to be effective they tend to be highly specific to certain disciplines, use cases, or sectors. A great number of these vocabularies already exist and are in wide use within the communities they were designed to serve. The role of the W3C should be to provide means to enable publishers and others in the publishing ecosystem—particularly those who develop systems used by publishers and their partners and customers to create, manage, disseminate, and access publications—to efficiently and effectively use those vocabularies in the three modes described at the beginning of this section: within a publication, in a separate document associated with a publication, or in systems that provide information about publications. 

*Specific recommendation:* The W3C should collaborate with [BISG](#dfn-bisg), the Book Industry Study Group; [EDItEUR](#dfn-editeur), the international organization responsible for [ONIX](#dfn-onix), the standard messaging format for dissemimation of book supply chain metadata; [schema.org](#dfn-schema.org), which provides the most commonly used means of embedding metadata in web content; and other appropriate parties internationally to develop optimal ways for book publishers to embed appropriate and useful metadata in Web content based on the well known and widely implemented [ONIX](#dfn-onix) model. The [BISG](#dfn-bisg) has already formed a Working Group to address this issue from the point of view of its US constituency, and that WG is chaired by the Executive Director of [EDItEUR](#dfn-editeur), who can ensure that the resulting recommendations are globally applicable. The W3C is uniquely positioned to be a key partner to all of these organizations, providing the foundational technologies on which much of their work is based. It could serve a valuable role in facilitating collaboration internationally and addressing any technological limitations revealed in the course of that collaboration so that solutions are truly global and interoperable.
- **Educate publishers and their partners on how best to use existing features of the OWP.** While technical specifications, sometimes supplemented by primers, are already provided on such features by the W3C and the community at large, these are often targeted at technical users. There is a need for much simpler, more user-friendly documentation aimed at non-technical people within the publishing ecosystem. There is also a need for much more aggressive dissemination of this information throughout the publishing ecosystem to demystify these features of the OWP and encourage their broad and proper use both by creators and recipients of metadata. 

*Specific recommendation:* Focus initially on encouraging proper understanding and use of URIs and of RDF/RDFa. To this end, the Metadata Task Force developed two lists:

  - An extensive (though by no means exhaustive) list of identifiers used in publishing (see Appendix [B.List of Some Identifiers for the Publishing Industry](#list_identifiers)), documenting those that are recommended to be expressed as URIs. (The focus was on open, non-proprietary identifiers; in addition, there are many proprietary identifiers that may be expressed as URIs but were considered out of scope for this list.) It is clear from this research that in fact a great many identifiers either are or can be expressed as URIs. Within specific domains—typically those whose content is mostly online and whose constituents depend on the web for their work—identifiers are in fact commonly expressed as URIs. Within other domains—typically those whose content is not generally online, such as trade book publishers—identifiers are seldom expressed as URIs. It is the recommendation of the Metadata Task Force that the W3C reach out to organizations representing domains not commonly using URIs for identifiers to help them educate their members. It is through such organizations as the BISG, BIC, and EDItEUR (the book publishing supply chain), IDEAlliance (magazine publishers), and SSP and STM (scholarly publishing) that such education can most effectively be done.
  - A list of a variety of resources available that document or explain RDF and related semantic technologies (see Appendix [C.List of Some RDF/RDFa Outreach Documents](#list_docs)). Again, this is *not* an exhaustive list; instead, it was developed to show that there are indeed a variety of resources—some targeted at developers and other technical people, but others specifically targeted at non-technical people—that serve these purposes. Most of these have been developed within a certain domain (e.g., libraries, magazine publishers, news organizations) and are virtually unknown outside that domain. As is the case with URIs mentioned above, the W3C is ideally positioned to serve as a clearinghouse or hub for such information, as well as to serve as an authoritative resource to vet such publications for accuracy.

- **Work to help facilitate the association of rights metadata with content.** While various sectors of publishing—specifically, trade book publishers, educational publishers, scholarly/STM publishers, magazine publishers, and news organizations—have different priorities, different needs, and different vocabularies for the expression of rights information, they share a need to be able to communicate that metadata in an interoperable way, at an arbitrarily granular level, in web-based content. For example, the ODRL Community Group has developed the Open Digital Rights Language, which is currently in draft form as version 2.1, but this is not a W3C Recommendation nor on a Recommendation track. The IDEAlliance is working on the development of rights metadata for the magazine publishing industry, and intends to base it on ODRL. The BISG has developed a rights vocabulary for the book publishing industry. In today's web-based world, previously siloed content now spans domains: for example, a single educational resource could use a chapter from a book, an image from a scholarly journal, a video from the entertainment industry, an article from a magazine, and a blog or podcast from a news organization. Its need to manage the rights information for all those components is crucial, and the ability for those separate organizations to both manage the rights offered for their content and gain income from its use is compelling. It would be beneficial to the publishing ecosystem as a whole if a canonical, interoperable standard were available for the expression of such rights metadata that would span or undergird such domain-specific vocabularies. 

## 2.  Background: Interviews 

 In order to assess the “pain points” with regard to metadata for publishers, the co-leaders of the task force, Madi Solomon of Pearson and Bill Kasdorf of Apex, conducted a number of interviews in 2014 with publishers, service providers, and representatives from related organizations. The inverviews themeselves are available in a [separate document](interviews.html). 

 The interviewees were selected to provide insight from a variety of perspectives, and were individuals known to the interviewers to be knowledgeable and authoritative within their spheres. Ms. Solomon took a “vertical” approach, interviewing a broad range of individuals within Pearson, a large global educational publisher. Mr. Kasdorf took a “horizontal” approach, interviewing experts from diverse types of publishing (book, journal, magazine, and news) and representing diverse roles within the digital publishing ecosystem (publishers, metadata service providers, consultants, and representatives from other organizations that are addressing the issue of metadata in publishing). 

 The interview strategy was to conduct casual, open-ended interviews with a single individual without an agenda or a prepared set of questions. The reason for this strategy was to avoid steering the discussion in particular directions. Instead, in this initial phase, the goal was to elicit what each interviewer would perceive as the key issues and pain points with regard to metadata from their own point of view. Thus the interviews deliberately did not focus on the issue of what the W3C could do—and what changes could be made to the Open Web Platform to address them. Instead, the interviews stayed on the general level. Since many of the interviewees were not technical, framing the discussion in too technical a manner would have impeded the ability to obtain authentic responses. As expected, few of the interviewees felt able to identify specific “pain points” with regard to the OWP. They spoke instead of general issues of concern to them in their work. The hope was that with an understanding of these issues and pain points, the DPUB IG could then assess where the W3C and the OWP could potentially help address them—and could avoid addressing theoretical technical issues that might not in fact align with publishers’ priorities. 

 While the published interview reports cited above will provide the best understanding of both the common themes and diverse perspectives revealed by the interviews, this report attempts to summarize key observations and offer initial recommendations for subsequent strategies. 
### 2.1  Primary Observations 

 If there is a single overarching lesson revealed by these interviews, it is that the issues with regard to metadata seen as priorities for publishers and their clients and partners differ significantly between publishing sectors (although they all share all of these issues to some extent). 

- *Trade book publishers are primarily concerned with discovery:* providing metadata to the supply chain that will attract readers to their books and result in increased sales. It was observed that at the present time book content itself is not typically online; it is available digitally only as products (e.g., EPUB), and typically only at the title (book) level, and the metadata regarding those products (primarily in [ONIX](#dfn-onix)) is created, maintained, and disseminated independently of the products themselves. 
- *Educational publishers see metadata primarily in the context of asset and content management:* the identification and characterization of granular components of content within a large repository of content in order to facilitate the creation of publications, the delivery of content in “chunks,” the repurposing of content to create new editions and new products, the ability to guide students and teachers to highly targeted components of content, and the ability manage both rights and permissions associated with those components of content. The ability to personalize content to individual students, the ability to associate learning objectives with arbitrarily granular components of content, and the ability to monitor and assess the use of content by students and the learning outcomes that result are all key metadata priorities for educational publishers. 
- *Scholarly publishers often perceive metadata as a “solved problem”:* while none would assert that the current situation is perfect, the standards-based consensus in the scholarly publishing world—consisting of nearly universal participation in [CrossRef](#dfn-crossref) and CCC (the Copyright Clearance Center), the ubiquitous use of the [JATS](#dfn-jats) XML model[1](#_ftn2) for markup and metadata, and the reliance upon the [DOI](#dfn-doi) as a persistent, actionable identifier—initially for journal articles but now increasingly for book chapters and components, reference content, conference proceedings, and other publications, as well as the data sets that support research)—has enabled the development a rich ecosystem of services and platforms that has made the Web the primary mode of publication, dissemination, and access for scholarly content. It has also led to the development of other standards—such as [ORCID](#dfn-orcid), the Open Researcher and Contributor ID, and [FundRef](#dfn-fundref), a system for making public the funders of research—that continually refine the sophistication and utility of metadata in the scholarly publishing world, solving what were previously significant pain points (e.g., disambiguating contributor identities, revealing potential conflicts of interest or reliably documenting the absence of such conflicts). However, it is increasingly being recognised among scholarly and STM publishers that while they somewhat uniquely enjoy a common model (JATS) that accommodates extensive metadata, the lack of consistency in the implementation and use of that metadata is indeed a problem. 
- *Magazine publishers and news organizations are currently focused on rights metadata:* the rapid shift to the Web as a source of news, entertainment, and information has created an urgent need to identify the owners of content and the rights associated with very granular components of content-both the rights that apply broadly to a particular unit of content (e.g., copyright) and the usage rights conveyed by the rightsholder to specific parties, in specific contexts, for specific purposes, and in specific modes. While there are well established metadata models in each of these areas—[PRISM](#dfn-prism) is a very rich metadata framework virtually universal in the magazine world, and standards such as [IPTC](#dfn-iptc) photo and media metadata, [rNews](#dfn-rnews), [newsML](#dfn-newsml), and [schema.org](#dfn-schema.org) are widely used by news organizations—standards bodies in both of these areas (IDEAlliance for magazines and [IPTC](#dfn-iptc) for news) are each actively working on developing and refining rights metadata models. 

 While all of these issues—discovery via subject metadata and other metadata characterizing content and products, management of content via metadata, development and participation of cross-publisher platforms and services via metadata, and the communication of rights via metadata—cross all sectors of publishing, it is clear from the interviews that the priorities in distinct sectors diverge significantly. 

 Another major theme heard in virtually all of the interviews was that metadata is “too complicated.” Book publishers, for example, recognize that [ONIX](#dfn-onix) is the standard way to communicate supply chain metadata; as such, it is an extremely rich, complex, and useful standard. Similarly, the [BISAC](#dfn-bisac) standard is a rich vocabulary used in the US for subject classification; there are similar such standards in most other countries or regions, and also a new global standard, Thema. While publishers recognize the value of these standards, they often characterize them as “too hard”; yet when pressed for what an individual publisher needs to communicate (to the supply chain, or about the subjects of its books), they often wind up asking for more complexity. (E.g., a U.S. publisher may want to describe a book as being about “the Battle of the Bulge, within the topic “World War II” which itself is in the category of military history; this can be done with [BISAC](#dfn-bisac) but not with [Thema](#dfn-thema).) The truth is that these systems are complex because what they are designed to do is complex. The desire for an “ONIX Lite” expressed by several interviewees may prove to be unrealistic, because a significantly simpler model would be significantly less expressive. 

 Another common theme was that in too many cases metadata may exist—or may potentially exist, if applied to a given publication—but it often “doesn’t do anything.” It is very frustrating to users if it is the case—or even if it is their perception—that going the work to adding metadata is futile because systems are not seen as using it. (This is of course true of some types of metadata but not others: clearly trade publishers know how their [ONIX](#dfn-onix) metadata is used by the supply chain, and scholarly publishers know how their [CrossRef](#dfn-crossref) metadata is used for citation linking.) This particularly surfaced in the context of the Pearson interviews because complex educational content is created by a vast team of participants, each of whom may have the ability to provide some aspect of metadata but most of whom have no clear understanding of how to do so, no systems to enable to do that consistently, and no faith that if they “go to all that work,” it will actually be used for any purpose downstream. 

 In thinking about metadata, it is important to distinguish between metadata that is incorporated within a publication (an EPUB, a website); metadata that is separate from the publication or publications it describes (e.g., [ONIX](#dfn-onix), which can continually change over time without requiring the publications it communicates metadata about to be altered); and metadata that is incorporated in systems designed to provide information about publications (e.g., a publisher’s, retailer’s, or aggregator’s website). 

 And finally, it should be noted that an important theme that *did not* emerge from the interviews was the importance of accessibility. Revealing this was one of the benefits of the interview strategy of not asking leading questions: when anybody is asked if accessibility is an important issue, they will almost always say it is. So it is particularly—and lamentably—of note that none of the interviewees mentioned accessibility as a priority issue with regard to metadata. 
### 2.2  Important Themes 

 The key themes of the interviews conducted by Mr. Kasdorf are summarized in the following appendix. They are the following: 

- Complexity
- Inconsistency
- Sacrificing Richness for Simplicity
- ONIX vs. Subject Metadata
- Few Books are Online Anyway
- Discovery (AKA Marketing) is the Priority
- Identifiers, Identifiers, Identifiers
- And Now for Something Completely Different: News

 Please see the [summary on the group’s wiki page](https://www.w3.org/dpub/IG/wiki/Task_Forces/Metadata#Phase_1_Strategy) for a discussion of these themes, including important comments by members of the DPUB IG. 

 The key themes of the interviews conducted by Ms. Solomon are summarized as follows: 

- Governance
- Rights
- Flow
- Lack of Skills
- Lack of Authority
- Standards
- Inconsistency
- Lack of Incentives
- Need for Learning Objectives
- More Education and Guidance

 Please see Ms. Solomon’s report in the [interview document](interviews.html#vertical) for a more detailed discussion of these themes. 
## A. Acronyms and Terms Used in the Report

- BIBFRAME: is a proposed successor to [MARC](#dfn-marc), mainly developed and promoted by the Library of Congress and Virginia Tech.
- BISAC: Book Industry Standards and Communications, [`https://www.bisg.org/complete-bisac-subject-headings-2013-edition`](https://www.bisg.org/complete-bisac-subject-headings-2013-edition)
- BISG: Book Industry Study Group, [`http://www.bisg.org`](http://www.bisg.org)
- CrossMark: identification service from [CrossRef](#dfn-crossref), [`http://www.crossref.org/crossmark/`](http://www.crossref.org/crossmark/)
- CrossRef: association of scholarly publishers that develops shared infrastructure to support more effective scholarly communications, [`http://www.crossref.org`](http://www.crossref.org)
- Dewey: Dewey Decimal Classification (or Dewey Decimal System) used mainly by libraries, [`http://www.oclc.org/dewey.en.html`](http://www.oclc.org/dewey.en.html)
- EDI: Electronic Data Interchange []()
- DOI: Digital Object Identifier, [`http://www.doi.org`](http://www.doi.org)
- EDItEUR: international group coordinating development of the standards infrastructure for electronic commerce in the book, e-book and serials sectors, [`http://www.editeur.org`](http://www.editeur.org)
- Fundref: provides a standard way to report funding sources for published scholarly research, [`http://www.crossref.org/fundref/`](http://www.crossref.org/fundref/)
- GS1: international not-for-profit association that develops and maintains standards for supply and demand chains across multiple sectors, [`http://www.gs1.org`](http://www.gs1.org)
- ICEDIS: EDItEUR’s special interest group for subscriptions, serials and library supply, [`http://www.editeur.org/131/Overview/`](http://www.editeur.org/131/Overview/)
- IPTC: International Press and Telecommunications Council, [`http://www.iptc.org`](http://www.iptc.org)
- IPTC 7901: text transmission format, [`http://www.iptc.org/site/News_Exchange_Formats/IPTC_7901/`](http://www.iptc.org/site/News_Exchange_Formats/IPTC_7901/)
- IIM: Information Interchange Model, [`http://www.iptc.org/cms/site/index.html?channel=CH0108`](http://www.iptc.org/cms/site/index.html?channel=CH0108)
- ISBN: International Standard Book Number, [`http://www.isbn-international.org/`](http://www.isbn-international.org/)
- ISNI: International Standard Name Identifier, [`http://www.isni.org`](http://www.isni.org)
- ISSN: International identifier for serials and other continuing resources, in the electronic and print world, [`http://www.issn.org`](http://www.issn.org)
- JATS: Journal Article Tag Suite, [`http://jats.nlm.nih.gov`](http://jats.nlm.nih.gov)
- MARC (usually referring to MARC 21): MAchine-Readable Cataloging, [`http://www.loc.gov/marc/bibliographic/ecbdhome.html`](http://www.loc.gov/marc/bibliographic/ecbdhome.html)
- NewsML: an XML standard designed to provide a media-independent, structural framework for multi-media news, [`http://www.newsml.org/`](http://www.newsml.org/)
- NISO: National Information Standards Organization, [`http://www.niso.org/`](http://www.niso.org/)
- ODRL: Open Digital Rights Language, [`http://www.w3.org/community/odrl/two/model/`](http://www.w3.org/community/odrl/two/model/)
- ONIX (usually referring to ONIX for Books in this document): international standard for representing and communicating book industry product information in electronic form, [`http://www.editeur.org/11/Books/`](http://www.editeur.org/11/Books/)
- ONIX-PC: a complement to ONIX for Books that is currently mainly oriented to journals, [`http://www.editeur.org/126/ONIX-PC/`](http://www.editeur.org/126/ONIX-PC/)
- ORCID: Open Researcher and Contributor ID, [`http://orcid.org/`](http://orcid.org/)
- PRISM: Publishing Requirements for Industry Standard Metadata, [`http://www.idealliance.org/specifications/prism-metadata-initiative/prism`](http://www.idealliance.org/specifications/prism-metadata-initiative/prism)
- RFID: Radio-frequency identification
- RDFa: specification to express RDF data in HTML, [`http://rdfa.info`](http://rdfa.info)
- RightsML: IPTC's Rights Expression Language for the media industry, [`http://www.iptc.org/site/RightsML/`](http://www.iptc.org/site/RightsML/)
- rNews: an IPTC vocabulary for using semantic markup to annotate news-specific metadata in HTML documents, [`http://dev.iptc.org/rNews`](http://dev.iptc.org/rNews)
- schema.org: initiative to create and support a common set of schemas for structured data markup on web pages, [`http://schema.org`](http://schema.org)
- SKOS: Simple Knowledge Organization System, [`http://www.w3.org/2004/02/skos/`](http://www.w3.org/2004/02/skos/)
- STEM: Science, Technology, Education, and Medical (publishing)
- STM: Science, Technology, and Medical (publishing)
- Thema: subject category scheme for a global book trade, [`http://www.editeur.org/151/Thema/`](http://www.editeur.org/151/Thema/)
- TOC: Table of Contents
- UPC: Universal Product Code
- XMP: Extensible Metadata Platform, [`http://partners.adobe.com/public/developer/en/xmp/sdk/XMPspecification.pdf`](http://partners.adobe.com/public/developer/en/xmp/sdk/XMPspecification.pdf)

## B. List of Some Identifiers for the Publishing Industry

(See also [BISG’s Guide to Identifiers](https://www.bisg.org/guide-identifiers-0).) 

|List of Identifiers Used by the Publishing Industry  Category  |  Identifier  |  URI/URN Example (if defined)  |  Authority  |  Resolution result  |
|---|
|
|
|
|
|
|
|
|
|
|

|
|
|
|
|

|
|
|
|
|
|
|
|
|
|  Creator/Contributor  | [IPI—Interested Parties Information](http://www.ipisystem.org/SUISASITES/IPI/ipipublic.nsf/pages/index1) |  | [International Confederation of Societies of Authors and Composers (CISAC)](http://www.cisac.org/) |  |  Creator/Contributor  | [ISNI—International Standard Name Identifier](http://isni.org/how-isni-works) |  http://isni.org/isni/0000000134596488  | [ISNI Registration Authority, ISO](http://isni.org). Current Registries include Bowker and Ringgold  |  ISNI record  |  Creator/Contributor  | [ORCID—Open Researcher and Contributor ID](http://orcid.org/about/what-is-orcid) |  http://orcid.org/0000-0002-1825-0097  | [ORCID.org](http://orcid.org) |  ORCID servers  |  Creator/Contributor  | [DAI—Digital Author ID](https://www.surf.nl/en/themes/research/research-information/digital-author-identifier-dai/digital-author-identifier-dai.html) |  | [SURF](https://www.surf.nl/en) |  |  Creator/Contributor  | [Lattes Platform](http://lattes.cnpq.br) |  |  Brazilian Government  |  |  Creator/Contributor  | [Deutsche Biographie](http://www.deutsche-biographie.de) |  http://data.deutsche-biographie.de/sfz26859  | [Historischen Kommission](http://www.historischekommission-muenchen.de/) of the “Bayerischen Akademie der Wissenschaften”  |  RDF description  |  Creator/Contributor  | [CERL Thesaurus](http://thesaurus.cerl.org) |  http://thesaurus.cerl.org/record/cnp01379452  | [Consortium of European Research Libraries (CERL)](http://www.cerl.org) |  resolves to human HTML description; RDF serializations available.  |  Creator/Contributor  | [VIAF—Virtual International Authority File](http://viaf.org) |  http://viaf.org/viaf/10179357  | [OCLC](http://oclc.org) |  HTML or RDF serialization (content negotiation?)  |  Work  | [DOI—Digital Object Identifer](http://www.doi.org) |  http://dx.doi.org/10.1007/1-4020-4466-6  | [International DOI Foundation](http://www.doi.org) |  Registerd digital object.  |  Work (not really)  | [LoC—Library of Congress Control No. (LCCN)](http://www.loc.gov/publish/pcn/) |  http://lccn.loc.gov/2003556443 http://lccn.loc.gov/sh2007001751  | [Library of Congress](http://www.loc.gov) (LoC)  |  Metadata, e.g., MARC or MODS/MADS record  |  Work  | [ISRC—International Standard Recording Code](http://isrc.ifpi.org/en/) |  | [National ISRC Agencies](http://isrc.ifpi.org/en/contact/national-agency-contacts) |  |  Work  | [ISTC—International Standard Text Code](http://www.istc-international.org) |  | [ISTC Agencies](http://www.istc-international.org/html/registration.aspx) |  |  Product & Unit  | [EPC—Electronic Product Code](http://www.gs1.org/gsmp/kc/epcglobal/tds) |  urn:epc:id:sgtin:978817525.0766.999999999999  | [GS1](http://www.gs1.org) |  |  Product & Unit  | [GTIN—Global Trade Item Number](http://www.gtin.info) |  | [GS1](http://www.gs1.org) |  |  Product & Unit  | [ISBN—International Standard Book Number](https://www.isbn-international.org) |  urn:isbn:978-952-10-9981-6 http://urn.fi/URN:ISBN:978-952-10-9981-6  | [International ISBN Agencies](https://www.isbn-international.org) |  |  Product & Unit  | [ISMN—International Standard Music Number](http://www.ismn-international.org/whatis.html) |  | [ISMN agencies](http://www.ismn-international.org/howtoget.html) |  |  Product & Unit  | [ISSN—International Standards Serial Number](http://www.issn.org/) |  | [ISSN Agencies](http://www.issn.org/the-centre-and-the-network/members-countries/the-issn-network-today/) |  |  Product & Unit  | [EAN–International Article Number](http://www.officialeancode.com/barcode-book.html) |  | [Bookwire](http://www.bookwire.com) |  Redirection to bib manifestation (in RDF, using schema.org semantics).  |  Library (work metadata like LCCN)  | [OLID—Open Library ID](https://openlibrary.org) |  https://openlibrary.org/books/OL17870452M/  | [Open Library](https://openlibrary.org) (Internet Archive)  |  HTML, RDF, JSON  |  Library (Item)  | [ARK—Archival Resource Key Identifier](https://wiki.ucop.edu/display/Curation/ARK) |  http://ark.cdlib.org/ark:/13030/tf5p30086k http://hdl.handle.net/2027/uiuo.ark:/13960/t7np24670  | [ARK Name Assigning Authorities, California Digital Library (CDL)](http://www.cdlib.org/uc3/naan_table.html) |  Object or description; servicing entity is part of the URI  |  Distribution  | [GLN—Global Location Number](http://www.gs1.org/barcodes/technical/idkeys/gln) |  | [GS1](http://www.gs1.org) |  |  Distribution  | [SAN—Standard Address Number](http://www.niso.org/apps/group_public/project/details.php?project_id=54) |  | [R.R. Bowker](http://www.bowker.com) |  |  Distribution  | [SSCC—Serial Shipping Container Code](http://www.gs1.org/barcodes/technical/idkeys/sscc) |  | [GS1](http://www.gs1.org) |  |  Discovery  | [ISLI—International Standard Link Identifier](http://www.iso.org/iso/catalogue_detail.htm?csnumber=59560) |  | [ISO](http://www.iso.org) |  Identifies link between two entities and the nature of the link; Under development  |  Work  | [NOID—Nice Opaque Identifiers](https://wiki.ucop.edu/display/Curation/NOID) |  Need to be combined with an ARK/HDL to be expressed as an URI http://ark.cdlib.org/ark:/13030/tf5p30086k  | [California Digital Library](http://www.cdlib.org) |  Creates an opaque object identifier known as a NOID  |
## C. List of Some RDF/RDFa Outreach Documents

(See also [W3C’s list on Semantic Web related books](https://www.w3.org/2001/sw/wiki/Books).) 

| List of RDF and RDFa related outreach documents.   Title  |  Targeted sector  |  Technical level  |  Date created or updated  |  Free and open?  |
|---|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
| [RDF 1.1 Concepts and Abstract Syntax](http://www.w3.org/TR/rdf11-concepts/) |  Tech  |  High  |  2014-02-25  |  Yes  | [RDF 1.1 Primer](http://www.w3.org/TR/rdf11-primer/) |  General  |  Intermediate  |  2014-06-24  |  Yes  | [RDFa 1.1 Primer](http://www.w3.org/TR/rdfa-primer/) |  Tech  |  Intermediate  |  2014-08-22  |  Yes  | [Linked Data: Evolving the Web into a Global Data Space](http://linkeddatabook.com/editions/1.0/), Tom Heath and Christian Bizer, Morgan & Claypool Publishers (2011), ISBN: 9781608454310  |  Tech  |  High  |  2011  |  Yes, in HTML format  | [A Semantic Web Primer, (Third Edition)](http://www.worldcat.org/title/semantic-web-primer/oclc/811249469), Grigoris Antoniou, Paul Groth, Frank van van Harmelen, Rinke Hoekstra ISBN: 0262018284  |  Tech  |  High  |  2012  |  No  | [Semantic Web for the Working Ontologist (2nd ed.)](http://www.worldcat.org/title/semantic-web-for-the-working-ontologist-effective-modeling-in-rdfs-and-owl/oclc/733936673), Dean Allemang and Jim Hendler, Morgan Kaufmann (2011), ISBN: 0123859654  |  Tech  |  High  |  |  No  | [HTML Data Guide](http://www.w3.org/TR/html-data-guide/) |  Tech  |  Intermediate  |  2012-03-08  |  Yes  | [Cool URIs for the Semantic Web](http://www.w3.org/TR/cooluris/) |  Tech  |  Intermediate  |  2008-12-03  |  Yes  | [Introduction to Linked Open Data](http://www.w3.org/2013/Talks/0902-Lisbon-IH/) (DC2013 Tutorial slide set)  |  Tech  |  Intermediate/td>  |  2013  |  Yes  | [Resource Description Framework, Wikipedia](http://en.wikipedia.org/wiki/Resource_Description_Framework) |  General  |  Somewhat technical  |  Varies  |  Yes  | [RDF101](http://www.cambridgesemantics.com/semantic-university/rdf-101) (Cambridge Semantics)  |  General  |  Beginner  |  2012  |  Yes  | [Linked Data for Libraries, Archives, and Museums](http://book.freeyourmetadata.org/), Seth van Hooland and Ruben Verborgh, Facet Publishing (2014), ISBN: 9781856049641  |  Librarians  |  Beginner  |  2014  |  Only Partially  | [Linked Archival Metadata: A Guidebook](http://sites.tufts.edu/liam/2014/04/24/version-099/) (LiAM Project)  |  Archivists/Librarians/CHI/GLAMs  |  Beginner  |  2014  |  Yes  | [Introduction to: RDF](http://semanticweb.com/introduction-to-rdf_b17953) |  C-Suite  |  Beginner  |  2011  |  Yes  | [RDF “Just Enough” Video](http://www.idealliance.org/videos/Just_Enough_Publish/JustEnough_RDF/index.html) (IDEAlliance)  |  Magazines  |  Simple  |  2014  |  Yes  | [RDFa Tutorial and demo](http://rdfa.info/play/) |  General  |  Beginner/Intermediate  |  |  Yes  | [webplatform.org](http://webplatform.org) |  General  |  Beginner/Intermediate  |  2012 - ongoing  |  Yes  |
## D.  Footnotes 

[1](#_ftnref2) JATS, the Journal Article Tag Suite, and BITS, the Book Interchange Tag Suite—which share a common markup model below the article and chapter level and which have very rich metadata models and mechanisms—are the current versions of what were previously known as the “NLM DTDs,” the markup and metadata model on which virtually all publications, platforms, and services in the area of scholarly publishing are based. This is unique to scholarly publishing: in no other sector is there such universal consensus on a single markup and metadata model.