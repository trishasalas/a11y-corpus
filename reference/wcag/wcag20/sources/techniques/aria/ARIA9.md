---
source: wcag
path: wcag20/sources/techniques/aria/ARIA9.xml
type: technique
---

Using aria-labelledby to concatenate a label from several text nodes

Technologies that support Accessible Rich Internet Applications (WAI-ARIA). 

See  for general information on user agent support.

Note: In order to support IE, the attribute `tabindex="-1"` may need to be provided on non-interactive elements that are referenced by aria-labelledby attributes. For more details see Using WAI-ARIA in HTML. 

 Full support: 

 WIN7 / FF16 / NVDA 2012.2.1 (Example 2: also reads column headers) 

 WIN7 / FF16 / JAWS 13 (Example 2: also reads column headers) 

 WIN7 / IE9 / JAWS 13 

 WIN XP /FF16 / NVDA 2011.3 

 iOS X / VoiceOver 

 Partial support: 

 WIN7 / IE9 / NVDA 2012.2.1 (Example 1: drops default text of text field: "Extend time-out to minutes edit selected 20") 

 Not supported: 

 WIN XP / IE8 / NVDA 2001.3 Example 1: Does not read text referenced by `aria-labelledby` ('20','minutes'): "Extend time-out to edit selected 20"

 System Access To Go (IE8) 

The aria-labelledby property can be used to label all visual objects. Applied to inputs, the aria-labelledby property can be used to label native inputs as well as non-native elements, such as custom text inputs constructed with `div contenteditable="true"`.

One particular use of aria-labelledby is for text inputs in situations where a meaningful label should consist of more than one label string.

Authors assign unique ids to the label strings to be concatenated as the label for the input element. The value of the aria-labelledby attribute is then a space-separated list of all ids in the order in which the label strings referenced should be read by screen readers. Supporting user agents will concatenate the label strings referenced and read them as one continuous label of the input.

The concatenation of label strings can be useful for different reasons. In example 1, an input is nested within the context of a full sentence. The desired screen reader output is "Extend time-out to [ 20 ] minutes - edit with autocomplete, selected 20". Since the id of the text input is included in the string of ids referenced by aria-labelledby, the value of the input is included in the concatenated label at the right position.

Another application of aria-labelledby is when there is no space to provide a visible label next to the input, or when using native labels would create unnecessary redundancy. Here, the use aria-labelledby makes it possible to associate visible elements on the page as label for such inputs. This is demonstrated in example 2 where table column and row headings are concatenated into labels for the text input elements inside the table.

The ARIA accessible name and description calculation specifies that the string specified in aria-labelledby should replace rather than add to the content of the element that carries the property. So adding the aria-labelledby property to a native label should replace the text content inside that label unless the label itself is referenced as part of the sequence of ids in aria-labelledby. A time-out input field with concatenated label

A text input allows users to extend the default time before a time-out occurs.

The string "Extend time-out to" is contained in a native label element and is associated with the input with the input by `id="timeout-duration"` . This label is associated with this input using the for/id association only on user agents that don't support ARIA. On user agents that support ARIA, the for/id association is ignored and the label for the input is provided only by aria-labelledby, per the accessible name and description calculation in the HTML to Platform Accessibility APIs Implementation Guide.

The aria-labelledby attribute on the text input references three elements: (1) the span containing the native label, (2) the text input containing the default text '20' (recall that this input is not labelled with the for/id associated label text), and (3) the string 'minutes' contained in a span. These elements should be concatenated to provide the full label for the text input

The use of `tabindex="-1"` on the span element is not meant to support focusing by scripts - here, it merely serves to ensure that some browsers (IE9, IE10) will include the span element in the accessibility tree, thus making it available for reference by aria-labelledby. For more details see Accessible HTML Elements

Extend time-out to minutes

Working example, Time-out input field with concatenated label, adapted from Easy ARIA tip #2: aria-labelledby and aria-describedby, an example put together by Marco Zehe.A simple data table with text inputs

A simple data table containing text inputs. The input labels are concatenated through aria-labelledby referencing the respective column and row headers.

|
|
|  | Taxpayer | Spouse | W2 Gross |  |  | Dividends |  |  |

Working example, Using aria-labelledby for simple table with text inputs, based on an example by Jim Thatcher.A conference workshop booking table

A conference workshop booking table with two parallel tracks allows users to select the workshop they want to attend. When tabbing through the checkbox inputs in the table, the track (1 or 2), the title, and the speaker of the workshop followed by the adjacent checkbox label "Attend" are provided as concatenated label for the checkboxes via aria-labelledby.

Some browser / screen reader combinations (e.g. Mozilla Firefox and NVDA) will in addition speak the relevant table cell headers.
# Dinosaur Conference workshops timetable Thursday, 14. & Friday, 15. March 2013

|
|
|Dinosaur Conference workshop booking table  | Thursday | Friday | 9 to 12 AM | 2 to 5 PM | 9 to 12 AM | 2 to 5 PM | track 1 | 
## The Paleozoic era 

2 places left

Attend | 
## The Mesozoic era overview

2 places left

Attend | 
## The Triassic period, rise of the dinosaurs

1 place left

Attend | 
## The Jurassic period

11 places left

|Attend | track 2 | 
## The Cretaceous period

18 places left

Attend | 
## The end of the dinosaurs

2 places left

Attend | 
## First discoveries of dinosaurs

2 places left

Attend | 
## Emerging scholarship

19 places left

Attend |

Working example: Conference workshop booking timetable.

HTML to Platform Accessibility APIs Implementation Guide: Accessible Name and Description Calculation

WAI-ARIA Authoring Practices Guide

Using WAI-ARIA in HTML: Section 2.7 aria-labelledby and aria-describedby

For inputs that use aria-labelledby:

Check that ids referenced in aria-labelledby are unique and match the ids of the text nodes that together provide the label

Check that the concatenated content of elements referenced by aria-labelledby is descriptive for the purpose or function of the element labeled

#1 and #2 are true.

If this is a sufficient technique for a success criterion, failing this test procedure does not necessarily mean that the success criterion has not been satisfied in some other way, only that this technique has not been successfully implemented and can not be used to claim conformance.