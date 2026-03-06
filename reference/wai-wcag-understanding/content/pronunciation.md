---
source: wai-wcag-understanding
path: content/pronunciation.html
type: general
---

Understanding Success Criterion 3.1.6: Pronunciation

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 3.1.6:Pronunciation (Level AAA) 

A [mechanism](#dfn-mechanism) is available for identifying specific pronunciation of words where meaning of the words, in context, is ambiguous without knowing the pronunciation. 
## Intent

The intent of this Success Criterion is to help people who are blind, people who have low vision, and people with reading disabilities to understand content in cases where meaning depends on pronunciation. Often words or characters have different meanings, each with its own pronunciation. The meaning of such words or characters can usually be determined from the context of the sentence. However, for more complex or ambiguous sentences, or for some languages, the meaning of the word cannot be easily determined or determined at all without knowing the pronunciation. When the sentence is read aloud and the screen reader reads the word using the wrong pronunciation, it can be even more difficult to understand than when read visually. When words are ambiguous or indeterminate unless the pronunciation is known, then providing some means of determining the pronunciation is needed. 

 For example, in the English language heteronyms are words that are spelled the same but have different pronunciations and meanings, such as the words desert (abandon) and desert (arid region). If the proper pronunciation can be determined from the context of the sentence, then nothing is required. If it cannot then some mechanism for determining the proper pronunciation would be required. Additionally, in some languages certain characters can be pronounced in different ways. In Japanese, for example, there are characters like Han characters(Kanji) that have multiple pronunciations. Screen readers may speak the characters incorrectly without the information on pronunciation. When read incorrectly, the content will not make sense to users. 
## Benefits

This Success Criterion may help people who: 

- have difficulty decoding words
- have difficulty using context to aid understanding
- use technologies that read the words aloud

## Examples

- 

**Giving the reading of a person's name.**

Web content in Japanese provides kana (Japanese phonetic syllabary characters) written next to Han characters (Kanji) show the pronunciation of a person's name. The kana is provided to users in parentheses right after the word. Giving the reading of the words written in Han characters (Kanji) allows both sighted users and screen readers to read/pronounce the words correctly. Note that screen readers will speak the word twice: the Han characters (Kanji) that can be pronounced in a wrong way are read first and then kana is spoken in order to provide the correct reading. 
- 

**Showing the reading of the words by ruby element.**

Web content using XHTML 1.1 provides kana (phonetic syllabary characters) written above the characters to show the reading (pronunciation) of the words by using the ruby element. 
- 

**Providing sound files of the pronunciation.**

A document includes some words whose meaning cannot be determined without knowing the correct pronunciation. Each word is linked to a sound file that gives the correct pronunciation. Users can select these links to find out how to pronounce the words. 
- 

**Including pronunciation information in the glossary.**

 A Web page includes a glossary section. Some items in the glossary include pronunciation information as well as definitions. Words in the content whose meaning cannot be determined without knowing their pronunciation are linked to the appropriate entries in the glossary. 
- 

**Text that includes pronunciation information for characters shared by several languages but pronounced differently in each language **

A Japanese university Web site includes several short phrases quoted from scholarly texts in Chinese and Korean. The quotations are written using the same script as the Japanese text. Pronunciation information is provided to show the correct reading of the Chinese and Korean characters. 
Note

For Japanese, the ruby element is used for showing the "reading" rather than "pronunciation." 
## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G120: Providing the pronunciation immediately following the word](/techniques/general/G120)
2. [G121: Linking to pronunciations](/techniques/general/G121)
3. [G62: Providing a glossary](/techniques/general/G62) that includes pronunciation information for words that have a unique pronunciation in the content and have meaning that depends on pronunciation 
4. [G163: Using standard diacritical marks that can be turned off](/techniques/general/G163)
5. [H62: Using the ruby element](/techniques/html/H62) (XHTML 1.1) 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)