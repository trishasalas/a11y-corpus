---
source: wai-wcag-understanding
path: content/media-alternative-prerecorded.html
type: general
---

Understanding Success Criterion 1.2.8: Media Alternative (Prerecorded)

*This Understanding document is not normative, which means it is [ not required to meet WCAG](about).*
# Understanding SC 1.2.8:Media Alternative (Prerecorded) (Level AAA) 

An [alternative for time-based media](#dfn-alternative-for-time-based-media) is provided for all [prerecorded](#dfn-prerecorded)[synchronized media](#dfn-synchronized-media) and for all prerecorded [video-only](#dfn-video-only) media. 
## Intent

The intent of this Success Criterion is to make audio visual material available to individuals whose vision is too poor to reliably read [captions](#dfn-captions) and whose hearing is too poor to reliably hear dialogue and [audio description](#dfn-audio-description). This is done by providing an alternative for time-based media. 

This approach involves providing all of the information in the synchronized media (both visual and auditory) in text form. An alternative for time-based media provides a running description of all that is going on in the synchronized media content. The alternative for time-based media reads something like a book. Unlike audio description, the description of the video portion is not constrained to just the pauses in the existing dialogue. Full descriptions are provided of all visual information, including visual context, actions and expressions of actors, and any other visual material. In addition, non-speech sounds (laughter, off-screen voices, etc.) are described, and transcripts of all dialogue are included. The sequence of descriptions and dialogue transcripts is the same as the sequence in the synchronized media itself. As a result, the alternative for time-based media can provide a much more complete representation of the synchronized media content than audio description alone. 

If there is any interaction as part of the synchronized media presentation (e.g., "press now to answer the question") then the alternative for time-based media would provide hyperlinks or whatever is needed to provide parallel functionality. 

Individuals whose vision is too poor to reliably read captions and whose hearing is too poor to reliably hear dialogue can access the alternative for time-based media by using a refreshable braille display. Note

 For 1.2.3, 1.2.5, and 1.2.7, if all of the information in the video track is already provided in the audio track, no audio description is necessary. 

 1.2.3, 1.2.5, and 1.2.8 overlap somewhat with each other. This is to give the author some choice at the minimum conformance level, and to provide additional requirements at higher levels. At Level A in Success Criterion 1.2.3, authors do have the choice of providing either an audio description or a full text alternative. If they wish to conform at Level AA, under Success Criterion 1.2.5 authors must provide an audio description - a requirement already met if they chose that alternative for 1.2.3, otherwise an additional requirement. At Level AAA under Success Criterion 1.2.8 they must provide an extended text description. This is an additional requirement if both 1.2.3 and 1.2.5 were met by providing an audio description only. If 1.2.3 was met, however, by providing a text description, and the 1.2.5 requirement for an audio description was met, then 1.2.8 does not add new requirements. 
## Benefits

- People who cannot see well or at all and who also cannot hear well or at all can get access to information in audio-visual presentations. 

## Examples

- 

**Example 1. alternative for time-based media for a training video**

A community center purchases a Training video for use by its clients and puts it on the center's intranet. The video involves explaining use of a new technology and has a person talking and showing things at the same time. The community center provides an alternative for time-based media that all clients, including those who can neither see the demonstrations nor hear the explanations in the synchronized media, can use to better understand what is being presented. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [uiAccess list of transcription services](http://www.uiaccess.com/transcripts/transcript_services.html)
- [Transcripts on the Web: Getting people to your podcasts and videos](http://www.uiaccess.com/transcripts/transcripts_on_the_web.html)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section. 
### Sufficient Techniques

Select the situation below that matches your content. Each situation includes techniques or combinations of techniques that are known and documented to be sufficient for that situation. 
#### Situation A: If the content is prerecorded synchronized media:

1. 

[G69: Providing an alternative for time based media](/techniques/general/G69) using one of the following techniques 

  - [G58: Placing a link to the alternative for time-based media immediately next to the non-text content](/techniques/general/G58)
  - [SL17: Providing Static Alternative Content for Silverlight Media Playing in a MediaElement](/techniques/silverlight/SL17)

2. 

Linking to the alternative for time-based media using one of the following techniques 

  - [H53: Using the body of the object element](/techniques/html/H53)

#### Situation B: If the content is prerecorded video-only:

1. [G159: Providing an alternative for time-based media for video-only content](/techniques/general/G159)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations. 

- [H46: Using noembed with embed ](/techniques/html/H46)

### Failures

The following are common mistakes that are considered failures of this Success Criterion by the WCAG Working Group. 

- [F74: Failure of Success Criterion 1.2.2 and 1.2.8 due to not labeling a synchronized media alternative to text as an alternative](/techniques/failures/F74)
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub [E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)