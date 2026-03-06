---
source: wcag-eo
path: understanding/20/timing-adjustable.html
type: general
---

Understanding Timing Adjustable
# Understanding Timing Adjustable

## Intent of Timing Adjustable

The intent of this Success Criterion is to ensure that users with disabilities are given adequate time to interact with Web content whenever possible. People with disabilities such as blindness, low vision, dexterity impairments, and cognitive limitations may require more time to read content or to perform functions such as filling out on-line forms. If Web functions are time-dependent, it will be difficult for some users to perform the required action before a time limit occurs. This may render the service inaccessible to them. Designing functions that are not time-dependent will help people with disabilities succeed at completing these functions. Providing options to disable time limits, customize the length of time limits, or request more time before a time limit occurs helps those users who require more time than expected to successfully complete tasks. These options are listed in the order that will be most helpful for the user. Disabling time limits is better than customizing the length of time limits, which is better than requesting more time before a time limit occurs. 

Any process that happens without user initiation after a set time or on a periodic basis is a time limit. This includes partial or full updates of content (for example, page refresh), changes to content, or the expiration of a window of opportunity for a user to react to a request for input. 

 It also includes content that is advancing or updating at a rate beyond the user's ability to read and/or understand it. In other words, animated, moving or scrolling content introduces a time limit on a users ability to read content. 

In some cases, however, it is not possible to change the time limit (for example, for an auction or other real-time event) and exceptions are therefore provided for those cases. 

**Notes regarding server time limits**

- Timed server redirects can be found below under Common Failures.
- Non-timed server redirects (e.g., 3xx response codes) are not applicable because there is no time limit: they work instantly. 
- This Success Criterion applies only to time limits that are set by the content itself. For example, if a time limit is included in order to address security concerns, it would be considered to have been set by the content because it is designed to be part of the presentation and interaction experience for that content. Time limits set externally to content, such as by the user agent or by factors intrinsic to the Internet are not under the author's control and not subject to WCAG conformance requirements. Time limits set by Web servers should be under the author's/organization's control and are covered. (Success Criteria [2.2.3](no-timing), [2.2.4](interruptions) and [2.2.5](re-authenticating) may also apply.) 
- Ten times the default was chosen based on clinical experience and other guidelines. For example, if 15 seconds is allowed for a user to respond and hit a switch, 150 seconds would be sufficient to allow almost all users to hit a switch even if they had trouble. 
- 20 seconds was also based on clinical experience and other guidelines. 20 seconds to hit 'any switch' is sufficient for almost all users including those with spasticity. Some would fail, but some would fail all lengths of time. A reasonable period for requesting more time is required since an arbitrarily long time can provide security risks to all users, including those with disabilities, for some applications. For example, with kiosks or terminals that are used for financial transactions, it is quite common for people to walk away without signing off. This leaves them vulnerable to those walking up behind them. Providing a long period of inactivity before asking, and then providing a long period for the person to indicate that they are present can leave terminals open for abuse. If there is no activity the system should ask if the user is there. It should then ask for an indication that a person is there ('hit any key') and then wait long enough for almost anyone to respond. For "hit any key," 20 seconds would meet this. If the person indicates that they are still present, the device should return the user to the exact condition that existed before it asked the question. 
- 20 hours was chosen as an upper limit because it is longer than a full waking day. 

In cases where timing is not an intrinsic requirement but giving users control over timed events would invalidate the outcome, a third party can control the time limits for the user (for example, granting double time on a test). 

See also [2.2.1: No Timing](no-timing). 
## Benefits of Timing Adjustable

- People with physical disabilities often need more time to react, to type and to complete activities. People with low vision need more time to locate things on screen and to read. People who are blind and using screen readers may need more time to understand screen layouts, to find information and to operate controls. People who have cognitive or language limitations need more time to read and to understand. People who are deaf and communicate in sign language may need more time to read information printed in text (which may be a second language for some). 
- In circumstances where a sign-language interpreter may be relating audio content to a user who is deaf, control over time limits is also important. 
- People with reading disabilities, cognitive limitations, and learning disabilities who may need more time to read or comprehend information can have additional time to read the information by pausing the content. 

## Examples of Timing Adjustable

- A Web site uses a client side time limit to help protect users who may step away from their computer. After a period of inactivity the Web page asks if the user needs more time. If it doesn't get a response – it times out. 
- A Web page has a field that automatically updates with the latest headlines in a rotating fashion. There is an interactive control that allows the user to extend the length of time between each update to as much as ten times the default. The control can be operated with either a mouse or a keyboard. 
- A Web page includes an animation which includes text that appears and disappears throughout. In some cases, the text is scrolling across the screen and in others, it is only displayed for a short time before it fades into the background. The page includes a pause button so that users who have trouble reading the text before it disappears can read it. 
- In an auction, there is a time limit on the amount of time a user has to submit a bid. Since the time limit applies to all users who want to bid on a particular item, it would be unfair to extend the time limit for any one particular user. Therefore, a time limit is required for this type of activity and no extension, adjustment, or deactivation of the time limit is required by this Success Criteria. 
- An on-line ticket-purchasing site gives the user two minutes to confirm a purchase before the seats are returned to the general pool. Because tickets on such sites can sell out quickly, holding a ticket longer than that may invalidate the nature of the site, so this is a case in which the timing is essential and cannot be extended without invalidating the activity. However, the site does move as much of the process out of the time-critical period as possible, for instance allowing users to provide necessary information like name, payment method, etc., before entering the time-critical stage. 
- A ticket-purchasing site allows the user two minutes to confirm purchase of selected seats, but warns the user when their time is almost out and allows the user to extend this time limit some number of times with a simple action such as clicking a "Extend time limit" button. 

## Resources for Timing Adjustable

## Techniques for Timing Adjustable

### Sufficient Techniques for Timing Adjustable

#### Situation A: If there are session time limits:

1. [Providing a checkbox on the first page of a multipart form that allows users to ask for longer session time limit or no session time limit ](https://www.w3.org/WAI/WCAG21/Techniques/general/G133)
2. [Providing a way for the user to turn the time limit off](https://www.w3.org/WAI/WCAG21/Techniques/general/G198)

#### Situation B: If a time limit is controlled by a script on the page:

1. [Providing a way for the user to turn the time limit off](https://www.w3.org/WAI/WCAG21/Techniques/general/G198)
2. [Providing the user with a means to set the time limit to 10 times the default time limit ](https://www.w3.org/WAI/WCAG21/Techniques/general/G180)
3. [Providing a script that warns the user a time limit is about to expire](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR16)**AND**[Allowing the user to extend the default time limit ](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR1)
4. [Providing a script that warns the user a time limit is about to expire and provides a way to extend it ](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH19)
5. [Allowing the user to extend the default time limit](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH24)
6. [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL21)

#### Situation C: If there are time limits on reading:

1. [G4: Allowing the content to be paused and restarted from where it was paused](https://www.w3.org/WAI/WCAG21/Techniques/general/G4)
2. [Providing a way for the user to turn the time limit off](https://www.w3.org/WAI/WCAG21/Techniques/general/G198)
3. [Using script to scroll content, and providing a mechanism to pause it](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR33)
4. [Providing a mechanism to allow user to display moving, scrolling, or repeating text in a static window ](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR36)

### Additional Techniques (Advisory) for Timing Adjustable

### Failures for Timing Adjustable

- [Failure due to using meta redirect with a time limit ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F40)
- [Failure due to using meta refresh with a time limit ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F41)
- [Failure due to using server-side techniques to automatically redirect pages after a time limit ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F58)