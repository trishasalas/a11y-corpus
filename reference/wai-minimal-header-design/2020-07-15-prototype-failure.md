---
source: wai-minimal-header-design
path: 2020-07-15-prototype-failure.html
type: general
---

Prototype: Technique document| W3C WAI
# Failure F2, due to  Using changes in text presentation to convey information without using the appropriate markup or text 

This technique shows a way to **fail** WCAG criterion [**1.3.1 Info and relationships**](#).
## Description

This document describes a failure that occurs when a change in the appearance of text conveys meaning without using appropriate semantic markup. This failure also applies to images of text that are not enclosed in the appropriate semantic markup. 
## Examples

### Example 1: Using CSS to style the `p` element to look like a heading 

The author intended to make a heading but didn't want the look of the default HTML heading. So they used CSS to style the P element to look like a heading and they called it a heading. But they failed to use the proper HTML heading element. Therefore, the Assisitive Technology could not distinguish it as a heading. 

```
 <style type="text/css">
  .heading1{
         font-family: Times, serif;
         font-size:200%;
         font-weight:bold;
  }
  </style>
 
  <p class="heading1">Introduction</p>
  <p>This introduction provides detailed information about how to use this 
  ........
  </p>
 
```
Note

In this case, the proper approach would be to use CSS to style the `H1` element in HTML. 
### Example 2: Images of text used as headings where the images are not marked up with heading tags 

Chapter1.gif is an image of the words, "Chapter One" in a Garamond font sized at 20 pixels. This is a failure because at a minimum the img element should be enclosed within a header element. A better solution would be to eliminate the image and to enclose the text within a header element which has been styled using CSS. 

```
<img src="Chapter1.gif" alt="Chapter One">
  
 <p>Once upon a time in the land of the Web.....
 </p>
 
```

### Example 3: Using CSS to visually emphasize a phrase or word without conveying that emphasis semantically 

The following example fails because the information conveyed by using the CSS font-weight property to change to a bold font is not conveyed through semantic markup or stated explicitly in the text. 

Here is a CSS class to specify bold:

```
.yell {
   font-weight:bold;
   text-transform: uppercase;
 }
 
```

And here is the corresponding HTML:

```
<p>
  "I said, <span class="yell">no</span>, not before dinner!", 
  was the exasperated response when Timmy asked his mother for the 
  fourth time for an ice cream cone. 
  </p>
 
```

### Example 4: Contact information using a definition list

This example uses a defintion list to mark up pairs of related items. The pairs themselves are a logically related list. Since browsers lack wide support for CSS styling on definition list elements, span elements have been included in the markup for styling purposes only, and are not required: 

```
<dl>
<dt><span>name:</span></dt><dd><span>John Doe</span></dd>
<dt><span>tel:</span></dt><dd><span>01-2345678</span></dd>
<dt><span>fax:</span></dt><dd><span>02-3456789</span></dd>
<dt><span>email:</span></dt><dd><span>johndoe@someemail.com</span></dd>
</dl>

```

The following CSS styling can be used to format each paired item in the list on its own line, as well as giving a table-like layout: 

```
dt, dd{float: left;margin: 0;padding: 0;}
dt{clear:both;font-weight: bold}
dt span{display: inline-block; width: 70px;}
dd span{display: inline-block; margin-right: 5px;}

```

This is shown in the [working example of Contact information using a definition list](../../working-examples/definition-list-contact-info/)
### Example 5: Using lists to group links

In this example the links are grouped using the `ul` and `li` elements. 

```
<a name="categories" id="categories"></a><h2>Product Categories</h2>
<ul class="navigation">
    <li><a href="kitchen.html">Kitchen</a></li>
    <li><a href="bedbath.html">Bed &amp; Bath</a></li>
    <li><a href="dining.html">Fine Dining</a></li>
    <li><a href="lighting.html">Lighting</a></li>
    <li><a href="storage.html">Storage</a><li>
</ul> 
```

CSS can be used to style the list elements, so this technique can be used with a variety of visual appearances. 

Here is a style that removes the list bullets and the left padding that creates the indent and flows the individual list elements horizontally. 

```
ul.navigation {
  list-style: none; 
  padding: 0;
}
ul.navigation li {
  display: inline;
}
```

This style removes the list bullets and the left padding and displays the items in a floating block. 

```
ul.navigation {
 list-style: none; 
 padding: 0;
}
ul.navigation li {
 display: block; 
 float: left;
}
```

## Tests

### Procedure

1. 

For images of text:

  1. Check if any images of text are used to convey structural information of the document.
  2. Check that the proper semantic structure (e.g., HTML headings) is used with the text to convey the information. 

2. 

For styled text that conveys information:

  1. Check if there is any styled text that conveys structural information.
  2. Check that in addition to styling, the proper semantic structure is used with the text to convey the information. 

### Expected Results

- If check #1.1 is true, then #1.2 is true.
- If check #2.1 is true, then #2.2 is true.

## About this page

*Failure Techniques* show ways in which criteria are considered “not met”.

**Type of technique Explain types of techniques

There are different types of techniques:

- Sufficient - reliable ways to meet a WCAG Criterion
- Advisory - suggested ways to improve accessibility
- Failure - things that cause accessibility barriers and fail specific success criteria

Note: all techniques are “informative”, that is, you do not have to use them.**
: Failure

**Example of a failure of**
: [1.3.1 Info and relationships](https://www.w3.org/WAI/WCAG21/quickref/?versions=2.1#info-and-relationships)

**Related test rules Explain test rulesWCAG Success Criteria interpreted as test rules, created by the ACT Task Force.**
: [HTML page has title](2020-07-15-prototype-act.html)

**Related Techniques**
: [H40: Using description lists](https://www.w3.org/WAI/WCAG21/Techniques/html/H40)
### Other sources

*No endorsement implied.*

- HTML 4.01 [Unordered lists (UL), ordered lists (OL), and list items (LI)](https://www.w3.org/TR/html4/struct/lists.html#h-10.2)
- HTML 4.01 [Definition lists: the DL, DT, and DD elements](https://www.w3.org/TR/html4/struct/lists.html#h-10.3)

 Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [wai-eo-editors@w3.org](mailto:wai-eo-editors@w3.org?subject=[en]%20Accessibility%20Fundamentals%20Overview) or via GitHub. [E-mail](mailto:wai-eo-editors@w3.org?subject=[en]%20ATAG%20Report%20Tool&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wai-atag-report-tool/)[New GitHub Issue](https://github.com/w3c/wai-atag-report-tool/issues/new)