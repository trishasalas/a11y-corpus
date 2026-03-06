---
source: wai-website
path: pages/test-evaluate/easy-checks/form-field-labels.md
type: general
---

## What are Form Field Labels?

Form field labels are the text beside or above form fields. They should tell us what information to enter or what checkbox or radio button to select. 

![Example of labeled login fields]({{ "/content-images/easy-checks/example-form-field-names.png" | relative_url }}){:.medium}

## Why are Form Field Labels important?

Form field labels that are coded correctly are important for people listening to the page being read out by a screen reader in order to know how to complete a form.

People with low dexterity using a mouse need the visual label to be associated with the form field in the code to create a larger clickable area, especially for radio buttons and checkboxes.

## Checking Form Field Labels

### Checking this page

This is just for practice. Also, you can see what the check will look like on an accessible page.

Click on the button below:

{::nomarkdown}
<p>
  <a class="button active" href="{{ page.bookmarklet }}">Check field labels on this page</a>
</p>
{:/}

Example form fields:

<form>
  <label for="name">Name:</label> <input id="name" type="text"><br>
  <span>Role:</span> <input type="text"><br>
  <fieldset>
    <legend>Which flowers do you like:</legend>
    <input id="rose" type="checkbox" name="flower" value="rose"> <label>Roses</label><br>
    <input id="poppy" type="checkbox" name="flower" value="poppy"> <label for="poppy">Poppy</label><br>
    <label><input type="checkbox" name="flower" value="hellebore"> Hellebore</label><br>
  </fieldset>
  </form>

### Checking other pages
To check other pages you need to add the check link as a bookmark.

1. Make sure your browser bookmarks bar is open. Ctrl/CMD+Shift+B will usually toggle the bar
2. Drag this link to your browser bookmarks bar: <a href="{{ page.bookmarklet }}">Check field labels</a>
3. Visit the page you want to check
4. Click on the ‘Check field labels’ link in your bookmarks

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

### What to look for

There are many ways to provide a label. To support assistive technology users, including mouse users, form elements must have a programatically associated label. When using the 'Check field labels' link, this is shown by the form element being marked as 'Labelled' and the form label being marked with 'Label for field with ID=...'. For example,

![Example of form field with correctly associated label]({{ "/content-images/easy-checks/example-correct-label.png" | relative_url }})

Other checks to make include:

* Click on a label. If the form field is correctly coded then it should receive keyboard focus
* After using the 'Check field labels' link, check that there are no fields marked with '✗ Missing label'
* Check for labels marked with '! Labelled (using ARIA)'. This isn't a failure but it isn't as helpful as using a proper label

## Learn more

* Tip: [Ensure that form elements include clearly associated labels](https://www.w3.org/WAI/tips/designing/#ensure-that-form-elements-include-clearly-associated-labels)
* Tip: [Associate a label with every form control](https://www.w3.org/WAI/tips/developing/#associate-a-label-with-every-form-control) in the Tips for Developers page
* Tutorial: [Labeling Controls](https://www.w3.org/WAI/tutorials/forms/labels/)
* [Understanding 3.3.2: Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)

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