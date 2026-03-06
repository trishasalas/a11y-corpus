---
source: wcag-eo
path: understanding/20/keyboard.html
type: general
---

Understanding Keyboard
# Understanding Keyboard

## Intent of Keyboard

The intent of this Success Criterion is to ensure that, wherever possible, content can be operated through a keyboard or keyboard interface (so an alternate keyboard can be used). When content can be operated through a keyboard or alternate keyboard, it is operable by people with no vision (who cannot use devices such as mice that require eye-hand coordination) as well as by people who must use alternate keyboards or input devices that act as keyboard emulators. Keyboard emulators include speech input software, sip-and-puff software, on-screen keyboards, scanning software and a variety of assistive technologies and alternate keyboards. Individuals with low vision also may have trouble tracking a pointer and find the use of software much easier (or only possible) if they can control it from the keyboard. 

Examples of "specific timings for individual keystrokes" include situations where a user would be required to repeat or execute multiple keystrokes within a short period of time or where a key must be held down for an extended period before the keystroke is registered. 

The phrase "except where the underlying function requires input that depends on the path of the user's movement and not just the endpoints" is included to separate those things that cannot reasonably be controlled from a keyboard. 

Most actions carried out by a pointing device can also be done from the keyboard (for example, clicking, selecting, moving, sizing). However, there is a small class of input that is done with a pointing device that cannot be done from the keyboard in any known fashion without requiring an inordinate number of keystrokes. Free hand drawing, watercolor painting, and flying a helicopter through an obstacle course are all examples of functions that require path dependent input. Drawing straight lines, regular geometric shapes, re-sizing windows and dragging objects to a location (when the path to that location is not relevant) do not require path dependent input. 

The use of MouseKeys would not satisfy this Success Criterion because it is not a keyboard equivalent to the application; it is a mouse equivalent (i.e., it looks like a mouse to the application). 

It is assumed that the design of user input features takes into account that operating system keyboard accessibility features may be in use. For example, modifier key locking may be turned on. Content continues to function in such an environment, not sending events that would collide with the modifier key lock to produce unexpected results. 
## Benefits of Keyboard

- People who are blind (who cannot use devices such as mice that require eye-hand coordination)
- People with low vision (who may have trouble finding or tracking a pointer indicator on screen) 
-  Some people with hand tremors find using a mouse very difficult and therefore usually use a keyboard 

## Examples of Keyboard

- 

**Example 1: A drawing Program.**

A drawing program allows users to create, size, position and rotate objects from the keyboard. 
- 

**Example 2: A drag and Drop Feature.**

An application that uses drag and drop also supports "cut" and "paste" or form controls to move objects. 
- 

**Example 3: Moving between and connecting discrete points.**

A connect-the-dots program allows the user to move between dots on a screen and use the spacebar to connect the current dot to the previous one. 
- 

**Example 4: Exception - Painting Program.**

A watercolor painting program passes as an exception because the brush strokes vary depending on the speed and duration of the movements. 
- 

**Example 5: Exception - Model helicopter flight training simulator.**

A model helicopter flight training simulator passes as an exception because the nature of the simulator is to teach real-time behavior of a model helicopter. 
- 

**Example 6: A PDA with an optional keyboard**

A PDA device that is usually operated via a stylus has an optional keyboard that can be attached. The keyboard allows full Web browsing in standard fashion. The Web content is operable because it was designed to work with keyboard-only access. 

## Resources for Keyboard

## Techniques for Keyboard

### Sufficient Techniques for Keyboard

1. [Ensuring keyboard control for all functionality](https://www.w3.org/WAI/WCAG21/Techniques/general/G202)
2. 

Ensuring keyboard control by using one of the following techniques.

  - [Using HTML form controls and links](https://www.w3.org/WAI/WCAG21/Techniques/html/H91)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF3)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF11)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF23)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL15)

3. 

[Providing keyboard-controllable event handlers](https://www.w3.org/WAI/WCAG21/Techniques/general/G90) using one of the following techniques: 

  - [Using both keyboard and other device-specific functions](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR20)
  - [Making JavaScript actions keyboard accessible](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR35)
  - [Using redundant keyboard and mouse event handlers](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR2)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL9)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL14)

4. 

[Preventing a keyboard trap in Flash content](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH17)**AND** using the following techniques as applicable: 

  - [Adding keyboard-accessible actions to static elements](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH22)
  - [Making actions keyboard accessible by using the click event on standard components](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH16)
  - [Using redundant keyboard and mouse event handlers in Flash](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH14)

### Additional Techniques (Advisory) for Keyboard

- Using XHTML role, state, and value attributes if repurposing static elements as interactive user interface components (future link) AND [Adding keyboard-accessible actions to static HTML elements](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR29)

### Failures for Keyboard

- [Failure due to using only pointing-device-specific event handlers (including gesture) for a function ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F54)
- [Failure due to using script to remove focus when focus is received](https://www.w3.org/WAI/WCAG21/Techniques/failures/F55)
- [Failure of Success Criterion 1.3.1 and 2.1.1 due to using scripting events to emulate links ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F42)