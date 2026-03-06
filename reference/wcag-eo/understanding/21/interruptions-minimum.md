---
source: wcag-eo
path: understanding/21/interruptions-minimum.html
type: general
---

Understanding Interruptions (Minimum)
# Understanding Interruptions (Minimum)

## Intent

The intent of this Success Criterion is to avoid interrupting users during their interaction with a Web page. When users are distracted, especially users with impaired attention or memory, they may forget what they were doing and abandon the task. This can happen even when the original task is extremely important.

Where a site may generate interruptions, the user must be able to postpone or suppress them, such that: 

1. Popups and other interruptions can be easily delayed or turned off [Editor: do we need a definition for popup?]
2. Media events can be easily delayed or turned off [Editor: how is this different from Pause, Hide, Stop?]
3. Chat functions can be easily turned off and on again 
4. Non-critical messages can easily be turned off and on again 

Changes in content that are not initiated by the user must be avoided. Secondary content (such as special offers or complementary material) should be easily identified, controlled and turned off.

Other potential distractions are covered by existing WCAG Success Criteria [Pause, Stop, Hide](pause-stop-hide), [Audio Control](audio-control), [Three Flashes or Below Threshold](three-flashes-or-below-threshold), [Low or No Background Audio](low-or-no-background-audio), [Timing Adjustable](timing-adjustable). These success criteria are aimed at specific considerations which can have repercussions on certain user groups, but also have a broader effect of reducing distractions for all users.
## Benefits

- Removing distractions allows some people with cognitive disabilities to more easily maintain focus on the current action being performed. This is fully discussed in the [Distraction](https://rawgit.com/w3c/coga/master/issue-papers/distractions.html) Issue paper
- Removing distractions can benefit users with a range of disabilities. Different users may find that distractions like popups disrupt their assistive technology output, or cause them to lose their reading location on the page. 
- Avoiding changes in content that are not initiated by the user can help ensure users complete the primary task intended by the author.

## Examples

### Popus can be turned off by the user

Overlays, such as those designed to notify the user of new features, can be easily toggled off by the user through a 'show no more messages' checkbox on the overlays. Instructions on how to re-enable the overlays are included if the user chooses this option.
### Chat functions can be disabled

A chat function that offers real-time assistance can be closed by users, so that they are not distracted by new content which appears that is not the result of their actions. A prominent mechanism to re-open the chat function is available.
### Status updates can be turned off by the user

Status notices which appear in a region of the screen, and which may distract certain users, can be disabled through a checkbox. The same checkbox allows the user to toggle the updates back on.
## Resources

- [Gap analysis section X .... ](https://rawgit.com/w3c/coga/master/gap-analysis/)
- [User needs Table 2: Context and distractions](https://rawgit.com/w3c/coga/master/gap-analysis/table.html)
- [Background research document](https://w3c.github.io/wcag/coga/user-research.html)
- [Semantics for adaptive interfaces](https://rawgit.com/w3c/coga/master/issue-papers/links-buttons.html)
- [Script for personalization](https://www.w3.org/WAI/PF/cognitive-a11y-tf/wiki/Easy_Personalization) and [Example for personalization](https://github.com/ayelet-seeman/coga.personalisation)
- [Personalization and Preferences](https://rawgit.com/w3c/coga/master/issue-papers/personalization-preferences.html)
- [COGA Techniques](https://rawgit.com/w3c/coga/master/techniques/index.htm)
- [Attention Alert: A Study on Distraction Reveals Some Surprises](https://www.psychologytoday.com/blog/rewired-the-psychology-technology/201204/attention-alert-study-distraction-reveals-some)
- [Experimentally Induced Distraction Impacts Cognitive but not Emotional Processes in Think-Aloud Cognitive Assessment](http://www.ncbi.nlm.nih.gov/pmc/articles/PMC4033004/)
- Wiig, E. H., & Austin, P. W. (1972). Visual attention and distraction in aphasic and non-aphasic children. *Perceptual and motor skills*, *35*(3), 863-866.

## Techniques

### Sufficient

Techniques that are sufficient to meet the Guideline or Success Criterion.
#### Situation

- [ID](idref) [AND [ID](idref)]* [using] 

  - [ID](idref)

## Advisory

Techniques that are not sufficient by themselves to meet the Guideline or Success Criterion.

Same template as sufficient techniques.
## Failure

Techniques that document conditions that would cause the page not to meet the Guideline or Success Criterion, even if sufficient techniques are also used.

Same template as sufficient techniques.