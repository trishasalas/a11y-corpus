---
source: wcag-redesign
path: techniques/smil/SM6.html
type: general
---

SM6: Providing audio description in SMIL 1.0 | WAI | W3C[Skip to content](#main)[WCAG 2.2 Techniques](/techniques/)Examples of ways to meet WCAG; not required[About WCAG Techniques](/techniques/about)[](http://w3.org/)[](http://w3.org/WAI/)
# Technique SM6:Providing audio description in SMIL 1.0

This technique is **Sufficient** to meet [1.2.3: Audio Description or Media Alternative (Prerecorded)](/understanding/audio-description-or-media-alternative-prerecorded) when used with [G173: Providing a version of a movie with audio descriptions](../general/G173) and **Sufficient** to meet [1.2.5: Audio Description (Prerecorded)](/understanding/audio-description-prerecorded) when used with [G173: Providing a version of a movie with audio descriptions](../general/G173) .
## Applicability

 Applies whenever SMIL 1.0 player is available 

This technique relates to:

- [1.2.3: Audio Description or Media Alternative (Prerecorded)](/understanding/audio-description-or-media-alternative-prerecorded) (Sufficient when used with [G173: Providing a version of a movie with audio descriptions](../general/G173))
- [1.2.5: Audio Description (Prerecorded)](/understanding/audio-description-prerecorded) (Sufficient when used with [G173: Providing a version of a movie with audio descriptions](../general/G173))

## Description

 The objective of this technique is to provide a way for people who are blind or otherwise have trouble seeing the video in audio-visual material to be able to access the material. With this technique a description of the video is provided via audio description that will fit into the gaps in the dialogue in the audio-visual material. 
## Examples

### Example 1: SMIL 1.0 audio description sample for QuickTime player

```
   
<?xml version="1.0" encoding="UTF-8"?>
<smil xmlns:qt="http://www.apple.com/quicktime/resources/smilextensions" 
  xmlns="https://www.w3.org/TR/REC-smil" qt:time-slider="true">
  <head>
    <layout>
      <root-layout background-color="black" height="266" width="320"/>
      <region id="videoregion" background-color="black" top="26" left="0" 
      height="144" width="320"/>
    </layout>
  </head>
  <body>
    <par>
      <video dur="0:01:20.00" region="videoregion" src="salesdemo.mov" 
      alt="Sales Demo"/>
      <audio dur="0:01:20.00" src="salesdemo_ad.mp3" 
      alt="Sales Demo Audio Description"/>
    </par>
  </body>
</smil> 
```

### Example 2: SMIL 1.0 audio description sample for RealTime player

```
 
<?xml version="1.0" encoding="UTF-8"?>
<smil xmlns="https://www.w3.org/TR/REC-smil">
  <head>
    <layout>
      <root-layout background-color="black" height="266" width="320"/>
      <region id="videoregion" background-color="black" top="26" left="0" 
      height="144" width="320"/>
    </layout>
  </head>
  <body>
    <par>
      <video src="salesdemo.mov" region="videoregion" title="Sales Demo" 
      alt="Sales Demo"/>
      <audio src="salesdemo_ad.mp3" title="audio description" 
      alt="Sales Demo Audio Description"/>
    </par>
  </body>
</smil>
```

### Other sources

*No endorsement implied.*

- [Synchronized Multimedia Integration Language (SMIL) 1.0](https://www.w3.org/TR/REC-smil/)
- [Synchronized Multimedia Integration Language (SMIL 2.0)](https://www.w3.org/TR/SMIL/)
- [Accessibility Features of SMIL](https://www.w3.org/TR/SMIL-access/)
- [NCAM Rich Media Accessibility, Accessible SMIL Templates](http://ncam.wgbh.org/invent_build/web_multimedia/accessible-digital-media-guide/guideline-h-multimedia#techH12)
- [SAMI 1.0](https://msdn.microsoft.com/en-us/library/ms971327.aspx)
- [Accessibility Features of SMIL](https://www.w3.org/TR/SMIL-access/)

## Related Techniques

- [SM2](../smil/SM2)
- [SM7](../smil/SM7)

## Tests

### Procedure

1.  Find method for turning on audio description from content/player (unless it is always played by default) 
2.  Play file with audio description 
3.  Check whether audio description is played 

### Expected Results

-  #3 is true 
[ Back to Top ](#top)

Please share your ideas, suggestions, or comments via e-mail to the publicly-archived list [group-ag-chairs@w3.org](mailto:group-ag-chairs@w3.org@w3.org?subject=Techniques) or via GitHub[E-mail](mailto:group-ag-chairs@w3.org@w3.org?subject=WCAG%20documents&body=[put%20comment%20here...])[Fork & Edit on GitHub](https://github.com/w3c/wcag/issues/)[New GitHub Issue](https://github.com/w3c/wcag/issues/new)