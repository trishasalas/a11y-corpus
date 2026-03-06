---
source: silver
path: methods/decorative-images/glossary.html
type: wcag3
---

Method - Glossary
## Accessible Name

The *accessible name* is the programmatically determined name of a user interface element that is [included in the accessibility tree](#included-in-the-accessibility-tree).

The accessible name is calculated using the [accessible name and description computation](https://www.w3.org/TR/accname).

For native markup languages, such as HTML and SVG, additional information on how to calculate the accessible name can be found in [HTML Accessibility API Mappings 1.0, Accessible Name and Description Computation (working draft)](https://www.w3.org/TR/html-aam/#accessible-name-and-description-computation) and [SVG Accessibility API Mappings, Name and Description (working draft)](https://www.w3.org/TR/svg-aam/#mapping_additional).

For more details, see [ACT’s examples of accessible name](https://act-rules.github.io/pages/examples/accessible-name/).

**Note:** As per the [accessible name and description computation](https://www.w3.org/TR/accname), each element always has an accessible name. When no accessible name is provided, the element will nonetheless be assigned an empty (`""`) one.

**Note:** As per the [accessible name and description computation](https://www.w3.org/TR/accname), accessible names are [flat string](https://www.w3.org/TR/accname-1.1/#terminology) trimmed of leading and trailing whitespace. Notably, it is not possible for a non-empty accessible name to be composed only of whitespace since these must be trimmed.
## Accessibility Support For Accessible Name

- Because the [accessible name and description computation](https://www.w3.org/TR/accname) is not clear about which whitespace are considered, browsers behave differently when trimming and flattening the accessible name. For example, some browsers completely trim non-breaking spaces while some keep them in the accessible name.
- There exists a popular browser which does not perform the same trimming and flattening depending whether the accessible name comes from content, an `aria-label` attribute, or an `alt` attribute.
- There exists a popular browser which assign no accessible name (`null`) when none is provided, instead of assigned an empty accessible name (`""`).
- The [accessible name and description computation](https://www.w3.org/TR/accname) suggest that if an `aria-labelledby` attribute refers to an existing but empty element, the computation should stop and return an empty name without defaulting to the next steps. Several user agents and assistive technologies chose to use the next step in the computation in this case.

## Accessibility Support For Definition Of Semantic Role For Semantic Role

- There exist popular web browsers and assistive technologies which do not correctly implement [Presentational Roles Conflict Resolution](https://www.w3.org/TR/wai-aria-1.1/#conflict_resolution_presentation_none). These technologies will not [include in the accessibility tree](#included-in-the-accessibility-tree) elements that should be, according to Specifications. Thus, some elements that should have their *semantic role* fixed by case **Conflict** above are instead falling into case **Explicit** and are hidden for users of assistive technologies.
- A similar conflict exists for [focusable](#focusable) elements with a `aria-hidden="true"` attribute. The WAI ARIA specification does not explain how to solve it. Some browsers give precedence to the element being focusable (and expose it in the accessibility tree) while some give precedence to the `aria-hidden` attribute (and hide the element).

## Accessibility Support For Explicit Semantic Role

Some browsers and assistive technologies treat the tokens of the `role` attribute as case-sensitive. Unless lowercase letters are used for the value of the `role` attribute, not all user agents will be able to interpret the tokens correctly. [ARIA in HTML (working draft)](https://www.w3.org/TR/html-aria/) also specifies that [authors must use lowercase letters for the `role` and `aria-*` attributes](https://www.w3.org/TR/html-aria/#case-sensitivity).
## Accessibility Support For Implicit Semantic Role

Images with an empty `alt` attribute should have an implicit role of `presentation`, according to the [HTML Accessibility API Mapping (work in progress)](https://www.w3.org/TR/html-aam-1.0/#html-element-role-mappings). However, there are several popular browsers that do not treat images with empty `alt` attribute as having a role of `presentation`. Instead, they add the `img` element to the accessibility tree with a role of either `img` or `graphic`.
## Ancestor

An object A is called an ancestor of an object B if and only if B is a descendant of A.
## Current Request

An `img` element has a current request and a pending request. The current request is initially set to a new image request. The pending request is initially set to null.
## Explicit Semantic Role

The *explicit semantic role* of an element is determined by its [role attribute](https://www.w3.org/TR/role-attribute/) (if any).

The [role attribute](https://www.w3.org/TR/role-attribute/) takes a list of tokens. The explicit semantic role is the first valid role in this list. The valid roles are all non-abstract roles from [WAI-ARIA Specifications](#wai-aria-specifications). If the element has no [role attribute](https://www.w3.org/TR/role-attribute/), or if it has one with no valid role, then this element has no explicit semantic role.

Other roles may be added as they become available. Not all roles will be supported in all assistive technologies. Testers are encouraged to adjust which roles are allowed according to the [accessibility support base line](https://www.w3.org/TR/WCAG-EM/#step1c). For the purposes of executing test cases in all rules, it should be assumed that all roles are supported by assistive technologies so that none of the roles fail due to lack of accessibility support.
## Flat Tree

While Selectors operates on the DOM tree as the host language presents it, with separate trees that are unreachable via the standard parent/child relationship, the rest of CSS needs a single unified tree structure to work with. This is called the flattened element tree (or flat tree)
## Focusable

Elements that can become the target of keyboard input as described in the [HTML specification of focusable](https://html.spec.whatwg.org/multipage/interaction.html#focusable-area) and [HTML specification of can be focused](https://html.spec.whatwg.org/multipage/interaction.html#focusable).
## Hidden State

An HTML element’s *hidden state* is “true” if at least one of the following is true for itself or any of its [ancestors](https://dom.spec.whatwg.org/#concept-tree-ancestor) in the [flat tree](https://drafts.csswg.org/css-scoping/#flat-tree):

- has a `hidden` attribute; or
- has a [computed](https://www.w3.org/TR/css-cascade/#computed-value)CSS property `display` of `none`; or
- has a [computed](https://www.w3.org/TR/css-cascade/#computed-value) CSS property `visibility` of `hidden`; or
- has an `aria-hidden` attribute set to `true`

In any other case, the element’s *hidden state* is “false”.
## Image Request State

An image request has a state, current URL, and image data. An image request's state is one of the following:

**Unavailable**
: The user agent hasn't obtained any image data, or has obtained some or all of the image data but hasn't yet decoded enough of the image to get the image dimensions.

**Partially available**
: The user agent has obtained some of the image data and at least the image dimensions are available.

**Completely available**
: The user agent has obtained all of the image data and at least the image dimensions are available.

**Broken**
: The user agent has obtained all of the image data that it can, but it cannot even decode the image enough to get the image dimensions (e.g. the image is corrupted, or the format is not supported, or no data could be obtained).
## Implicit Semantic Role

The *implicit semantic role* of an element is a pre-defined value given by the host language which depends on the element and its ancestors.

Implicit roles for HTML and SVG, are documented in the [HTML accessibility API mappings (working draft)](https://www.w3.org/TR/html-aam/#html-element-role-mappings) and the [SVG accessibility API mappings (working draft)](https://www.w3.org/TR/svg-aam/#mapping_role_table).
## Included In The Accessibility Tree

Elements included in the accessibility tree of platform specific accessibility APIs. Elements in the accessibility tree are exposed to assistive technologies, allowing users to interact with the elements in a way that meet the requirements of the individual user.

The general rules for when elements are included in the accessibility tree are defined in the [core accessibility API mappings](https://www.w3.org/TR/core-aam/). For native markup languages, such as HTML and SVG, additional rules for when elements are included in the accessibility tree can be found in the [HTML accessibility API mappings (working draft)](https://www.w3.org/TR/html-aam/) and the [SVG accessibility API mappings (working draft)](https://www.w3.org/TR/svg-aam/).

For more details, see [ACT’s examples of included in the accessibility tree](https://act-rules.github.io/pages/examples/included-in-the-accessibility-tree/).

**Note:** Users of assistive technologies might still be able to interact with elements that are not included in the accessibility tree. An example of this is a [focusable](#focusable) element with an `aria-hidden` attribute with a value of `true`. Such an element could still be interacted using sequential keyboard navigation regardless of the assistive technologies used, even though the element would not be included in the accessibility tree.
## Marked As Decorative

An element is *marked as decorative* if one of the following conditions is true:

- it has an [explicit role](#explicit-role) of `none` or `presentation`; or
- it is an `img` element with an `alt` attribute whose value is the empty string (`alt=""`), and with no [explicit role](#explicit-role).

Elements are marked as decorative as a way to convey the intention of the author that they are [pure decoration](https://www.w3.org/TR/WCAG21/#dfn-pure-decoration). It is different from the element actually being [pure decoration](https://www.w3.org/TR/WCAG21/#dfn-pure-decoration) as authors may make mistakes. It is different from the element being effectively ignored by assistive technologies as rules such as [presentational roles conflict resolution](https://www.w3.org/TR/wai-aria-1.1/#conflict_resolution_presentation_none) may overwrite this intention.

Elements can also be ignored by assistive technologies if their [hidden state](#hidden-state) is true. This is different from marking the element as decorative and does not convey the same intention. Notably, the [hidden state](#hidden-state) of an element may change as users interact with the page (showing and hiding elements) while being marked as decorative should stay the same through all states of the page.
## Roles Supporting Name from Author

All roles support name from author with two exceptions. The roles that do not support name from author are presentation and none.
## Outcome

An *outcome* is a conclusion that comes from evaluating an ACT Rule on a [test subject](https://www.w3.org/TR/act-rules-format/#test-subject) or one of its constituent [test target](https://www.w3.org/TR/act-rules-format/#test-target). An outcome can be one of the three following types:

**Inapplicable:**
: No part of the test subject matches the applicability.

**Passed:**
: A [test target](https://www.w3.org/TR/act-rules-format/#test-target) meets all expectations.

**Failed:**
: A [test target](https://www.w3.org/TR/act-rules-format/#test-target) does not meet all expectations

**Note:** A rule has one `passed` or `failed` outcome for every [test target](https://www.w3.org/TR/act-rules-format/#test-target). When there are no test targets the rule has one `inapplicable` outcome. This means that each [test subject](https://www.w3.org/TR/act-rules-format/#test-subject) will have one or more outcomes.

**Note:** Implementations using the [EARL 1.0 Schema](https://www.w3.org/TR/EARL10-Schema/) can express the outcome with the [outcome property](https://www.w3.org/TR/EARL10-Schema/#outcome). In addition to `passed`, `failed` and `inapplicable`, EARL 1.0 also defined an `incomplete` outcome. While this cannot be the outcome of an ACT Rule when applied in its entirety, it often happens that rules are only partially evaluated. For example, when applicability was automated, but the expectations have to be evaluated manually. Such “interim” results can be expressed with the `incomplete` outcome.
## Pure Decoration

serving only an aesthetic purpose, providing no information, and having no functionality.

**Note:** Text is only purely decorative if the words can be rearranged or substituted without changing their purpose.
## Semantic Role

The *semantic role* of an element is determined by the first of these cases that applies:

**Conflict:**
: If the element is [marked as decorative](#marked-as-decorative), but the element is [included in the accessibility tree](#included-in-the-accessibility-tree); or would be [included in the accessibility tree](#included-in-the-accessibility-tree) when its [hidden state](#hidden-state) is false, then its *semantic role* is its [implicit role](#implicit-role).

**Explicit:**
: If the element has an [explicit role](#explicit-role), then its *semantic role* is its [explicit role](#explicit-role).

**Implicit:**
: The *semantic role* of the element is its [implicit role](#implicit-role).
## Visible

Content perceivable through sight.

Content is considered *visible* if making it fully transparent would result in a difference in the pixels rendered for any part of the document that is currently within the viewport or can be brought into the viewport via scrolling.

[Content is defined in WCAG](https://www.w3.org/TR/WCAG21/#dfn-content).

For more details, see [ACT examples of visible](https://act-rules.github.io/pages/examples/visible/).
## WAI-ARIA Specifications

The *WAI-ARIA Specifications* group both the WAI ARIA W3C Recommendation and ARIA modules, namely:

- [Accessible Rich Internet Applications (WAI-ARIA) 1.1](https://www.w3.org/TR/wai-aria-1.1/)
- [WAI-ARIA Graphics Module 1.0](https://www.w3.org/TR/graphics-aria-1.0/)
- [Digital Publishing WAI-ARIA Module 1.0](https://www.w3.org/TR/dpub-aria-1.0/)

**Note:** depending on the type of content being evaluated, part of the specifications might be irrelevant and should be ignored.