---
source: wai-minimal-header-design
path: index.html
type: general
---

Overview - Supporting Documents Redesign Project
# Supporting Documents Redesign Project

In this project, we are redesigning what WCAG supporting documents look like, with the goals of making them easier to discover, navigate and apply to web projects ([full requirements analysis](https://github.com/w3c/wai-wcag-supporting-documents-redesign/wiki/Requirements-Analysis)). 
## Prototypes and templates

Work in progress templates
### Page “All WCAG 2.1 guidance”

The supporting documents are “stand-alone” from the WAI website: they don't contain the full WAI header and navigation. To bridge between these documents and the WAI website and provide context, we will link to the WCAG documents page on the WAI website.

This is where users of one document (e.g. a specific Technique) can find out which other documents exists (Techniques, Understanding, COGA Guidance, etc). 

- [Draft revised “The Documents” page](alt-index.html)
- [Currently live "WCAG 2 Documents" page](https://www.w3.org/WAI/standards-guidelines/wcag/docs/)

### Techniques

#### Generated

Some of these files are generated with XSLT using ANT from the [WCAG repository](https://github.com/w3c/wcag).

- [All Techniques](https://draft-wcag-redesign.netlify.app/techniques)
- [About Techniques](https://draft-wcag-redesign.netlify.app/techniques/about-techniques/)
- [Example of Technique - C6](https://draft-wcag-redesign.netlify.app/techniques/css/c6)

#### Prototypes

- [Example Technique (AND)](2020-09-22-technique-and.html) (need to find way to add “if combined” sentence)
- [Example Technique (Failure)](2020-07-15-prototype-failure.html) (need to find way to establish technique is of the “Failure” kind)
- [Example Technique (Advisory)](2020-09-22-technique-advisory.html) (need to find way to establish technique is of the “Advisory” kind)

### Understanding documents

#### Generated

Some of these files are generated with XSLT using ANT from the [WCAG repository](https://github.com/w3c/wcag).

- [All Understanding pages](https://draft-wcag-redesign.netlify.app/understanding)
- [Example of Understanding page](https://draft-wcag-redesign.netlify.app/understanding/captions-prerecorded)
- [Example of Understanding with long SC and scenarios](https://draft-wcag-redesign.netlify.app/understanding/non-text-content)

#### Prototypes

- [About Understanding pages](2020-10-21.html) (need to copy text over)
- [Example of Understanding with quote](2020-07-15-prototype-understanding-quote.html) (need to decide on adding user quotes to these documents)
- [Example of Understanding with quote and video](2020-07-15-prototype-understanding-quote-video.html) (need to decide on adding videos to these documents)

### ACT Rules

All of these files are generated from Markdown files in [wcag-act-rules](https://github.com/w3c/wcag-act-rules/), a WAI Website style repository, in the [use-supporting-docs-template](https://github.com/w3c/wcag-act-rules/tree/use-supporting-docs-template) branch, using the [stand-alone document layout](https://wai-website-theme.netlify.app/writing/supporting-documents/). [PR 51](https://github.com/w3c/wcag-act-rules/pull/51) moves the files to this layout.

- [All ACT Rules](https://deploy-preview-51--wcag-act-rules.netlify.app/standards-guidelines/act/rules/)
- [About ACT Rules](https://deploy-preview-51--wcag-act-rules.netlify.app/standards-guidelines/act/rules/about/)
- [Example of ACT Rule](https://deploy-preview-51--wcag-act-rules.netlify.app/standards-guidelines/act/rules/image-button-accessible-name-59796f/)

### COGA Design Patterns

All of these files are generated from Markdown files in [wai-coga-design-guide](https://github.com/w3c/wai-coga-design-guide/), a WAI Website style repository, using the [stand-alone document layout](https://wai-website-theme.netlify.app/writing/supporting-documents/).

- [All COGA patterns](https://wai-coga-design-guide.netlify.app/patterns/)
- [Example of COGA design pattern](https://wai-coga-design-guide.netlify.app/patterns/controls-do-not-move/)
- [Example of COGA objective](https://wai-coga-design-guide.netlify.app/objectives/what-things-are/)
- [About the COGA design guide](https://wai-coga-design-guide.netlify.app/about/)

## Features

A short explanation of how we try address specific user needs (see also [user flows](https://github.com/w3c/wai-wcag-supporting-documents-redesign/wiki/Current-user-flows), about current user flows and potential issues) 

**User: I want to find out which other documents exist**
: All documents link to [all guidance](#all-guidance) page

**User: I want to find out which set this document is part of**
: Blue header at the top has name of the set of documents, for instance “WCAG 2.1 Techniques”. 

**User: I want to know what kind of document I am looking at**
: Sidebar contains short sentence that explains the kind of document, for instance “Techniques are examples of ways to meet a WCAG success criterion.”, and there is a link to “About Techniques” in the top navigation.

**User: I want to know if the document is “required” (normative or informative)**
: This should be clear from the sidebar sentence, can be further explained in the “About” page linked from the header.

**User: I want to know if guidance is accurate / recent**
: @@TODO@@ Banner to be displayed if guidance is outdated
## Open questions

- Will we add user quotes to Understanding documents? (see [prototype with quote](#quote))
- Will we add videos to Understanding documents? (see [prototype with quote](#video))
- Can we generate WCAG documents so that Failure and “if combined” information can be printed in the template as designed?

## Changelog

- 27 April 2021: removed links to old examples; added context and overview of features