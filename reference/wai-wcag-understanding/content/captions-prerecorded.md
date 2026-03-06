---
source: wai-wcag-understanding
path: content/captions-prerecorded.html
type: general
---

Understanding Success Criterion 1.2.2: Captions (Prerecorded)

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.2.2:Captions (Prerecorded) (Level A) 

[Captions](#dfn-captions) are provided for all [prerecorded](#dfn-prerecorded)[audio](#dfn-audio) content in [synchronized media](#dfn-synchronized-media), except when the media is a [media alternative for text](#dfn-media-alternative-for-text) and is clearly labeled as such. 
## Intent

The intent of this Success Criterion is to enable people who are deaf or hard of hearing to watch synchronized media presentations. Captions provide the part of the content available via the audio track. Captions not only include dialogue, but identify who is speaking and include non-speech information conveyed through sound, including meaningful sound effects. 

It is acknowledged that at the present time there may be difficulty in creating captions for time-sensitive material and this may result in the author being faced with the choice of delaying the information until captions are available, or publishing time-sensitive content that is inaccessible to the deaf, at least for the interval until captions are available. Over time, the tools for captioning as well as building the captioning into the delivery process can shorten or eliminate such delays. 

Captions are not needed when the synchronized media is, itself, an alternate presentation of information that is also presented via text on the Web page. For example, if information on a page is accompanied by a synchronized media presentation that presents no more information than is already presented in text, but is easier for people with cognitive, language, or learning disabilities to understand, then it would not need to be captioned since the information is already presented on the page in text or in text alternatives (e.g., for images). 

See also [1.2.1: Captions (Live)](captions-live). 
## Benefits

-  People who are deaf or have a hearing loss can access the auditory information in the synchronized media content through captions. 

## Examples

- 

**A captioned tutorial**

 A video clip shows how to tie a knot. The captions read, 

"(music) 

Using rope to tie knots was an important skill

for the likes of sailors, soldiers and woodsmen.." 

From Sample Transcript Formatting by Whit Anderson.
- A complex legal document contains synchronized media clips for different paragraphs that show a person speaking the contents of the paragraph. Each clip is associated with its corresponding paragraph. No captions are provided for the synchronized media. 
- An instruction manual containing a description of a part and its necessary orientation is accompanied by a synchronized media clip showing the part in its correct orientation. No captions are provided for the synchronized media clip. 
- 

An orchestra provides captions for videos of performances. In addition to capturing dialog and lyrics verbatim, captions identify non-vocal music by title, movement, composer, and any information that will help the user comprehend the nature of the audio. For instance captions read, 

"[Orchestral Suite No. 3.2 in D major, BWV 1068, Air]

[Johann Sebastian Bach, Composer] 

♪ Calm melody with a slow tempo ♪"Note

Style guides for captions may differ among different languages.

## Related Resources

Resources are for information purposes only, no endorsement implied.
### Guides to Captioning

- [Captioning Key: Guidelines and Preferred Techniques](http://www.captioningkey.org/)
- [Best Practices in Online Captioning](http://joeclark.org/access/captioning/bpoc/)

### SMIL Resources

- [Synchronized Multimedia Integration Language (SMIL) 1.0](https://www.w3.org/TR/REC-smil/)
- [Synchronized Multimedia Integration Language (SMIL 2.0)](https://www.w3.org/TR/SMIL/)
- [Accessibility Features of SMIL](https://www.w3.org/TR/SMIL-access/)
- [NCAM Rich Media Accessibility, Accessible SMIL Templates](http://ncam.wgbh.org/invent_build/web_multimedia/accessible-digital-media-guide/guideline-h-multimedia#techH12)

### Other Captioning Resources

- [National Center for Accessible Media](http://ncam.wgbh.org/)
- [WebAIM: Captioning Resource List](http://webaim.org/techniques/captions/)

### Captioning Tools

- [Media Access Generator (MAGpie) ](http://ncam.wgbh.org/invent_build/web_multimedia/tools-guidelines)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

1. [G93: Providing open (always visible) captions](/techniques/general/G93)
2. [G87: Providing closed captions](/techniques/general/G87) using any readily available media format that has a video player that supports closed captioning 
3. 

[G87: Providing closed captions](/techniques/general/G87) using any of the technology-specific techniques below 

  - [SM11: Providing captions through synchronized text streams in SMIL 1.0](/techniques/smil/SM11)
  - [SM12: Providing captions through synchronized text streams in SMIL 2.0](/techniques/smil/SM12)
  - [H95: Using the track element to provide captions](/techniques/html/H95)
  - [SL16: Providing Script-Embedded Text Captions for MediaElement Content](/techniques/silverlight/SL16)
  - [SL28: Using Separate Text-Format Text Captions for MediaElement Content](/techniques/silverlight/SL28)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F8: Failure of Success Criterion 1.2.2 due to captions omitting some dialogue or important sound effects](/techniques/failures/F8)
- [F75: Failure of Success Criterion 1.2.2 by providing synchronized media without captions when the synchronized media presents more information than is presented on the page](/techniques/failures/F75)
- [F74: Failure of Success Criterion 1.2.2 and 1.2.8 due to not labeling a synchronized media alternative to text as an alternative](/techniques/failures/F74)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)