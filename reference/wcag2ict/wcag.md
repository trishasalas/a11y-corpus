---
source: wcag2ict
path: wcag.json
type: general
---

content: <p>Information and user interface components must be presentable to users in ways they can perceive.</p>

content: <p>Provide text alternatives for any non-text content so that it can be changed into other forms people need, such as large print, braille, speech, symbols or simpler language.</p>

content: <p>All <a href="https://www.w3.org/TR/WCAG22/#dfn-non-text-content" title="any content that is not a sequence of characters that can be programmatically determined or where the sequence is not expressing something in human language">non-text content</a> that is presented to the user has a <a href="https://www.w3.org/TR/WCAG22/#dfn-text-alternative" title="Text that is programmatically associated with non-text content or referred to from text that is programmatically associated with non-text content. Programmatically associated text is text whose location can be programmatically determined from the non-text content.">text alternative</a> that serves the equivalent purpose, except for the situations listed below.
   </p>
   
   <dl>
      
      <dt>Controls, Input</dt>
      
      <dd>
         
         <p>If non-text content is a control or accepts user input, then it has a <a href="https://www.w3.org/TR/WCAG22/#dfn-name" title="text by which software can identify a component within web content to the user">name</a> that describes its purpose. (Refer to <a href="https://www.w3.org/TR/WCAG22/#name-role-value">Success Criterion 4.1.2</a> for additional requirements for controls and content that accepts user input.)
         </p>
         
      </dd>
      
      <dt>Time-Based Media</dt>
      
      <dd>
         
         <p>If non-text content is time-based media, then text alternatives at least provide descriptive
            identification of the non-text content. (Refer to <a href="https://www.w3.org/TR/WCAG22/#time-based-media">Guideline 1.2</a> for additional requirements for media.)
         </p>
         
      </dd>
      
      <dt>Test</dt>
      
      <dd>
         
         <p>If non-text content is a test or exercise that would be invalid if presented in <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a>, then text alternatives at least provide descriptive identification of the non-text
            content.
         </p>
         
      </dd>
      
      <dt>Sensory</dt>
      
      <dd>
         
         <p>If non-text content is primarily intended to create a <a href="https://www.w3.org/TR/WCAG22/#dfn-specific-sensory-experience" title="a sensory experience that is not purely decorative and does not primarily convey important information or perform a function">specific sensory experience</a>, then text alternatives at least provide descriptive identification of the non-text
            content.
         </p>
         
      </dd>
      
      <dt><a href="https://www.w3.org/TR/WCAG22/#dfn-captcha" title="initialism for &quot;Completely Automated Public Turing test to tell Computers and Humans Apart&quot;">CAPTCHA</a></dt>
      
      <dd>
         
         <p>If the purpose of non-text content is to confirm that content is being accessed by
            a person rather than a computer, then text alternatives that identify and describe
            the purpose of the non-text content are provided, and alternative forms of CAPTCHA
            using output modes for different types of sensory perception are provided to accommodate
            different disabilities.
         </p>
         
      </dd>
      
      <dt>Decoration, Formatting, Invisible</dt>
      
      <dd>
         
         <p>If non-text content is <a href="https://www.w3.org/TR/WCAG22/#dfn-pure-decoration" title="serving only an aesthetic purpose, providing no information, and having no functionality">pure decoration</a>, is used only for visual formatting, or is not presented to users, then it is implemented
            in a way that it can be ignored by <a href="https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies" title="hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents">assistive technology</a>.
         </p>
         
      </dd>
      
   </dl>

content: <p>For <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-audio-only" title="a time-based presentation that contains only audio (no video and no interaction)">audio-only</a> and prerecorded <a href="https://www.w3.org/TR/WCAG22/#dfn-video-only" title="a time-based presentation that contains only video (no audio and no interaction)">video-only</a> media, the following are true, except when the audio or video is a <a href="https://www.w3.org/TR/WCAG22/#dfn-media-alternative-for-text" title="media that presents no more information than is already presented in text (directly or via text alternatives)">media alternative for text</a> and is clearly labeled as such:
   </p>
   
   <dl>
      
      <dt>Prerecorded Audio-only</dt>
      
      <dd>
         
         <p>An <a href="https://www.w3.org/TR/WCAG22/#dfn-alternative-for-time-based-media" title="document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction">alternative for time-based media</a> is provided that presents equivalent information for prerecorded audio-only content.
         </p>
         
      </dd>
      
      <dt>Prerecorded Video-only</dt>
      
      <dd>
         
         <p>Either an alternative for time-based media or an audio track is provided that presents
            equivalent information for prerecorded video-only content.
         </p>
         
      </dd>
      
   </dl>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-captions" title="synchronized visual and/or text alternative for both speech and non-speech audio information needed to understand the media content">Captions</a> are provided for all <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-audio" title="the technology of sound reproduction">audio</a> content in <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a>, except when the media is a <a href="https://www.w3.org/TR/WCAG22/#dfn-media-alternative-for-text" title="media that presents no more information than is already presented in text (directly or via text alternatives)">media alternative for text</a> and is clearly labeled as such.
   </p>

content: <p>An <a href="https://www.w3.org/TR/WCAG22/#dfn-alternative-for-time-based-media" title="document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction">alternative for time-based media</a> or <a href="https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions" title="narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone">audio description</a> of the <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-video" title="the technology of moving or sequenced pictures or images">video</a> content is provided for <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a>, except when the media is a <a href="https://www.w3.org/TR/WCAG22/#dfn-media-alternative-for-text" title="media that presents no more information than is already presented in text (directly or via text alternatives)">media alternative for text</a> and is clearly labeled as such.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-captions" title="synchronized visual and/or text alternative for both speech and non-speech audio information needed to understand the media content">Captions</a> are provided for all <a href="https://www.w3.org/TR/WCAG22/#dfn-live" title="information captured from a real-world event and transmitted to the receiver with no more than a broadcast delay">live</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-audio" title="the technology of sound reproduction">audio</a> content in <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a>.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions" title="narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone">Audio description</a> is provided for all <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-video" title="the technology of moving or sequenced pictures or images">video</a> content in <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a>.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-sign-language-interpretation" title="translation of one language, generally a spoken language, into a sign language">Sign language interpretation</a> is provided for all <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-audio" title="the technology of sound reproduction">audio</a> content in <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a>.
   </p>

content: <p>Where pauses in foreground audio are insufficient to allow <a href="https://www.w3.org/TR/WCAG22/#dfn-audio-descriptions" title="narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone">audio descriptions</a> to convey the sense of the video, <a href="https://www.w3.org/TR/WCAG22/#dfn-extended-audio-description" title="audio description that is added to an audiovisual presentation by pausing the video so that there is time to add additional description">extended audio description</a> is provided for all <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-video" title="the technology of moving or sequenced pictures or images">video</a> content in <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a>.
   </p>

content: <p>An <a href="https://www.w3.org/TR/WCAG22/#dfn-alternative-for-time-based-media" title="document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction">alternative for time-based media</a> is provided for all <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a> and for all prerecorded <a href="https://www.w3.org/TR/WCAG22/#dfn-video-only" title="a time-based presentation that contains only video (no audio and no interaction)">video-only</a> media.
   </p>

content: <p>An <a href="https://www.w3.org/TR/WCAG22/#dfn-alternative-for-time-based-media" title="document including correctly sequenced text descriptions of time-based visual and auditory information and providing a means for achieving the outcomes of any time-based interaction">alternative for time-based media</a> that presents equivalent information for <a href="https://www.w3.org/TR/WCAG22/#dfn-live" title="information captured from a real-world event and transmitted to the receiver with no more than a broadcast delay">live</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-audio-only" title="a time-based presentation that contains only audio (no video and no interaction)">audio-only</a> content is provided.
   </p>

content: <p>Create content that can be presented in different ways (for example simpler layout) without losing information or structure.</p>

content: <p>Information, <a href="https://www.w3.org/TR/WCAG22/#dfn-structure" title="The way the parts of a web page are organized in relation to each other; and The way a collection of web pages is organized">structure</a>, and <a href="https://www.w3.org/TR/WCAG22/#dfn-relationships" title="meaningful associations between distinct pieces of content">relationships</a> conveyed through <a href="https://www.w3.org/TR/WCAG22/#dfn-presentation" title="rendering of the content in a form to be perceived by users">presentation</a> can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a> or are available in text.
   </p>

content: <p>When the sequence in which content is presented affects its meaning, a <a href="https://www.w3.org/TR/WCAG22/#dfn-correct-reading-sequence" title="any sequence where words and paragraphs are presented in an order that does not change the meaning of the content">correct reading sequence</a> can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a>.
   </p>

content: <p>Instructions provided for understanding and operating content do not rely solely on
      sensory characteristics of components such as shape, color, size, visual location, orientation,
      or sound.
   </p>
  
  <div class="note" role="note" id="issue-container-generatedID"><div role="heading" class="note-title marker" id="h-note" aria-level="5"><span>Note</span></div><p class="">For requirements related to color, refer to <a href="https://www.w3.org/TR/WCAG22/#distinguishable">Guideline 1.4</a>.</p></div>

content: <p>Content does not restrict its view and operation to a single display orientation, such as portrait or landscape, unless a specific display orientation is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a>.</p>
   				
   <div class="note" role="note" id="issue-container-generatedID-0"><div role="heading" class="note-title marker" id="h-note-0" aria-level="5"><span>Note</span></div><p class="">Examples where a particular display orientation may be essential are a bank check, a piano application, slides for a projector or television, or virtual reality content where content is not necessarily restricted to landscape or portrait display orientation.</p></div>

content: <p>The purpose of each input field collecting information about the user can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a> when:</p>
  
  <ul>
    <li>The input field serves a purpose identified in the <a href="https://www.w3.org/TR/WCAG22/#input-purposes">Input Purposes for user interface components section</a>; and</li>
    <li>The content is implemented using technologies with support for identifying the expected meaning for form input data.</li>
  </ul>

content: <p>In content implemented using markup languages, the purpose of <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface components</a>, icons, and <a href="https://www.w3.org/TR/WCAG22/#dfn-regions" title="perceivable, programmatically determined section of content">regions</a> can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a>.</p>

content: <p>Make it easier for users to see and hear content including separating foreground from background.</p>

content: <p>Color is not used as the only visual means of conveying information, indicating an
      action, prompting a response, or distinguishing a visual element.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-1"><div role="heading" class="note-title marker" id="h-note-1" aria-level="5"><span>Note</span></div><p class="">This success criterion addresses color perception specifically. Other forms of perception are covered in <a href="https://www.w3.org/TR/WCAG22/#adaptable">Guideline 1.3</a> including programmatic access to color and other visual presentation coding.</p></div>

content: <p>If any audio on a web page plays automatically for more than 3 seconds, either a <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to <a href="https://www.w3.org/TR/WCAG22/#dfn-pause" title="stopped by user request and not resumed until requested by user">pause</a> or stop the audio, or a mechanism is available to control audio
      volume independently from the overall system volume level.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-2"><div role="heading" class="note-title marker" id="h-note-2" aria-level="5"><span>Note</span></div><p class="">Since any content that does not meet this success criterion can interfere with a user's
      ability to use the whole page, all content on the web page (whether or not it is used
      to meet other success criteria) must meet this success criterion. See <a href="https://www.w3.org/TR/WCAG22/#cc5">Conformance Requirement 5: Non-Interference</a>.
   </p></div>

content: <p>The visual presentation of <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a> and <a href="https://www.w3.org/TR/WCAG22/#dfn-images-of-text" title="text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect">images of text</a> has a <a href="https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio" title="(L1 + 0.05) / (L2 + 0.05), where">contrast ratio</a> of at least 4.5:1, except for the following:
   </p>
   
   <dl>
      
      <dt>Large Text</dt>
      
      <dd>
         
         <p><a href="https://www.w3.org/TR/WCAG22/#dfn-large-scale" title="with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts">Large-scale</a> text and images of large-scale text have a contrast ratio of at least 3:1;
         </p>
         
      </dd>
      
      <dt>Incidental</dt>
      
      <dd>
         
         <p>Text or images of text that are part of an inactive <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface component</a>, that are <a href="https://www.w3.org/TR/WCAG22/#dfn-pure-decoration" title="serving only an aesthetic purpose, providing no information, and having no functionality">pure decoration</a>, that are not visible to anyone, or that are part of a picture that contains significant
            other visual content, have no contrast requirement.
         </p>
         
      </dd>
      
      <dt>Logotypes</dt>
      
      <dd>
         
         <p>Text that is part of a logo or brand name has no contrast requirement.</p>
         
      </dd>
      
   </dl>

content: <p>Except for <a href="https://www.w3.org/TR/WCAG22/#dfn-captions" title="synchronized visual and/or text alternative for both speech and non-speech audio information needed to understand the media content">captions</a> and <a href="https://www.w3.org/TR/WCAG22/#dfn-images-of-text" title="text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect">images of text</a>, <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a> can be resized without <a href="https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies" title="hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents">assistive technology</a> up to 200 percent without loss of content or functionality.
   </p>

content: <p>If the technologies being used can achieve the visual presentation, <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a> is used to convey information rather than <a href="https://www.w3.org/TR/WCAG22/#dfn-images-of-text" title="text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect">images of text</a> except for the following:
   </p>
   
   <dl>
      
      <dt>Customizable</dt>
      
      <dd>
         
         <p>The image of text can be <a href="https://www.w3.org/TR/WCAG22/#dfn-visually-customized" title="the font, size, color, and background can be set">visually customized</a> to the user's requirements;
         </p>
         
      </dd>
      
      <dt>Essential</dt>
      
      <dd>
         
         <p>A particular presentation of text is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> to the information being conveyed.
         </p>
         
      </dd>
      
   </dl>
   
   <div class="note" role="note" id="issue-container-generatedID-3"><div role="heading" class="note-title marker" id="h-note-3" aria-level="5"><span>Note</span></div><p class="">Logotypes (text that is part of a logo or brand name) are considered essential.</p></div>

content: <p>The visual presentation of <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a> and <a href="https://www.w3.org/TR/WCAG22/#dfn-images-of-text" title="text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect">images of text</a> has a <a href="https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio" title="(L1 + 0.05) / (L2 + 0.05), where">contrast ratio</a> of at least 7:1, except for the following:
   </p>
   
   <dl>
      
      <dt>Large Text</dt>
      
      <dd>
         
         <p><a href="https://www.w3.org/TR/WCAG22/#dfn-large-scale" title="with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts">Large-scale</a> text and images of large-scale text have a contrast ratio of at least 4.5:1;
         </p>
         
      </dd>
      
      <dt>Incidental</dt>
      
      <dd>
         
         <p>Text or images of text that are part of an inactive <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface component</a>, that are <a href="https://www.w3.org/TR/WCAG22/#dfn-pure-decoration" title="serving only an aesthetic purpose, providing no information, and having no functionality">pure decoration</a>, that are not visible to anyone, or that are part of a picture that contains significant
            other visual content, have no contrast requirement.
         </p>
         
      </dd>
      
      <dt>Logotypes</dt>
      
      <dd>
         
         <p>Text that is part of a logo or brand name has no contrast requirement.</p>
         
      </dd>
      
   </dl>

content: <p>For <a href="https://www.w3.org/TR/WCAG22/#dfn-prerecorded" title="information that is not live">prerecorded</a>
      <a href="https://www.w3.org/TR/WCAG22/#dfn-audio-only" title="a time-based presentation that contains only audio (no video and no interaction)">audio-only</a> content that (1) contains primarily speech in the foreground, (2) is not an audio
      <a href="https://www.w3.org/TR/WCAG22/#dfn-captcha" title="initialism for &quot;Completely Automated Public Turing test to tell Computers and Humans Apart&quot;">CAPTCHA</a> or audio logo, and (3) is not vocalization intended to be primarily musical expression
      such as singing or rapping, at least one of the following is true:
   </p>
   
   <dl>
      
      <dt>No Background</dt>
      
      <dd>
         
         <p>The audio does not contain background sounds.</p>
         
      </dd>
      
      <dt>Turn Off</dt>
      
      <dd>
         
         <p>The background sounds can be turned off.</p>
         
      </dd>
      
      <dt>20 dB</dt>
      
      <dd>
         
         <p>The background sounds are at least 20 decibels lower than the foreground speech content,
            with the exception of occasional sounds that last for only one or two seconds.
         </p>
         
         <div class="note" role="note" id="issue-container-generatedID-4"><div role="heading" class="note-title marker" id="h-note-4" aria-level="5"><span>Note</span></div><p class="">Per the definition of "decibel," background sound that meets this requirement will
            be approximately four times quieter than the foreground speech content.
         </p></div>
         
      </dd>
      
   </dl>

content: <p>For the visual presentation of <a href="https://www.w3.org/TR/WCAG22/#dfn-blocks-of-text" title="more than one sentence of text">blocks of text</a>, a <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to achieve the following:
   </p>
   <ul>
     <li>Foreground and background colors can be selected by the user.</li>   
     <li>Width is no more than 80 characters or glyphs (40 if CJK).</li>   
     <li>Text is not justified (aligned to both the left and the right margins).</li>   
     <li>Line spacing (leading) is at least space-and-a-half within paragraphs, and paragraph spacing is at least 1.5 times larger than the line spacing.</li>   
     <li>Text can be resized without <a href="https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies" title="hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents">assistive technology</a> up to 200 percent in a way that does not require the user to scroll horizontally to read a line of text <a href="https://www.w3.org/TR/WCAG22/#dfn-on-a-full-screen-window" title="on the most common sized desktop/laptop display with the viewport maximized">on a full-screen window</a>.</li>   
  </ul>

<div class="note" role="note" id="issue-container-generatedID-5"><div role="heading" class="note-title marker" id="h-note-5" aria-level="5"><span>Note 1</span></div><p class="">Content is not required to use these values. The requirement is that a mechanism is available for users to change these presentation aspects. The mechanism can be provided by the browser or other user agent. Content is not required to provide the mechanism.</p></div>

<div class="note" role="note" id="issue-container-generatedID-6"><div role="heading" class="note-title marker" id="h-note-6" aria-level="5"><span>Note 2</span></div><p class="">Writing systems for some languages use different presentation aspects to improve readability and legibility. If a presentation aspect in this success criterion is not used in a writing system, content in that writing system does not need to use that presentation setting and can conform without it. Authors are encouraged to follow guidance for improving readability and legibility of text in their writing system.</p></div>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-images-of-text" title="text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect">Images of text</a> are only used for <a href="https://www.w3.org/TR/WCAG22/#dfn-pure-decoration" title="serving only an aesthetic purpose, providing no information, and having no functionality">pure decoration</a> or where a particular presentation of <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a> is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> to the information being conveyed.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-7"><div role="heading" class="note-title marker" id="h-note-7" aria-level="5"><span>Note</span></div><p class="">Logotypes (text that is part of a logo or brand name) are considered essential.</p></div>

content: <p>Content can be presented without loss of information or functionality, and without requiring scrolling in two dimensions for:</p>
   <ul>
       <li>Vertical scrolling content at a width equivalent to 320 <a href="https://www.w3.org/TR/WCAG22/#dfn-css-pixels" title="visual angle of about 0.0213 degrees">CSS pixels</a>;</li>
       <li>Horizontal scrolling content at a height equivalent to 256 <a href="https://www.w3.org/TR/WCAG22/#dfn-css-pixels" title="visual angle of about 0.0213 degrees">CSS pixels</a>.</li>
   </ul>
   <p>Except for parts of the content which require two-dimensional layout for usage or meaning.</p>
  
  <div class="note" role="note" id="issue-container-generatedID-8"><div role="heading" class="note-title marker" id="h-note-8" aria-level="5"><span>Note 1</span></div><p class="">320 CSS pixels is equivalent to a starting <a href="https://www.w3.org/TR/WCAG22/#dfn-viewport" title="object in which the user agent presents content">viewport</a> width of 1280 CSS pixels wide at 400% zoom. For web content which is designed to scroll horizontally (e.g., with vertical text), 256 CSS pixels is equivalent to a starting viewport height of 1024 CSS pixels at 400% zoom.</p></div>
   
   <div class="note" role="note" id="issue-container-generatedID-9"><div role="heading" class="note-title marker" id="h-note-9" aria-level="5"><span>Note 2</span></div><p class="">Examples of content which requires two-dimensional layout are images required for understanding (such as maps and diagrams), video, games, presentations, data tables (not individual cells), and interfaces where it is necessary to keep toolbars in view while manipulating content. It is acceptable to provide two-dimensional scrolling for such parts of the content.</p></div>

content: <p>The visual <a href="https://www.w3.org/TR/WCAG22/#dfn-presentation" title="rendering of the content in a form to be perceived by users">presentation</a> of the following have a <a href="https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio" title="(L1 + 0.05) / (L2 + 0.05), where">contrast ratio</a> of at least 3:1 against adjacent color(s):</p>
   					
   <dl>
      						
      <dt>User Interface Components</dt>
      						
     <dd>Visual information required to identify <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface components</a> and <a href="https://www.w3.org/TR/WCAG22/#dfn-states" title="dynamic property expressing characteristics of a user interface component that may change in response to user action or automated processes">states</a>, except for inactive components or where the appearance of the component is determined by the <a href="https://www.w3.org/TR/WCAG22/#dfn-user-agents" title="any software that retrieves and presents web content for users">user agent</a> and not modified by the author;</dd>
      						
      <dt>Graphical Objects</dt>
      						
      <dd>Parts of graphics required to understand the content, except when a particular presentation of graphics is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> to the information being conveyed.</dd>
      						
   </dl>

content: <p>In content implemented using markup languages that support the following <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a> <a href="https://www.w3.org/TR/WCAG22/#dfn-style-properties" title="property whose value determines the presentation (e.g. font, color, size, location, padding, volume, synthesized speech prosody) of content elements as they are rendered (e.g. onscreen, via loudspeaker, via braille display) by user agents">style properties</a>, no loss of content or functionality occurs by setting all of the following and by changing no other style property:</p>
   
   <ul>
     <li>Line height (line spacing) to at least 1.5 times the font size;</li>
     <li>Spacing following paragraphs to at least 2 times the font size;</li>
     <li>Letter spacing (tracking) to at least 0.12 times the font size;</li>
     <li>Word spacing to at least 0.16 times the font size.</li>
   </ul>
 
 <p>Exception: <a href="https://www.w3.org/TR/WCAG22/#dfn-human-language-s" title="language that is spoken, written or signed (through visual or tactile means) to communicate with humans">Human languages</a> and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script.</p>

 <div class="note" role="note" id="issue-container-generatedID-10"><div role="heading" class="note-title marker" id="h-note-10" aria-level="5"><span>Note 1</span></div><p class="">Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost.</p></div>

 <div class="note" role="note" id="issue-container-generatedID-11"><div role="heading" class="note-title marker" id="h-note-11" aria-level="5"><span>Note 2</span></div><p class="">Writing systems for some languages use different text spacing settings, such as paragraph start indent. Authors are encouraged to follow locally available guidance for improving readability and legibility of text in their writing system.</p></div>

content: <p>Where receiving and then removing pointer hover or keyboard focus triggers additional content to become visible and then hidden, the following are true:</p>

  <dl>

    <dt>Dismissible</dt>
    <dd>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to dismiss the additional content without moving pointer hover or keyboard focus, unless the additional content communicates an <a href="https://www.w3.org/TR/WCAG22/#dfn-input-error" title="information provided by the user that is not accepted">input error</a> or does not obscure or replace other content;</dd>

    <dt>Hoverable</dt>
   <dd>If pointer hover can trigger the additional content, then the pointer can be moved  over the additional content without the additional content disappearing;</dd>

    <dt>Persistent</dt>
    <dd>The additional content remains visible until the hover or focus trigger is removed, the user dismisses it, or its information is no longer valid.</dd>

  </dl>
    	
    	<p>Exception: The visual presentation of the additional content is controlled by the <a href="https://www.w3.org/TR/WCAG22/#dfn-user-agents" title="any software that retrieves and presents web content for users">user agent</a> and is not modified by the author.</p>

    	<div class="note" role="note" id="issue-container-generatedID-12"><div role="heading" class="note-title marker" id="h-note-12" aria-level="5"><span>Note 1</span></div><p class="">Examples of additional content controlled by the user agent include browser tooltips created through use of the <abbr title="HyperText Markup Language">HTML</abbr> <a href="https://html.spec.whatwg.org/multipage/dom.html#the-title-attribute"><code>title</code> attribute</a> [<cite><a href="https://www.w3.org/TR/WCAG22/#bib-html" title="HTML Standard">HTML</a></cite>].</p></div>
     <div class="note" role="note" id="issue-container-generatedID-13"><div role="heading" class="note-title marker" id="h-note-13" aria-level="5"><span>Note 2</span></div><p class="">Custom tooltips, sub-menus, and other nonmodal popups that display on hover and focus are examples of additional content covered by this criterion.</p></div>
     <div class="note" role="note" id="issue-container-generatedID-14"><div role="heading" class="note-title marker" id="h-note-14" aria-level="5"><span>Note 3</span></div><p class="">This criterion applies to content that appears in addition to the triggering component itself. Since hidden components that are made visible on keyboard focus (such as links used to skip to another part of a page) do not present additional content they are not covered by this criterion.</p></div>

content: <p>User interface components and navigation must be operable.</p>

content: <p>Make all functionality available from a keyboard.</p>

content: <p>All <a href="https://www.w3.org/TR/WCAG22/#dfn-functionality" title="processes and outcomes achievable through user action">functionality</a> of the content is operable through a <a href="https://www.w3.org/TR/WCAG22/#dfn-keyboard-interface" title="interface used by software to obtain keystroke input">keyboard interface</a> without requiring specific timings for individual keystrokes, except where the underlying
      function requires input that depends on the path of the user's movement and not just
      the endpoints.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-15"><div role="heading" class="note-title marker" id="h-note-15" aria-level="5"><span>Note 1</span></div><p class="">This exception relates to the underlying function, not the input technique. For example,
      if using handwriting to enter text, the input technique (handwriting) requires path-dependent
      input but the underlying function (text input) does not.
   </p></div>
   
   <div class="note" role="note" id="issue-container-generatedID-16"><div role="heading" class="note-title marker" id="h-note-16" aria-level="5"><span>Note 2</span></div><p class="">This does not forbid and should not discourage providing mouse input or other input
      methods in addition to keyboard operation.
   </p></div>

content: <p>If keyboard focus can be moved to a component of the page using a <a href="https://www.w3.org/TR/WCAG22/#dfn-keyboard-interface" title="interface used by software to obtain keystroke input">keyboard interface</a>, then focus can be moved away from that component using only a keyboard interface,
      and, if it requires more than unmodified arrow or tab keys or other standard exit
      methods, the user is advised of the method for moving focus away.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-17"><div role="heading" class="note-title marker" id="h-note-17" aria-level="5"><span>Note</span></div><p class="">Since any content that does not meet this success criterion can interfere with a user's
      ability to use the whole page, all content on the web page (whether it is used to
      meet other success criteria or not) must meet this success criterion. See <a href="https://www.w3.org/TR/WCAG22/#cc5">Conformance Requirement 5: Non-Interference</a>.
   </p></div>

content: <p>All <a href="https://www.w3.org/TR/WCAG22/#dfn-functionality" title="processes and outcomes achievable through user action">functionality</a> of the content is operable through a <a href="https://www.w3.org/TR/WCAG22/#dfn-keyboard-interface" title="interface used by software to obtain keystroke input">keyboard interface</a> without requiring specific timings for individual keystrokes.
   </p>

content: <p>If a <a href="https://www.w3.org/TR/WCAG22/#dfn-keyboard-shortcuts" title="alternative means of triggering an action by the pressing of one or more keys">keyboard shortcut</a> is implemented in content using only letter (including upper- and lower-case letters), punctuation, number, or symbol characters, then at least one of the following is true:</p>

  <dl>
   
   <dt>Turn off</dt>
    <dd>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to turn the shortcut off;</dd>
      						
   <dt>Remap</dt>
     <dd>A mechanism is available to remap the shortcut to include one or more non-printable keyboard keys (e.g., Ctrl, Alt);</dd>

    <dt>Active only on focus</dt>
    <dd>The keyboard shortcut for a <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface component</a> is only active when that component has focus.</dd>
    
  </dl>

content: <p>Provide users enough time to read and use content.</p>

content: <p>For each time limit that is set by the content, at least one of the following is true:</p>
   
   <dl>
      
      <dt>Turn off</dt>
      
      <dd>
         
         <p>The user is allowed to turn off the time limit before encountering it; or</p>
         
      </dd>
      
      <dt>Adjust</dt>
      
      <dd>
         
         <p>The user is allowed to adjust the time limit before encountering it over a wide range
            that is at least ten times the length of the default setting; or
         </p>
         
      </dd>
      
      <dt>Extend</dt>
      
      <dd>
         
         <p>The user is warned before time expires and given at least 20 seconds to extend the
            time limit with a simple action (for example, "press the space bar"), and the user
            is allowed to extend the time limit at least ten times; or
         </p>
         
      </dd>
      
      <dt>Real-time Exception</dt>
      
      <dd>
         
        <p>The time limit is a required part of a <a href="https://www.w3.org/TR/WCAG22/#dfn-real-time-events" title="event that a) occurs at the same time as the viewing and b) is not completely generated by the content">real-time event</a> (for example, an auction),
            and no alternative to the time limit is possible; or
         </p>
         
      </dd>
      
      <dt>Essential Exception</dt>
      
      <dd>
         
         <p>The time limit is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> and extending it would invalidate the activity; or
         </p>
         
      </dd>
      
      <dt>20 Hour Exception</dt>
      
      <dd>
         
         <p>The time limit is longer than 20 hours.</p>
         
      </dd>
      
   </dl>
   
   <div class="note" role="note" id="issue-container-generatedID-18"><div role="heading" class="note-title marker" id="h-note-18" aria-level="5"><span>Note</span></div><p class="">This success criterion helps ensure that users can complete tasks without unexpected
      changes in content or context that are a result of a time limit. This success criterion
      should be considered in conjunction with <a href="https://www.w3.org/TR/WCAG22/#on-focus">Success Criterion 3.2.1</a>, which puts limits on changes of content or context as a result of user action.
   </p></div>

content: <p>For moving, <a href="https://www.w3.org/TR/WCAG22/#dfn-blinking" title="switch back and forth between two visual states in a way that is meant to draw attention">blinking</a>, scrolling, or auto-updating information, all of the following are true:
   </p>
   
   <dl>
      
      <dt>Moving, blinking, scrolling</dt>
      
      <dd>
         
         <p>For any moving, blinking or scrolling information that (1) starts automatically, (2)
            lasts more than five seconds, and (3) is presented in parallel with other content,
           there is a <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> for the user to <a href="https://www.w3.org/TR/WCAG22/#dfn-pause" title="stopped by user request and not resumed until requested by user">pause</a>, stop, or hide it unless the movement, blinking, or scrolling is part of an activity
            where it is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a>; and
         </p>
         
      </dd>
      
      <dt>Auto-updating</dt>
      
      <dd>
         
         <p>For any auto-updating information that (1) starts automatically and (2) is presented
            in parallel with other content, there is a mechanism for the user to pause, stop,
            or hide it or to control the frequency of the update unless the auto-updating is part
            of an activity where it is essential.
         </p>
         
      </dd>
      
   </dl>
   
   <div class="note" role="note" id="issue-container-generatedID-19"><div role="heading" class="note-title marker" id="h-note-19" aria-level="5"><span>Note 1</span></div><p class="">For requirements related to flickering or flashing content, refer to <a href="https://www.w3.org/TR/WCAG22/#seizures-and-physical-reactions">Guideline 2.3</a>.
   </p></div>
   
   <div class="note" role="note" id="issue-container-generatedID-20"><div role="heading" class="note-title marker" id="h-note-20" aria-level="5"><span>Note 2</span></div><p class="">Since any content that does not meet this success criterion can interfere with a user's
      ability to use the whole page, all content on the web page (whether it is used to
      meet other success criteria or not) must meet this success criterion. See <a href="https://www.w3.org/TR/WCAG22/#cc5">Conformance Requirement 5: Non-Interference</a>.
   </p></div>
   
   <div class="note" role="note" id="issue-container-generatedID-21"><div role="heading" class="note-title marker" id="h-note-21" aria-level="5"><span>Note 3</span></div><p class="">Content that is updated periodically by software or that is streamed to the user agent
      is not required to preserve or present information that is generated or received between
      the initiation of the pause and resuming presentation, as this may not be technically
      possible, and in many situations could be misleading to do so.
   </p></div>
   
   <div class="note" role="note" id="issue-container-generatedID-22"><div role="heading" class="note-title marker" id="h-note-22" aria-level="5"><span>Note 4</span></div><p class="">An animation that occurs as part of a preload phase or similar situation can be considered
      essential if interaction cannot occur during that phase for all users and if not indicating
      progress could confuse users or cause them to think that content was frozen or broken.
   </p></div>

content: <p>Timing is not an <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> part of the event or activity presented by the content, except for non-interactive
      <a href="https://www.w3.org/TR/WCAG22/#dfn-synchronized-media" title="audio or video synchronized with another format for presenting information and/or with time-based interactive components, unless the media is a media alternative for text that is clearly labeled as such">synchronized media</a> and <a href="https://www.w3.org/TR/WCAG22/#dfn-real-time-events" title="event that a) occurs at the same time as the viewing and b) is not completely generated by the content">real-time events</a>.
   </p>

content: <p>Interruptions can be postponed or suppressed by the user, except interruptions involving
      an <a href="https://www.w3.org/TR/WCAG22/#dfn-emergency" title="a sudden, unexpected situation or occurrence that requires immediate action to preserve health, safety, or property">emergency</a>.
   </p>

content: <p>When an authenticated session expires, the user can continue the activity without
      loss of data after re-authenticating.
   </p>

content: <p>Users are warned of the duration of any <a href="https://www.w3.org/TR/WCAG22/#dfn-user-inactivity" title="any continuous period of time where no user actions occur">user inactivity</a> that could cause data loss, unless the data is preserved for more than 20 hours when the user does not take any actions.</p>
  
<div class="note" role="note" id="issue-container-generatedID-23"><div role="heading" class="note-title marker" id="h-note-23" aria-level="5"><span>Note</span></div><p class="">Privacy regulations may require explicit user consent before user identification has been authenticated and before user data is preserved. In cases where the user is a minor, explicit consent may not be solicited in most jurisdictions, countries or regions. Consultation with privacy professionals and legal counsel is advised when considering data preservation as an approach to satisfy this success criterion.</p></div>

content: <p>Do not design content in a way that is known to cause seizures or physical reactions.</p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">Web pages</a> do not contain anything that flashes more than three times in any one second period,
      or the <a href="https://www.w3.org/TR/WCAG22/#dfn-flashes" title="a pair of opposing changes in relative luminance that can cause seizures in some people if it is large enough and in the right frequency range">flash</a> is below the <a href="https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds" title="a flash or rapidly changing image sequence is below the threshold (i.e., content passes) if any of the following are true:">general flash and red flash thresholds</a>.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-24"><div role="heading" class="note-title marker" id="h-note-24" aria-level="5"><span>Note</span></div><p class="">Since any content that does not meet this success criterion can interfere with a user's
      ability to use the whole page, all content on the web page (whether it is used to
      meet other success criteria or not) must meet this success criterion. See <a href="https://www.w3.org/TR/WCAG22/#cc5">Conformance Requirement 5: Non-Interference</a>.
   </p></div>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">Web pages</a> do not contain anything that <a href="https://www.w3.org/TR/WCAG22/#dfn-flashes" title="a pair of opposing changes in relative luminance that can cause seizures in some people if it is large enough and in the right frequency range">flashes</a> more than three times in any one second period.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-motion-animation" title="addition of steps between conditions to create the illusion of movement or to give a sense of a smooth transition">Motion animation</a> triggered by interaction can be disabled, unless the animation is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> to the functionality or the information being conveyed.</p>

content: <p>Provide ways to help users navigate, find content, and determine where they are.</p>

content: <p>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to bypass blocks of content that are repeated on multiple <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web pages</a>.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">Web pages</a> have titles that describe topic or purpose.
   </p>

content: <p>If a <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web page</a> can be <a href="https://www.w3.org/TR/WCAG22/#dfn-navigated-sequentially" title="navigated in the order defined for advancing focus (from one element to the next) using a keyboard interface">navigated sequentially</a> and the navigation sequences affect meaning or operation, focusable components receive
      focus in an order that preserves meaning and operability.
   </p>

content: <p>The <a href="https://www.w3.org/TR/WCAG22/#dfn-purpose-of-each-link" title="nature of the result obtained by activating a hyperlink">purpose of each link</a> can be determined from the link text alone or from the link text together with its
      <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determined-link-context" title="additional information that can be programmatically determined from relationships with a link, combined with the link text, and presented to users in different modalities">programmatically determined link context</a>, except where the purpose of the link would be <a href="https://www.w3.org/TR/WCAG22/#dfn-ambiguous-to-users-in-general" title="the purpose cannot be determined from the link and all information of the web page presented to the user simultaneously with the link (i.e., readers without disabilities would not know what a link would do until they activated it)">ambiguous to users in general</a>.
   </p>

content: <p>More than one way is available to locate a <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web page</a> within a <a href="https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages" title="collection of web pages that share a common purpose and that are created by the same author, group or organization">set of web pages</a> except where the web page is the result of, or a step in, a <a href="https://www.w3.org/TR/WCAG22/#dfn-processes" title="series of user actions where each action is required in order to complete an activity">process</a>.
   </p>

content: <p>Headings and <a href="https://www.w3.org/TR/WCAG22/#dfn-labels" title="text or other component with a text alternative that is presented to a user to identify a component within web content">labels</a> describe topic or purpose.
   </p>

content: <p>Any keyboard operable user interface has a mode of operation where the keyboard <a href="https://www.w3.org/TR/WCAG22/#dfn-focus-indicator" title="New">focus indicator</a> is visible.
   </p>

content: <p>Information about the user's location within a <a href="https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages" title="collection of web pages that share a common purpose and that are created by the same author, group or organization">set of web pages</a> is available.
   </p>

content: <p>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to allow the <a href="https://www.w3.org/TR/WCAG22/#dfn-purpose-of-each-link" title="nature of the result obtained by activating a hyperlink">purpose of each link</a> to be identified from link text alone,
      except where the purpose of the link would be <a href="https://www.w3.org/TR/WCAG22/#dfn-ambiguous-to-users-in-general" title="the purpose cannot be determined from the link and all information of the web page presented to the user simultaneously with the link (i.e., readers without disabilities would not know what a link would do until they activated it)">ambiguous to users in general</a>.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-section" title="a self-contained portion of written content that deals with one or more related topics or thoughts">Section</a> headings are used to organize the content.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-25"><div role="heading" class="note-title marker" id="h-note-25" aria-level="5"><span>Note 1</span></div><p class="">"Heading" is used in its general sense and includes titles and other ways to add a
      heading to different types of content.
   </p></div>
   
   <div class="note" role="note" id="issue-container-generatedID-26"><div role="heading" class="note-title marker" id="h-note-26" aria-level="5"><span>Note 2</span></div><p class="">This success criterion covers sections within writing, not <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface components</a>. User interface components are covered under <a href="https://www.w3.org/TR/WCAG22/#name-role-value">Success Criterion 4.1.2</a>.
   </p></div>

content: <p>When a <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface component</a> receives keyboard focus, the component is not entirely hidden due to author-created content.</p>

    <div class="note" role="note" id="issue-container-generatedID-27"><div role="heading" class="note-title marker" id="h-note-27" aria-level="5"><span>Note 1</span></div><p class="">Where content in a configurable interface can be repositioned by the user, then only the initial positions of user-movable content are considered for testing and conformance of this success criterion.</p></div>

    <div class="note" role="note" id="issue-container-generatedID-28"><div role="heading" class="note-title marker" id="h-note-28" aria-level="5"><span>Note 2</span></div><p class="">Content opened by the <em>user</em> may obscure the component receiving focus. If the user can reveal the focused component without advancing the keyboard focus, the component with focus is not considered visually hidden due to author-created content.</p></div>

content: <p>When a <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface component</a> receives keyboard focus, no part of the component is hidden by author-created content.</p>

content: <p>When the keyboard <a href="https://www.w3.org/TR/WCAG22/#dfn-focus-indicator" title="New">focus indicator</a> is visible, an area of the focus indicator meets all the following:</p>
    <ul>
        <li>is at least as large as the area of a 2 <a href="https://www.w3.org/TR/WCAG22/#dfn-css-pixels" title="visual angle of about 0.0213 degrees">CSS pixel</a> thick <a href="https://www.w3.org/TR/WCAG22/#dfn-perimeter" title="New">perimeter</a> of the unfocused component or sub-component, and</li>
        <li>has a contrast ratio of at least 3:1 between the same pixels in the focused and unfocused states.</li>
    </ul>

    <p>Exceptions:</p>
    <ul>
        <li>The focus indicator is determined by the <a href="https://www.w3.org/TR/WCAG22/#dfn-user-agents" title="any software that retrieves and presents web content for users">user agent</a> and cannot be adjusted by the author, or</li>
        <li>The focus indicator and the indicator's background color are not modified by the author.</li>
    </ul>

    <div class="note" role="note" id="issue-container-generatedID-29"><div role="heading" class="note-title marker" id="h-note-29" aria-level="5"><span>Note 1</span></div><p class="">What is perceived as the user interface component or sub-component (to determine the perimeter) depends on its visual <a href="https://www.w3.org/TR/WCAG22/#dfn-presentation" title="rendering of the content in a form to be perceived by users">presentation</a>. The visual presentation includes the component's visible <a href="https://www.w3.org/TR/WCAG22/#dfn-content" title="information and sensory experience to be communicated to the user by means of a user agent, including code or markup that defines the content's structure, presentation, and interactions">content</a>, border, and component-specific background. It does not include shadow and glow effects outside the component's content, background, or border.</p></div>

    <div class="note" role="note" id="issue-container-generatedID-30"><div role="heading" class="note-title marker" id="h-note-30" aria-level="5"><span>Note 2</span></div><p class="">Examples of sub-components that may receive a focus indicator are menu items in an opened drop-down menu, or focusable cells in a grid.</p></div>

    <div class="note" role="note" id="issue-container-generatedID-31"><div role="heading" class="note-title marker" id="h-note-31" aria-level="5"><span>Note 3</span></div><p class="">Contrast calculations can be based on colors defined within the <a href="https://www.w3.org/TR/WCAG22/#dfn-technologies" title="mechanism for encoding instructions to be rendered, played or executed by user agents">technology</a> (such as <abbr title="HyperText Markup Language">HTML</abbr>, CSS, and SVG). Pixels modified by user agent resolution enhancements and anti-aliasing can be ignored.</p></div>

content: <p>Make it easier for users to operate functionality through various inputs beyond keyboard.</p>

content: <p>All <a href="https://www.w3.org/TR/WCAG22/#dfn-functionality" title="processes and outcomes achievable through user action">functionality</a> that uses multipoint or path-based gestures for operation can be operated with a <a href="https://www.w3.org/TR/WCAG22/#dfn-single-pointer" title="an input modality that only targets a single point on the page/screen at a time – such as a mouse, single finger on a touch screen, or stylus.">single pointer</a> without a path-based gesture, unless a multipoint or path-based gesture is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a>.</p>
   					
   <div class="note" role="note" id="issue-container-generatedID-32"><div role="heading" class="note-title marker" id="h-note-32" aria-level="5"><span>Note</span></div><p class="">This requirement applies to web content that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).</p></div>

content: <p>For <a href="https://www.w3.org/TR/WCAG22/#dfn-functionality" title="processes and outcomes achievable through user action">functionality</a> that can be operated using a <a href="https://www.w3.org/TR/WCAG22/#dfn-single-pointer" title="an input modality that only targets a single point on the page/screen at a time – such as a mouse, single finger on a touch screen, or stylus.">single pointer</a>, at least one of the following is true:</p>
   					
   <dl>
   
   <dt>No Down-Event</dt>
     <dd>The <a href="https://www.w3.org/TR/WCAG22/#dfn-down-event" title="platform event that occurs when the trigger stimulus of a pointer is depressed">down-event</a> of the pointer is not used to execute any part of the function;</dd>
      						
   <dt>Abort or Undo</dt>
     <dd>Completion of the function is on the <a href="https://www.w3.org/TR/WCAG22/#dfn-up-event" title="platform event that occurs when the trigger stimulus of a pointer is released">up-event</a>, and a <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to abort the function before completion or to undo the function after completion;</dd>
      						
   <dt>Up Reversal</dt>
     <dd>The up-event reverses any outcome of the preceding down-event;</dd>
      						
   <dt>Essential</dt>
     <dd>Completing the function on the down-event is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a>.</dd>
      						
   </dl>
   <div class="note" role="note" id="issue-container-generatedID-33"><div role="heading" class="note-title marker" id="h-note-33" aria-level="5"><span>Note 1</span></div><p class="">Functions that emulate a keyboard or numeric keypad key press are considered essential.</p></div>
   					
  <div class="note" role="note" id="issue-container-generatedID-34"><div role="heading" class="note-title marker" id="h-note-34" aria-level="5"><span>Note 2</span></div><p class="">This requirement applies to web content that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).</p></div>

content: <p>For <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface components</a> with <a href="https://www.w3.org/TR/WCAG22/#dfn-labels" title="text or other component with a text alternative that is presented to a user to identify a component within web content">labels</a> that include <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a> or <a href="https://www.w3.org/TR/WCAG22/#dfn-images-of-text" title="text that has been rendered in a non-text form (e.g., an image) in order to achieve a particular visual effect">images of text</a>, the <a href="https://www.w3.org/TR/WCAG22/#dfn-name" title="text by which software can identify a component within web content to the user">name</a> contains the text that is presented visually.</p>

  <div class="note" role="note" id="issue-container-generatedID-35"><div role="heading" class="note-title marker" id="h-note-35" aria-level="5"><span>Note</span></div><p class="">A best practice is to have  the text of the label at the start of the name.</p></div>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-functionality" title="processes and outcomes achievable through user action">Functionality</a> that can be operated by device motion or user motion can also be operated by <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface components</a> and responding to the motion can be disabled to prevent accidental actuation, except when:</p>
   
   <dl>
   
   <dt>Supported Interface</dt>
     <dd>The motion is used to operate functionality through an <a href="https://www.w3.org/TR/WCAG22/#dfn-accessibility-supported" title="supported by users' assistive technologies as well as the accessibility features in browsers and other user agents">accessibility supported</a> interface;</dd>
   
   <dt>Essential</dt>
   <dd>The motion is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> for the function and doing so would invalidate the activity.</dd>
   
   </dl>

content: <p>The size of the <a href="https://www.w3.org/TR/WCAG22/#dfn-targets" title="region of the display that will accept a pointer action, such as the interactive area of a user interface component">target</a> for <a href="https://www.w3.org/TR/WCAG22/#dfn-pointer-inputs" title="input from a device that can target a specific coordinate (or set of coordinates) on a screen, such as a mouse, pen, or touch contact">pointer inputs</a> is at least 44 by 44 <a href="https://www.w3.org/TR/WCAG22/#dfn-css-pixels" title="visual angle of about 0.0213 degrees">CSS pixels</a> except when:</p>
<dl>
	<dt>Equivalent</dt> 
  <dd>The target is available through an equivalent link or control on the same page that is at least 44 by 44 CSS pixels;</dd>
	<dt>Inline</dt> 
  <dd>The target is in a sentence or <a href="https://www.w3.org/TR/WCAG22/#dfn-blocks-of-text" title="more than one sentence of text">block of text</a>;</dd>
	<dt>User Agent Control</dt> 
  <dd>The size of the target is determined by the <a href="https://www.w3.org/TR/WCAG22/#dfn-user-agents" title="any software that retrieves and presents web content for users">user agent</a> and is not modified by the author;</dd>
	<dt>Essential</dt> 
  <dd>A particular <a href="https://www.w3.org/TR/WCAG22/#dfn-presentation" title="rendering of the content in a form to be perceived by users">presentation</a> of the target is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> to the information being conveyed.</dd>
</dl>

content: <p>Web content does not restrict use of input modalities available on a platform except where the restriction is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a>, required to ensure the security of the content, or required to respect user settings.</p>

content: <p>All <a href="https://www.w3.org/TR/WCAG22/#dfn-functionality" title="processes and outcomes achievable through user action">functionality</a> that uses a <a href="https://www.w3.org/TR/WCAG22/#dfn-dragging-movements" title="New">dragging movement</a> for operation can be achieved by a <a href="https://www.w3.org/TR/WCAG22/#dfn-single-pointer" title="an input modality that only targets a single point on the page/screen at a time – such as a mouse, single finger on a touch screen, or stylus.">single pointer</a> without dragging, unless dragging is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> or the functionality is determined by the <a href="https://www.w3.org/TR/WCAG22/#dfn-user-agents" title="any software that retrieves and presents web content for users">user agent</a> and not modified by the author.</p>
    <div class="note" role="note" id="issue-container-generatedID-36"><div role="heading" class="note-title marker" id="h-note-36" aria-level="5"><span>Note</span></div><p class="">This requirement applies to web content that interprets pointer actions (i.e., this does not apply to actions that are required to operate the user agent or assistive technology).</p></div>

content: <p>The size of the <a href="https://www.w3.org/TR/WCAG22/#dfn-targets" title="region of the display that will accept a pointer action, such as the interactive area of a user interface component">target</a> for <a href="https://www.w3.org/TR/WCAG22/#dfn-pointer-inputs" title="input from a device that can target a specific coordinate (or set of coordinates) on a screen, such as a mouse, pen, or touch contact">pointer inputs</a> is at least 24 by 24 <a href="https://www.w3.org/TR/WCAG22/#dfn-css-pixels" title="visual angle of about 0.0213 degrees">CSS pixels</a>, except when:</p>
    <dl>
        <dt>Spacing</dt>
        <dd>Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the <a href="https://www.w3.org/TR/WCAG22/#dfn-bounding-boxes" title="New">bounding box</a> of each, the circles do not intersect another target or the circle for another undersized target;</dd>
        <dt>Equivalent</dt> 
        <dd>The function can be achieved through a different control on the same page that meets this criterion;</dd>
        <dt>Inline</dt> 
        <dd>The target is in a sentence or its size is otherwise constrained by the line-height of non-target text;</dd>
        <dt>User Agent Control</dt> 
        <dd>The size of the target is determined by the <a href="https://www.w3.org/TR/WCAG22/#dfn-user-agents" title="any software that retrieves and presents web content for users">user agent</a> and is not modified by the author;</dd>
        <dt>Essential</dt> 
        <dd>A particular <a href="https://www.w3.org/TR/WCAG22/#dfn-presentation" title="rendering of the content in a form to be perceived by users">presentation</a> of the target is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a> or is legally required for the information being conveyed.</dd>
    </dl>
    <div class="note" role="note" id="issue-container-generatedID-37"><div role="heading" class="note-title marker" id="h-note-37" aria-level="5"><span>Note 1</span></div><p class="">Targets that allow for values to be selected spatially based on position within the target are considered one target for the purpose of the success criterion. Examples include sliders, color pickers displaying a gradient of colors, or editable areas where you position the cursor.</p></div>
    <div class="note" role="note" id="issue-container-generatedID-38"><div role="heading" class="note-title marker" id="h-note-38" aria-level="5"><span>Note 2</span></div><p class="">For inline targets the line-height should be interpreted as perpendicular to the flow of text. For example, in a language displayed vertically, the line-height would be horizontal.</p></div>

content: <p>Information and the operation of the user interface must be understandable.</p>

content: <p>Make text content readable and understandable.</p>

content: <p>The default <a href="https://www.w3.org/TR/WCAG22/#dfn-human-language-s" title="language that is spoken, written or signed (through visual or tactile means) to communicate with humans">human language</a> of each <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web page</a> can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a>.
   </p>

content: <p>The <a href="https://www.w3.org/TR/WCAG22/#dfn-human-language-s" title="language that is spoken, written or signed (through visual or tactile means) to communicate with humans">human language</a> of each passage or phrase in the content can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a> except for proper names, technical terms, words of indeterminate language, and words
      or phrases that have become part of the vernacular of the immediately surrounding
     <a href="https://www.w3.org/TR/WCAG22/#dfn-text" title="sequence of characters that can be programmatically determined, where the sequence is expressing something in human language">text</a>.
   </p>

content: <p>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available for identifying specific definitions of words or phrases <a href="https://www.w3.org/TR/WCAG22/#dfn-used-in-an-unusual-or-restricted-way" title="words used in such a way that requires users to know exactly which definition to apply in order to understand the content correctly">used in an unusual or restricted way</a>, including <a href="https://www.w3.org/TR/WCAG22/#dfn-idioms" title="phrase whose meaning cannot be deduced from the meaning of the individual words and the specific words cannot be changed without losing the meaning">idioms</a> and <a href="https://www.w3.org/TR/WCAG22/#dfn-jargon" title="words used in a particular way by people in a particular field">jargon</a>.
   </p>

content: <p>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> for identifying the expanded form or meaning of <a href="https://www.w3.org/TR/WCAG22/#dfn-abbreviations" title="shortened form of a word, phrase, or name where the abbreviation has not become part of the language">abbreviations</a> is available.
   </p>

content: <p>When text requires reading ability more advanced than the <a href="https://www.w3.org/TR/WCAG22/#dfn-lower-secondary-education-level" title="the two or three year period of education that begins after completion of six years of school and ends nine years after the beginning of primary education">lower secondary education level</a> after removal of proper names and titles, <a href="https://www.w3.org/TR/WCAG22/#dfn-supplementary-content" title="additional content that illustrates or clarifies the primary content">supplemental content</a>, or a version that does not require reading ability more advanced than the lower
      secondary education level, is available.
   </p>

content: <p>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available for identifying specific pronunciation of words where meaning of the
      words, in context, is ambiguous without knowing the pronunciation.
   </p>

content: <p>Make web pages appear and operate in predictable ways.</p>

content: <p>When any <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface component</a> receives focus, it does not initiate a <a href="https://www.w3.org/TR/WCAG22/#dfn-change-of-context" title="major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously">change of context</a>.
   </p>

content: <p>Changing the setting of any <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface component</a> does not automatically cause a <a href="https://www.w3.org/TR/WCAG22/#dfn-change-of-context" title="major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously">change of context</a> unless the user has been advised of the behavior before using the component.
   </p>

content: <p>Navigational mechanisms that are repeated on multiple <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web pages</a> within a <a href="https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages" title="collection of web pages that share a common purpose and that are created by the same author, group or organization">set of web pages</a> occur in the <a href="https://www.w3.org/TR/WCAG22/#dfn-same-relative-order" title="same position relative to other items">same relative order</a> each time they are repeated, unless a change is initiated by the user.
   </p>

content: <p>Components that have the <a href="https://www.w3.org/TR/WCAG22/#dfn-same-functionality" title="same result when used">same functionality</a> within a <a href="https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages" title="collection of web pages that share a common purpose and that are created by the same author, group or organization">set of web pages</a> are identified consistently.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-change-of-context" title="major changes that, if made without user awareness, can disorient users who are not able to view the entire page simultaneously">Changes of context</a> are initiated only by user request or a <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to turn off such changes.
   </p>

content: <p>If a <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web page</a> contains any of the following help <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanisms</a>, and those mechanisms are repeated on multiple web pages within a <a href="https://www.w3.org/TR/WCAG22/#dfn-set-of-web-pages" title="collection of web pages that share a common purpose and that are created by the same author, group or organization">set of web pages</a>, they occur in the same order relative to other page content, unless a change is initiated by the user:</p>

    <ul>
        <li>Human contact details;</li>
        <li>Human contact mechanism;</li>
        <li>Self-help option;</li>
        <li>A fully automated contact mechanism.</li>
    </ul>

  <div class="note" role="note" id="issue-container-generatedID-39"><div role="heading" class="note-title marker" id="h-note-39" aria-level="5"><span>Note 1</span></div><p class="">Help mechanisms may be provided directly on the page, or may be provided via a direct link to a different page containing the information.</p></div>
  <div class="note" role="note" id="issue-container-generatedID-40"><div role="heading" class="note-title marker" id="h-note-40" aria-level="5"><span>Note 2</span></div><p class="">For this success criterion, "the same order relative to other page content" can be thought of as how the content is ordered when the page is serialized. The visual position of a help mechanism is likely to be consistent across pages for the same page variation (e.g., CSS break-point). The user can initiate a change, such as changing the page's zoom or orientation, which may trigger a different page variation. This criterion is concerned with relative order across pages displayed in the same page variation (e.g., same zoom level and orientation).</p></div>

content: <p>If an <a href="https://www.w3.org/TR/WCAG22/#dfn-input-error" title="information provided by the user that is not accepted">input error</a> is automatically detected, the item that is in error is identified and the error
      is described to the user in text.
   </p>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-labels" title="text or other component with a text alternative that is presented to a user to identify a component within web content">Labels</a> or instructions are provided when content requires user input.
   </p>

content: <p>If an <a href="https://www.w3.org/TR/WCAG22/#dfn-input-error" title="information provided by the user that is not accepted">input error</a> is automatically detected and suggestions for correction are known, then the suggestions
      are provided to the user, unless it would jeopardize the security or purpose of the
      content.
   </p>

content: <p>For <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web pages</a> that cause <a href="https://www.w3.org/TR/WCAG22/#dfn-legal-commitments" title="transactions where the person incurs a legally binding obligation or benefit">legal commitments</a> or financial transactions for the user to occur, that modify or delete <a href="https://www.w3.org/TR/WCAG22/#dfn-user-controllable" title="data that is intended to be accessed by users">user-controllable</a> data in data storage systems, or that submit user test responses, at least one of
      the following is true:
   </p>

   <dl>
     <dt>Reversible</dt><dd>Submissions are reversible.</dd>
     <dt>Checked</dt><dd>Data entered by the user is checked for <a href="https://www.w3.org/TR/WCAG22/#dfn-input-error" title="information provided by the user that is not accepted">input errors</a> and the user is provided an opportunity to correct them.</dd>
     <dt>Confirmed</dt><dd>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available for reviewing, confirming, and correcting information before finalizing the submission.</dd>
  </dl>

content: <p><a href="https://www.w3.org/TR/WCAG22/#dfn-context-sensitive-help" title="help text that provides information related to the function currently being performed">Context-sensitive help</a> is available.
   </p>

content: <p>For <a href="https://www.w3.org/TR/WCAG22/#dfn-web-page-s" title="a non-embedded resource obtained from a single URI using HTTP plus any other resources that are used in the rendering or intended to be rendered together with it by a user agent">web pages</a> that require the user to submit information, at least one of the following is true:
   </p>
   
   <dl>
     <dt>Reversible</dt><dd>Submissions are reversible.</dd>
     <dt>Checked</dt><dd>Data entered by the user is checked for <a href="https://www.w3.org/TR/WCAG22/#dfn-input-error" title="information provided by the user that is not accepted">input errors</a> and the user is provided an opportunity to correct them.</dd>
     <dt>Confirmed</dt><dd>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available for reviewing, confirming, and correcting information before finalizing the submission.</dd>
  </dl>

content: <p>Information previously entered by or provided to the user that is required to be entered again in the same <a href="https://www.w3.org/TR/WCAG22/#dfn-processes" title="series of user actions where each action is required in order to complete an activity">process</a> is either:</p>

    <ul>
        <li>auto-populated, or</li>
        <li>available for the user to select.</li>
    </ul>
    <p>Except when:</p> 
    <ul>
        <li>re-entering the information is <a href="https://www.w3.org/TR/WCAG22/#dfn-essential" title="if removed, would fundamentally change the information or functionality of the content, and information and functionality cannot be achieved in another way that would conform">essential</a>,</li>
        <li>the information is required to ensure the security of the content, or</li>
        <li>previously entered information is no longer valid.</li>
    </ul>

content: <p>A <a href="https://www.w3.org/TR/WCAG22/#dfn-cognitive-function-test" title="New">cognitive function test</a> (such as remembering a password or solving a puzzle) is not required for any step in an authentication <a href="https://www.w3.org/TR/WCAG22/#dfn-processes" title="series of user actions where each action is required in order to complete an activity">process</a> unless that step provides at least one of the following:</p> 
    <dl>
        <dt>Alternative</dt>
        <dd>Another authentication method that does not rely on a cognitive function test.</dd>
        <dt>Mechanism</dt>
      <dd>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to assist the user in completing the cognitive function test.</dd>
        <dt>Object Recognition</dt>
        <dd>The cognitive function test is to recognize objects.</dd>
        <dt>Personal Content</dt>
      <dd>The cognitive function test is to identify <a href="https://www.w3.org/TR/WCAG22/#dfn-non-text-content" title="any content that is not a sequence of characters that can be programmatically determined or where the sequence is not expressing something in human language">non-text content</a> the user provided to the website.</dd>
    </dl>

    <div class="note" role="note" id="issue-container-generatedID-41"><div role="heading" class="note-title marker" id="h-note-41" aria-level="5"><span>Note 1</span></div><p class="">"Object recognition" and "Personal content" may be represented by images, video, or audio.</p></div>
    <div class="note" role="note" id="issue-container-generatedID-42"><div role="heading" class="note-title marker" id="h-note-42" aria-level="5"><span>Note 2</span></div><div class="">Examples of mechanisms that satisfy this criterion include:
        <ul>
            <li>support for password entry by password managers to reduce memory need, and</li>
            <li>copy and paste to reduce the cognitive burden of re-typing.</li>
        </ul>
    </div></div>

content: <p>A <a href="https://www.w3.org/TR/WCAG22/#dfn-cognitive-function-test" title="New">cognitive function test</a> (such as remembering a password or solving a puzzle) is not required for any step in an authentication <a href="https://www.w3.org/TR/WCAG22/#dfn-processes" title="series of user actions where each action is required in order to complete an activity">process</a> unless that step provides at least one of the following:</p> 
    <dl>
        <dt>Alternative</dt>
        <dd>Another authentication method that does not rely on a cognitive function test.</dd>
        <dt>Mechanism</dt>
        <dd>A <a href="https://www.w3.org/TR/WCAG22/#dfn-mechanism" title="process or technique for achieving a result">mechanism</a> is available to assist the user in completing the cognitive function test.</dd>
    </dl>

content: <p>Content must be robust enough that it can be interpreted by a wide variety of user agents, including assistive technologies.</p>

content: <p>Maximize compatibility with current and future user agents, including assistive technologies.</p>

content: <p>In content implemented using markup languages, elements have complete start and end
      tags, elements are nested according to their specifications, elements do not contain
      duplicate attributes, and any IDs are unique, except where the specifications allow
      these features.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-26"><div role="heading" class="note-title marker" id="h-note-26" aria-level="5"><span>Note 1</span></div><p class="">This success criterion should be considered as always satisfied for any content using HTML or XML.</p></div>

   <div class="note" role="note" id="issue-container-generatedID-27-411-21"><div role="heading" class="note-title marker" id="h-note-27-411-21" aria-level="5"><span>Note 2</span></div><div class="">
      <p>Since this criterion was written, the HTML Living Standard has adopted specific requirements governing how user agents must handle incomplete tags, incorrect element nesting, duplicate attributes, and non-unique IDs. [<cite><a href="https://www.w3.org/TR/WCAG21/#bib-html" title="HTML Standard">HTML</a></cite>]</p>
      
      <p>Although the HTML standard treats some of these cases as non-conforming for authors, it is considered to "allow these features" for the purposes of this success criterion because the specification requires that user agents support handling these cases consistently. In practice, this criterion no longer provides any benefit to people with disabilities in itself.</p>
      
      <p>Issues such as missing roles due to inappropriately nested elements or incorrect states or names due to a duplicate ID are covered by different success criteria and should be reported under those criteria rather than as issues with 4.1.1.</p>
   </div></div>

content: <div class="note" role="note" id="issue-container-generatedID-43"><div role="heading" class="note-title marker" id="h-note-43" aria-level="5"><span>Note</span></div><p class="">This criterion was originally adopted to address problems that assistive technology had directly parsing <abbr title="HyperText Markup Language">HTML</abbr>. Assistive technology no longer has any need to directly parse <abbr title="HyperText Markup Language">HTML</abbr>. Consequently, these problems either no longer exist or are addressed by other criteria. This criterion no longer has utility and is removed.</p></div>

content: <p>For all <a href="https://www.w3.org/TR/WCAG22/#dfn-user-interface-components" title="a part of the content that is perceived by users as a single control for a distinct function">user interface components</a> (including but not limited to: form elements, links and components generated by scripts),
     the <a href="https://www.w3.org/TR/WCAG22/#dfn-name" title="text by which software can identify a component within web content to the user">name</a> and <a href="https://www.w3.org/TR/WCAG22/#dfn-role" title="text or number by which software can identify the function of a component within Web content">role</a> can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a>; <a href="https://www.w3.org/TR/WCAG22/#dfn-states" title="dynamic property expressing characteristics of a user interface component that may change in response to user action or automated processes">states</a>, properties, and values that can be set by the user can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-set" title="set by software using methods that are supported by user agents, including assistive technologies">programmatically set</a>; and notification of changes to these items is available to <a href="https://www.w3.org/TR/WCAG22/#dfn-user-agents" title="any software that retrieves and presents web content for users">user agents</a>, including <a href="https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies" title="hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents">assistive technologies</a>.
   </p>
   
   <div class="note" role="note" id="issue-container-generatedID-44"><div role="heading" class="note-title marker" id="h-note-44" aria-level="5"><span>Note</span></div><p class="">This success criterion is primarily for web authors who develop or script their own
      user interface components. For example, standard <abbr title="HyperText Markup Language">HTML</abbr> controls already meet this success
      criterion when used according to specification.
   </p></div>

content: <p>In content implemented using markup languages, <a href="https://www.w3.org/TR/WCAG22/#dfn-status-messages" title="change in content that is not a change of context, and that provides information to the user on the success or results of an action, on the waiting state of an application, on the progress of a process, or on the existence of errors">status messages</a> can be <a href="https://www.w3.org/TR/WCAG22/#dfn-programmatically-determinable" title="determined by software from author-supplied data provided in a way that different user agents, including assistive technologies, can extract and present this information to users in different modalities">programmatically determined</a> through <a href="https://www.w3.org/TR/WCAG22/#dfn-role" title="text or number by which software can identify the function of a component within Web content">role</a> or properties such that they can be presented to the user by <a href="https://www.w3.org/TR/WCAG22/#dfn-assistive-technologies" title="hardware and/or software that acts as a user agent, or along with a mainstream user agent, to provide functionality to meet the requirements of users with disabilities that go beyond those offered by mainstream user agents">assistive technologies</a> without receiving focus.</p>