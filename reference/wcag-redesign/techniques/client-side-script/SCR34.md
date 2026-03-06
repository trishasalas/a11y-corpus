---
source: wcag-redesign
path: techniques/client-side-script/SCR34.html
type: general
---

SCR34: Calculating size and position in a way that scales with text size | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique SCR34:Calculating size and position in a way that scales with text size

This technique is **Sufficient** to meet [1.4.4: Resize Text](/understanding/resize-text) and **Sufficient** to meet [1.4.8: Visual Presentation](/understanding/visual-presentation) when used with [G146: Using liquid layout](../general/G146) and **Sufficient** to meet [1.4.10: Reflow](/understanding/reflow) .
## Applicability

Client-side scripting.

This technique relates to:

- [1.4.4: Resize Text](/understanding/resize-text) (Sufficient when used with Ensuring that text containers resize when the text resizes AND using measurements that are relative to other measurements in the content by using one or more of the following techniques: Techniques for text container resizing)
- [1.4.8: Visual Presentation](/understanding/visual-presentation) (Sufficient when used with [G146: Using liquid layout](../general/G146))
- [1.4.10: Reflow](/understanding/reflow) (Sufficient)

## Description

The objective of this technique is to calculate the size and position of elements in a way that will scale appropriately as the text size is scaled. 

There are four properties in JavaScript that help determine the size and position of elements: 

-  offsetHeight (the height of the element in pixels) 
-  offsetWidth (the width of the element in pixels) 
-  offsetLeft (the distance of the element from the left of its parent (offsetParent) in pixels) 
-  offsetTop (the distance of the element from the top of its parent (offsetParent) in pixels) 

Calculating the height and width using offsetHeight and offsetWidth is straightforward, but when calculating an object's left and top position as absolute values, we need to consider the parent element. The calculatePosition function below iterates through all of an element's parent nodes to give a final value. The function takes two parameters; objElement (the name of the element in question), and the offset property (offsetLeft or offsetTop): 
## Examples

### Example 1

The Javascript function:

```

function calculatePosition(objElement, strOffset)
{
    var iOffset = 0;

    if (objElement.offsetParent)
    {
        do 
        {
            iOffset += objElement[strOffset];
            objElement = objElement.offsetParent;
        } while (objElement);
    }

    return iOffset;
}

```

The following example illustrates using the function above by aligning an object beneath a reference object, the same distance from the left: 

```

// Get a reference object
var objReference = document.getElementById('refobject');
// Get the object to be aligned
var objAlign = document.getElementById('lineup');

objAlign.style.position = 'absolute';
objAlign.style.left = calculatePosition(objReference, 'offsetLeft') + 'px';
objAlign.style.top = calculatePosition(objReference, 'offsetTop') + objReference.offsetHeight + 'px'; 

```

### Other sources

*No endorsement implied.*

- [MSDN: Fix the Box Instead of Thinking Outside It](https://msdn.microsoft.com/en-us/library/bb250395(VS.85).aspx#cssenhancements_topic3)

## Related Techniques

- [C12](../css/C12)
- [C14](../css/C14)
- [C17](../css/C17)
- [C20](../css/C20)
- [C24](../css/C24)
- [G206](../general/G206)

## Tests

### Procedure

1. Open a page that is designed to adjust container sizes as text size changes. 
2. Increase the text size up to 200% using the browser's text size adjustment (not the zoom feature). 
3. Examine the text to ensure the text container size is adjusted to accommodate the size of the text. 
4. Ensure that no text is "clipped" or has disappeared as a result of the increase in text size. 

### Expected Results

- Checks #3 and #4 are true.
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)