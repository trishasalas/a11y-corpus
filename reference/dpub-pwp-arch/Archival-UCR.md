---
source: dpub-pwp-arch
path: Archival-UCR.html
type: general
---

Digital Publishing: Archival Use Cases and Requirements

 It is anticipated that Portable Web Publications (PWP) for the Open Web Platform will need to be archived. [[pwp-archival-services](#bib-pwp-archival-services)] This document describes archival use cases and requirements of potential interest to those developing the vision and requirements for PWPs. 

 This document was created by a Task Force of the [Digital Publishing Interest Group](http://www.w3.org/dpub/IG/). If you wish to make comments regarding this document, please send them to [public-digipub-ig@w3.org](mailto:public-digipub-ig@w3.org) ([subscribe](mailto:public-digipub-ig-request@w3.org?subject=subscribe), [archives](http://lists.w3.org/Archives/Public/public-digipub-ig/)). All comments are welcome. Prefix your subject line with "[dpub-arch]". 
## Introduction

There are multiple definitions of "digital preservation," but among the more useful starting point definitions are the [[definitions-of-digital-preservation](#bib-definitions-of-digital-preservation)] posted several years ago by the American Library Association's Association for Library Collections and Technical Services. These include: "Digital preservation combines policies, strategies and actions to ensure access to reformatted and born digital content regardless of the challenges of media failure and technological change. The goal of digital preservation is the accurate rendering of authenticated content over time." Various workflows and approaches (i.e., use cases) have been developed over time to create services that strive to meet this definition of digital preservation.

Captured here are some of these use cases and parts of use cases that provide context and articulate the requirements and expectations typical of archival services that are likely to archive PWPs. To add a use case, please copy and populate the template and insert as next new section below. The use cases are for now unordered. The template provided is adapted from the IG's Use Case Template. [[dpub-use-case-template](#bib-dpub-use-case-template)] 
## Use Cases

##  Initial harvest of a PWP by an archiving service 

**Description**
: An archiving service wants to harvest a PWP.

**Requirement(s)**
: - The archiving service must have a way to discover the locations of all the components of the PWP.
- All components of the PWP must be dereferenceable by the archiving service.

**Stakeholder(s)**
: ARCHIVING-SERVICES, IMPLEMENTERS, PUBLISHERS-ALL

**Relations/dependencies**
: Optional, links to other use cases.

**Relevant W3C group(s)/specification(s)**
: Where the target WG/spec is obvious, specify it.

**External relevant group(s)/specification(s)**
: [ResourceSync Framework Specification (ANSI/NISO Z39.99-2014)](http://www.openarchives.org/rs/resourcesync)

**Comments**
: Any additional info (clarifications, etc.).

**Created By**
: Nicholas Taylor

**Status**
: NEW
##  A new version of a PWP component is published 

**Description**
: An archiving service needs to update an Archival Information Package (i.e., a previously harvested PWP) because a new version of a component of the PWP has been published.

**Requirement(s)**
: - The archiving service must have a way to discover that an updated component of the PWP with an unchanged URI has been published.
- The mechanism for enabling the archiving of a new version of a single component of the PWP should also scale up to multiple or all new components of the PWP.

**Stakeholder(s)**
: ARCHIVING-SERVICES, IMPLEMENTERS, PUBLISHERS-ALL

**Relations/dependencies**
: Optional, links to other use cases.

**Relevant W3C group(s)/specification(s)**
: Where the target WG/spec is obvious, specify it.

**External relevant group(s)/specification(s)**
: [ResourceSync Framework Specification (ANSI/NISO Z39.99-2014)](http://www.openarchives.org/rs/resourcesync)

**Comments**
: The magnitude of the change to the component (e.g., correcting a spelling error versus major editorial revisions) should not otherwise matter.

**Created By**
: Nicholas Taylor

**Status**
: NEW
##  A new PWP component is published 

**Description**
: An archiving service needs to update an Archival Information Package (i.e., a previously harvested PWP) because a new component of the PWP has been published.

**Requirement(s)**
: - The archival service must have a way to discover that a new component of the PWP has been published.
- The mechanism for enabling the archiving of a new component should also scale up to multiple new components of the PWP.

**Stakeholder(s)**
: ARCHIVING-SERVICES, IMPLEMENTERS, PUBLISHERS-ALL

**Relations/dependencies**
: Optional, links to other use cases.

**Relevant W3C group(s)/specification(s)**
: Where the target WG/spec is obvious, specify it.

**External relevant group(s)/specification(s)**
: [ResourceSync Framework Specification (ANSI/NISO Z39.99-2014)](http://www.openarchives.org/rs/resourcesync)

**Comments**
: Any additional info (clarifications, etc.).

**Created By**
: Nicholas Taylor

**Status**
: NEW
##  Bibliographic metadata associated with a PWP 

**Description**
: An archiving service wants to harvest bibliographic metadata associated with a PWP.

**Requirement(s)**
: List of requirements drawn from the above Description.

**Stakeholder(s)**
: ARCHIVING-SERVICES, IMPLEMENTERS, PUBLISHERS-ALL

**Relations/dependencies**
: Optional, links to other use cases.

**Relevant W3C group(s)/specification(s)**
: Where the target WG/spec is obvious, specify it.

**External relevant group(s)/specification(s)**
: [Signposting the scholarly web](https://github.com/zimeon/signposting)

**Comments**
: Parsing of harvested bibliographic metadata is the responsibility of the archiving service.

**Created By**
: Nicholas Taylor

**Status**
: NEW
##  A Retraction Notice of a PWP or PWP Component is Issued (but the original PWP Remains) 

**Description**
: An archival service needs to harvest the retraction notice and update the Archival Information Package for the original PWP to include / link to the Retraction Notice. (Need to clarify likely action here and if archives in practice use more than one approach, may need more use cases.)

**Requirement(s)**
: List of requirements drawn from the above Description.

**Stakeholder(s)**
: Always use a consistent and preferably predefined value: ARCHIVING-SERVICES, LIBRARIES, PUBLISHERS-ALL, PUBLISHERS-STEM, USERS-ALL, USERS-A11Y, RETAILERS, IMPLEMENTERS. New values can be added to this space as they are needed. 

**Relations/dependencies**
: - [A new version of a PWP component is published](#Revisioning)
- [A new PWP component is published](#Versioning)
- [A PWP or PWP component is taken down](#TakeDown)

**Relevant W3C group(s)/specification(s)**
: Where the target WG/spec is obvious, specify it.

**External relevant group(s)/specification(s)**
: Where there are external groups/specifications that address on this problem in whole or part.

**Comments**
: Are there any requirements unique to this use case that are not addressed by some combination of [updates to existing components](#Revisioning), [new components being published](#Versioning), and [existing components being taken down](#TakeDown)?

**Created By**
: Ayla Stein

**Status**
: NEW
##  A PWP or PWP Component is Taken Down 

**Description**
: An archival service needs to update an Archival Information Package (i.e., a previously harvested PWP) because it or one of its components has been taken down by the publisher.

**Requirement(s)**
: List of requirements drawn from the above Description.

**Stakeholder(s)**
: Always use a consistent and preferably predefined value: ARCHIVING-SERVICES, LIBRARIES, PUBLISHERS-ALL, PUBLISHERS-STEM, USERS-ALL, USERS-A11Y, RETAILERS, IMPLEMENTERS. New values can be added to this space as they are needed. 

**Relations/dependencies**
: Optional, links to other use cases. 

**Relevant W3C group(s)/specification(s)**
: Where the target WG/spec is obvious, specify it.

**External relevant group(s)/specification(s)**
: Where there are external groups/specifications that address on this problem in whole or part.

**Comments**
: Any additional info (clarifications, etc.).

**Created By**
: Ayla Stein

**Status**
: NEW
##  An Archived PWP needs to be validated periodically while in archive in order to know when format migration is required. 

**Description**
: An archival service needs to validate that a previously harvested PWP and all of its components are still viable in order to determine when format migration is required.

**Requirement(s)**
: List of requirements drawn from the above Description.

**Stakeholder(s)**
: Always use a consistent and preferably predefined value: ARCHIVING-SERVICES, LIBRARIES, PUBLISHERS-ALL, PUBLISHERS-STEM, USERS-ALL, USERS-A11Y, RETAILERS, IMPLEMENTERS. New values can be added to this space as they are needed. 

**Relations/dependencies**
: Optional, links to other use cases. 

**Relevant W3C group(s)/specification(s)**
: Where the target WG/spec is obvious, specify it.

**External relevant group(s)/specification(s)**
: Where there are external groups/specifications that address on this problem in whole or part.

**Comments**
: Any additional info (clarifications, etc.).

**Created By**
: Tim Cole

**Status**
: NEW
## References

### Informative references

**[pwp-archival-services]**
: Markus Gylling; Ivan Herman; Tzviya Siegman. [Portable Web Publications for the Open Web Platform](http://w3c.github.io/dpub-pwp/#libraries-and-archival-services). 4 February 2016. W3C Editor's Draft. URL:[ http://w3c.github.io/dpub-pwp/#libraries-and-archival-services](http://w3c.github.io/dpub-pwp/#libraries-and-archival-services).

**[dpub-use-case-template]**
: Digital Publishing Interest Group. [Use Case Template](https://www.w3.org/dpub/IG/wiki/UseCase_Template). 8 June 2015. URL: [https://www.w3.org/dpub/IG/wiki/UseCase_Template](https://www.w3.org/dpub/IG/wiki/UseCase_Template). 

**[bib-definitions-of-digital-preservation]**
: Association for Library Collections and Technical Services, American Library Association. [Definitions of Digital Preservation](http://www.ala.org/alcts/resources/preserv/defdigpres0408). 24 June 2007. URL: [http://www.ala.org/alcts/resources/preserv/defdigpres0408](http://www.ala.org/alcts/resources/preserv/defdigpres0408).