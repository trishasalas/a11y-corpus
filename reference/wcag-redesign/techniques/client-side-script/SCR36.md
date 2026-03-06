---
source: wcag-redesign
path: techniques/client-side-script/SCR36.html
type: general
---

SCR36: Providing a mechanism to allow users to display moving, scrolling, or auto-updating text in a static window or area | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique SCR36:Providing a mechanism to allow users to display moving, scrolling, or auto-updating text in a static window or area

This technique is **Sufficient** to meet [2.2.1: Timing Adjustable](/understanding/timing-adjustable).
## Applicability

Any technology that moves, blinks, or updates text and can create a static block of text. 

This technique relates to [2.2.1: Timing Adjustable](/understanding/timing-adjustable) (Sufficient).
## Description

Some Web pages display scrolling text because there is limited space available. Scrolling the text in a small text window makes the content available for users who can read quickly enough, but causes problems for users who read more slowly or use assistive technology. This technique provides a mechanism to stop the movement and make the entire block of text available statically. The text may be made available in a separate window or in a (larger) section of the page. Users can then read the text at their own speed. 

This technique does not apply when the text that is moving can not be displayed all at once on the screen (e.g., a long chat conversation).

This technique can be used in combination with a style switching technique to present a page that is a [conforming alternate version](/guidelines/#dfn-conforming-alternate-version) for non-conforming content. Refer to [C29: Using a style switcher to provide a conforming alternate version](https://www.w3.org/WAI/WCAG21/Techniques/css/C29) and [Understanding Conforming Alternate Versions](https://www.w3.org/WAI/WCAG21/Understanding/conformance#conforming-alt-versions) for more information. 
## Examples

### Example 1: Expanding Scrolling Text in Place 

A large block of text is scrolled through a small marquee area of the page. A button lets the user stop the scrolling and display the entire block of text. 

This code example requires that both CSS and JavaScript be turned on and available. 

The CSS component:

```
#scrollContainer {
        visibility: visible;
        overflow: hidden;
        top: 50px; left: 10px;
        background-color: darkblue;
      }
      .scrolling {
        position: absolute;
        width: 200px;
        height: 50px;
      }
      .notscrolling {
        width: 500px;
        margin:10px;
      }
      #scrollingText {
        top: 0px;
        color: white;
      }
      .scrolling #scrollingText {
        position: absolute;
      }
      </a>    
```

The script and HTML content:

```
<script type="text/javascript">

      var tid;
      function init() {
        var st = document.getElementById('scrollingText');
        st.style.top = '0px';
        initScrolling();
      }
      function initScrolling () {
        tid = setInterval('scrollText()', 300);
      }
      function scrollText () {
        var st = document.getElementById('scrollingText');
        if (parseInt(st.style.top) > (st.offsetHeight*(-1) + 8)) {
          st.style.top = (parseInt(st.style.top) - 5) + 'px';
        } else {
          var sc = document.getElementById('scrollContainer');
          st.style.top = parseInt(sc.offsetHeight) + 8 + 'px';
        }
      }
      function toggle() {
        var scr = document.getElementById('scrollContainer');
        if (scr.className == 'scrolling') {
          scr.className = 'notscrolling';
          clearInterval(tid);
           document.getElementById('scrollButton').value="Shrink";
        } else {
          scr.className = 'scrolling';
          initScrolling();
          document.getElementById('scrollButton').value="Expand";
        }
      }
  <input type="button" id="scrollButton" value="Expand" onclick="toggle()" />
  <div id="scrollContainer" class="scrolling">
    <div id="scrollingText" class="on">
    .... Text to be scrolled ...
    </div>
  </div>
...

```

Working example of this code: [Expanding Scrolling Text in Place](../../working-examples/script-scroll-text-expand/).
## Related Techniques

- [G4](../general/G4)
- [G187](../general/G187)
- [SCR33](../client-side-script/SCR33)
- [SCR22](../client-side-script/SCR22)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)