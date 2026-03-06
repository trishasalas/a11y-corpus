---
source: wcag
path: techniques/aria/ARIA21.html
type: general
---

Using aria-invalid to Indicate An Error Field
# Using `aria-invalid` to Indicate An Error Field

ID: ARIA21

Technology: aria

Type: Technique
## When to Use

HTML with [Accessible Rich Internet Applications](https://www.w3.org/TR/wai-aria/).
## Description

This technique demonstrates how `aria-invalid` may be employed to specifically identify fields that have failed validation. Its use is most suitable when:

- The error description does not programmatically identify the failed fields
- The failed fields are identified in a manner that is not available to some users - for example by using an error-icon rendered visually by some technique that does not rely on color such as a visual cue like a border.

One of the above two situations may be true for a field which has programmatically associated label and / or instructions that conveys data format, a data range, or the `required` property.

While it is always preferable to programmatically associate specific error description with the failed field, the page's design or the framework employed may sometimes constrain the author's ability to do so. In these cases, authors may programmatically set `aria-invalid` to `"true"` on the fields that have failed validation. This is interpretable mainly by assistive technologies (like screen readers / screen magnifiers) employed by users who are vision impaired. When a field has `aria-invalid` set to “true”, VoiceOver in Safari announces invalid data when the field gets focus; JAWS and NVDA notify the error as an invalid entry.

This ARIA attribute has to be set / turned on programmatically. It should not be set to “true” before input validation is performed or the form is submitted. Setting `aria-invalid` to `"false"` is the same as not placing the attribute for the form control at all. Quite understandably, nothing is conveyed by assistive technology to users in this case.

When visible text is used to programmatically identify a failed field and / or convey how the error can be corrected, setting `aria-invalid` to `"true"` is not required from a strict compliance standpoint but may still provide helpful information for users.
## Examples

### Using aria-invalid on required fields

The `aria-invalid` attribute is used on required fields that have no input. A message above the form conveys that form submission has failed due to this.

A portion of the jQuery code and the HTML form markup follow:

```
<script>
...
...
   if ($('#first').val() === '') {
      $('#first').attr("aria-invalid", "true");
$("label[for='first']").addClass('failed');
   }
   if ($('#last').val() === '') {
      $('#last').attr("aria-invalid", "true");
$("label[for='last']").addClass('failed');
   } 
   if ($('#email').val() === '') {
      $('#email').attr("aria-invalid", "true");
$("label[for='email']").addClass('failed');
   } 
...
...
</script>

<style>
  label.failed {
    border: red thin solid;
  }
</style>

<form name="signup" id="signup">
  <div>
    <label for="first">First Name (required)</label>
    <input type="text" name="first" id="first">
  </div>
  <div>
    <label for="last">Last Name (required)</label>
    <input type="text" name="last" id="last">
  </div>
  <div>
    <label for="email">Email (required)</label>
    <input type="email" name="email" id="email">
  </div>
  <div>
    <input type="submit" name="button" id="button" value="Submit">
  </div>
</form>
```

[Working example: Using aria-invalid on required fields](../../working-examples/aria-invalid-required-fields/).
### Identifying errors in data format

`aria-invalid` and `aria-describedby` are used together to indicate an error when the personal identification number (PIN), email address, or start date are not in the expected format. The error message is associated with the field using `aria-describedby`, and `aria-invalid` makes it easier to programmatically find fields with errors.

Below is the rendered HTML code for the email address field in Example 1: When an invalid email address is entered by the user such as "samexample.com" (instead of sam@example.com), the HTML code is:

```
<div class="control">
  <div>
    <label for="email">Email address: [*]</label> 
    <input type="email" name="email" id="email" class="error"
     aria-invalid="true" aria-describedBy="err_1">
  </div>
  <span class="errtext" id="err_1">Error: Incorrect data</span>
</div>
```

And when no data is entered in the email field, the HTML code is:

```
<div class="control">
  <div><label for="email">Email address: [*]</label> 
    <input type="email" name="email" id="email" class="error"
     aria-invalid="true" aria-describedBy="err_2">
  </div>
  <span class="errtext" id="err_2">Error: Input data missing</span>
</div>
```

jQuery code: jQuery is used to add aria-invalid or aria-describedby attributes as well as the class attribute and append the error text. This is the code that inserts aria-invalid and class="error" but does not associate the error text "incorrect data" with the control programmatically:

```
$(errFld).attr("aria-invalid", "true").attr("class", "error");
// Suffix error text: 
$(errFld).parent().append('<span class="errtext">Error: Incorrect data</span>');
```

CSS Code:

```
input.error {
  border: red thin solid;
}

span.errtext {
  background-color: #EEEEFF;
  background-image:url('images/iconError.gif');
  background-position:right;	
  background-repeat:no-repeat;
  border: red thin solid;
  margin-bottom: 1em;
  padding: .25em 1.4em .25em .25em;
}
```

[Working example: Identifying errors in data format](../../working-examples/aria-invalid-data-format/).
## Tests

### Procedure

For each form control that relies on `aria-invalid` to convey a validation failure:

1. Check that `aria-invalid` is not set to true when a validation failure does not exist.
2. Check that `aria-invalid` is set to true when a validation failure does exist.
3. Check that the programmatically associated labels / programmatically associated instructional text for the field provide enough information to understand the error.

### Expected Results

- Checks #1-3 are true.

## Related Techniques

- [G83](../general/G83)
- [G85](../general/G85)
- [G139](../general/G139)
- [SCR32](../client-side-script/SCR32)
- [ARIA18](../aria/ARIA18)
- [ARIA19](../aria/ARIA19)

## Resources

- [Supported States and Properties: WAI-ARIA 1.1](https://www.w3.org/TR/wai-aria-1.1/#states_and_properties)
- [Using Aria-invalid for Error Indication](http://www.deque.com/blog/aria-invalid-error-indication/)