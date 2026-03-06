---
source: wai-planning-and-implementation
path: pol.html
type: general
---

Developing Organizational Policies on Web Accessibility[-]()

**Status:** This is an in-progress, unapproved draft.
# Developing Organizational Policies on Web Accessibility

## Page contents

- [Introduction](#intro)
- [Reference standards](#reference)
- [Define conformance levels](#conformance)
- [Define scope of policy](#scope)
- [Set conformance milestones](#milestones)
- [Consider third-party content](#thirdparty)
- [Define monitoring and review process](#monitor)
- [Example policies](#examples)
- [Policy template](#template)
- [Next steps: Maintaining your policy](#maintain)
- [Longer term: Strategic planning](#strategic)

## Introduction

This guide helps you develop a policy for creating, managing, and delivering accessible websites. Refer to [Planning and Managing Web Accessibility](https://www.w3.org/WAI/impl/Overview) to learn about how such policies form part of a broader approach to implementing accessibility.
### Designing a policy

Your web accessibility policy may be standalone or integrated into other policies, such as non-discrimination or equal opportunity policies. Ideally web accessibility should also be reflected in related documents, such as brand guidelines, coding standards, and project management frameworks. This helps accessibility to be considered as a core feature rather than an afterthought.

Your organizational policy may be an internal document and not suitable for the public. To communicate your effort, consider providing a public accessibility statement that reflects your policy, goals, and achievements.
#### Example of simple policy

ACME Inc. is committed to ensuring that its website is accessible to people with disabilities. All the pages on our website will meet W3CWAI's [Web Content Accessibility Guidelines](/TR/WCAG/) 2.0, Level AA conformance. Any issues should be reported to [accessibility@acme.inc](mailto:accessibility@acme.inc).
## Reference standards

Reference specific standards in policy documents to ensure clear criteria for accessibility.The W3C Web Accessibility Initiative (WAI) provides a set of accessibility standards that are commonly recognized by governments and organizations from around the world. These include:

- **Web Content Accessibility Guidelines (WCAG) 2.0** is applicable to all web content and applications, including on mobile, television, and other delivery channels. The [WCAG Overview](/WAI/intro/wcag) provides more background.
- **Authoring Tool Accessibility Guidelines (ATAG) 2.0** is applicable for websites that provide users the opportunity to generate content, such as adding comments, posting to forums, or uploading images or videos. ATAG is also relevant if your organization provides tools, such as CMS's, for staff or customers to manage websites and content. The [ATAG Overview](/WAI/intro/atag) provides more background.
- **User Agent Accessibility Guidelines (UAAG) 2.0** is applicable when additional plug-ins, such as media players, are provided to deliver content or when custom controls are developed to provide non-standard functionality. UAAG may also be relevant where mobile applications deliver web content as part of the application, and to the procurement process if your organization provides browsers for staff. The [UAAG Overview](/WAI/intro/uaag) provides more background.

### Referencing Approaches

As technologies and standards continually evolve, it is important to keep policies current. Including accessibility requirements within the text of policies causes them to become outdated more quickly, and introduce gaps between current accessibility standards and older policies. Ideally a policy would reference the W3C/WAI standards, and define a mechanism to transition to newer versions of the standards when they become available.

Referencing options are explained in [Referencing Guidelines and Other Technical Specifications](/WAI/intro/linking#trs).

[back to page contents](#contents)
## Define conformance levels

W3C WAI guidelines provide three levels of conformance: A, AA, and AAA. The generally accepted level of conformance in many countries is Level AA. Selecting a conformance level that is realistically achievable for your particular organization is critical for the success of your policy. Once selected, specify what level of conformance is to be achieved for each referenced standard.
### Examples

#### Simple example of referencing WCAG

ACME Inc. seeks to make sure our website conforms to W3CWAI[WCAG](/TR/WCAG20/) 2.0 Level AA.
#### Example of reference to WCAG and ATAG

At ACME Inc. we seek to ensure all of our websites and web applications, both customer-facing and for internal use, conform to all Level AA success criteria of W3CWAI[WCAG 2.0](/TR/WCAG20/). We also aim to ensure that our authoring tools conform to all Level AA criteria of [ATAG](/TR/ATAG20/).

[back to page contents](#contents)
## Define scope of policy

Clearly state the scope of your policy, and how it applies to different parts of the websites in scope. This includes third-party, legacy, and mobile content and applications provided as part of these websites. Your policy may apply to websites internal to the organization, such as intranets, and to websites for external audiences. It also includes the tools used to create and to access your website.

Note that broader policies, for example for public websites and services or for access to workplace, may impact your scope considerations.
### Examples

#### Simple example of content scope

This policy applies to all new, updated, and existing web content on http://www.acme.inc/ and all content provided internally at http://intranet.acme.inc/.

[back to page contents](#contents)
## Set conformance milestones

For all items in scope of your policy, define clear and measureable milestones, including dates, by which each will be met. If the policy is already achieved, then indicate when the content was last reviewed. Deadlines should be realistic but issues should not be left too long.

In some cases, a phased approach might be appropriate by first quickly fixing significant accessibility barriers, then implementing fixes for other issues, for example, as part of a planned maintenance update. Clearly outline any details of this type of approach in your policy.
### Examples

#### Simple example of conformance milestone

By February 1, 20XX, ACME Inc's web content will meet WCAG 2.0, Level AA conformance.
#### Example of staged conformance milestones

By November 1, 20XX, ACME Inc's websites will meet WCAG 2.0, Level A conformance; and by May 1, 20XX web content will meet WCAG 2.0, Level AA conformance.
#### Example of supplier milestone

By June 1, 20XX, all vendors of content management systems (CMS) used by ACME Inc's should provide information regarding their plans for ATAG 2.0 conformance in future versions of their software. By June 1, 20XX ACME Inc. will preferentially purchase ATAG conformant authoring tools.

[back to page contents](#contents)
## Consider third-party content

Procured or syndicated third-party content needs to be considered as part of your accessibility policy. This is particularly relevant for third-party content that provides essential parts of a website. For example, this could include credit card payment services, video streaming channels, or online mapping services.

While website owners may not have full control over such content and services, they are responsible for ensuring accessibility or for providing accessible alternatives. For example, social media feeds may need to be monitored or moderated to ensure accessibility. See the WCAG 2.0 conformance requirement for [complete processes](https://www.w3.org/TR/WCAG20/#cc3) and the concept of [conforming alternate version](https://www.w3.org/TR/WCAG20/#conforming-alternate-versiondef) for more background.
### Examples

#### Example including third-party content scope

This policy applies to all web content produced or updated by ACME Inc. In addition, ACME Inc. will ensure third-party content providers are aware of our web accessibility policy. ACME Inc. will also favor providers based on their accessibility conformance claims.

[back to page contents](#contents)
## Define monitoring and review process

Progress towards policy goals should be reviewed regularly. Any changes in timescale or milestones that have been met should be updated in the policy.

Specify a recommended process and schedule for reviewing all web content and tools in scope to ensure that the target level of accessibility is maintained.

Capturing feedback from users who might find accessibility barriers can help you identify issues that need to be fixed. Your policy should include information on what mechanisms will be included and how feedback is to be handled and responded to.
### Examples

#### Example simple review policy

All areas of the ACME Inc. website will be reviewed annually using the process described at [Website Accessibility Conformance Evaluation Methodology](/TR/WCAG-EM/). Reviews are the responsibility of the ICT department. Accessibility checks will be incorporated into the publishing workflow for all new content.
#### Example of feedback policy

Each page of the website will include a link to a form allowing users to submit feedback on the site; this information will be compiled and considered during the review process. Any submitted feedback will be responded to within 48 hours.

[back to page contents](#contents)
## Example policies

### Example of simple policy

ACME Inc. is committed to ensuring the accessibility of its web content to people with disabilities. All of the content on our website will meet W3C WAI's [Web Content Accessibility Guidelines](/TR/WCAG/) 2.0, Level AA conformance. Any issues should be reported to [accessibility@acme.inc](mailto:accessibility@acme.inc).
### Comprehensive policies

More comprehensive policies may capture broader information, such as how the policy might be implemented, who or what departments are responsible, specific exclusions.

An [example comprehensive policy](examplepolicy) is provided.

[back to page contents](#contents)
## Policy template

In the template below, the [hints] in brackets are sections for you to complete.

[Organization name] is committed to ensuring accessibility of its website and intranet to people with disabilities. New and updated web content produced by our organization will meet [link to standard][version number], [level of conformance], by [compliance date].

Existing web content produced by our organization will meet our standard by [existing content compliance date].

Content provided for our site by third-party developers will meet [third-party content standard][version number] by [third-party content compliance date]. This [does/does not] include user-generated content.

We aim to ensure that our authoring tools and processes meet [authoring tools standard][version number] by [authoring tools compliance date]. By [preferential purchasing date] we will preferentially purchase authoring tools that meet or exceed our web accessibility policy.

This policy will be reviewed [review period] on or before the [policy review date]. This policy was last reviewed on [last review date], by [reviewer].

[back to page contents](#contents)
## Next steps: Maintaining your policy

If your policy includes milestones and references to particular standards by version number, then review the policy regularly to ensure that it is accurate and up-to-date. Any review should check if milestones have been met, as well as checking if any changes are required due to new or updated standards.

Consider whether the scope of your policy needs to be adjusted due to new content or significant changes to the structure of your website. Changes in authoring tools or processes may also need to be thought about.

[back to page contents](#contents)
## Longer term: Strategic planning

An accessibility policy is one part of a broader strategic approach to accessibility. Making accessibility an integral part of your web development strategy is more cost effective and efficient than considering it in isolation. There are several things you can do to help your organization create more accessible websites as standard.

[Planning and Managing Web Accessibility](Overview) outlines how to integrate accessibility throughout your web development. Ensure that when redesigns or updates are planned, accessibility is included from the start of the project. Accessibility is much less costly and time-consuming when tackled at the beginning of a project, rather than the end.

[back to page contents](#contents)
## Help improve this page

Please share your ideas, suggestions, or comments via email to the publicly-archived list [wai-eo-editors@w3.org](mailto:wai-eo-editors@w3.org?subject=%5bDeveloping%20Organizational%20Policies%20on%20Web%20Accessibility%5d) or via GitHub.[E-mail](mailto:wai-eo-editors@w3.org?subject=%5bDeveloping%20Organizational%20Policies%20on%20Web%20Accessibility%5d)[Fork & edit on GitHub](https://github.com/w3c/wai-planning-and-implementation/blob/gh-pages/pol.html)[New GitHub Issue](https://github.com/w3c/wai-planning-and-implementation/issues/new?title=[Developing%20Organizational%20Policies%20on%20Web%20Accessibility]&body=This%20is%20a%20comment%20related%20to%20the%20page%20[Developing%20Organizational%20Policies%20on%20Web%20Accessibility](//w3c.github.io/wai-planning-and-implementation/pol.html))