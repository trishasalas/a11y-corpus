---
source: wcag-eo
path: understanding/20/info-and-relationships.html
type: general
---

Understanding Info and Relationships
# Understanding Info and Relationships

## Intent of Info and Relationships

The intent of this Success Criterion is to ensure that information and relationships that are implied by visual or auditory formatting are preserved when the presentation format changes. For example, the presentation format changes when the content is read by a screen reader or when a user style sheet is substituted for the style sheet provided by the author. 

 Sighted users perceive structure and relationships through various visual cues — headings are often in a larger, bold font separated from paragraphs by blank lines; list items are preceded by a bullet and perhaps indented; paragraphs are separated by a blank line; items that share a common characteristic are organized into tabular rows and columns; form fields may be positioned as groups that share text labels; a different background color may be used to indicate that several items are related to each other; words that have special status are indicated by changing the font family and /or bolding, italicizing, or underlining them; items that share a common characteristic are organized into a table where the relationship of cells sharing the same row or column and the relationship of each cell to its row and/or column header are necessary for understanding; and so on. Having these structures and these relationships programmatically determined or available in text ensures that information important for comprehension will be perceivable to all. 

Auditory cues may be used as well. For example, a chime might indicate the beginning of a new section; a change in voice pitch or speech rate may be used to emphasize important information or to indicate quoted text; etc. 

 When such relationships are perceivable to one set of users, those relationships can be made to be perceivable to all. One method of determining whether or not information has been properly provided to all users is to access the information serially in different modalities. 

If links to glossary items are implemented using anchor elements (or the proper link element for the technology in use) and identified using a different font face, a screen reader user will hear that the item is a link when the glossary term is encountered even though they may not receive information about the change in font face. An on-line catalog may indicate prices using a larger font colored red. A screen reader or person who cannot perceive red, still has the information about the price as long as it is preceded by the currency symbol. 

Some technologies do not provide a means to programmatically determine some types of information and relationships. In that case then there should be a text description of the information and relationships. For instance, "all required fields are marked with an asterisk (*)". The text description should be near the information it is describing (when the page is linearized), such as in the parent element or in the adjacent element. 

There may also be cases where it may be a judgment call as to whether the relationships should be programmatically determined or be presented in text. However, when technologies support programmatic relationships, it is strongly encouraged that information and relationships be programmatically determined rather than described in text. 

It is not required that color values be programmatically determined. The information conveyed by color cannot be adequately presented simply by exposing the value. Therefore, [Success Criterion 1.4.1 ](use-of-color) addresses the specific case of color, rather than Success Criterion 1.3.1. 
## Benefits of Info and Relationships

- This Success Criterion helps people with different disabilities by allowing user agents to adapt content according to the needs of individual users. 
- Users who are blind (using a screen reader) benefit when information conveyed through color is also available in text (including text alternatives for images that use color to convey information). 
- Users who are deaf-blind using braille (text) refreshable displays may be unable to access color-dependent information. 

## Examples of Info and Relationships

- 

** A form with required fields **

 A form contains several required fields. The labels for the required fields are displayed in red. In addition, at the end of each label is an asterisk character, *. The instructions for completing the form indicate that "all required fields are displayed in red and marked with an asterisk *", followed by an example. 
- 

**A form that uses color and text to indicate required fields**

A form contains both required and optional fields. Instructions at the top of the form explain that required fields are labeled with red text and also with an icon whose text alternative says, "Required." Both the red text and the icon are programmatically associated with the appropriate form fields so that assistive technology users can determine the required fields. 
- 

**A bus schedule table where the headers for each cell can be programmatically determined**

A bus schedule consists of a table with the bus stops listed vertically in the first column and the different buses listed horizontally across the first row. Each cell contains the time when the bus will be at that bus stop. The bus stop and bus cells are identified as headers for their corresponding row or column so that assistive technology can programmatically determine which bus and which bus stop are associated with the time in each cell. 
- 

**A form where the labels for the checkboxes can be programmatically determined**

In a form, the labels for each checkbox can be programmatically determined by assistive technology. 
- 

**A text document**

A simple text document is formatted with double blank lines before titles, asterisks to indicate list items and other standard formatting conventions so that its structure can be programmatically determined. 

## Resources for Info and Relationships

- [WebAIM: Semantic Structure](http://webaim.org/techniques/semanticstructure/)
- [Heading Tags](http://accessibility.psu.edu/headingshtml/)

## Techniques for Info and Relationships

### Sufficient Techniques for Info and Relationships

#### Situation A: The technology provides semantic structure to make information and relationships conveyed through presentation programmatically determinable: 

1. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA11)
2. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA12)
3. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA13)
4. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA16)
5. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA17)
6. [](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA20)
7. [Using semantic elements to mark up structure](https://www.w3.org/WAI/WCAG21/Techniques/general/G115)**AND**[H49 Using semantic markup to mark emphasized or special text](https://www.w3.org/WAI/WCAG21/Techniques/html/H49)
8. [Using text to convey information that is conveyed by variations in presentation of text ](https://www.w3.org/WAI/WCAG21/Techniques/general/G117)
9. [Separating information and structure from presentation to enable different presentations](https://www.w3.org/WAI/WCAG21/Techniques/general/G140)
10. 

Making information and relationships conveyed through presentation programmatically determinable using the following techniques: 

  - [Using semantic markup whenever color cues are used](https://www.w3.org/WAI/WCAG21/Techniques/general/G138)
  - [Using table markup to present tabular information](https://www.w3.org/WAI/WCAG21/Techniques/html/H51)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF6)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF20)
  - [Using caption elements to associate data table captions with data tables](https://www.w3.org/WAI/WCAG21/Techniques/html/H39)
  - [Specifying caption text for a DataGrid](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH31)
  - [Using the summary attribute of the table element to give an overview of data tables](https://www.w3.org/WAI/WCAG21/Techniques/html/H73)
  - [Adding summary information to a DataGrid](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH23)
  - [Using the scope attribute to associate header cells and data cells in data tables](https://www.w3.org/WAI/WCAG21/Techniques/html/H63)
  - [Using id and headers attributes to associate data cells with header cells in data tables ](https://www.w3.org/WAI/WCAG21/Techniques/html/H43)
  - [Using the DataGrid component to associate column headers with cells](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH21)
  - [Using label elements to associate text labels with form controls](https://www.w3.org/WAI/WCAG21/Techniques/html/H44)
  - [Using the title attribute to identify form controls when the label element cannot be used ](https://www.w3.org/WAI/WCAG21/Techniques/html/H65)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF10)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF12)
  - [Using auto labeling to associate text labels with form controls](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH32)
  - [Setting the label property for form components](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH29)
  - [Labeling a form control by setting its accessible name](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH25)
  - [Providing a label for groups of radio buttons or checkboxes using the fieldset and legend elements ](https://www.w3.org/WAI/WCAG21/Techniques/html/H71)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL20)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL26)
  - [Using OPTGROUP to group OPTION elements inside a SELECT](https://www.w3.org/WAI/WCAG21/Techniques/html/H85)
  - [Using ol, ul and dl for lists](https://www.w3.org/WAI/WCAG21/Techniques/html/H48)
  - [Using h1-h6 to identify headings](https://www.w3.org/WAI/WCAG21/Techniques/html/H42)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF9)
  - [Using functions of the Document Object Model (DOM) to add content to a page](https://www.w3.org/WAI/WCAG21/Techniques/client-side-script/SCR21)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF11)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF17)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF21)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/html/H97)

####  Situation B: The technology in use does NOT provide the semantic structure to make the information and relationships conveyed through presentation programmatically determinable: 

1. [Using text to convey information that is conveyed by variations in presentation of text ](https://www.w3.org/WAI/WCAG21/Techniques/general/G117)
2. [Adding a group name to the accessible name of a form control](https://www.w3.org/WAI/WCAG21/Techniques/flash/FLASH8)
3. 

Making information and relationships conveyed through presentation programmatically determinable or available in text using the following techniques: 

  - [Using standard text formatting conventions for paragraphs](https://www.w3.org/WAI/WCAG21/Techniques/text/T1)
  - [Using standard text formatting conventions for lists](https://www.w3.org/WAI/WCAG21/Techniques/text/T2)
  - [Using standard text formatting conventions for headings](https://www.w3.org/WAI/WCAG21/Techniques/text/T3)

### Additional Techniques (Advisory) for Info and Relationships

- [Using CSS to control visual presentation of text](https://www.w3.org/WAI/WCAG21/Techniques/css/C22)
- [Positioning labels to maximize predictability of relationships](https://www.w3.org/WAI/WCAG21/Techniques/general/G162)
- [ARIA1: Using Accessible Rich Internet Application describedby property to provide a descriptive, programmatically determined label ](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA1)
- [Using Dynamic Web Content Accessibility to programmatically identify form fields as required ](https://www.w3.org/WAI/WCAG21/Techniques/aria/ARIA2)
- [G141](https://www.w3.org/WAI/WCAG21/Techniques/general/G141)

### Failures for Info and Relationships

- [Failure due to using CSS to create variations in presentation of text that conveys information without also using the appropriate markup or text ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F2)
- [Failure due to using white space characters to create multiple columns in plain text content ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F33)
- [Failure due to using white space characters to format tables in plain text content](https://www.w3.org/WAI/WCAG21/Techniques/failures/F34)
- [Failure due to using scripting events to emulate links](https://www.w3.org/WAI/WCAG21/Techniques/failures/F42)
- [Failure due to using structural markup in a way that does not represent relationships in the content ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F43)
- [Failure due to using th elements, caption elements, or non-empty summary attributes in layout tables ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F46)
- [Failure due to using the pre element to markup tabular information](https://www.w3.org/WAI/WCAG21/Techniques/failures/F48)
- [](https://www.w3.org/WAI/WCAG21/Techniques/failures/F87)
- [](https://www.w3.org/WAI/WCAG21/Techniques/failures/F90)
- [](https://www.w3.org/WAI/WCAG21/Techniques/failures/F91)
- [](https://www.w3.org/WAI/WCAG21/Techniques/failures/F92)