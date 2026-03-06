---
source: wai-wcag-understanding
path: content/keyboard.html
type: general
---

Understanding Success Criterion 2.1.1: Keyboard

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 2.1.1:Keyboard (Level A) 

All [functionality](#dfn-functionality) of the content is operable through a [keyboard interface](#dfn-keyboard-interface) without requiring specific timings for individual keystrokes, except where the underlying function requires input that depends on the path of the user's movement and not just the endpoints. Note

This exception relates to the underlying function, not the input technique. For example, if using handwriting to enter text, the input technique (handwriting) requires path-dependent input but the underlying function (text input) does not. Note

This does not forbid and should not discourage providing mouse input or other input methods in addition to keyboard operation. 
## Intent

The intent of this Success Criterion is to ensure that, wherever possible, content can be operated through a keyboard or keyboard interface (so an alternate keyboard can be used). When content can be operated through a keyboard or alternate keyboard, it is operable by people with no vision (who cannot use devices such as mice that require eye-hand coordination) as well as by people who must use alternate keyboards or input devices that act as keyboard emulators. Keyboard emulators include speech input software, sip-and-puff software, on-screen keyboards, scanning software and a variety of assistive technologies and alternate keyboards. Individuals with low vision also may have trouble tracking a pointer and find the use of software much easier (or only possible) if they can control it from the keyboard. 

Examples of "specific timings for individual keystrokes" include situations where a user would be required to repeat or execute multiple keystrokes within a short period of time or where a key must be held down for an extended period before the keystroke is registered. 

The phrase "except where the underlying function requires input that depends on the path of the user's movement and not just the endpoints" is included to separate those things that cannot reasonably be controlled from a keyboard. 

Most actions carried out by a pointing device can also be done from the keyboard (for example, clicking, selecting, moving, sizing). However, there is a small class of input that is done with a pointing device that cannot be done from the keyboard in any known fashion without requiring an inordinate number of keystrokes. Free hand drawing, watercolor painting, and flying a helicopter through an obstacle course are all examples of functions that require path dependent input. Drawing straight lines, regular geometric shapes, re-sizing windows and dragging objects to a location (when the path to that location is not relevant) do not require path dependent input. 

The use of MouseKeys would not satisfy this Success Criterion because it is not a keyboard equivalent to the application; it is a mouse equivalent (i.e., it looks like a mouse to the application). 

It is assumed that the design of user input features takes into account that operating system keyboard accessibility features may be in use. For example, modifier key locking may be turned on. Content continues to function in such an environment, not sending events that would collide with the modifier key lock to produce unexpected results. 
## Benefits

- People who are blind (who cannot use devices such as mice that require eye-hand coordination)
- People with low vision (who may have trouble finding or tracking a pointer indicator on screen) 
-  Some people with hand tremors find using a mouse very difficult and therefore usually use a keyboard 

## Examples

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

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G202: Ensuring keyboard control for all functionality](/techniques/general/G202)
2. 

Ensuring keyboard control by using one of the following techniques.

  - [H91: Using HTML form controls and links](/techniques/html/H91)
  - [PDF3: Ensuring correct tab and reading order in PDF documents](/techniques/pdf/PDF3)
  - [PDF11: Providing links and link text using the Link annotation and the /Link structure element in PDF documents](/techniques/pdf/PDF11)
  - [PDF23: Providing interactive form controls in PDF documents](/techniques/pdf/PDF23)
  - [SL15: Providing Keyboard Shortcuts that Work Across the Entire Silverlight Application](/techniques/silverlight/SL15)

3. 

[G90: Providing keyboard-triggered event handlers](/techniques/general/G90) using one of the following techniques: 

  - [SCR20: Using both keyboard and other device-specific functions](/techniques/client-side-script/SCR20)
  - [SCR35: Making actions keyboard accessible by using the onclick event of anchors and buttons](/techniques/client-side-script/SCR35)
  - [SCR2: Using redundant keyboard and mouse event handlers](/techniques/client-side-script/SCR2)
  - [SL9: Handling Key Events to Enable Keyboard Functionality in Silverlight](/techniques/silverlight/SL9)
  - [SL14: Providing Custom Control Key Handling for Keyboard Functionality in Silverlight](/techniques/silverlight/SL14)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- Using XHTML role, state, and value attributes if repurposing static elements as interactive user interface components (future link) AND [SCR29: Adding keyboard-accessible actions to static HTML elements](/techniques/client-side-script/SCR29)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F54: Failure of Success Criterion 2.1.1 due to using only pointing-device-specific event handlers (including gesture) for a function](/techniques/failures/F54)
- [F55: Failure of Success Criteria 2.1.1, 2.4.7, and 3.2.1 due to using script to remove focus when focus is received](/techniques/failures/F55)
- [F42: Failure of Success Criteria 1.3.1, 2.1.1, 2.1.3, or 4.1.2 when emulating links](/techniques/failures/F42)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)