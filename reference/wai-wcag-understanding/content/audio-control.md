---
source: wai-wcag-understanding
path: content/audio-control.html
type: general
---

Understanding Success Criterion 1.4.2: Audio Control

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.4.2:Audio Control (Level A) 

If any audio on a Web page plays automatically for more than 3 seconds, either a [mechanism](#dfn-mechanism) is available to pause or stop the audio, or a mechanism is available to control audio volume independently from the overall system volume level. Note

Since any content that does not meet this success criterion can interfere with a user's ability to use the whole page, all content on the Web page (whether or not it is used to meet other success criteria) must meet this success criterion. See [Conformance Requirement 5: Non-Interference](#cc5). 
## Intent

Individuals who use screen reading software can find it hard to hear the speech output if there is other audio playing at the same time. This difficulty is exacerbated when the screen reader's speech output is software based (as most are today) and is controlled via the same volume control as the sound. Therefore, it is important that the user be able to turn off the background sound. Note: Having control of the volume includes being able to reduce its volume to zero. Note

Playing audio automatically when landing on a page may affect a screen reader user's ability to find the mechanism to stop it because they navigate by listening and automatically started sounds might interfere with that navigation. Therefore, we discourage the practice of automatically starting sounds (especially if they last more than 3 seconds), and encourage that the sound be *started* by an action initiated by the user after they reach the page, rather than requiring that the sound be *stopped* by an action of the user after they land on the page. 

See also [1.4.2: Low or No Background Audio](low-or-no-background-audio). 
## Benefits

- Individuals who use screen reading technologies can hear the screen reader without other sounds playing. This is especially important for those who are hard of hearing and for those whose screen readers use the system volume (so they cannot turn sound down and screen reader up). 
- This Success Criterion also benefits people who have difficulty focusing on visual content (including text) when audio is playing. 

## Examples

- An audio file begins playing automatically when a page is opened. However, the audio can be stopped by the user by selecting a "silent" link at the top of the page. 

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G60: Playing a sound that turns off automatically within three seconds](/techniques/general/G60)
2. [G170: Providing a control near the beginning of the Web page that turns off sounds that play automatically](/techniques/general/G170)
3. [G171: Playing sounds only on user request](/techniques/general/G171)
4. [SL24: Using AutoPlay to Keep Silverlight Media from Playing Automatically](/techniques/silverlight/SL24)
5. [SL3: Controlling Silverlight MediaElement Audio Volume](/techniques/silverlight/SL3)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F23: Failure of 1.4.2 due to playing a sound longer than 3 seconds where there is no mechanism to turn it off](/techniques/failures/F23)
- [F93: Failure of Success Criterion 1.4.2 for absence of a way to pause or stop an HTML5 media element that autoplays](/techniques/failures/F93)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)