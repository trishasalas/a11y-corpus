---
source: publ-a11y
path: a11y-meta-display-guide/implementations/index.html
type: general
---

Accessibility Metadata Display Guide for Digital Publications — Implementation Report
# Accessibility Metadata Display Guide for Digital Publications

Implementation Report
## Introduction

## Implementations

### Catalogo LIA

**Web site**: [http://www.libriitalianiaccessibili.it/](http://www.libriitalianiaccessibili.it/)

**Organization**: [Fondazione LIA](https://www.fondazionelia.org/)

The LIA Catalogue is a website that presents all accessible ebooks certified by Fondazione LIA. Developed following accessibility paradigm, the LIA Catalog is independently navigable by everyone, including those who use assistive technologies to browse the catalog of accessible ebooks, search by genre, author, or title, select titles of interest, view the book detail page, and read about an ebook's accessibility features.

The LIA catalog brings together more than 38,000 ebooks from over 76 publishing brands.

The implementation of the display of accessibility metadata is based on the guidelines defined in the W3C. The Italian localization of the text labels was carried out by Fondazione LIA.

The graphic layout and the icons used in the presentation of accessibility metadata were designed by Fondazione LIA, which can grant their use to third parties. If interested, you may contact Fondazione LIA by email ([segreteria@fondazionelia.org](mailto:segreteria@fondazionelia.org)).Accessibility features' box is shown on the detail page of each ebook
### DAISY Accessibility Metadata Viewer

**Web site**: [https://daisy.github.io/a11y-meta-viewer/](https://daisy.github.io/a11y-meta-viewer/)

**Organization**: [DAISY Consortium](https://daisy.org)

The DAISY Accessibility Metadata Viewer is a free browser-based testing tool that allows users to review the metadata that will be generated according to the display guidelines and techniques. It can run online or downloaded and run locally.

To use the tool, a user only needs to paste an EPUB package document or ONIX record into the user interface. The viewer has options to display either the descriptive or compact display statements, as well as to select the display language and suppress fields for which no information is available.

The site provides some free sample records for testing purposes for users who not have access to digital publication metadata.The result dialog for the DAISY Accessibility Metadata Viewer has options at the top to control the display of the metadata. The metadata headings are laid out in a tabular format with their corresponding display statements to their right.
### Readium Mobile

**Web site**: [https://readium.org/mobile/](https://readium.org/mobile/)

**Organization**: [Readium Foundation](https://readium.org/)

Readium Mobile is an open source toolkit for ebooks, audiobooks and comics written in Swift & Kotlin with 60+ applications.

The implementation is as complete as possible, offering the flexibility to choose between compact or descriptive statements. It will be displayed in the bookshelf as well as in the catalog view (OPDS). A [dedicated documentation section](https://github.com/readium/swift-toolkit/blob/main/docs/Guides/Accessibility.md) is provided.

 At this moment, the certified information is not available because of a [placeholders localization issue](https://github.com/w3c/publ-a11y/issues/688) that has to be addressed by the working group.TThe book information panel contains Title, Identifier, Author, Publisher and Publication Date. After a separator, the section titled "Accessibility Claims" begins. The first toggle button allows to hide or show fields with no metadata, a second button allows to use descriptive instead of compact statements. Then the list of accessibility information is visible, starting with Ways of reading, followed by Navigation, Additional accessibility information, Hazards and Conformance.
### Thorium Desktop

**Web site**: [https://thorium.edrlab.org](https://thorium.edrlab.org)

**Organization**: [European Digital Reading Lab (edrlab)](https://edrlab.org/)

Thorium Desktop (formerly Thorium Reader) is a reading application available for MacOS, Windows and Linux.

The implementation focus on Ways of Reading and Navigation information that are always shown. All other information are available on user action thru a "More Information" toggle button. 

Complementary accessibility information on Thorium usage is available on the dedicated [accessibility section of the support webpage](https://thorium.edrlab.org/en/th3/500_accessibility/).

Thorium Desktop is open source and therefore can be forked, meaning that this same behavior can appear in other applications based on Thorium code.

 At this moment, the date of certification information is not available because of a [placeholders localization issue](https://github.com/w3c/publ-a11y/issues/688) that has to be addressed by the working group. The book information panel shows two titles: Publication details and Accessibility. The accessibility section is composed of the always shown titles Ways of Reading and Navigation. Then a "More Information" toggle button can include other accessibility information if they are available. The compact sentences are displayed and the descriptive ones are available as title of the line element, visually marked by a question mark pictogram. 

[↑](#title)