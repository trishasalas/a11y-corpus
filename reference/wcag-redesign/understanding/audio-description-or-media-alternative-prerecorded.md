---
source: wcag-redesign
path: understanding/audio-description-or-media-alternative-prerecorded.html
type: general
---

Understanding Success Criterion 1.2.3: Audio Description or Media Alternative (Prerecorded) | WAI | W3C[Skip to content](#main)[WCAG 2.2 Understanding Docs](/understanding/)Informative explanations, not required to meet WCAG[About WCAG Understanding Docs](/understanding/about)[](http://w3.org/)[](http://w3.org/WAI/)

- [Intent](#intent)
- [Benefits](#benefits)
- [Examples](#examples)
- [Related Resources](#resources)
- [Techniques](#techniques)
- [Key Terms](#key-terms)

# Understanding SC 1.2.3:Audio Description or Media Alternative (Prerecorded) (Level A)

An [alternative for time-based media](#dfn-alternative-for-time-based-media) or [audio description](#dfn-audio-description) of the [prerecorded](#dfn-prerecorded)[video](#dfn-video) content is provided for [synchronized media](#dfn-synchronized-media), except when the media is a [media alternative for text](#dfn-media-alternative-for-text) and is clearly labeled as such. 
## Intent

The intent of this Success Criterion is to provide people who are blind or visually impaired access to the visual information in a synchronized media presentation. This Success Criterion describes two approaches, either of which can be used. 

One approach is to provide audio description of the video content. The audio description augments the audio portion of the presentation with the information needed when the video portion is not available. During existing pauses in dialogue, audio description provides information about actions, characters, scene changes, and on-screen text that are important and are not described or spoken in the main sound track. 

The second approach involves providing all of the information in the synchronized media (both visual and auditory) in text form. An alternative for time-based media provides a running description of all that is going on in the synchronized media content. The alternative for time-based media reads something like a screenplay or book. Unlike audio description, the description of the video portion is not constrained to just the pauses in the existing dialogue. Full descriptions are provided of all visual information, including visual context, actions and expressions of actors, and any other visual material. In addition, non-speech sounds (laughter, off-screen voices, etc.) are described, and transcripts of all dialogue are included. The sequence of description and dialogue transcripts are the same as the sequence in the synchronized media itself. As a result, the alternative for time-based media can provide a much more complete representation of the synchronized media content than audio description alone. 

If there is any interaction as part of the synchronized media presentation (e.g., "press now to answer the question") then the alternative for time-based media would provide hyperlinks or whatever is needed to provide the same functionality. Note

 For 1.2.3, 1.2.5, and 1.2.7, if all of the information in the video track is already provided in the audio track, no audio description is necessary. 

 1.2.3, 1.2.5, and 1.2.8 overlap somewhat with each other. This is to give the author some choice at the minimum conformance level, and to provide additional requirements at higher levels. At Level A in Success Criterion 1.2.3, authors do have the choice of providing either an audio description or a full text alternative. If they wish to conform at Level AA, under Success Criterion 1.2.5 authors must provide an audio description - a requirement already met if they chose that alternative for 1.2.3, otherwise an additional requirement. At Level AAA under Success Criterion 1.2.8 they must provide an extended text description. This is an additional requirement if both 1.2.3 and 1.2.5 were met by providing an audio description only. If 1.2.3 was met, however, by providing a text description, and the 1.2.5 requirement for an audio description was met, then 1.2.8 does not add new requirements. 

See also [1.2.2: Audio Description (Prerecorded)](audio-description-prerecorded), [1.2.2: Extended Audio Description (Prerecorded)](extended-audio-description-prerecorded) and [1.2.3: Media Alternative (Prerecorded)](media-alternative-prerecorded). 
## Benefits

- This Success Criterion may help some people who have difficulty watching video or other synchronized media content, including people who have difficulty perceiving or understanding moving images. 

## Examples

- 

**A movie with audio description.**

**Describer: **A title, "Teaching Evolution Case Studies. Bonnie Chen." A teacher shows photographs of birds with long, thin beaks. 

**Bonnie Chen: **"These photos were all taken at the Everglades." 

**Describer: **The teacher hands each student two flat, thin wooden sticks. 

**Bonnie Chen: **"Today you will pretend to be a species of wading bird that has a beak like this." 

**Describer: **The teacher holds two of the sticks to her mouth making the shape of a beak. 

Transcript of audio based on the first few minutes of " [Teaching Evolution Case Studies, Bonnie Chen](http://www.pbs.org/wgbh/evolution/educators/teachstuds/tvideos.html)" (copyright WGBH and Clear Blue Sky Productions, Inc.) 
- 

**An alternative for time-based media for a training video**

A company purchases a Training video for use by its employees and puts it on the companies intranet. The video involves explaining use of a new technology and has a person talking and showing things at the same time. Since there is no place to insert audio description of the visual demonstrations during gaps in dialogue, the company provides an alternative for time-based media that all employees, including those who cannot see the demonstrations, can use to better understand what is being presented. 

## Related Resources

Resources are for information purposes only, no endorsement implied.

- [NCAM Rich Media Accessibility, Accessible SMIL Templates](http://ncam.wgbh.org/invent_build/web_multimedia/accessible-digital-media-guide/guideline-h-multimedia#techH12)
- [Standard Techniques in Audio Description](http://joeclark.org/access/description/ad-principles.html)
- [Synchronized Multimedia Integration Language (SMIL) 1.0](https://www.w3.org/TR/REC-smil/)
- [Synchronized Multimedia Integration Language (SMIL 2.0)](https://www.w3.org/TR/SMIL/)
- [Accessibility Features of SMIL](https://www.w3.org/TR/SMIL-access/)

## Techniques

Each numbered item in this section represents a technique or combination of techniques that the WCAG Working Group deems sufficient for meeting this Success Criterion. However, it is not necessary to use these particular techniques. For information on using other techniques, see [Understanding Techniques for WCAG Success Criteria](understanding-techniques), particularly the "Other Techniques" section.
### Sufficient Techniques

1. 

[G69: Providing an alternative for time based media](/techniques/general/G69) using one of the following techniques 

  - [G58: Placing a link to the alternative for time-based media immediately next to the non-text content](/techniques/general/G58)

2. 

Linking to the alternative for time-based media using one of the following techniques 

  - [H53: Using the body of the object element](/techniques/html/H53)

3. [G78: Providing a second, user-selectable, audio track that includes audio descriptions](/techniques/general/G78)
4. 

[G173: Providing a version of a movie with audio descriptions](/techniques/general/G173) using one of the following: 

  - [SM6: Providing audio description in SMIL 1.0](/techniques/smil/SM6)
  - [SM7: Providing audio description in SMIL 2.0](/techniques/smil/SM7)
  - Using any player that supports audio and video

5. 

[G8: Providing a movie with extended audio descriptions](/techniques/general/G8) using one of the following: 

  - [SM1: Adding extended audio description in SMIL 1.0](/techniques/smil/SM1)
  - [SM2: Adding extended audio description in SMIL 2.0](/techniques/smil/SM2)
  - Using any player that supports audio and video

6. [G203: Using a static text alternative to describe a talking head video](/techniques/general/G203)

### Advisory Techniques

Although not required for conformance, the following additional techniques should be considered in order to make content more accessible. Not all techniques can be used or would be effective in all situations.

- [H96: Using the track element to provide audio descriptions](/techniques/html/H96)

## Key Terms

**alternative for time-based media**
: document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction Note

A screenplay used to create the synchronized media content would meet this definition only if it was corrected to accurately represent the final synchronized media after editing. 

**audio**
: the technology of sound reproductionNote

Audio can be created synthetically (including speech synthesis), recorded from real world sounds, or both. 

**audio description**
: narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone Note

Audio description of [video](#dfn-video) provides information about actions, characters, scene changes, on-screen text, and other visual content. Note

In standard audio description, narration is added during existing pauses in dialogue. (See also [extended audio description](#dfn-extended-audio-description).) Note

Where all of the [video](#dfn-video) information is already provided in existing [audio](#dfn-audio), no additional audio description is necessary. Note

Also called "video description" and "descriptive narration."

**extended audio description**
: audio description that is added to an audiovisual presentation by pausing the [video](#dfn-video) so that there is time to add additional description Note

This technique is only used when the sense of the [video](#dfn-video) would be lost without the additional [audio description](#dfn-audio-description) and the pauses between dialogue/narration are too short. 

**live**
: information captured from a real-world event and transmitted to the receiver with no more than a broadcast delay Note

A broadcast delay is a short (usually automated) delay, for example used in order to give the broadcaster time to cue or censor the audio (or video) feed, but not sufficient to allow significant editing. Note

If information is completely computer generated, it is not live.

**media alternative for text**
: media that presents no more information than is already presented in text (directly or via text alternatives) Note

A media alternative for text is provided for those who benefit from alternate representations of text. Media alternatives for text may be audio-only, video-only (including sign-language video), or audio-video. 

**prerecorded**
: information that is not [live](#dfn-live)

**synchronized media**
: [audio](#dfn-audio) or [video](#dfn-video) synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a [media alternative for text](#dfn-media-alternative-for-text) that is clearly labeled as such 

**video**
: the technology of moving or sequenced pictures or imagesNote

Video can be made up of animated or photographic images, or both.[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)