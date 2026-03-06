---
source: wcag-eo
path: understanding/20/media-alternative-prerecorded.html
type: general
---

Understanding Media Alternative (Prerecorded)
# Understanding Media Alternative (Prerecorded)

## Intent of Media Alternative (Prerecorded)

The intent of this Success Criterion is to make audio visual material available to individuals whose vision is too poor to reliably read [captions]() and whose hearing is too poor to reliably hear dialogue and [audio description](). This is done by providing an alternative for time-based media. 

This approach involves providing all of the information in the synchronized media (both visual and auditory) in text form. An alternative for time-based media provides a running description of all that is going on in the synchronized media content. The alternative for time-based media reads something like a book. Unlike audio description, the description of the video portion is not constrained to just the pauses in the existing dialogue. Full descriptions are provided of all visual information, including visual context, actions and expressions of actors, and any other visual material. In addition, non-speech sounds (laughter, off-screen voices, etc.) are described, and transcripts of all dialogue are included. The sequence of descriptions and dialogue transcripts is the same as the sequence in the synchronized media itself. As a result, the alternative for time-based media can provide a much more complete representation of the synchronized media content than audio description alone. 

If there is any interaction as part of the synchronized media presentation (e.g., "press now to answer the question") then the alternative for time-based media would provide hyperlinks or whatever is needed to provide parallel functionality. 

Individuals whose vision is too poor to reliably read captions and whose hearing is too poor to reliably hear dialogue can access the alternative for time-based media by using a refreshable braille display. 

 For 1.2.3, 1.2.5, and 1.2.7, if all of the information in the video track is already provided in the audio track, no audio description is necessary. 

 1.2.3, 1.2.5, and 1.2.8 overlap somewhat with each other. This is to give the author some choice at the minimum conformance level, and to provide additional requirements at higher levels. At Level A in Success Criterion 1.2.3, authors do have the choice of providing either an audio description or a full text alternative. If they wish to conform at Level AA, under Success Criterion 1.2.5 authors must provide an audio description - a requirement already met if they chose that alternative for 1.2.3, otherwise an additional requirement. At Level AAA under Success Criterion 1.2.8 they must provide an extended text description. This is an additional requirement if both 1.2.3 and 1.2.5 were met by providing an audio description only. If 1.2.3 was met, however, by providing a text description, and the 1.2.5 requirement for an audio description was met, then 1.2.8 does not add new requirements. 
## Benefits of Media Alternative (Prerecorded)

- People who cannot see well or at all and who also cannot hear well or at all can get access to information in audio-visual presentations. 

## Examples of Media Alternative (Prerecorded)

- 

**Example 1. alternative for time-based media for a training video**

A community center purchases a Training video for use by its clients and puts it on the center's intranet. The video involves explaining use of a new technology and has a person talking and showing things at the same time. The community center provides an alternative for time-based media that all clients, including those who can neither see the demonstrations nor hear the explanations in the synchronized media, can use to better understand what is being presented. 

## Resources for Media Alternative (Prerecorded)

- [uiAccess list of transcription services](http://www.uiaccess.com/transcripts/transcript_services.html)
- [Transcripts on the Web: Getting people to your podcasts and videos](http://www.uiaccess.com/transcripts/transcripts_on_the_web.html)

## Techniques for Media Alternative (Prerecorded)

### Sufficient Techniques for Media Alternative (Prerecorded)

#### Situation A: If the content is prerecorded synchronized media:

1. 

[Providing an alternative for time-based media including any interaction](https://www.w3.org/WAI/WCAG21/Techniques/general/G69) using one of the following techniques 

  - [Placing a link to the transcript immediately next to the non-text content](https://www.w3.org/WAI/WCAG21/Techniques/general/G58)
  - [](https://www.w3.org/WAI/WCAG21/Techniques/silverlight/SL17)

2. 

Linking to the alternative for time-based media using one of the following techniques 

  - [Using the body of the object element](https://www.w3.org/WAI/WCAG21/Techniques/html/H53)

#### Situation B: If the content is prerecorded video-only:

1. [Providing a full text transcript of the video content](https://www.w3.org/WAI/WCAG21/Techniques/general/G159)

### Additional Techniques (Advisory) for Media Alternative (Prerecorded)

- [Using noembed with embed](https://www.w3.org/WAI/WCAG21/Techniques/html/H46)

### Failures for Media Alternative (Prerecorded)

- [Failure of 1.2.1 due to not labeling a synchronized media alternative to text as an alternative ](https://www.w3.org/WAI/WCAG21/Techniques/failures/F74)