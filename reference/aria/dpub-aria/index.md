---
source: aria
path: dpub-aria/index.html
type: spec
---

Digital Publishing WAI-ARIA Module 1.1

 Enabling users of assistive technologies to find their way through web content requires embedding semantic metadata about web document structural divisions. This is particularly important for structural divisions of long-form documents and goes along with embedding semantic metadata about web-application widgets and behaviors for assistive technologies. This specification defines a set of WAI-ARIA roles that are specific to helping users of assistive technologies navigate through such long-form documents. 

This document is part of the WAI-ARIA suite that is described in the [WAI-ARIA Overview](https://www.w3.org/WAI/standards-guidelines/aria).

We encourage feedback on all aspects of the specification, including on the newest additions of the `doc-pageheader` and `doc-pagefooter` roles.

Future updates to this specification may incorporate [new features](https://www.w3.org/policies/process/20231103/#allow-new-features).
## Introduction

WAI-ARIA is a technical specification that defines a common host language semantic accessibility API and framework that enables web browsers to map the accessibility semantics in web content to platform-specific accessibility APIs. This enables web content to be interoperable with platform assistive technologies that are similar to native platform applications without platform dependencies. 

 This specification is a modular extension of WAI-ARIA that is designed for the digital publishing industry. This specification includes the following goals: 

- Expand [[WAI-ARIA]] to produce structural semantic extensions to accommodate the digital publishing industry,
- Align with a new governance model for modularization and extensions to WAI-ARIA, and
- Provide structural semantics extensions that will both support assistive technologies and enable semantic navigation, styling and interactive features used by readers.

The roles defined in this specification are derived from the [EPUB Structural Semantics Vocabulary](https://www.w3.org/TR/epub-ssv/).

 For a more detailed explanation of WAI-ARIA, see the [WAI-ARIA Overview](https://www.w3.org/WAI/standards-guidelines/aria) and how it applies to Rich Internet Application Accessibility. 
### Target Audience

 This specification defines a module of WAI-ARIA for digital publishing, including the values used to define [=roles=], [=states=], and [=ARIA/properties=] of elements. It impacts several audiences: 

-  [=User agents=] that process content containing WAI-ARIA and Digital Publishing WAI-ARIA features 
- [Assistive technologies](https://www.w3.org/TR/wai-aria/#dfn-assistive-technology) that provide specialized reading experiences to users with disabilities
- Authors of digital publications
- Authoring tools that help authors create conforming digital publications
-  Conformance checkers, that verify appropriate use of WAI-ARIA and this Digital Publishing WAI-ARIA module 

Each conformance requirement indicates the audience to which it applies.

 Although this specification applies to the above audiences, it is not specifically targeted — nor is it intended to be the sole source of information for — any of these audiences. In the future, additional documents will be created to assist authors to apply these WAI-ARIA semantics for use in the publishing industry, and to define how the information in this document is mapped to platform accessibility APIs. 
### User Agent Support

 This module builds on the general [User Agent support](https://www.w3.org/TR/wai-aria-1.1/#ua-support) principles defined in [[WAI-ARIA]] by also providing the ability for user agents to enhance the general user interface presented to readers. 
### Co-evolution of WAI-ARIA and Host Languages

 The Digital Publishing WAI-ARIA module follows the model for [co-evolution of WAI-ARIA and host languages](https://www.w3.org/TR/wai-aria-1.1/#co-evolution) that are defined in [[WAI-ARIA]]. It is intended to augment semantics in supporting languages like [[HTML]], [[SVG2]] and [[EPUB]], or to be used as an accessibility enhancement technology in other markup-based languages that do not explicitly include support for ARIA. It clarifies semantics to assistive technologies when authors create new types of objects via style and script that are not yet directly supported by the language of the page, because the invention of new types of objects is faster than standardized support for them appears in web languages. 

 It is not appropriate to create objects with style and script when the host language provides a semantic element for those types of objects. While WAI-ARIA can improve the accessibility of these objects, accessibility is best provided by allowing the user agent to handle the object natively. For example, it is better to use a native heading element, such as an `h1`, than it is to use a heading role on a `div` element. 

 over time, it is expected that host languages will evolve to provide semantics for objects that currently can only be declared with this specification. This is natural and desirable, as one goal of WAI-ARIA is to help stimulate the emergence of more semantic and accessible markup. When native semantics for a given feature become available, it is appropriate for authors to use the native feature and stop using this module for that feature. Legacy content can continue to use the Digital Publishing WAI-ARIA module, however, so the need for user agents to support it remains. 

 While specific features of this module could lose importance over time, the general possibility of the Digital Publishing WAI-ARIA module to add semantics to web pages or open web-based standards, such as EPUB, is expected to be a persistent need. Host languages might not implement all the semantics this module provides, and various host languages might implement different subsets of the features. New types of objects are continually being developed, and one goal of this specification is to provide a way to make such objects accessible, because authoring practices often advance faster than host language standards. In this way, this module and host languages both evolve together but at different rates. 

 Some host languages exist to create semantics for features other than the user interface. For example, SVG expresses the semantics behind the production of graphical objects, not of the user interface components that those objects might represent. Host languages such as these might, by design, not provide native semantics that map to this specification's features. In these cases, the Digital Publishing WAI-ARIA module could be adopted as a long-term approach to add semantic information to these host languages. 
### Authoring Practices

#### Authoring Tools

 Many of the requirements in the definitions of the WAI-ARIA and Digital Publishing WAI-ARIA [=roles=], [=states=] and [=ARIA/properties=] can be checked automatically during the development process, similar to other quality control processes that are used for validating code. To assist authors who are creating digital publications, such as EPUB, such processes can compare the semantic structure of Digital Publishing WAI-ARIA roles from the DOM to that defined in this specification and notify the author of errors or simply create templates that enforce that structure. 
#### Testing Practices and Tools

 The accessibility of interactive content cannot be confirmed by static checks alone. Developers of interactive content need to test for device-independent access to [widgets]() and applications, and verify accessibility API access to all content and changes during user interaction. 
### Assistive Technologies

 Programmatic access to accessibility semantics is essential for assistive technologies. For more information, see the[Assistive Technologies](https://www.w3.org/TR/wai-aria-1.1/#at_support) section in [[WAI-ARIA]]. 

 Normative sections provide requirements that authors, user agents and assistive technologies MUST follow for an implementation to conform to this specification. 

 Non-normative (informative) sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification. 
## Digital Publishing Roles

 This section defines additions to the WAI-ARIA[roles]() model and describes the characteristics and properties of all [roles](). See [ARIA Roles](#roles) for descriptions of the fields provided by this module. 
### Definition of Roles

 Below is an alphabetical list of WAI-ARIA[roles]() to be used by rich internet application authors. 

Placeholder for compact list of rolesdoc-abstract

A short summary of the principal ideas, concepts, and conclusions of the work, or of a section or excerpt within it.

```

<section role="doc-abstract" aria-label="Abstract">
   <p>Accessibility of web content requires semantic information about widgets, structures,
      and behaviors …</p>
</section>
```

| Characteristics of `doc-abstract`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [abstract](https://www.w3.org/TR/epub-ssv/#abstract) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-acknowledgments

A section or statement that acknowledges significant contributions by persons, organizations, governments, and other entities to the realization of the work.

```

<section role="doc-acknowledgments">
   <p>I would like to extend my sincere gratitude to … </p>
</section>
```

| Characteristics of `doc-acknowledgments`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [acknowledgments](https://www.w3.org/TR/epub-ssv/#acknowledgments) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-afterword

 A closing statement from the author or a person of importance, typically providing insight into how the content came to be written, its significance, or related events that have transpired since its timeline. 

```

<section role="doc-afterword">
   <h2>Afterword: Why I Wrote This Book</h2>
   …
</section>
```

| Characteristics of `doc-afterword`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [afterword](https://www.w3.org/TR/epub-ssv/#afterword) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-appendix

A section of supplemental information located after the primary content that informs the content but is not central to it.

```

<section role="doc-appendix">
   <h2>Appendix A. Historical Timeline</h2>
   …
</section>
```

| Characteristics of `doc-appendix`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [appendix](https://www.w3.org/TR/epub-ssv/#appendix) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-backlink

A link that allows the user to return to a related location in the content (e.g., from a footnote to its reference or from a glossary definition to where a term is used).

```

<aside id="fn01" role="doc-footnote">
   <a role="doc-backlink" href="#fnref01">1.</a>
   Additional results of this study and
   similar studies can be found at …
</aside>
```

| Characteristics of `doc-backlink`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | link | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [referrer](https://www.w3.org/TR/epub-ssv/#backlink) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | 

- contents
- author

|
|
|
|
| | Accessible Name Required: | True | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-biblioentry

 [Deprecated in DPUB-ARIA 1.1] A single reference to an external source in a bibliography. A biblioentry typically provides more detailed information than its reference(s) in the content (e.g., full title, author(s), publisher, publication date, etc.). 

 The `doc-biblioentry`[role]() was designed for use as a list item, but due to clarifications in the WAI-ARIA specification, it is not valid as a child of the list role. As the doc-bibliography role already identifies a section of bibliography entries, authors are instead advised to use the list and listitem roles when native HTML elements cannot be used to structure the entries. 

| Characteristics of `doc-biblioentry`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | listitem | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [biblioentry](https://www.w3.org/TR/epub-ssv/#biblioentry) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | True | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-bibliography

A list of external references cited in the work, which could be to print or digital sources.

 The element carrying the `doc-bibliography`[role]() MUST contain at least one descendant list containing the bibliography entries (if the entries are subdivided, for example alphabetically, the element would contain more than one list). 

Authors MUST NOT apply the `doc-bibliography` role directly to the list containing the entries.

```

<section role="doc-bibliography">
   <h2>Select Bibliography</h2>
   <ul>
      …
   </ul>
</section>
```

| Characteristics of `doc-bibliography`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [bibliography](https://www.w3.org/TR/epub-ssv/#bibliography) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-biblioref

A reference to a bibliography entry.

```

<p>
   As <a role="doc-biblioref"
      href="#b8cab5dd-bc24-459c-9858-7afa9da69b64">Steinbeck</a>
   says in his great novel …
</p>
```

| Characteristics of `doc-biblioref`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | link | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [biblioref](https://www.w3.org/TR/epub-ssv/#biblioref) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | 

- contents
- author

|
|
|
|
| | Accessible Name Required: | True | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-chapter

A major thematic section of content in a work.

```

<section role="doc-chapter">
   <h2>Chapter 1. Loomings.</h2>
   …
</section>
```

| Characteristics of `doc-chapter`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [chapter](https://www.w3.org/TR/epub-ssv/#chapter) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-colophon

A short section of production notes particular to the edition (e.g., describing the typeface used), often located at the end of a work.

```

<section role="doc-colophon" aria-label="About the type">
   <p>This publication was set using … </p>
</section>
```

| Characteristics of `doc-colophon`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [colophon](https://www.w3.org/TR/epub-ssv/#colophon) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-conclusion

A concluding section or statement that summarizes the work or wraps up the narrative.

```

<section role="doc-conclusion">
   <h2>Summary</h2>
   <p>A central task in feminist scholarship is to expose and dismantle the stereotypes … </p>
</section>
```

| Characteristics of `doc-conclusion`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [conclusion](https://www.w3.org/TR/epub-ssv/#conclusion) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-cover

An image that sets the mood or tone for the work and typically includes the title and author.

```
<img role="doc-cover" src="coverimage.jpg" alt="A Room of One's Own by Virginia Woolf"/>
```

| Characteristics of `doc-cover`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | img | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [cover](https://www.w3.org/TR/epub-ssv/#cover) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-credit

An acknowledgment of the source of integrated content from third-party sources, such as photos. Typically identifies the creator, copyright, and any restrictions on reuse.

```

<p role="doc-credit">
   Page 62, Table 3.1 from <cite>“Economic Foundations of Cost-Effectiveness Analysis”</cite>
   by A. M. Garber and C. E. Phelps …
</p>
```

| Characteristics of `doc-credit`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [credit](https://www.w3.org/TR/epub-ssv/#credit) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-credits

A collection of credits.

```

<section role="doc-credits">
   <h2>Photo Credits</h2>
   …
</section>
```

| Characteristics of `doc-credits`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [credits](https://www.w3.org/TR/epub-ssv/#credits) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-dedication

An inscription at the front of the work, typically addressed in tribute to one or more persons close to the author.

```
<p role="doc-dedication">To my family, without whom this would have never been possible.</p>
```

| Characteristics of `doc-dedication`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [dedication](https://www.w3.org/TR/epub-ssv/#dedication) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-endnote

[Deprecated in DPUB-ARIA 1.1] One of a collection of notes that occur at the end of a work, or a section within it, that provides additional context to a referenced passage of text.

 The `doc-endnote`[role]() was designed for use as a list item, but due to clarifications in the WAI-ARIA specification, it is not valid as a child of the list role. As the doc-endnotes role already identifies a section of endnotes, authors are instead advised to use the list and listitem roles when native HTML elements cannot be used to structure the entries. 

| Characteristics of `doc-endnote`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | listitem | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [rearnote](https://www.w3.org/TR/epub-ssv/#rearnote) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: |  | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-endnotes

A collection of notes at the end of a work or a section within it.

 The element carrying the `doc-endnotes`[role]() MUST contain at least one descendant list containing the endnotes (if the notes are subdivided, for example by chapter, the element would contain more than one list). 

Authors MUST NOT declare elements with the role doc-footnote within the endnotes as it is redundant with the implied role.

Authors MUST NOT apply the `doc-endnotes` role directly to the list containing the endnotes.

```

<section role="doc-endnotes">
   <h2>Notes</h2>
   <ol>
      <li id="6baa07af">
         <p>Additional results of this study can be found at … </p>
      </li>
      <li id="7b2c0555">
         <p>…</p>
      </li>
      …
   </ol>
</section>
```

```

<section role="doc-endnotes">
   <h2>Notes</h2>
   <section>
      <h3>Canto I</h3>
      <div role="list>
         <div role="listitem">
            <p>1. The use of alliteration here … </p>
         </div>
         …
      </div>
   </section>
   …
</section>
```

| Characteristics of `doc-endnotes`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [rearnotes](https://www.w3.org/TR/epub-ssv/#rearnotes) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-epigraph

A quotation set at the start of the work or a section that establishes the theme or sets the mood.

```

<blockquote role="doc-epigraph">
   <p>“Would you tell me please, which way I ought to go from here?”</p>
   <p>“That depends a good deal on where you want to get to,” said the cat.</p>
</blockquote>
```

| Characteristics of `doc-epigraph`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [epigraph](https://www.w3.org/TR/epub-ssv/#epigraph) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-epilogue

A concluding section of narrative that wraps up or comments on the actions and events of the work, typically from a future perspective.

```

<section role="doc-epilogue">
   <header>
      <h2>Epilogue</h2>
      <p>SPOKEN BY PROSPERO</p>
   </header>
   <p>Now my charms are all o'erthrown, …</p>
   …
</section>
```

| Characteristics of `doc-epilogue`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [epilogue](https://www.w3.org/TR/epub-ssv/#epilogue) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-errata

A set of corrections discovered after initial publication of the work, sometimes referred to as corrigenda.

```

<section role="doc-errata">
   <h2>Corrections</h2>
   …
</section>
```

| Characteristics of `doc-errata`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [errata](https://www.w3.org/TR/epub-ssv/#errata) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-example

An illustration of a key concept of the work, such as a code listing, case study or problem.

```

<figure role="doc-example">
   <figcaption>Example 1 — Hello World!</figcaption>
   …
</figure>
```

| Characteristics of `doc-example`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | figure | Subclass Roles: |  | Base Concept: |  | Related Concepts: |  | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-footnote

Ancillary information, such as a citation or commentary, that provides additional context to a referenced passage of text.

 The `doc-footnote`[role]() is only for representing individual notes that occur within the body of a work. For collections of notes that occur at the end of a section, see doc-endnotes. 

```

<aside id="6baa07af" role="doc-footnote">
   * Additional results of this study and similar studies can be found at …
</aside>
```

| Characteristics of `doc-footnote`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [footnote](https://www.w3.org/TR/epub-ssv/#footnote) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: |  | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-foreword

An introductory section that precedes the work, typically not written by the author of the work.

```

<section role="doc-foreword">
   <h2>Foreword</h2>
   …
</section>
```

| Characteristics of `doc-foreword`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [foreword](https://www.w3.org/TR/epub-ssv/#foreword) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-glossary

A brief dictionary of new, uncommon, or specialized terms used in the content.

The structure of a glossary SHOULD make it possible for end users to identify each term and associated definition (e.g., using the [[HTML]] `dfn` element).

```

<section role="doc-glossary" aria-label="glossary">
   <dl>
      …
      <dt id="bcc0f155"><dfn>Credit default swap</dfn></dt>
      <dd>
         A credit default swap effectively insures against
         default by a borrower.
      </dd>
      …
   </dl>
</section>
```

```

<section role="doc-glossary" aria-labelledby="glosshd">
   <h2 id="glosshd">Glossay of Technical Terms</h2>
   <ul>
      <li id="gtt00110001"><dfn>algorithm</dfn> A set of rules …</li>
      …
   </ul>
</section>
```

| Characteristics of `doc-glossary`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [glossary](https://www.w3.org/TR/epub-ssv/#glossary) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-glossref

A reference to a glossary definition.

```

<p>
   This is indicated in the cost of a
   <a href="#bcc0f155" role="doc-glossref">credit default swap</a> …
</p>
```

| Characteristics of `doc-glossref`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | link | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [glossref](https://www.w3.org/TR/epub-ssv/#glossref) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | 

- contents
- author

|
|
|
|
| | Accessible Name Required: | True | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-index

A navigational aid that provides a detailed list of links to key subjects, names and other important topics covered in the work.

```

<section role="doc-index">
   <h2>Index</h2>
   <section>
      <h2>A</h2>
      <ul>
         <li>A/B testing, <a href="chapter03.xhtml#page230">230</a></li>
         …
      </ul>
   </section>
   …
</section>
```

| Characteristics of `doc-index`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | navigation | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [index](https://www.w3.org/TR/epub-ssv/#index) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-introduction

A preliminary section that typically introduces the scope or nature of the work.

```

<section role="doc-introduction">
   <p>Everyone has some experience with marketing … </p>
</section>
```

| Characteristics of `doc-introduction`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [introduction](https://www.w3.org/TR/epub-ssv/#introduction) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-noteref

A reference to a footnote or endnote, typically appearing as a superscripted number or symbol in the main body of text.

```
<p> … as studies have shown.<a href="#fn01" id="fnref01" role="doc-noteref">[1]</a></p>
```

| Characteristics of `doc-noteref`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | link | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [noteref](https://www.w3.org/TR/epub-ssv/#noteref) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | 

- contents
- author

|
|
|
|
| | Accessible Name Required: | True | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-notice

Notifies the user of consequences that might arise from an action or event. Examples include warnings, cautions and dangers.

```

<section role="doc-notice">
   <img src="warning.png" alt="warning icon"/>
   <p>Just because you can include a font doesn’t mean you should.
      Think carefully about readability. Also, be respectful of intellectual property.
      There are many excellent free open-source fonts available.</p>
</section>
```

Authors SHOULD include a label when the notice needs to be navigable to.

```

<div role="doc-notice" aria-label="Explosion Risk">
   <p><em>Danger!</em> Mixing reactive materials may cause an explosion.</p>
</div>
```

| Characteristics of `doc-notice`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | note | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [notice](https://www.w3.org/TR/epub-ssv/#notice) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-pagebreak

A separator denoting the position before which a break occurs between two contiguous pages in a statically paginated version of the content.

 Page break locators are also commonly used to provide static markers in purely digital publications (i.e., where no statically paginated equivalent exists). These markers provide consistent navigation regardless of differences in font and screen size that can otherwise affect the dynamic pagination of the content. 

 Authors MUST ensure the name of the page break is an end user-consumable page number that identifies the page that is beginning so that assistive technologies can announce the page as needed (e.g., in a command to identify the current page). 

 The page break locator MUST precede the content of the page it identifies. If a page includes a header (doc-pageheader), the page break locator SHOULD be located before it, even if the header includes a visible page number. The page break locator MAY be used with the page number in a page header if the number precedes all other content in the header. 

 When reproducing page break locators from a static page equivalent, it is sometimes the case that words are hyphenated across pages. When this happens, the page break locator SHOULD be placed either before or after the word to ensure it does not interfere with text-to-speech playback. 

 The following example shows three equivalent patterns for marking up page breaks in digital publications. Either the `aria-label` or `title` attributes can be used to assign the accessible name when an explicit page number is not provided. 

```

<hr id="pg04" role="doc-pagebreak" aria-label="4"/>

<span id="pg04" role="doc-pagebreak" title="4"/>

<div id="pg04" role="doc-pagebreak">4</div>
```

| Characteristics of `doc-pagebreak`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | separator | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [pagebreak](https://www.w3.org/TR/epub-ssv/#pagebreak) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | 

- contents
- author

|
|
|
|
| | Accessible Name Required: | True | Inherits Name Required: |  | Children Presentational: | True | Inherits Presentational: |  | Implicit Value for Role: |  |doc-pagefooter

 A section of text appearing at the bottom of a page that provides context about the current work and location within it. The page footer is distinct from the body text and normally follows a repeating template that contains (possibly truncated) items such as the document title, current section, author name(s), and page number. 

The `doc-pagefooter` role MUST be used on every instance of the page footer.

The `doc-pagefooter` MUST NOT contain the doc-pagebreak.

The `doc-pagefooter` MUST NOT contain footnotes (doc-footnote).

Assistive technologies MAY allow the user to read the document content continuously without interruption from the page footer.

```

<section role="doc-pagefooter">
   <div>Leo Tolstoy</div>
   <div>321</div>
   …
</section>
```

| Characteristics of `doc-pagefooter`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: |  | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | prohibited | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-pageheader

 A section of text appearing at the top of a page that provides context about the current work and location within it. The page header is distinct from the body text and normally follows a repeating template that contains (possibly truncated) items such as the document title, current section, author name(s), and page number. 

The `doc-pageheader` role MUST be used on every instance of the page header.

Assistive technologies MAY allow the user to read the document content continuously without interruption from the page header.

```

<section role="doc-pageheader">
   <div>War and Peace</div>
   <div>321</div>
   …
</section>
```

| Characteristics of `doc-pageheader`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: |  | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | prohibited | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-pagelist

A navigational aid that provides a list of links to the page breaks in the content.

```

<nav role="doc-pagelist">
   <h2>Pages</h2>
   <ol>
      <li><a href="chapter.xhtml#Page_1">1</a></li>
      <li><a href="chapter.xhtml#Page_2">2</a></li>
      …
   </ol>
</nav>
```

| Characteristics of `doc-pagelist`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | navigation | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [page-list](https://www.w3.org/TR/epub-ssv/#page-list) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-part

A major structural division in a work that contains a set of related sections dealing with a particular subject, narrative arc, or similar encapsulated theme.

```

<section role="doc-part">
   <h2>Part One</h2>
   <section role="doc-chapter">
      <h2>Chapter 1</h2>
      …
   </section>
   …
</section>
```

| Characteristics of `doc-part`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [part](https://www.w3.org/TR/epub-ssv/#part) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-preface

An introductory section that precedes the work, typically written by the author of the work.

```

<section role="doc-preface">
   <h2>Introduction:A Guide to the Galaxy</h2>
   …
</section>
```

| Characteristics of `doc-preface`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [preface](https://www.w3.org/TR/epub-ssv/#preface) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-prologue

An introductory section that sets the background to a work, typically part of the narrative.

```

<section role="doc-prologue">
   <header>
      <h2>Prologue</h2>
      <p>Chorus</p>
   </header>
   <p>Two households, both alike in dignity, …</p>
   …
</section>
```

| Characteristics of `doc-prologue`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | landmark | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [prologue](https://www.w3.org/TR/epub-ssv/#prologue) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-pullquote

A distinctively placed or highlighted quotation from the current content designed to draw attention to a topic or highlight a key point.

 Unlike a passage quoted from another source, a pullquote is a direct repetition of text in the current document. As a result, authors MUST ensure that the presentational occurrence is hidden from users of assistive technologies (e.g., using the aria-hidden attribute). 

 The following example shows the identification of a pullquote that will be presented elsewhere (e.g., via a script). In this case, the pullquote is not hidden as the marked text is not presentational. 

```

<p>… I may die, but first you, my tyrant and tormentor, shall curse the sun that gazes on your misery.
   <span id="pq01" role="doc-pullquote">Beware, for I am fearless and therefore powerful.</span>
   I will watch with the wiliness of a snake, that I may sting with its venom. … </p>
```

The next example shows a pullquote that duplicates the text. This quote is hidden because it is for presentational purposes only.

```

<p>… Better habits pave the way to growth, and growth leads to greater happiness.</p>
<aside role="doc-pullquote" aria-hidden="true">
   Better habits pave the way to growth, and growth leads to greater happiness.
</aside>
```

| Characteristics of `doc-pullquote`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [pullquote](https://www.w3.org/TR/epub-ssv/#pullquote) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-qna

A section of content structured as a series of questions and answers, such as an interview or list of frequently asked questions.

```

<section role="doc-qna">
   <h2>Interview with the Author</h2>
   <dl>
      <dt>Q: When did you begin writing this book?</dt>
      <dd>A: I first got the idea …</dd>
      …
   </dl>
</section>
```

| Characteristics of `doc-qna`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | section | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [qna](https://www.w3.org/TR/epub-ssv/#qna) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-subtitle

An explanatory or alternate title for the work, or a section or component within it.

```

<header>
   <h2>Chapter 2 The Battle</h2>
   <p role="doc-subtitle">Once more unto the breach</p>
</header>
```

| Characteristics of `doc-subtitle`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | sectionhead | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [subtitle](https://www.w3.org/TR/epub-ssv/#subtitle) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | 

- contents
- author

|
|
|
|
| | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-tip

Helpful information that clarifies some aspect of the content or assists in its comprehension.

```

<aside role="doc-tip">
   <h3>Tip</h3>
   <p>You can assign a variable a new value that is the result
      of an expression involving its previous value.</p>
</aside>
```

| Characteristics of `doc-tip`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | note | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [help](https://www.w3.org/TR/epub-ssv/#help) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |doc-toc

 A navigational aid that provides an ordered list of links to the major sectional headings in the content. A table of contents could cover an entire work or only a smaller section of it. 

```

<nav role="doc-toc">
   <h2>Contents</h2>
   <ol role="directory">
      <li><a href="preface_001.xhtml">Original Transcriber’s Notes:</a></li>
      <li><a href="introduction_001.xhtml">ETYMOLOGY.</a></li>
      <li><a href="epigraph_001.xhtml">EXTRACTS (Supplied by a Sub-Sub-Librarian).</a></li>
      <li><a href="chapter_001.xhtml">Chapter 1. Loomings.</a></li>
      …
   </ol>
</nav>
```

| Characteristics of `doc-toc`:  Characteristic | Value |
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
| Is Abstract: |  | Superclass Role: | navigation | Subclass Roles: |  | Base Concept: |  | Related Concepts: | EPUB [toc](https://www.w3.org/TR/epub-ssv/#toc) [[EPUB-SSV-11]] | Required Context Role: |  | Required Owned Elements: |  | Required States and Properties: |  | Supported States and Properties: |  | Inherited States and Properties: |  | Name From: | author | Accessible Name Required: | False | Inherits Name Required: |  | Children Presentational: |  | Inherits Presentational: |  | Implicit Value for Role: |  |
## Security Considerations

This specification introduces no new security considerations.
## Privacy Considerations

 In accordance with [Web Platform Design Principles](https://w3ctag.github.io/design-principles/#do-not-expose-use-of-assistive-tech), this specification provides no programatic interface to determine if information is being used by assistive technologies. However, this specificaton does allow an author to present different information to users of assistive technologies from the information available to users who do not use assistive technologies. This is possible using many features of the DPUB-ARIA specification, just as this is possible using many other parts of the web technology stack. This content disparity could be abused to perform [active fingerprinting]() of users of assistive technologies. 
## Change Log

### Substantive changes since the [last Candidate Recommendation Snapshot](https://www.w3.org/TR/2024/CR-dpub-aria-1.1-20240227/)

- 04-March-2025: Add back the superclass role for `doc-biblioentry`

### Substantive changes since the [DPUB-ARIA 1.0 Recommendation](https://www.w3.org/TR/dpub-aria-1.0/)

-  01-Dec-2023: Removed the requirements to imply list items descendants of `doc-bibliography` and `doc-endnotes` are `doc-biblioentry` and `doc-endnote`
-  20-Sep-2021: Clarified ambiguities in the formatting and processing of endnote and bibliography lists and require that the doc-footnote role not be used within endnotes. See [issue 38](https://github.com/w3c/dpub-aria/issues/38). 
-  24-Feb-2021: Changed required accessible name for doc-part to false to match the other landmark roles. See [issue 34](https://github.com/w3c/dpub-aria/issues/34). 
- 02-Oct-2020: Added new doc-pageheader and doc-pagefooter roles. See [issue 28](https://github.com/w3c/dpub-aria/issues/28).
-  31-July-2020: Clarified that the name of doc-pagebreak is the page number of the page that is beginning. See [issue 27](https://github.com/w3c/dpub-aria/issues/27). 
-  31-July-2020: Removed term and definition as required children of doc-glossary to accommodate various ways glossaries can be constructed. See [issue 9](https://github.com/w3c/dpub-aria/issues/9). 
- 25-July-2020: Recommend that doc-pagebreak name be end user-consumable. See [issue 17](https://github.com/w3c/dpub-aria/issues/17).
-  24-July-2020: Changed the superclass of doc-example to figure to make compatible with use on HTML figure. See [issue 19](https://github.com/w3c/dpub-aria/issues/19). 
-  23-July-2020: Deprecated the doc-biblioentry and doc-endnote roles due to the inability of them to be recognized as children of list. See [issue 15](https://github.com/w3c/dpub-aria/issues/15). 
- 23-July-2020: Updated doc-pagebreak to allow name from contents. See [issue 12](https://github.com/w3c/dpub-aria/issues/12).
-  15-Mar-2018: Fixed superclass of doc-pullquote to section to match the mapping in the [[dpub-aam-1.0]]. See [issue 7](https://github.com/w3c/dpub-aria/issues/7). 
- 15-Mar-2018: Updated doc-subtitle to allow name from contents. See [issue 6](https://github.com/w3c/dpub-aria/issues/6).

## Acknowledgments

The following people contributed to the development of this document:

#### ARIA WG participants at the time of publication