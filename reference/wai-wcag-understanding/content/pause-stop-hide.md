---
source: wai-wcag-understanding
path: content/pause-stop-hide.html
type: general
---

Understanding Success Criterion 2.2.2: Pause, Stop, Hide

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.2.2:Pause, Stop, Hide (Level A) 

For moving, [blinking](#dfn-blinking), scrolling, or auto-updating information, all of the following are true: 

**Moving, blinking, scrolling**
: For any moving, blinking or scrolling information that (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a mechanism for the user to [pause](#dfn-paused), stop, or hide it unless the movement, blinking, or scrolling is part of an activity where it is [essential](#dfn-essential); and 

**Auto-updating**
: For any auto-updating information that (1) starts automatically and (2) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it or to control the frequency of the update unless the auto-updating is part of an activity where it is essential. Note

For requirements related to flickering or flashing content, refer to [Guideline 2.3](#seizures-and-physical-reactions). Note

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the Web page (whether it is used to meet other success criteria or not) must meet this success criterion. See [Conformance Requirement 5: Non-Interference](#cc5). Note

Content that is updated periodically by software or that is streamed to the user agent is not required to preserve or present information that is generated or received between the initiation of the pause and resuming presentation, as this may not be technically possible, and in many situations could be misleading to do so. Note

An animation that occurs as part of a preload phase or similar situation can be considered essential if interaction cannot occur during that phase for all users and if not indicating progress could confuse users or cause them to think that content was frozen or broken. 
## Intent

The intent of this Success Criterion is to avoid distracting users during their interaction with a Web page. 

"Moving, blinking and scrolling" refers to content in which the visible content conveys a sense of motion. Common examples include motion pictures, synchronized media presentations, animations, real-time games, and scrolling stock tickers. "Auto-updating" refers to content that updates or disappears based on a preset time interval. Common time-based content includes audio, automatically updated weather information, news, stock price updates, and auto-advancing presentations and messages. The requirements for moving, blinking and scrolling content and for auto-updating content are the same except that: 

- authors have the option of providing the user with a means to control the frequency of updates when content is auto-updating and 
- there is no five second exception for auto-updating since it makes little sense to auto-update for a few seconds and then stop 

Content that moves or auto-updates can be a barrier to anyone who has trouble reading stationary text quickly as well as anyone who has trouble tracking moving objects. It can also cause problems for screen readers. 

Moving content can also be a severe distraction for some people. Certain groups, particularly those with attention deficit disorders, find blinking content distracting, making it difficult for them to concentrate on other parts of the Web page. Five seconds was chosen because it is long enough to get a user's attention, but not so long that a user cannot wait out the distraction if necessary to use the page. 

Content that is paused can either resume in real-time or continue playing from the point in the presentation where the user left off. 

1. 

Pausing and resuming where the user left off is best for users who want to pause to read content and works best when the content is not associated with a real-time event or status. Note

See [2.2.1: Timing Adjustable](timing-adjustable) for additional requirements related to time-limits for reading. 
2. 

Pausing and jumping to current display (when pause is released) is better for information that is real-time or "status" in nature. For example, weather radar, a stock ticker, a traffic camera, or an auction timer, would present misleading information if a pause caused it to display old information when the content was restarted. Note

Hiding content would have the same result as pausing and jumping to current display (when pause is released). 

For a mechanism to be considered "a mechanism for the user to pause," it must provide the user with a means to pause that does not tie up the user or the focus so that the page cannot be used. The word "pause" here is meant in the sense of a "pause button" although other mechanisms than a button can be used. Having an animation stop only so long as a user has focus on it (where it restarts as soon as the user moves the focus away) would not be considered a "mechanism for the user to pause" because it makes the page unusable in the process and would not meet this SC. 

It is important to note that the terms "blinking" and "flashing" can sometimes refer to the same content. 

- "Blinking" refers to content that causes a distraction problem. Blinking can be allowed for a short time as long as it stops (or can be stopped) 
- "Flashing" refers to content that can trigger a seizure (if it is more than 3 per second and large and bright enough). This cannot be allowed even for a second or it could cause a seizure. And turning the flash off is also not an option since the seizure could occur faster than most users could turn it off. 
- Blinking usually does not occur at speeds of 3 per second or more, but it can. If blinking occurs faster than 3 per second, it would also be considered a flash. 

## Benefits

- Providing content that stops blinking after five seconds or providing a mechanism for users to stop blinking content allows people with certain disabilities to interact with the Web page. 
- One use of content that blinks is to draw the visitor's attention to that content. Although this is an effective technique for all users with vision, it can be a problem for some users if it persists. For certain groups, including people with low literacy, reading and intellectual disabilities, and people with attention deficit disorders, content that blinks may make it difficult or even impossible to interact with the rest of the Web page. 

## Examples

- 

**An essential animation can be paused without affecting the activity**

A Web site helps users understand 'how things work' through animations that demonstrate processes. Animations have "pause" and "restart" buttons. 
- 

**A stock ticker**

 A stock ticker has "pause" and "restart" buttons. Pausing the ticker causes it to pause on the currently displayed stock. Restarting causes the ticker to resume from the stopped point but with a notice that the display is delayed. Since the intent of the stock ticker is usually to provide realtime information, there might also be a button that would advance the ticker to the most recently traded stock. 
- 

**A game is designed so that users take turns rather than competing in real-time**

One party can pause the game without invalidating the competitive aspect of it.
- 

**A Web advertisement**

An advertisement blinks to get viewers attention but stops after 5 seconds
- 

**A form prompt**

A form blinks an arrow near the submit button if a user finishes filling out the form but does not activate the submit button. The blinking stops after 5 seconds. 
- 

**An animation**

An animation runs in the upper portion of the page but has a "freeze animation" button near the bottom of the animation. 
- 

**A "loading" animation**

A preloader animation is shown on a page which requires a certain percentage of a large file to be downloaded before playback can begin. The animation is the only content on the page and instructs the user to please wait while the video loads. Because the moving content is not presented in parallel with other content, no mechanism to pause, stop or hide it needs to be provided, even though the animation may run for more than 5 seconds for users with slower connections. 
- 

**A full-page advertisement**

A site requires that all users view a 15 second advertisement before they can access free content available from their site. Because viewing the advertisement is a requirement for all users and because it is not presented in parallel with other content, no mechanism to pause, stop or hide it needs to be provided. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G4: Allowing the content to be paused and restarted from where it was paused](/techniques/general/G4)
2. [SL11: Pausing or Stopping A Decorative Silverlight Animation](/techniques/silverlight/SL11)
3. [SL12: Pausing, Stopping, or Playing Media in Silverlight MediaElements](/techniques/silverlight/SL12)
4. [SCR33: Using script to scroll content, and providing a mechanism to pause it](/techniques/client-side-script/SCR33)
5. [G11: Creating content that blinks for less than 5 seconds](/techniques/general/G11)
6. [G187: Using a technology to include blinking content that can be turned off via the user agent](/techniques/general/G187)
7. [G152: Setting animated gif images to stop blinking after n cycles (within 5 seconds)](/techniques/general/G152)
8. [SCR22: Using scripts to control blinking and stop it in five seconds or less](/techniques/client-side-script/SCR22)
9. [G186: Using a control in the Web page that stops moving, blinking, or auto-updating content](/techniques/general/G186)
10. [G191: Providing a link, button, or other mechanism that reloads the page without any blinking content](/techniques/general/G191)
11. [SL24: Using AutoPlay to Keep Silverlight Media from Playing Automatically](/techniques/silverlight/SL24)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F16: Failure of Success Criterion 2.2.2 due to including scrolling content where movement is not essential to the activity without also including a mechanism to pause and restart the content](/techniques/failures/F16)
- [F47: Failure of Success Criterion 2.2.2 due to using the blink element](/techniques/failures/F47)
- [F4: Failure of Success Criterion 2.2.2 due to using text-decoration:blink without a mechanism to stop it in less than five seconds](/techniques/failures/F4)
- [F50: Failure of Success Criterion 2.2.2 due to a script that causes a blink effect without a mechanism to stop the blinking at 5 seconds or less](/techniques/failures/F50)
- [F7: Failure of Success Criterion 2.2.2 due to an object or applet for more than five seconds](/techniques/failures/F7)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)