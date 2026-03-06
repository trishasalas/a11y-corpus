---
source: coga
path: extension/critical-features.html
type: coga
---

Add SC Shortname
## **SC Text: Critical features**

**Critical features** and important information are above the fold and are accentuated in the main modality of the content.
## Suggestion for Priority Level (A/AA/AAA)

## Related Glossary additions or changes

**critical features **
: features that are required to complete the main role or tasks of the user interface

** main modality of the content **
: modalities considered in the design of the content

**above the fold **
: positioned in the upper part of a web page and so visible without scrolling down the page in the main modality of the content.
## What Principle and Guideline the SC falls within.

Under principle 2, Operable 

2.4 Provide ways to help users navigate, find content, and determine where they are. 

**Or**

Under principle 3 Understandable 

 3.2 Make Web pages appear and operate in predictable ways, 

**Or**

Under principle 3 Understandable 

3.3 Help users avoid and correct mistakes. 
## Description

The intent of this Success Criterion is that users who do not remember to use the scroll will be able to use critical features.

When the main features are under the fold, these users will be unable to complete the main task. Therefore, designers should either have critical features above the fold or have a clearly labeled mechanism to help users find critical feature (such as a menu button).

 This can also be achieved via personalization. 

For example , in an application for drafting an email, the send button is a critical feature without which the application has no use. The author must put any critical features, such as send, above the fold.

See the section on testability for additional clarity.
## Benefits

People with low executive function, impaired memory, and other cognitive and learning disabilities may not be able to find features that are under the fold and that require the use of the scroll bar. 

Many users are happy with important features being "discoverable" where they have to figure out or learn how to use them. The interface becomes a problem to solve. However people with some cognitive and learning disabilities may lack the executive function to figure this out, and people with impaired memory may not remember to use the scroll as a mechanism for finding content.
### See also

- [Gap analysis ](https://rawgit.com/w3c/coga/master/gap-analysis/)
- [User needs Table 4: Help and support ](https://rawgit.com/w3c/coga/master/gap-analysis/table.html)
- [Background research document](https://w3c.github.io/wcag/coga/user-research.html)
- [Semantics for adaptive interfaces](https://w3c.github.io/personalization-semantics/)
- [COGA Techniques](https://rawgit.com/w3c/coga/master/techniques/index.html)

## Testability

Testing requires three parts:

Part one: Identify critical features

Part two: Confirm that they are above the fold in the main modality of the content.

Part three: Confirm that they are accentuated in the main modality of the content. 

**Step 1 Identify critical feature **

Identify the main role or tasks of the page, such as: 

- sending an email 
- finding out how to contact us
- finding out what we do

**Note that the main role is usually identified in the page title**

Perform a dry run of the task. Review the steps involved. Identify what information needs to be read or what events need to be activated for each step and/or the main task. These are the critical features.

For example:

- If the main role is sending an email, drafting and sending an email are critical features
- If the main role is finding out how to contact us, then access to the contact information is the critical feature

**Step 2: Confirm they are above the fold**

Load the page in the main modalities of the content, such as a laptop and mobile device. Confirm critical features are viewable, or a clearly labeled mechanism is available to reach them (see sufficient techniques).

**Step 3: Confirm that they are accentuated in the main modality of the content. **

- Identify the main modality of the content (such as a visual screen)
- Confirm that a sufficient technique has been used to accentuate them OR
- Confirm with a focus group that 9 out of 10 users will consider them accentuated.

Note: We may need to define semantics in the header, accessibility conformance statement or other mechanism for declaring the main modality.

## Techniques

Sufficient techniques for "Critical features are above the fold"

- Critical features are above the fold 
- Providing a clear mechanisism to reach critical features above the fold, such as a clear link 
- Using coga-simplification semantics and personalization to identify, position, and accentuate features 

Sufficient techniques such that critical features are accentuated

- Critical features and important information to the user are visually differentiated and accentuated 
- Critical features appear before the other main content
- Using coga-simplification semantics and personalization to identify, position, and accentuate features 
- Auditory emphasis using a slightly louder content, a change in the pitch, or a change in the voice

##  working groups notes (optional)