---
source: coga
path: extension/clear-text-and-voice.html
type: coga
---

Clear Text and Voice
## SC Shortname

**Clear Text and Voice**

## SC Text

**clear text and voice:** Provide clear typography (text and numbers), punctuation, and voice (speech) for readability and comprehension.

Exception: If a specific typography, punctuation, content (text or voice) is essential.

## Suggestion for Priority Level (A/AA/AAA)

AA
## Related Glossary additions or changes

Clear typography (font ), punctuation, or voice is one that is:

- backed up by user research where COGA users are part of the user testing; or
- identified in a known WCAG technique; or
- identified by user preferences (preferred); or
- defined by an international standard.

## What Principle and Guideline the SC falls within

We suggest a new guideline under Principle 3 " **Provide a clear structure and layout**".
## Description and Benefits

The intent of this SC is that users do not need to spend extra cognitive function deciphering letters, numbers, and words, and can focus on understanding the meaning of the content. When words are hard to read or discriminate, users with language-related disabilities will fully focus on identifying the letters, and on building the words. They then have to piece together the words to build the sentence. However, there is a limit to how many cognitive tasks a person can do at the same time. If so much energy is put into identifying the words, it is often not possible to also understand the meaning of a sentence. 

This may be avoided by making the task of reading and identifying words easier, so that the user can focus on the meaning.

If identifying words takes too much of a user's focus, the content will not be understood, making it not usable. 

### Layout for Numbers

Check use of white space and punctuation; and characters between numbers. Use of spaces and commas within numbers can change how text-to-speech engines read it. This confuses people with cognitive disabilities.
###### 
 Where any numbers are presented, their use needs to be considered. If they are representing dates, times, references, telephone numbers, or mathematical notation, their layout impacts on users' understanding. Users need not only to recognize standardized layouts, but also to understand the meaning as the numbers are read aloud by text-to-speech engines. This feature can provide those with dyscalculia, dyslexia, and attention deficit disorder, and those who may be under high-cognitive load or situationally disabled, with a better understanding of the concepts. 
##### Example

- Reference numbers compared to a quantity or a value, e.g., "Ref: 7241500", as opposed to "7,241,500 chickens".
- Telephone numbers have localized layouts. Text-to-speech readers cope in different ways with the layout. Thus, a telephone symbol and/or a word for telephone/mobile/cell phone, alongside the number, can help avoid confusion.

####  Roman Numerals
 Roman Numerals should be presented in upper case if used in isolation. 

Roman Numerals can be presented as lower case or upper case, especially when used with musical notation. However, these may not always be recognized by text-to-speech engines, or may be confused with other navigational elements, such as numerical bullet points. Use of Roman Numerals is not always easily understood. The use of this format for isolated numbers impacts on comprehension for those with dyscalculia, dyslexia, and attention deficit disorder, and should be avoided if possible.
##### Examples[§](#roman-numerals)

Text-to-speech engines will try to read the lower case Roman Numeral as a word, e.g., "vi" instead of "VI" - read as /vie/ instead of six.

**Pass example: **Roman Numerals presented in upper case if used in isolation.

Note that a blind person may also be dyslexic, or have a language disability. 

### Related Resources 

"Am I making myself clear?" Mencap's guidelines for accessible writing http://www.easy-read-online.co.uk/media/10609/making-myself-clear.pdf

"Top Five Instructional Tips for Students with Down syndrome" http://specialedpost.org/2013/01/31/top-five-instructional-strategies-for-students-with-down-syndrome/

"Down syndrome and Learning" http://inclusive.tki.org.nz/guides/down-syndrome-and-learning/

See http://www.bdadyslexia.org.uk/about-dyslexia/further-information/dyslexia-style-guide.html[](http://dyslexiahelp.umich.edu/sites/default/files/good_fonts_for_dyslexia_study.pdf)

[http://dyslexiahelp.umich.edu/sites/default/files/good_fonts_for_dyslexia_study.pdf](http://dyslexiahelp.umich.edu/sites/default/files/good_fonts_for_dyslexia_study.pdf)

Rello et al 2013 - [http://taln.upf.edu/content/biblio/578](http://taln.upf.edu/content/biblio/578)

W3C working group draft F82: Failure of Success Criterion 3.3.2 by visually formatting a set of phone number fields but not including a text label [http://www.w3.org/TR/WCAG20-TECHS/F82.html](http://www.w3.org/TR/WCAG20-TECHS/F82.html)

University of Loughborough DDIG - personal perceptions of dyscalculia and Dyspraxia[http://www.lboro.ac.uk/departments/mec/activities/maths-statistics-support/thedyscalculiaanddyslexiainterestgroup/personalperspectives/](http://www.lboro.ac.uk/departments/mec/activities/maths-statistics-support/thedyscalculiaanddyslexiainterestgroup/personalperspectives/).

Toepoel, V., Das, M. and van Soest, A. 2006. Design of web questionnaires: The effect of layout in rating scales, Tilberg, , The Netherlands: Tilburg University. (Discussion Paper No. 2006â€30, CentERdta)[https://www.researchgate.net/profile/Vera_Toepoel/publication/4784408_Design_of_Web_Questionnaires_The_Effect_of_Layout_in_Rating_Scales/links/0deec520de9f388043000000.pdf](https://www.researchgate.net/profile/Vera_Toepoel/publication/4784408_Design_of_Web_Questionnaires_The_Effect_of_Layout_in_Rating_Scales/links/0deec520de9f388043000000.pdf) (accessed 5th june, 2015)

Hartley, J. and Betts, L. 2010. Four layouts and a finding: the effects of changes in the order of the verbal labels and the numerical values on Likertâ€type scale scores. International Journal of Social Research Methodology, 13: 17-27

### **COGA links **

- [User needs table (table number 5)](https://rawgit.com/w3c/coga/master/gap-analysis/table.html)
- [Background research document](https://w3c.github.io/wcag/coga/user-research.html)
- [Semantics for adaptive interfaces](https://w3c.github.io/personalization-semantics/)

 issue papers

- [Multi-modal Content Delivery](https://rawgit.com/w3c/coga/master/issue-papers/multi-modal.html)
- 
[Online Payments](https://rawgit.com/w3c/coga/master/issue-papers/payments.html)
- [Numbers and Math](https://rawgit.com/w3c/coga/master/issue-papers/math.html)

[COGA Techniques](https://rawgit.com/w3c/coga/master/techniques/index.html)

## Testability

1. Are fonts (text and numbers), punctuation, and voice (speech) known to be clear from the WCAG techniques?
2. If not, can the font, clear punctuation, or voice be changed via an interoperable user setting?
3. If not, has the font, punctuation, or voice usability been tested via user testing with at least five users with reading disabilities?

Pass result is a yes to one of the above questions.
## Techniques

- Use a plain, evenly-spaced, sans-serif font, such as Arial or other simple typography, with good spacing, appropriate kerning, and leading, to separate text and darker-weight fonts. (List of good fonts.)
- Use appropriate punctuation and spacing when representing numbers and times.
- For left to right languages, use left justification with ragged right edge.
- For right to left languages, use right justification with ragged left edge.
- Take care to use bold text just for key items.
- Avoide using *italics*, ALL CAPS, or underline for emphasis.
- Make important information two font sizes bigger.
- Numbers 

  - Reference numbers compared to a quantity or value, e.g., "Ref: 7241500" as opposed to "7,241,500 chickens".
  - Telephone numbers have localized layouts. Text-to-speech readers cope in different ways with the layout. Thus, a telephone symbol and/or a word for telephone/mobile/cell phone, alongside the number, can help avoid confusion.
  - Numbers representing specific concepts can be recognized by their layout, as well as being read aloud accurately by text-to-speech engines.
  - Roman Numerals presented in upper case if used in isolation.

Failures

- Changing fonts in the same region . (List)
- Using all capital letters inappropriately. 
- Using non-standard font alternatives, such as "Cufo'n".
- Roman Numerals presented in lower case.
- Numbers fail to conform to recognized layouts, and are not read aloud accurately by text-to-speech engines.

##  working groups notes (optional)