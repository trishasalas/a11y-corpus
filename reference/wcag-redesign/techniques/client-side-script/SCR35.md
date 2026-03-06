---
source: wcag-redesign
path: techniques/client-side-script/SCR35.html
type: general
---

SCR35: Making actions keyboard accessible by using the onclick event of anchors and buttons | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique SCR35:Making actions keyboard accessible by using the onclick event of anchors and buttons

This technique is **Sufficient** to meet [2.1.1: Keyboard](/understanding/keyboard) when used with [G90: Providing keyboard-triggered event handlers](../general/G90).
## Applicability

Script used with HTML or XHTML.

This technique relates to [2.1.1: Keyboard](/understanding/keyboard) (Sufficient when used with [G90: Providing keyboard-triggered event handlers](../general/G90)).
## Description

The objective of this technique is to demonstrate how to invoke a scripting function in a way that is keyboard accessible by attaching it to a keyboard-accessible control. In order to ensure that scripted actions can be invoked from the keyboard, they are associated with "natively actionable" HTML elements (links and buttons). The onclick event of these elements is device independent. While "onclick" sounds like it is tied to the mouse, the onclick event is actually mapped to the default action of a link or button. The default action occurs when the user clicks the element with a mouse, but it also occurs when the user focuses the element and hits enter or space, and when the element is triggered via the accessibility API.

This technique relies on client-side scripting. However, it is beneficial to provide a backup implementation or explanation for environments in which scripting is not available. When using anchor elements to invoke a JavaScript action, a backup implementation or explanation is provided via the `href` attribute. When using buttons, it is provided via a form post. 
## Examples

### Example 1

Link that runs a script and has no fallback for non-scripted browsers. This approach should only be used when script is relied upon as an Accessibility Supported Technology.

Even though we do not want to navigate from this link, we must use the href attribute on the `a` element in order to make this a true link and get the proper eventing. In this case, we're using "#" as the link target, but you could use anything. This link will never be navigated.

The "return false;" at the end of the doStuff() event handling function tells the browser not to navigate to the URI. Without it, the page would refresh after the script ran. 

```

<script> 
function doStuff()
 {
  //do stuff
    return false;
  }
</script>
<a href="#" onclick="return doStuff();">do stuff</a>

```

### Example 2

Link that runs script, but navigates to another page when script is not available. This approach can be used to create sites that don't rely on script, if and only if the navigation target provides the same functionality as the script. This example is identical to the example 1, except that its href is now set to a real page, dostuff.htm. Dostuff.htm must provide the same functionality as the script.The "return false;" at the end of the doStuff() event handling function tells the browser not to navigate to the URI. Without it, the browser would navigate to dostuff.htm after the script ran.

```

<script> 
function doStuff() 
 {  
  //do stuff  
  return false; 
 }
</script>
<a href="dostuff.htm" onclick="return doStuff();">do stuff</a>

```

A working example of this code is available. Refer to [Creating Action Links using JavaScript](../../working-examples/script-action-links/).
### Example 3

Button that runs a script and falls back to a form post for users without script. This approach can be used by sites that do not rely on script, if and only if the form post provides the same functionality as the script. The onsubmit="return false;" prevents the form from submitting. 

```

<script>
  function doStuff()
 {
     //do stuff
 }
</script>
<form action="doStuff.aspx" onsubmit="return false;">
 <input type="submit" value="Do Stuff" onclick="doStuff();" />
</form>

```

A working example of this code is available. Refer to [Creating Action Buttons using JavaScript](../../working-examples/script-action-buttons/).
### Example 4

Button that runs a script, implemented with input type="image". Note that an alt attribute must be added to the `input` to provide a text equivalent for the image. This approach should only be used when script is relied upon. 

```

<script>
  function doStuff()
  {
     //do stuff
   return false;
  }
</script>
<input  type="image"  src="stuff.gif"  alt="Do stuff"  onclick="return doStuff();" />

```

### Example 5

Button that runs a script, implemented with input type="submit", input type="reset" or input type="button". This approach should only be used when script is relied upon. 

```

<input type="submit" onclick="return doStuff();" value="Do Stuff" />

```

### Example 6

Button that runs a script, implemented with `button`…`/button`. This is valuable when you want more control over the look of your button. In this particular example, the button contains both an icon and some text. This approach should only be used when script is relied upon. 

```

<button onclick="return doStuff();">
 <img src="stuff.gif" alt="stuff icon">
 Do Stuff
</button>

```

### Other sources

*No endorsement implied.*

- [HTML 4.01 Scripts](https://www.w3.org/TR/REC-html40/interact/scripts.html)
- [HTML 4.01 Forms](https://www.w3.org/TR/REC-html40/interact/forms.html)
- [HTML 4.01 Links](https://www.w3.org/TR/REC-html40/struct/links.html)
- [Document Object Model (DOM) Technical Reports](https://www.w3.org/DOM/DOMTR)

## Related Techniques

- [G90](../general/G90)
- [G108](../general/G108)
- [H91](../html/H91)
- [SCR20](../client-side-script/SCR20)
- [SCR24](../client-side-script/SCR24)
- [F42](../failures/F42)
- [F59](../failures/F59)

## Tests

### Procedure

For all script actions associated with `a`, `button`, or `input` elements: 

1. 

In a user agent that supports Scripting 

  - Click on the control with the mouse. 
  - Check that the scripting action executes properly. 
  - If the control is an anchor element, check that the URI in the `href` attribute of the anchor element is not invoked. 
  - Check that it is possible to navigate to and give focus to the control via the keyboard.
  - Set keyboard focus to the control.
  - Check that pressing ENTER invokes the scripting action. 
  - If the control is an anchor element, check that the URI in the `href` attribute of the anchor element is not invoked. 

2. 

In a user agent that does not support Scripting 

  - Click on the control with the mouse.
  - If the control is an anchor element, check that the URI in the `href` attribute of the anchor element is invoked. 
  - Check that it is possible to navigate to and give focus to the control via the keyboard.
  - Set keyboard focus to the control.
  - If the control is an anchor element, check that pressing ENTER invokes the URI of the anchor element's `href` attribute.

### Expected Results

- All of the above checks are true. 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)