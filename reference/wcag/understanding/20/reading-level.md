---
source: wcag
path: understanding/20/reading-level.html
type: general
---

Understanding Reading Level
# Understanding Reading Level

## In brief

**Goal**
: Users can get a simplified version of complex information.

**What to do**
: When text information becomes complex, create a more easily understood version.

**Why it's important**
: More people, especially those with cognitive disabilities, can understand the meaning of content.
## Intent of Reading Level

 Content should be written as clearly and simply as possible. The intent of this Success Criterion is: 

- to ensure that additional content is available to aid the understanding of difficult or complex text; 
- to establish a testable measure indicating when such additional content is required.

This success criterion helps people with reading disabilities while also allowing authors to publish difficult or complex web content. Text difficulty is described in terms of the level of education required to read the text. Education levels are defined according to the International Standard Classification of Education [[UNESCO]], which was created to allow international comparison among systems of education. 

Difficult or complex text may be appropriate for most members of the intended audience (that is, most of the people for whom the content has been created). But there are people with disabilities, including reading disabilities, even among highly educated users with specialized knowledge of the subject matter. It may be possible to accommodate these users by making the text more readable. If the text cannot be made more readable, then supplemental content is needed. Supplemental content is required when text demands reading ability more advanced than the lower secondary education level—that is, more than nine years of school. Such text presents severe obstacles to people with reading disabilities and is considered difficult even for people without disabilities who have completed upper secondary education. 

Reading disabilities such as dyslexia make it difficult to recognize written or printed words and associate them with the correct sounds. This is called "decoding" the text. Decoding must be automatic in order for people to read fluently. The act of decoding text word by word consumes much of the mental energy that most people are able to use for understanding what they read. Text that uses short, common words and short sentences is easier to decode and usually requires less advanced reading ability than text that uses long sentences and long or unfamiliar words. 

The education level required to read text content (also called "readability") is measured by analyzing selected passages of text from the web page. If the web page includes text written for different purposes or different styles are used, the selected passages include samples of the types of content in the web page and the different styles in which the content is written. (In many cases, the web page contains only one kind of text content—e.g., technical documentation, a legal notice, marketing material, etc.—and all the content uses the same style.) 

Educators can also measure the education level required to read text content. For example, qualified teachers can evaluate text according to local education standards to determine if it requires reading ability beyond what is expected for students in the last year of lower secondary education. 

Because people's names, the names of cities or other proper names cannot be changed to shorter names with fewer syllables, and because doing so or just referring to everyone by pronouns can make sentences harder to understand, the success criterion specifies that proper names can be ignored or removed from the text before assessing whether it meets the reading ability requirement. Titles refer to the name of documents, books, movies, etc. Titles are removed or ignored for the analysis because changing the words in titles might make the titles easier to read but would make it impossible to understand the item to which the title refers. This would make it harder to read and understand the content. (e.g., a book, academic paper, article, etc.). Therefore, titles are also exempted specifically. 

When a web page contains multiple languages, a readability result should be calculated for each language that constitutes at least 5% of the content and that is used in full sentences or paragraphs (not just individual words or phrases). The overall readability of the page should be judged on the language that yields the worst readability results. 

The readability of content may also be determined by applying a readability formula to the selected passage. Many (though not all) readability formulas base their calculations on passages of 100 words. Such formulas have been developed for many languages. The number of words in the passage is counted and the length of the words is determined by counting either the number of syllables or the number of characters. Most readability formulas also count the number and length of sentences. The average length of words and sentences in the content is then used to calculate a readability score. (Some languages, such as Japanese, may include multiple scripts within the same passage. Readability formulas for these languages may use the number and length of such "runs" in their calculations.) The result may be presented as a number (for example, on a scale from 0-100) or as a grade level. These results can then be interpreted using the education levels described in the International Standard Classification of Education. Readability formulas are available for at least some languages when running the spell checkers in popular software if you specify in the options of this engine that you want to have the statistics when it has finished checking your documents. 
### Levels of education

**Primary education**
: First 6 years of school

**Lower secondary education**
: 7-9 years of school

**Upper secondary education**
: 10-12 years of school

**Advanced education**
: More than 12 years of school

Adapted from [International Standard Classification of Education (UNESCO)](https://uis.unesco.org/en/topic/international-standard-classification-education-isced).

According to the Open Society Mental Health Initiative, the concept of Easy to Read cannot be universal, and it will not be possible to write a text that will suit the abilities of all people with literacy and comprehension problems. Using the clearest and simplest language appropriate is highly desirable, but the Accessibility Guidelines Working Group could not find a way to test whether this had been achieved. The use of reading level is a way to introduce testability into a success criterion that encourages clear writing. Supplementary content can be a powerful technique for people with some classes of cognitive disability. 
## Benefits of Reading Level

This success criterion may help people who:

- Have difficulty comprehending and interpreting written language (e.g., articles, instructions, or newspapers in text or braille), for the purpose of obtaining general knowledge or specific information 

## Examples of Reading Level

**A scientific journal including readable summaries of complex research articles**
: A scientific journal includes articles written in highly technical language aimed at specialists in the field. The journal's Table of Contents page includes a plain-language summary of each article. The summaries are intended for a general audience with eight years of school. The metadata for the journal uses the Dublin Core specification to identify the education level of the articles' intended audience as "advanced," and the education level of the intended audience for the summaries as "lower secondary education."

**Medical information for members of the public**
: A medical school operates a website that explains recent medical and scientific discoveries. The articles on the site are written for people without medical training. Each article uses the Dublin Core metadata specification to identify the education level of the intended audience as "lower secondary education" and includes the Flesch Reading Ease score for the article. A link on each page displays the education level and other metadata. No supplemental content is required because people who read at the lower secondary education level can read the articles.

**An e-learning application**
: An on-line course about Spanish cultural history includes a unit on Moorish architecture. The unit includes text written for students with different reading abilities. Photographs and drawings of buildings illustrate architectural concepts and styles. Graphic organizers are used to illustrate complex relationships, and an audio version using synthetic speech is available. The metadata for each version describes the academic level of the content and includes a readability score based on formulas developed for Spanish-language text. The learning application uses this metadata and metadata about the students to provide versions of instructional content that match the needs of individual students.

**Science information that requires a reading ability at the lower secondary education level**
: The text below (116 words total) requires a reading ability of grade 4.2 in the United States according to the Flesch-Kincaid formula. In the US, grade 4.2 is at the primary education level.

Science is about testing — and about looking closely. Some scientists use microscopes to take a close look. We're going to use a simple piece of paper.

Here's what you do: Print this page and cut out the square to make a "window" one inch square. (It's easiest to fold the page in half before you cut.)

Choose something interesting: a tree trunk, a leaf, flower, the soil surface, or a slice of soil from a shovel.

Put your window over the thing and look at it closely. Take your time — this is not a race.

To help you see more details, draw a picture of what's inside your square.

Now let's think about what you've found. 

(Source: Howard Hughes Medical Institute "CoolScience for Kids" Project)
## Resources for Reading Level

- The [Plain Language Association International](https://plainlanguagenetwork.org/) (PLAIN) website provides many useful resources to help writers produce documents that communicate clearly in a variety of cultural and rhetorical contexts. 
- [The US Government's plain language website](https://www.plainlanguage.gov/) provides general information about plain language as well as information about use of plain language in US Government documents, including legal requirements 
- [The Plain English Campaign website](https://www.plainenglish.co.uk/) provides useful information and guidance for authors writing in English. 
- [Juicy Studio's Readability Test](https://juicystudio.com/services/readability.php) analyzes the readability of all rendered content. 
- [Entry for Audience Education Level. Using Dublin Core – Dublin Core Qualifiers](https://www.dublincore.org/specifications/dublin-core/usageguide/qualifiers/)
- [IMS Learner Information Packaging Model Information Specification, Table 6.3 "accessibility" learner information data structure detailed description ](https://www.imsglobal.org/profiles/lipinfo01.html#tab6.3)
- [Leesbaar Nederlands](https://www.leesbaarnederlands.nl/) ("Readable Dutch") contains guidelines for writing text that is accessible for people with a reading disability. These guidelines address language, content and design. 
- [European Easy-to-Read Guidelines](https://www.inclusion-europe.eu/)
- [Flesch-Kincaid Readability Test](https://en.wikipedia.org/wiki/Flesch%E2%80%93Kincaid_readability_tests)
 {% # Data for associated techniques is defined in understanding/understanding.11tydata.js %} {% include "understanding/techniques.html" %}