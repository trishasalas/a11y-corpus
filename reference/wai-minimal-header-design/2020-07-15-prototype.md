---
source: wai-minimal-header-design
path: 2020-07-15-prototype.html
type: general
---

Prototype: Technique document| W3C WAI
# Technique H48 Using ol, ul and dl for lists or groups of links

This technique is sufficient to meet WCAG **[1.3.1: Info and relationships](#)**.
## Description

The objective of this technique is to create lists of related items using list elements appropriate for their purposes. The `ol` element is used when the list is ordered and the `ul` element is used when the list is unordered. Definition lists (`dl`) are used to group terms with their definitions. Although the use of this markup can make lists more readable, not all lists need markup. For instance, sentences that contain comma-separated lists may not need list markup. 

When markup is used that visually formats items as a list but does not indicate the list relationship, users may have difficulty in navigating the information. An example of such visual formatting is including asterisks in the content at the beginning of each list item and using <`br`> elements to separate the list items. 

Some assistive technologies allow users to navigate from list to list or item to item. Style sheets can be used to change the presentation of the lists while preserving their integrity. 

The list structure (`ul`/`ol`) is also useful to group hyperlinks. When this is done, it helps screen reader users to navigate from the first item in a list to the end of the list or jump to the next list. This helps them to bypass groups of links if they choose to. 
## Examples

### Example 1: A list showing steps in a sequence 

This example uses an ordered list to show the sequence of steps in a process.

```
 <ol>
  <li>Mix eggs and milk in a bowl.</li>
  <li>Add salt and pepper.</li>
</ol>
```

### Example 2: A grocery list 

This example shows an unordered list of items to buy at the store.

```
<ul>
  <li>Milk</li>
  <li>Eggs</li>
  <li>Butter</li>
</ul>
```

### Example 3: A word and its definition 

This example uses a definition list to group a definition with the term that is being defined. 

```
<dl>
  <dt>blink</dt>
  <dd>turn on and off between .5 and 3 times per second
  </dd>
</dl> 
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

1. Check that content that has the visual appearance of a list (with or without bullets) is marked as an unordered list. 
2. Check that content that has the visual appearance of a numbered list is marked as an ordered list. 
3. Check that content is marked as a definition list when terms and their definitions are presented in the form of a list. 

### Expected Results

- All the checks above are true.

## About this page

*Techniques* are examples of ways to meet a WCAG success criterion.

**Type of technique Explain types of techniques

There are different types of techniques:

- Sufficient - reliable ways to meet a WCAG Criterion
- Advisory - suggested ways to improve accessibility
- Failure - things that cause accessibility barriers and fail specific success criteria

Note: all techniques are “informative”, that is, you do not have to use them.**
: Sufficient

**Sufficient to meet**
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