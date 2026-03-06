---
source: wai-wcag-understanding
path: content/visible-controls.html
type: general
---

Understanding Success Criterion 3.2.7: Visible Controls

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.2.7:Visible Controls (Level AA) 

Where receiving pointer hover or keyboard focus triggers [user interface components](#dfn-user-interface-component) to be visible, information needed to identify that user interface components are available is visible, except when: 

- The information needed to identify the user interface components is available through an equivalent component that is visible on the same page or on a different step in a multi-step process without requiring pointer hover or keyboard focus; 
- The component is provided specifically to enhance the experience for keyboard navigation;
- A mechanism is available to make the information persistently visible;
- Hiding the information needed to identify the component is [essential](#dfn-essential). 
Note

User interface components can be available through other visible components such as sub-menus, edit buttons, tabs, or thumbnails of media. 

The working group is interested in feedback about whether there are Components determined by the user agent that should not be in scope. 
## Status

This understanding document is part of the [**draft** WCAG 2.2 content](https://w3c.github.io/wcag/guidelines/22/). It may change or be removed before the final WCAG 2.2 is published. 
## Intent

The intent of this Success Criterion is to ensure that user interface components (controls) can be found easily by people with cognitive disabilities, vision loss, and mobility and motor impairments. 

Some design approaches hide controls and require certain user interactions (such as mouseover) to display them. Where the hidden controls are needed to complete tasks, the difficulty in discovering the controls can leave some users with disabilities without a way to progress. 

People with low executive function, impaired memory, and other cognitive and learning disabilities may not be able to find hidden controls. If a hidden control is needed in order to progress, this can prevent some users from completing a task. Users who discover controls that display on hover may not remember how to show and operate the controls the next time they interact with the site. So even when a user is able to proceed, time on task can be affected for both one-time and repeated uses. 

One of the main challenges for people with vision loss is simply locating related controls on the screen, moving the mouse from control to control, and getting the keyboard focus to coincide with where they are looking. This Success Criterion can help reduce that cumulative load. 

People with vision loss may not see controls that display only on hover or focus, particularly if they display outside of the viewport. For users who require enlarged or magnified content, the portion of the content in the viewport may be significantly reduced. Low vision users may have 800 x 600 resolution as the default. They may look closely at the monitor from a few inches away due to limited acuity (inability to see detail) or Scotomas (blind spots). They may have a significant amount of head and neck movement while using content. When users don't see something on the screen, they may assume they are missing it — for example, that it’s in their blind spot or hidden in a menu — and go searching until they either find it or give up searching. 

People who use alternative input methods may have difficulty locating and operating controls that display only on hover or focus. For example, speech recognition users activate controls by speaking the name of the control. Functions that are only exposed through hover interaction or keyboard focus can pose significant barriers to alternative input methods. 

Information needed to identify controls does not need to be visible all the time. But information needed to identify controls must be visible *when the controls are needed* without hover interaction or keyboard focus. Controls can be available through a persistent ***visible entry point***, such as a menu button that opens subitems. In a multi-step process or multi-part form, controls may be hidden in an earlier step or part; however, at the time the user can move the process forward, the information needed to identify the control, which is usually the control itself, must be visible without hover interaction or keyboard focus. 

Ideally the information needed to identify controls exist would be visible all the time. Controls can be available through a persistent visible entry point, such as a menu button that opens subitems. There are also several exceptions outlined in the criterion text: 

- If controls are provided in multiple locations on a page or at multiple points within a process, at least one of the instances of the control must be visible without hover interaction or keyboard focus. For example, with an email reader some controls such as Trash may be visible when hovering over individual messages in the inbox list view. Those controls will always be visible on the email view so they do not need to be persistently visible on the inbox view. 
- If the control is to enhance keyboard navigation. For example, a link that skips from the top of the page to the navigation could become visible only on focus. 
- If there is a mechanism to make the indicators persistently visible. For example, a button at the top of the page could make all the hidden controls visible without needing to hover over them. 
- If hiding the information needed to identify the component is essential. For example, a memory game hides the controls for selecting a card to flip over. 

Information needed to identify user interface components is usually the component itself; however, there are situations where controls are not visible. Complex components such as video players and carousels often include controls that are visible on hover. The presence of the complex component — for example, the carousel component or the video image — provides the “Information needed to identify the user interface components.” For a carousel, controls displayed on hover should also be displayed when the carousel is activated. For a video player, activating the video image should launch the video (sometimes in a new window), at which point more video player controls, including controls displayed previously on hover, should be visible. Some users may still struggle if video controls are not persistently visible, so there is benefit to providing a mechanism that allows users to have the controls persistently visible. 

Many scenarios are out of scope because they do not rely on hover or focus, for example:

- Options/fields become visible because of a **selection** elsewhere on the form. For example, address and City fields only appearing once the user has selected a State. 
- An e-reader that allows the user to **select** a text passage and then pops-up a contextual toolbar with buttons that allows the user to interact with that text. 
- Controls that become visible upon scrolling, such as a confirmation button that only appears when the user has scrolled through all the content in a Terms and Conditions dialog. 

## Benefits

- People with cognitive and learning disabilities can more easily locate controls that allow them to successfully progress through a process. 
- People with memory impairments do not need to remember where controls are located.
- People with low vision do not need to coordinate visually searching for controls with the act of moving the pointer hover or keyboard focus. 
- People with mobility and motor impairments who use speech or other input methods do not need to use hover or focus to locate and operate controls. 

## Examples

- **Indication of which fields are editable: ** In a web editor, once a page is open for editing, all possible fields that can be edited always display a clear visible activation control, such as a pencil icon. 
- **Enable user to always show controls hidden until revealed by hover:** In a web editor that reveals hidden editing controls when a user hovers over them, a setting can be changed so that the editing controls are always shown by default, without requiring a hover event. 
- **Visible access to email controls: ** When viewing a list of emails the controls needed to delete or forward the email are not visible unless hovered. When an email has been selected for viewing, the same controls are persistently visible. 
Note

Other Success Criteria apply to the requirement for controls being “visible." Visibility is not limited to appearing graphically on the screen, but also includes following a meaningful sequence, not relying on sensory characteristics, and all other requirements under [1.4: Distinguishable](../../understanding/distinguishable). 
## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G222: Provide persistently visible controls ](/techniques/general/G222)
2. Indicate programmatically that a control is important (future)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)