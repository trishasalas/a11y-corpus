---
source: coga
path: research-modules/Online-Safety-and-Wellbeing.html
type: coga
---

Cognitive Accessibility Research Modules - Online Safety and Wellbeing (Algorithms and Data)
## Abstract

Internet use and apps can create a number of risks for people requiring cognitive accessibility. This module/paper covers safety issues for these users, including cybercrime, mental health, wellbeing, privacy, and more.

This module:

-  identifies safety issues that may arise when using the internet for people requiring cognitive accessibility, 
-  identifies key user needs and ways to address these barriers, and 
-  suggests areas for further research and potential solutions. 

Research modules are** primarily intended for groups in The World Wide Web Consortium (W3C).** For example, they are used as source material for [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/).

They may also contain useful information for:

-  researchers, 
-  inclusion and research-related policy makers, 
-  designers, content creators, and developers who wish to have a more in-depth understanding of inclusion issues. 

Note that these modules focus on explaining the issues that lead to diverse user needs impacting web accessibility. For this reason, they may sometimes address a broader scope than web accessibility alone.

This document is part of a set of related informative publications from the [Cognitive and Learning Disabilities Accessibility Task Force](http://www.w3.org/WAI/PF/cognitive-a11y-tf/) (COGA TF), a joint task force of the [Accessible Platform Architectures Working Group](http://www.w3.org/WAI/APA/) (APA WG) and the [Accessibility Guidelines Working Group](http://www.w3.org/WAI/GL/) (AG WG) of the [Web Accessibility Initiative](http://www.w3.org/WAI/).

This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C publications and the latest revision of this technical report can be found in the [W3C technical reports index](https://www.w3.org/TR/) at [https://www.w3.org/TR/](https://www.w3.org/TR/).

This is an early draft. The Task Force intends to add more research and improved discussion.

Feedback on any aspect of the document is accepted. For this publication, the Working Groups particularly seek feedback on the following questions:

-  Are issues for the included user groups well covered? 
-  Is there additional research we should look at? 
-  Does this research module effectively bridge between research and priorities for new work? 
-  Should additional user needs be addressed? 

To comment, [file an issue in the W3C coga GitHub repository](https://github.com/w3c/coga/issues/new). If this is not feasible, send email to [public-coga-comments@w3.org](mailto:public-coga-comments@w3.org) ([comment archive](http://lists.w3.org/Archives/Public/public-aria/)). Comments are requested by **15th April 2026**. In-progress updates to the document may be viewed in the [publicly visible editors' draft](http://w3c.github.io/coga/issue-papers/).

This document was published by the [Cognitive and Learning Disabilities Accessibility Task Force](https://www.w3.org/WAI/APA/), the [Accessible Platform Architectures Working Group](https://www.w3.org/WAI/GL/), and the Accessibility Guidelines Working Group as an Editor's Draft.

Comments regarding this document are welcome. Please send them to [public-coga-comments@w3.org](mailto:public-coga-comments@w3.org) ([archives](https://lists.w3.org/Archives/Public/public-coga-comments/)).

Publication as an Editor's Draft does not imply endorsement by the W3C Membership. This is a draft document and may be updated, replaced or obsoleted by other documents at any time. It is inappropriate to cite this document as other than work in progress.

This document was produced by groups operating under the [W3C Patent Policy](https://www.w3.org/Consortium/Patent-Policy/). The group does not expect this document to become a W3C Recommendation. W3C maintains a [public list of any patent disclosures (Cognitive and Learning Disabilities Accessibility Task Force)](https://www.w3.org/2004/01/pp-impl/83907/status), a [public list of any patent disclosures (Accessible Platform Architectures Working Group)](https://www.w3.org/2004/01/pp-impl/32212/status), and a public list of any patent disclosures (Accessibility Guidelines Working Group) made in connection with the deliverables of each group; these pages also include instructions for disclosing a patent. An individual who has actual knowledge of a patent which the individual believes contains [Essential Claim(s)](https://www.w3.org/Consortium/Patent-Policy/#def-essential) must disclose the information in accordance with [section 6 of the W3C Patent Policy](https://www.w3.org/Consortium/Patent-Policy/#sec-Disclosure).

This document is governed by the [1 March 2019 W3C Process Document](https://www.w3.org/2019/Process-20190301/).
## Introduction 

Disabilities that may require cognitive accessibility support include:

-  cognitive, developmental, intellectual, learning, and specific learning disabilities, 
-  language and communication disorders, 
-  neurodivergence, 
-  traumatic brain injury, 
-  age-related cognitive decline, 
-  mental health disabilities, and 
-  temporary impairments that affect cognitive function, such as anxiety, illness, effects of medication, treatments such as chemotherapy and others. 

Examples of specific disabilities include attention deficit hyperactivity disorder (ADHD), autism spectrum disorder, dyslexia and dyscalculia, mild cognitive impairment (MCI), Down syndrome, asphasia, and others. 

People with disabilities that require cognitive accessibility support can benefit from using the internet. However, there are risks as all users are at risk of experiencing activities like fraud, terrorism, extortion, harassment and hacking.These activities are collectively referred to as cybercrime [[RM-hökby1]].

Examples of cybercrime include:

-  Hackers steal someone’s identity, information or money without the user being aware of what is happening. 
-  Con Artists or cheats misleading people into giving them information or sometimes money. 
-  Sexual predators using the Internet to identify vulnerable people and exploit them, either online or offline. 

People with cognitive and learning disabilities are at higher risk and may be unable to take the recommended safety precautions.

Not all activities that affect people's safety are illegal. Personal information can be stored and sold to third parties or stolen. This information can be used to hurt the user, including through financial or emotional exploitation. This can include exploiting the user for marketing or to increase click throughs.

Fear of these dangers can prevent people from using apps and websites that may be valuable to them. For example, mental health apps are a potentially important part of health care. However, research shows that many people do not use mental health services via the web or apps due to concerns about whether mental health information is kept private and how their data is used [[RM-lipschitz1]].

Other research shows people may avoid apps that make them frustrated with the complexity and cognitive load. This deprives users of support and services. It also means fewer people with cognitive and learning disabilities and mental health conditions are in the data surrounding these services. This makes many groups invisible or underrepresented in data-driven decisions.

In this research module, we lay out potential safety issues for people with cognitive and learning disabilities. Proposed solutions include integrating processes that support safety and user control to ensure mental health, wellbeing, supported consent and decision making, privacy and more. Such a solution could be part of its own certification process.

This module focuses on explaining the issues that lead to diverse userneeds impacting web accessibility. For this reason, it may sometimes address a broader scope than web accessibility alone.
## Safety Issues for People with Cognitive disabilities

### Cybercrime

 Potentially rewriting this section to focus on the issues on development end that lead to risk/vulnerabilities.
#### Hackers and Identity Theft

People with cognitive and learning disabilities may not be able to easily use some of the common security measures used on the Web such as two-factor authentication and complex, unique passwords for each login [[RC-ophoff1]].

Extra security precautions to increase password strength often make this group more vulnerable to "human error". This can encourage risky behavior such as keeping a list of passwords on a desk that can be viewed by anyone with physical access to the room. Also, when users ask for assistance to complete these security procedures, they can put themselves at high risk of being abused by those they trust to help.
#### Con Artists and Deception

These cyber-criminals use deception to gain trust. This enables them to negatively influence the behavior of vulnerable individuals. People with cognitive and learning disabilities who experience difficulty understanding social cues may fail to accurately identify a potentially harmful situation. Those who have difficulty understanding others may be more trusting and more easily believe false information. Also, people with disabilities affecting reasoning, attention or memory may be similarly vulnerable to these situations, as they may struggle to validate presented information.
#### Sexual predators and Physical Safety

People with cognitive and learning disabilities may be more at risk of being a victim of a sexual crime. Some potential reasons for this include:

-  they tend to be unaware of someone using a fake identity or misleading information, 
-  they are dependent on caregivers and family who they are afraid of disappointing, which makes them susceptible to blackmail, 
-  they tend to believe false information and find it harder to validate facts, and 
-  they are less likely to identify unreasonable requests. 

### Data, Algorithms and privacy

#### Personalization 

Personalization is important, especially as a way to avoid conflict when meeting varying user needs. However, there is a significant risk that if poorly implemented, user information and vulnerabilities can be exposed. This puts the most vulnerable users of this population at the greatest risk.
#### Algorithms and Privacy

Algorithms are computer programs that try to solve a specific problem or achieve a goal. (Goals are set by the programmers and company they work for). Currently, computer algorithms are increasingly responsible for automated decision-making. These decisions use information from tracking our everyday behaviors online and via apps. This data is often sold to or used by companies, including organizations providing critical services such as employment, health care, and credit.

This creates multiple problems. Many users know that they are at risk of scams and data misuse, and are therefore afraid of using digital services that they may need. All users in a recent study had concerns about privacy and their data being inappropriately shared [[RM-rotondi1]].

The misuse of algorithms has the potential to cause financial harm to people with cognitive and learning disabilities and mental health conditions. As an example, a patent could be filed that included an algorithm that could help financial institutions analyze a person's social network and use that data with regard to granting a person's loan application. [[RM-oneil1]]

People with cognitive and learning disabilities may be vulnerable to risks related to algorithms and big data. This includes errors and biases in the algorithm and problems with privacy [[RC-venkit1]] [[RC-moura1]] [[RM-monteith1]].

In another use case, Internet of things (IoT) devices are involved more and more in providing medical care. This can include support for mental illness and cognitive support. Massive amounts of data from as many digital activities through devices as possible are collected. This erodes people's knowledge of what is public, as much of this data is done in homes and other private settings. This data is then used to drive decisions such as loans, insurance coverage, and more. Privacy becomes more important for individuals with mental health diagnoses and cognitive disabilities, especially where there is prejudice and stigma [[RM-monteith1]].

For example, people who are victims of domestic violence may avoid putting their picture online because they do not want to be easily found, but automated programs for job applications may be biased against profiles without a picture.
### Social media and Mental Health

 This section focuses on research from the Mental Health subgroup. More research is needed on social media and cognitive and learning disabilities.

Prolonged time spent on social media platforms appears to contribute to increased risk for a variety of mental health symptoms and poor wellbeing. This may partly be driven by the detrimental effects of screen time generally on mental health. Research suggests social media usage can cause increased severity of anxiety and depressive symptoms [[RM-hardy1]].

Recent studies have reported negative effects of social media use on mental health of young people particularly. Negative outcomes include social comparison pressure with others (sometimes called social media envy), rumination, depressive symptoms, anxiety, greater feeling of social isolation after being rejected by others on social media, and body image issues (especially in teens) [[RM-ang1]][[RC-karim1]].

For preteen girls, time spent on social networking sites produced stronger correlations with body image concern than did overall Internet exposure. This may lead to reduced self esteem, dieting and eating disorders. With overexposure to social media, preteens are highly likely to be exposed to material that they neither fully understand nor are equipped to evaluate sufficiently critically. Similarly, in another study with adults over 30, social media use seemed to correlate with increased anxiety[[RC-tiggemann1]] [[RM-hardy1]].

Social media does not seem to have a consistent affect on mental health, and many factors can come into play. The relationship between social media and mental well-being may be affected by age. However, some studies have shown the opposite effect for other groups. For adults aged 18–29, social media use decreases anxiety. This is a counterpoint, where sometimes social media reduces the incidence of anxiety , especially for younger people [[RM-hardy1]].

One study conducted with nurses argues that social networking site addiction stimulates various stressors such as envy, social anxiety and rumination. These stressors can lead to task distraction. A preference for online social interaction was also found to be linked to social anxiety and loneliness.[[RC-majid1]] [[RM-caplan1]]

Social networking sites have also been associated with likelihood of diminished future well-being and reduced self esteem. Also people with signs of depression linked to social networking sites spend even more time on social networking sites, leading to a vicious circle of depression [[RC-shakya1]].

On the other hand, social media does not seem to have a consistent affect on mental health, and many factors can come into play. The relationship between social media and mental well-being may be affected by age. However, some studies have shown the opposite effect for other groups. For adults aged 18–29, social media use correlates with decreased anxiety.This is a counterpoint, where sometimes social media reduces the incidence, especially for younger people [[RM-hardy1]].

Further, social media has become an important part of the lives of many people with mental health disabilities. Many of these individuals use social media to share their lived experiences with mental illness, to seek support from others, and to search for information about treatment recommendations, accessing mental health services and coping with symptoms. Overall, although time spent on the Internet was found to be negatively associated with mental health, some activities, such as school work, were positively associated. Additionally, studies have also shown social media helped teens cope with isolation in lockdown/covid. [[RC-naslund1]][[RM-hökby1]][[RM-cauberghe1]]

Online social participation can alleviate the negative effects of pain on mental well-being. Social Media may serve as a source of connection for people who are not able to participate in face-to-face interactions as much as they would like due to pain, disability, or age. Social media can support people with social anxiety and act as a safe form to increase human interaction and make friendships (assuming web sites support cognitive accessibility and social anxiety) [[RM-rotondi2]].

It is also worth noting that many of the studies reviewed were scientifically weak. For example, studies often have small samples, effects that are not scientifically significant, or show correlation rather than causality. For example, the correlation between social media use and mental health issues may be that users use social media to help with mental health issues. More robust research is needed in this area in order to develop solutions that enable use with less risk [[RC-odgers1]].
### Longevity of posts 

Further, people have reported (in response to this paper) that they are afraid of other long term consequences of posting online. For example, if they post about their disability (mental health issues), or if their posts are considered inappropriate or imply health issues, then they worry that it can be used against them or to harm them after recovery has started.
### Algorithms, AI (Artificial Intelligence) and Curated Content

Editor’s Note: This section focuses on research from the Mental Health subgroup. More research is needed on AI and curated content and cognitive and learning disability.

Algorithms and artificial intelligence can make all the above issues worse.

Artificial intelligence (AI) and cognitive computing can empower algorithms by learning. This includes learning the individual users' behaviors. For example, an algorithm may have a goal to increase the time the user spends on a web site or application. AI could then continuously adapt the algorithm to be more effective for each individual user. In our example they will be learning what makes you more likely to click on a link. Unfortunately, this is often anger, fear, and other negative emotions. This may have two main effects on the mental health of the user:

-  Existing mental health issues may become worse and 
-  People may develop mental health issues, such as anxiety, depression and paranoia. 

####  Curated content

Algorithms often adapt and tailor content to the individual. Often the algorithm changes the content so that the user stays on the site for longer and is more likely to click on links and advertisements. The effect is curated content. Curated content also creates “Echo Chambers,” or environments where you see content that you disproportionately agree with. The user is unlikely to be exposed to different points of view.

Users may not be aware of the goals, settings and biases of the algorithms, making it harder to realize their isolation. Issues that can get reinforced include unhealthy eating practices, such as eating disorders and antisocial behavior. Anxieties are also often reinforced by being exposed to many voices expressing similar views, such as conspiracy theorists. While this also occurs offline, on the web it happens faster and to a more extreme extent [[RC-tiggemann1]].

When groups are exposed to large amounts of content that disproportionately represents one point of view, and for the sake of clicks, encourages negative reactions to people outside the group, it is more difficult for people to live together and respect differences.
### Spending and Financial Commitments 

Conditions that impact emotional regulation may also affect how people act online, and make their reactions more extreme [RM-Yu1]].

For example, mental health conditions may impact spending. Further frustration from difficult interfaces can also cause stress and impair decision-making. When under stress, people can become more impulsive. Research on decision-making shows stress leads to fast intuitive decision-making over slower, more logical or analytical processes [RC-M1]].

For example the internet may enable a person with bipolar disorder to make substantial financial commitments whilst in the manic phase, often with much greater ease than in the physical world.

Further, some learning and cognitive disabilities impact spending habits and money management. For example a person with dyscalculia may be unable to tell the steep price difference between similar options. In the real world, they may use cash when shopping to limit the effect.
### Gatekeeping and Restricting Digital Access

Risks to users seem to increase with factors such as lower levels of sociability offline, loneliness, anxiety and depression, poorer insight, judgment, discrimination and ability to detect deception online, and reduced experience and life opportunities. Perceived high online risk may lead to gatekeeping restrictions and controlling digital access. Solutions include supportive communities and supported decision-making (see the research module on supported decision-making)

However, solution providers must be careful to reinforce the users rights. Restriction may affect online self-determination, participation and development by people with intellectual disabilities and others. There is also a significant risk of solutions being misused to control and oppress marginalized or vulnerable people. Providers should be very cautious about gatekeeping in locations where human rights for everyone are not well established and enforced. This paper only advocates providing tools of autonomy that can not easily be used as tools of repression, marginalisation or isolation. Solutions must be careful to not unnecessarily restrict access and autonomy for vulnerable groups without true consent [RM-Chadwick1]].
### Internet or Gaming Addiction and Overuse

Overuse of some internet features such as gaming can sometimes reach the level of addiction. Internet addiction disorder (IAD), or Internet gaming disorder (IGD) describes conditions in which people develop a problematic, compulsive use of the internet (mainly gaming) that causes some significant impairment in different aspects of their life over a prolonged period of time. This includes neglecting other important areas of life, (work, school, family,) or lying to hide the extent of internet use. Note that while not everyone agrees with this as a clinical diagnosis, the effect is well established [RC-IAD1]] [RM-Kim1]].

There is an association between Internet or gaming addiction and serious psychiatric symptoms such as somatization, sensitivity, depression, anxiety, aggression, phobias, and psychosis. This was after controlling for age, sex, education level, marital status, and type of universities [RM-Hökby1]].

In other research, people with schizophrenia or schizoaffective disorder using digital technology report negative feelings “often” or “very often” 56% (255/457). This included feelings of being unable to stop (27%, 123/457), frustration (25%, 114/457), paranoia (24%, 110/457), worry (20%, 91/457), sadness (20%, 91/457), anger (19%, 87/457), mania (16%, 73/457), or envy (16%, 73/457) [RM-Gay1]].
### Poor Representation in Data Sets

More and more decision making processes are based on data that is gathered from phone use and apps, such as smart city infrastructure and traffic allocations. This makes many groups under-represented or even entirely excluded in data-driven decisions. For example, decisions on parking spaces may be based on data from a parking app. People with disabilities may find the app confusing or unusable. They may pay with cash. The data collected by the parking app does not include their patterns or needs and they are left out of the data. When they go to events, their parking needs are not monitored. This can also occur for different public facilities as decision making becomes more data driven. Vertical and horizontal analysis of data needs to be performed to see what groups are missing in the data set, including the different sub-groups of learning cognitive, physical and mental health related disabilities.

Additionally, as discussed above, many people do not use apps for mental health services and cognitive support due to concerns about how their data is used and whether mental health information will be kept private. Other reasons include the complexity and frustration experienced when these apps are not designed with cognitive learning and emotional disabilities in mind [RM-Lipschitz1]].
## User Story and User Needs 

 This list of user needs is not complete. We are also seeking feedback on the format for presenting user needs.

In the next version, we will cross-reference this section with the user needs in [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/). New user needs that are identified in this research module will be included in the next version of [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/). 

-  As a user who has cognitive accessibility needs, I need extra support to be safe and secure when using a web site, especially if providing information or communicating with others. 
-  As a user who has cognitive accessibility needs, I need web content that safeguards against cybercrime such as hacking and exploitation that does not rely on memory or complex social reasoning. 
-  As a user with cognitive accessibility needs, I need privacy and data protection options presented clearly and in accessible language. 
-  As a user who requires cognitive accessibility and with a mood disorder, I need help avoiding apps and content that may increase anxiety, negatively impact my mental health or social exclusion. 
-  As a user with impaired executive function at times, I need supported decision making that does not affect my autonomy when I am able to make the decisions. 

Related Persona: [Gopal](https://www.w3.org/TR/coga-usable/#gopal-a-retired-lawyer-with-dementia), [Kwame](https://www.w3.org/TR/coga-usable/#kwame-a-traumatic-brain-injury-survivor), [Tal](https://www.w3.org/TR/coga-usable/#tal-a-student-who-has-dyslexia-and-impaired-eye-hand-coordination)
## Possible Solutions for Meeting User Needs

Below are some ideas that might help meet the user needs above. Note that digital solutions should also meet [[WCAG21]] and [[coga-usable]]. Also, this module focuses on explaining the issues that lead to diverse user needs impacting web accessibility. For this reason, it may sometimes address a broader scope than web accessibility alone.

Safety should be a priority when making content accessible for people with cognitive and learning disabilities. All user information must be kept safe, to the fullest extent possible. Any clues that the user has cognitive disabilities, such as a request for a simplified version, should be protected information.

Personalization systems should be designed so that any information implying vulnerabilities are on the user device and are secure.

Technical designs that may support privacy include

-  Simplification and other user accommodations are performed at the client end, without cookies or other mechanisms for storing these choices. 
-  Use of functional requirements can also be a safer alternative to describing user needs in systems such as meta-data. For example, a text to speech rendering could be preferable during sports and does not mean the user can not read. 

### Giving the user control

#### Use of data

Users should know when data is collected and how that data will be used. This requires testing that different groups of users requiring cognitive accessibility understand the privacy and data terms, including what data may be available or stored, how the data will be used and who will have access to it. It should be simple for users to see their data and make corrections when they discover errors [RM-oneil1]].

Settings and sources

Users should have more control over their personal data and the kind of content they are shown on social media [RM-Bernard1]].

Users should be able to know the source of their content. Having a bias ranking on different sources may also be helpful. This will allow users to notice the selection bias. This is especially important where a user is unlikely to be exposed to different points of view.

Also let the user know the setting and the potential biases of the algorithm. This can help the user understand how the content seen may be affected. Give examples to help the user understand this effect.
#### Ease of personalisation

Protecting one's data is often a site by site issue. Users should be able to set data protections themselves. This requires testing that different groups of users requiring cognitive accessibility understand the risks of different setting, and can change the setting to what they want.

Users should be able to easily cancel data storing in minimal steps. This should be among the first list of options about data. Users should not have to click or scroll to find this option

Example We would like to use information about you for a few different purposes. Choose from the options below.

| 

Option 1 | 

Option 2 | 

Option 3

 | 

|Option 4 | 

Do not store any data about me!

(The site might work less well.) | 

Only use data that is used by the site to function well | 

I want to choose different usages. | 

I am OK with all uses of my data in your standard data usage.

(See our data usages) |
### Supported decision making

Supported decision making (SDM) are functions that help people with disabilities make decisions as independently as possible whilst staying safe. This includes choosing helpers to help them make choices. See links including;

- [Supported Decision-making](Supported-Decision-Making.html)
- [Supported Decision-Making: Frequently Asked Questions](https://www.aclu.org/sites/default/files/field_document/faq_about_supported_decision_making.pdf)
- [About Supported Decision-Making](https://supporteddecisions.org/about-supported-decision-making/)
- [What is Supported Decision-Making?](https://drcnh.org/know-your-rights/what-is-supported-decision-making/)
- [What is Supported Decision-Making, SDMNY](https://sdmny.org/about-supported-decision-making/what-is-supported-decision-making/)

The helpers can be, friends, family members or professionals. Supported decision making helps people avoid a formal guardian . SDM needs to adapt to the changing needs of the individual. Please see the solutions suggested in the [supported decision making research module ](Supported-Decision-Making.html).
### Social Media and Algorithm Driven Content

For social media, provide a graded range of solutions including:

- **Right to Delete: **Users should have a right to delete social media content. For example, a person may wish to remove posts made during a psychotic episode. In another example, they may post about needing support during a crisis. However, later they may be on a path to recovery and not want people to know about their previous struggles. They should be able to completely remove old posts and comments such that they can move on with their lives. This should include posts and pictures that other people have reposted. 
- **Right to Remove Personal Information**: People may also post information that compromises their safety, such as their phone number, and they should be able to remove it. 
- **Adjust Content: **Users should be able to adjust content feeds dynamically. For example, a person experiencing a manic episode may wish to avoid content that they typically engage with at other times. 
- **Supported Decision-Making: **Supported decision making can help people check themselves. Please see the solutions suggested in the [supported decision making research module ](Supported-Decision-Making.html). 

### A Process for Safety and Wellbeing

This paper recommends establishing a process that promotes wellbeing of the users. Such a process could include:

-  Design that encourages supported and consistent decision-making. Design should help users: 

-  Understand the nature risks and benefits of treatments and alternatives, 
-  Appreciate and apply the relevant information to one’s self and one’s own situation, 
-  Engage in consequential and comparative reasoning and manipulating information rationally, and 
-  Express a clear and consistent decision [RM-Wojtowicz1]]. 

-  Best practices for safety and wellbeing in this sector. 
-  Review and constant improvement of algorithms and other risks that may affect mental health and safety, including for diverse user groups and vulnerable groups. 
-  Ongoing analytical studies and longitudinal studies for the effect of safety and wellbeing as above. 
-  Certification that mental health is being included ongoing in diverse user groups and vulnerable groups. 
-  Identification of problems, which are then corrected in a timely manner, and retested until fully addressed. 
-  Alerting users and caregivers of all known risks. 
-  Guarantee of the level of privacy of data, and the ease of which users can control their data. 
-  Supported decision-making where risks are otherwise unavoidable. 
-  Support for integrating safe caregivers and helpers. Please see the solutions suggested in the [supported decision making research module](Supported-Decision-Making.html). 

#### Hackers

Security should be strong and easily used by those with cognitive disabilities, such as a biometrics option. For a full discussion see the [research module on security](https://w3c.github.io/coga/issue-papers/privacy-security.html).
#### Sexual predators and Con Artists

-  A site with a chat option should prevent any exchange of personal information. 
-  Users should be regularly warned to avoid scams. 
-  Getting help and or reporting something worrying should be simple to do. Users should know they will never be penalized for reporting something. 
-  Users should find it easy to report cyber crime. These reports should go to the correct place and be swiftly addressed. 
-  Provide easy to use videos and tips that provide explanations about cyber criminals, how to stay safe and how to report anything you find odd. 
-  Server-side solutions, such as analytics, should be employed to find cyber-criminals. 
-  Advertisements and paid articles should be vetted for reliability. They should be clearly marked as external content in an easy to understand way. 
-  Users should be made aware when they are leaving your site or going to a less trustworthy site, including when following links from other users. 
-  Sites offering sexual content or intended for chats of sexual nature should state that clearly. 

### Naming Applications and Services

Apps and services should be careful when including disabilities, cognitive emotional and learning impairments, in their name. Consider naming after support provided rather than disability labels. For example, an app may be called “shopping support,” with a description that this may be useful for people with dyscalculia. With this name, people do not have to know they have dyscalculia to know they need support with numbers. In addition it is less obvious to others that they have dyscalculia.

Research has suggested that app titles related to anxiety disorders and symptoms have lower adoptions and fewer reviews than others.

Anxiety apps with titles related to mindfulness activities have more installs, reviews, and higher ratings by users. Since app titles related to mindfulness activities (eg, breathing and meditation) signal providing a method to help users reduce their anxiety, users may perceive them to be more useful and applicable. [[RM-huang1]] [[RM-bakker1]].
### Representation in Data

When using data for design and decision making, ensure that all groups and subgroups are proportionately represented. Research and longitudinal studies should be performed to ensure that all groups and subgroups of people are proportionately represented in the dataset.

Given the realities of app accuracy, efficacy, privacy, security, a variety of different technology platforms could be used for collecting data rather than just apps and smartphones. This will avoid biases against communities who struggle to use these devices or apps, and reduce the effect of the digital divide, such as those aging with memory impairments. [[RM-bauer1]]
## Terms 

Social media, refers broadly to web and mobile platforms that allow individuals to connect with others within a virtual network (such as Facebook, Twitter, Instagram, Snapchat, or LinkedIn), where they can share, co-create, or exchange various forms of digital content, including information, messages, photos, or videos [(Ahmed et al. 2019)](https://link.springer.com/article/10.1007/s41347-020-00134-x#ref-CR2)

Algorithms, refers broadly to the logic often used to run computer programs.
## Appendix: Acknowledgments

Thanks to Crimes against Children Investigations Israel National Cyber Unit for the review. Interviewed by Lisa seeman-horvitz 
### Key contributors and section editors

-  Eric Hind, Invited Expert 
-  Rashmi Katakwar, Invited Expert 
-  Leonard Beasley, CVS Pharmacy, Inc. 
-  Lisa Seeman-Horwitz, Invited Expert 
-  David Swallow, TPGi 
###  Participants active in the Cognitive and Learning Disabilities Task Force at the time of publication 

  -  Rebecca Monteleone, The University of Toledo 
  -  Leonard Beasley, CVS Pharmacy, Inc. 
  -  Rachael Bradley Montgomery, Library of Congress 
  -  Rain Breaw Michaels, Google LLC 
  -  Tiffany Burtin, Invited Expert 
  -  Deborah Dahl, Conversational Technologies 
  -  Jennifer Delisi, Invited Expert 
  -  E.A. Draffan, Global Symbols 
  -  Jeanne Erickson Cooley, TPGi 
  -  Eric Hind, Invited Expert 
  -  Rashmi Katakwar, Invited Expert 
  -  John Kirkwood, CityMouse, Inc 
  -  Andy Manea, Invited Expert 
  -  Jan McSorley, Invited Expert 
  -  Rebecca Monteleone, The University of Toledo 
  -  Abigail Ofer, Evinced Inc. 
  -  Justine Pascalides, Amazon 
  -  Ruoxi Ran, W3C 
  -  Julie Rawe, Understood.org 
  -  Charlotte Riggle, Amazon 
  -  John Rochford, University of Massachusetts Medical School 
  -  Janina Sajka, Invited Expert 
  -  Lisa Seeman-Horwitz, Invited Expert 
  -  Gareth Slinn, Invited Expert 
  -  David Swallow, TPGi 

## Additional Sources

  1. [Social Media and Mental Health: Benefits, Risks, and Opportunities for Research and Practice](https://link.springer.com/article/10.1007/s41347-020-00134-x#Sec10)
  2. [Going Online to Stay Connected: Online Social Participation Buffers the Relationship Between Pain and Depression](https://doi.org/10.1093/geronb/gby109)
  3. [From envy to social anxiety and rumination: How social media site addiction triggers task distraction amongst nurses](https://onlinelibrary.wiley.com/doi/10.1111/jonm.12948)
  4. [Association of Facebook Use With Compromised Well-Being: A Longitudinal Study](https://pubmed.ncbi.nlm.nih.gov/28093386/)
  5. [The moderating role of age in the relationship between social media use and mental well-being: An analysis of the 2016 General Social Survey](https://www.sciencedirect.com/science/article/pii/S0747563218301675)
  6. [Can social media cause PTSD?](https://www.bbc.com/news/blogs-trending-32852043)
  7. [Social Media Use and Its Connection to Mental Health: A Systematic Review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7364393/)
  8. [NetTweens: The Internet and Body Image Concerns in Preteenage Girls](https://journals.sagepub.com/doi/abs/10.1177/0272431613501083?journalCode=jeaa&)