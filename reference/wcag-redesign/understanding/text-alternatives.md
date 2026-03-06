---
source: wcag-redesign
path: understanding/text-alternatives.html
type: general
---

Understanding Guideline 1.1: Text Alternatives | WAI | W3C[Skip to content](#main)[WCAG 2.2 Understanding Docs](/understanding/)Informative explanations, not required to meet WCAG[About WCAG Understanding Docs](/understanding/about)[](http://w3.org/)[](http://w3.org/WAI/)

- [Intent](#intent)
- [Success Criteria](#success-criteria)
- [Key Terms](#key-terms)

# Understanding SC 1.1:Text Alternatives

Provide text alternatives for any non-text content so that it can be changed into other forms people need, such as large print, braille, speech, symbols or simpler language.
## Intent

The purpose of this guideline is to ensure that all non-text content is also available in [text](#dfn-text). "Text" refers to electronic text, not an image of text. Electronic text has the unique advantage that it is presentation neutral. That is, it can be rendered visually, auditorily, tactilely, or by any combination. As a result, information rendered in electronic text can be presented in whatever form best meets the needs of the user. It can also be easily enlarged, spoken aloud so that it is easier for people with reading disabilities to understand, or rendered in whatever tactile form best meets the needs of a user. Note

While changing the content into symbols includes changing it into graphic symbols for people with developmental disorders and speech comprehension difficulties, it is not limited to this use of symbols. 
## Success Criteria for this Guideline

- [1.1.1 Non-text Content](non-text-content)

## Key Terms

**assistive technology**
: hardware and/or software that acts as a [user agent](#dfn-user-agent), or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents Note

functionality provided by assistive technology includes alternative presentations (e.g., as synthesized speech or magnified content), alternative input methods (e.g., voice), additional navigation or orientation mechanisms, and content transformations (e.g., to make tables more accessible). Note

Assistive technologies often communicate data and messages with mainstream user agents by using and monitoring APIs. Note

The distinction between mainstream user agents and assistive technologies is not absolute. Many mainstream user agents provide some features to assist individuals with disabilities. The basic difference is that mainstream user agents target broad and diverse audiences that usually include people with and without disabilities. Assistive technologies target narrowly defined populations of users with specific disabilities. The assistance provided by an assistive technology is more specific and appropriate to the needs of its target users. The mainstream user agent may provide important functionality to assistive technologies like retrieving Web content from program objects or parsing markup into identifiable bundles. 

Assistive technologies that are important in the context of this document include the following: 

- screen magnifiers, and other visual reading assistants, which are used by people with visual, perceptual and physical print disabilities to change text font, size, spacing, color, synchronization with speech, etc. in order to improve the visual readability of rendered text and images; 
- screen readers, which are used by people who are blind to read textual information through synthesized speech or braille; 
- text-to-speech software, which is used by some people with cognitive, language, and learning disabilities to convert text into synthetic speech; 
- speech recognition software, which may be used by people who have some physical disabilities;
- alternative keyboards, which are used by people with certain physical disabilities to simulate the keyboard (including alternate keyboards that use head pointers, single switches, sip/puff and other special input devices.); 
- alternative pointing devices, which are used by people with certain physical disabilities to simulate mouse pointing and button activations. 

**human language**
: language that is spoken, written or signed (through visual or tactile means) to communicate with humans Note

See also [sign language](#dfn-sign-language). 

**programmatically determined**
: determined by software from author-supplied data provided in a way that different [user agents](#dfn-user-agent), including [assistive technologies](#dfn-assistive-technology), can extract and present this information to users in different modalities 

Determined in a markup language from elements and attributes that are accessed directly by commonly available assistive technology. 

Determined from technology-specific data structures in a non-markup language and exposed to assistive technology via an accessibility API that is supported by commonly available assistive technology. 

**sign language**
: a language using combinations of movements of the hands and arms, facial expressions, or body positions to convey meaning 

**text**
: sequence of characters that can be [programmatically determined](#dfn-programmatically-determined), where the sequence is expressing something in [human language](#dfn-human-language)

**user agent**
: any software that retrieves and presents Web content for users

Web browsers, media players, plug-ins, and other programs — including [assistive technologies](#dfn-assistive-technology) — that help in retrieving, rendering, and interacting with Web content. [ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)