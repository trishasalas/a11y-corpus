---
source: wcag-redesign
path: techniques/client-side-script/SCR28.html
type: general
---

SCR28: Using an expandable and collapsible menu to bypass block of content | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique SCR28:Using an expandable and collapsible menu to bypass block of content

This technique is **Sufficient** to meet [2.4.1: Bypass Blocks](/understanding/bypass-blocks).
## Applicability

Technologies that provide client side scripting.

This technique relates to [2.4.1: Bypass Blocks](/understanding/bypass-blocks) (Sufficient when used with Grouping blocks of repeated material in a way that can be skipped, using one of the following techniques: ).
## Description

This technique allows users to skip repeated material by placing that material in a menu that can be expanded or collapsed under user control. The user can skip the repeated material by collapsing the menu. The user invokes a user interface control to hide or remove the elements of the menu. The resources section lists several techniques for menus, toolbars and trees, any of which can be used to provide a mechanism for skipping navigation.

Similiar approaches can be implemented using server-side scripting and reloading a modified version of the Web page.
## Examples

### Example 1

The navigation links at top of a Web page are all entries in a menu implemented using HTML, CSS, and Javascript. When the navigation bar is expanded, the navigation links are available to the user. When the navigation bar is collapsed, the links are not available.

```

...

  <script type="text/javascript">
  function toggle(id){
    var n = document.getElementById(id);
    n.style.display =  (n.style.display != 'none' ? 'none' : '' );
  }
  </script>

...

  <a href="#" onclick="toggle('navbar')">Toggle Navigation Bar</a>

  <ul id="navbar">
  <li><a href="http://target1.html">Link 1</a></li>
  <li><a href="http://target2.html">Link 2</a></li>
  <li><a href="http://target3.html">Link 3</a></li>
  <li><a href="http://target4.html">Link 4</a></li>
  </ul>

...

```

Working example of this code: [Toggle navigation bar with a link](../../working-examples/script-toggle-navbar-link/).
### Example 2

The table of contents for a set of Web pages is repeated near the beginning of each Web page. A button at the beginning of the table of contents lets the user remove or restore it on the page.

```

...

   <script type="text/javascript">
  function toggle(id){
    var n = document.getElementById(id);
    n.style.display =  (n.style.display != 'none' ? 'none' : '' );
  }
  </script>

  ...

  <button onclick="return toggle('toc');">Toggle Table of Contents</button>
  <div id="toc">
    ...
  </div>

...

```

Working example of this code: [Toggle table of contents with a button](../../working-examples/script-toggle-toc-button/).
### Other sources

*No endorsement implied.*

- [Unobtrusive show/hide behavior reloaded](http://www.bobbyvandersluis.com/articles/unobtrusive-show-hide/)
- [Seven ways to toggle an element with JavaScript](http://www.dustindiaz.com/seven-togglers/)

## Related Techniques

- [H69](../html/H69)
- [H50](../html/H50)
- [H70](../html/H70)

## Tests

### Procedure

1. Check that some user interface control allows the repeated content to be expanded or collapsed.
2. Check that when the content is expanded, it is included in the programmatically determined content at a logical place in the reading order.
3. Check that when the content is collapsed, it is not part of the programmatically determined content.

### Expected Results

- All checks above are true.
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)