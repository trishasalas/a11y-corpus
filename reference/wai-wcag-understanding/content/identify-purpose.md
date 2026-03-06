---
source: wai-wcag-understanding
path: content/identify-purpose.html
type: general
---

Understanding Success Criterion 1.3.6: Identify Purpose

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.3.6:Identify Purpose (Level AAA) 

In content implemented using markup languages, the purpose of [user interface components](#dfn-user-interface-component), icons, and [regions](#dfn-region) can be [programmatically determined](#dfn-programmatically-determined). 
## Intent

The intent of this Success Criterion is to ensure that the purpose of many elements on a page can be programmatically determined, so that user agents can extract and present that purpose to users using different modalities. 

Many users with limited vocabularies rely on familiar terms or symbols in order to use the web. However, what is familiar to one user may not be familiar to another. When authors indicate the purpose, users can take advantage of personalization and user preferences to load a set of symbols or vocabulary familiar to them. 

This Success Criterion requires the author to programmatically associate the purpose of icons, regions and components (such as buttons, links, and fields) so that user agents can determine the purpose of each and adapt indicators or terminology to make them understandable for the user. It is achieved by adding semantics or metadata that provide this context. It is similar to adding role information (as required by 4.1.2) but instead of providing information about what the UI component is (such as an image) it provides information about what the component represents (such as a link to the home page). 

Identifying regions of the page allows people to remove or highlight regions with their user agent. 

Products for people who are non-vocal often use symbols to help users communicate. These symbols are in fact people's language. Unfortunately, many of these symbols are both subject to copyright and not interoperable. That means end users can only use one device, and cannot use content, apps, or assistive technologies that have not been made by a single company. 

This Success Criterion enables symbols to be interoperable so that symbol users can understand different content that was not just made by one company. When users' symbols are mapped to the same nodes, then user agents can load the user-understandable symbol. People can then buy the symbols and use them across different devices or applications. (Note that the symbols would still be proprietary, but they could then be interoperable.) 
## Benefits

People who benefit have many different cognitive disabilities including:

- Memory
- Focus and attention
- Language-related
- Executive function and decision making.

Meeting this Success Criterion helps users who need extra support or a familiar interface, including the need for: 

- Symbols and graphics with which users are familiar
- Fewer features and less cognitive overload
- Keyboard shortcuts

## Examples

- A website uses [ARIA landmarks](https://www.w3.org/TR/2017/NOTE-wai-aria-practices-1.1-20171214/examples/landmarks/index.html) to identify the regions of the page, and users can hide areas that do not have a role of `main`. 
- The links in the navigation of a website are marked up so that users can add their own icons. 
- Icons on a website are marked up so that users can substitute their own icon sets into the page. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [Issue-papers on personalization and preferences](https://rawgit.com/w3c/coga/master/issue-papers/personalization-preferences.html)
- An [example of adaptive page](https://github.com/ayelet-seeman/coga.personalisation/tree/ExampleWebPage/)
- [Background research document](https://w3c.github.io/wcag/coga/user-research.html)
- [Semantics for adaptive interfaces](https://w3c.github.io/personalization-semantics/)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

- Programmatically indicating the purpose of icons, regions and user interface components
- [ARIA11: Using ARIA landmarks to identify regions of a page](/techniques/aria/ARIA11) AND 
- Using microdata to markup user interface components (future link)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- Enabling user agents to find the version of the content that best fits their needs
- Using semantics to identify important features (e.g., `coga-simplification="simplest"`) 
- Using `aria-invalid` and `aria-required`
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)