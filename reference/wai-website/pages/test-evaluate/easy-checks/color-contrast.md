---
source: wai-website
path: pages/test-evaluate/easy-checks/color-contrast.md
type: general
---

## What is Color Contrast?


Color contrast refers to the contrast between:
* text and the background color
* interactive elements such as [focus indicators](/test-evaluate/easy-checks/keyboard-focus/) and their background
* elements in a graph, chart or map that need to be understood

The following images show an example of the same part of a webpage. The first example has poor contrast and the second one has good contrast.

![Example of webpage with poor contrast]({{ "/content-images/easy-checks/example-contrast-poor.png" | relative_url }}){:.normal}
![Example of webpage with good contrast]({{ "/content-images/easy-checks/example-contrast-good.png" | relative_url }}){:.normal}

Technically, color contrast is the relative luminance of two or more colors to each other, particularly between text and its background. The tools we can use to measure this take care of the math and make checking that we have enough contrast easy. 

## Why is Color Contrast important?

Good contrast is important for many people with low vision who have reduced contrast acuity. People with color deficient vision (‘color blindness’) often need good contrast too.

## Checking Color Contrast

### Quick check

Determine contrast issues by viewing the page in grayscale.

Click on the button below:

{::nomarkdown}
<p>
  <a class="button active" href="{{ page.bookmarklet }}">Check grayscale on this page</a>
</p>
{:/}

This gives a rough check as to whether the text on the page is easily read or needs increased  contrast.

To return to full color, close the dialog that appears.

### Checking other pages

To check other pages you need to add the check link as a bookmark.

1. Make sure your browser bookmarks bar is open. Ctrl/CMD+Shift+B will usually toggle the bar
2. Drag this link to your browser bookmarks bar: <a href="{{ page.bookmarklet }}">Convert to grayscale</a>
3. Visit the page you want to check
4. Click on the 'Covert to grayscale' link in your bookmarks
5. To return to full color, close the dialog that appears 

{% include excol.html type="start" %}
#### Add link using keyboard only
{% include excol.html type="middle" %}
1. <button onclick="copyBookmarklet()">Copy script to clipboard</button>
2. Make sure your browser bookmarks/favorites bar is open. Ctrl/CMD+Shift+B will usually toggle the bar
3. Create a bookmark to this page using Ctrl/CMD+D
4. Edit your bookmarks - this varies depending on browser and operating system. There is usually a menu option to manage your bookmarks
5. Edit the newly added bookmark to this page
6. Paste the script copied into the URL or Link field
{% include excol.html type="end" %}

### Accurate check

Tools are available to help you test more thoroughly. These will do the math and tell you if the colors meet the correct ratios for sufficient contrast.

Search the [Evaluation Tools List](https://www.w3.org/WAI/ER/tools/) for 'color' or 'colour' to find tools that will help.

Some tools allow you to sample the colors directly. For example, by using an eye dropper to select the colors. Other tools need you to know what the <a href="https://simple.wikipedia.org/wiki/RGB">color code</a> is for the colors being checked. For example, RGB (238, 208, 9) or Hex #eed009 is the code for a gold/yellow color.

## Learn more

* Story: [How a user with “color blindness” experiences the Web](https://www.w3.org/WAI/people-use-web/user-stories/archived/#shopper)
* Tip: [Provide sufficient contrast between foreground and background](https://www.w3.org/WAI/tips/designing/#provide-sufficient-contrast-between-foreground-and-background)
* [Understanding 1.4.3: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum)
* [Understanding 1.4.6: Contrast (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced)
* [Understanding 1.4.11: Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

<script>
  function copyBookmarklet() {
    navigator.clipboard.writeText("{{page.bookmarklet}}").then(
      () => {
        alert("Check copied");        
      },
      () => {
        alert("Unable to copy the check");
      },
    );
  }
</script>