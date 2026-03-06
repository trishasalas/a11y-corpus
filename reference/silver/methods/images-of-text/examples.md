---
source: silver
path: methods/images-of-text/examples.html
type: wcag3
---

Method - Examples

- [Link Image ](#example1)
- [Styled text with decorative effect ](#example2)
- [Image of text used as an unlinked logo ](#example3)
- [Mathematical expressions ](#example4)
- [Image of text for a heading ](#example5)
- [An advertising image consisting of text ](#example6)
- [Inline image of a character: A new-fangled currency symbol ](#example7)
- [An illuminated manuscript ](#example8)
- [An illuminated letter ](#example9)

### Link Image

An image on a Website provides a link to a free newsletter. The image contains the text Free newsletter. Get free recipes, news, and more. Learn more. The alt text matches the text in the image.> 

```

<img src="newsletter.gif" alt="Free newsletter. Get free recipes, news, and more. Learn more.">

```

### Styled text with decorative effect

This following image is used to convey a slogan text with decorative effects. This example is from the [WAI Tutorials Images](https://www.w3.org/WAI/tutorials/images/textual/#styled-text-with-decorative-effect). See the WAI Tutorials for more examples and CSS solutions. > 

```

<img src="access-city.png" alt="Your access to the city.">

```

The text alternative for this image is the same as the slogan presented in the image: “Your access to the city”. The decorative effects (stylized text and shadow) are not described because they are not relevant.
### Image of text used as an unlinked logo

The following image is the logo for the Web Accessibility Initiative. It is not part of a link, so the text alternative is “Web Accessibility Initiative”. There’s no need to mention that it is a logo. This example is from the [WAI Tutorials Images](https://www.w3.org/WAI/tutorials/images/textual/#image-of-text-used-as-an-unlinked-logo).

**Note:** If this logo were linked then it would become a functional image. See “Example 7” and “Example 8” in the Method “Text alternative for Functional Images”.> 

```

<img src="wai.png" alt="Web Accessibility initiative">

```

### Mathematical expressions

The image below displays a recurring decimal number (decimal numbers that never end). The alt text for this recurring number is “0.3333 recurring. (In the image, the recurrence is indicated by a line over the ‘3’ in the fourth decimal place.)”

In this particular example, the way that the recurrence is shown is important, so it is also described in the text alternative. As with other images, the author is in the best position to determine what information is intended to be conveyed by the image and construct the text alternative accordingly.

This example is from the [WAI Tutorials Images](https://www.w3.org/WAI/tutorials/images/textual/#using-images). > 

```

<img src="0dot3333recurring.png" alt="0.3333 recurring. (The recurrence is indicated by a line over the ‘3’ in the fourth decimal place)">

```

**Note**: Historically, math expressions have often been presented as images because of the difficulty of presenting equations and special math symbols with HTML. However, MathML is emerging as the preferred presentation of accessible math on the Web. See the [WAI Tutorials Images](https://www.w3.org/WAI/tutorials/images/textual/#using-images) for examples of MathML solutions. 
### Image of text for a heading

This example shows an image of the text Get Happy! written in a fancy multi colored freehand style. The image makes up the content of a heading. In this case the text alternative for the image is Get Happy!. This example is from [EXAMPLE 34 of HTML 5.3](https://www.w3.org/TR/html53/semantics-embedded-content.html#images-of-text). 

```

<h1><img src="gethappy.gif" alt="Get Happy!"></h1>

```

### An advertising image consisting of text

n this example we have an advertising image consisting of text, the phrase The BIG sale is repeated 3 times, each time the text gets smaller and fainter, the last line reads ...ends Friday In the context of use, as an advertisement, it is recommended that the image’s text alternative only include the text The BIG sale once as the repetition is for visual effect and the repetition of the text for users who cannot view the image is unnecessary and could be confusing. This example is from [EXAMPLE 35 of HTML 5.3](https://www.w3.org/TR/html53/semantics-embedded-content.html#example-ee4a6773). 

```

<p><img src="sale.gif" alt="The BIG sale ...ends Friday."></p>

```

**NOTE:** In situations where there is also a photo or other graphic along with the image of text, ensure that the words in the image text are included in the text alternative, along with any other description of the image that conveys meaning to users who can view the image, so the information is also available to users who cannot view the image.
### Inline image of a character: A new-fangled currency symbol 

In this example from 1997, a new-fangled currency symbol that looks like a curly E with two bars in the middle instead of one is represented using an image. The alternative text gives the character’s pronunciation. This example is from [EXAMPLE 36 of HTML 5.3](https://www.w3.org/TR/html53/semantics-embedded-content.html#example-99a2d0dd).

Only 5.99!

```

<p>Only <img src="euro.png" alt="euro ">5.99!</p>

```

An image should not be used if Unicode characters would serve an identical purpose. Only when the text cannot be directly represented using Unicode, e.g., because of decorations or because the character is not in the Unicode character set (as in the case of gaiji), would an image be appropriate. 

**NOTE:** If an author is tempted to use an image because their default system font does not support a given character, then [Web Fonts](https://www.w3.org/TR/2018/REC-WOFF2-20180301/) are a better solution than images.
### An illuminated manuscript

An illuminated manuscript might use graphics for some of its letters. The text alternative in such a situation is just the character that the image represents. This example is from [EXAMPLE 37 of HTML 5.3](https://www.w3.org/TR/html53/semantics-embedded-content.html#example-bb24157f).

nce upon a time and a long long time ago…

```

<p><img src="initials/fancyO.png" alt="O">nce upon a time and a long long time ago...

```

### An illuminated letter

Where the design of the illuminated letter is important, the primary text alternative in is the character that the image represents, and longdesc can provide a link to a more detailed description. This example is from [EXAMPLE 38 of HTML 5.3](https://www.w3.org/TR/html53/semantics-embedded-content.html#example-6af6c3a6).

nce upon a time and a long long time ago...

```

<p><img src="initials/story-o.jpg" alt="O" longdesc="letters/story-0.html">nce upon a time and a long long time ago...
 

```