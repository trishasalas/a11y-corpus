---
source: wai-statements
path: content/generator_layout.html
type: general
---

{::nomarkdown}  {% include box.html type="start" title=page.intro_explaination class="" %} 

{{ page.introduction }} {% include box.html type="end" %} {% include_cached toc.html type="start" title=page.page_contents class="full" %} 

- [{{ page.basic_info.title }}](#create-basic)
- [{{ page.your_efforts.title }}](#create-efforts)
- [{{ page.technical_info.title }}](#create-technical)
- [{{ page.approval_and_complaints.title }}](#create-approval)
 {% include_cached toc.html type="end" %}  {% include excol.html type="all" %} {{ page.show_all_info }} {% include excol.html type="start" open="true" %} 
## {{ page.basic_info.title }}

{{ page.basic_info.info }} {% include excol.html type="middle" %} 
### {{ page.basic_info.about_statement.title }} {{ page.show_info }}

{{ page.basic_info.about_statement.info }}{{ page.basic_info.about_statement.name.title }}*{{ page.basic_info.about_statement.name.example }}*{{ page.basic_info.about_statement.address.title }}*{{ page.basic_info.about_statement.address.example }}*{{ page.basic_info.about_statement.app_name.title }}*{{ page.basic_info.about_statement.app_name.example }}*
### {{ page.basic_info.standards.title }} {{ page.show_info }}

{{ page.basic_info.standards.info }}{{ page.basic_info.standards.standard_followed }}{{ page.basic_info.standards.wcag_22_AA }}{{ page.basic_info.standards.wcag_21_AA }}{{ page.basic_info.standards.wcag_20_AA }}{{ page.other }}
### {{ page.basic_info.conformance.title }} {{ page.show_info }}

{{ page.basic_info.conformance.info }}{{ page.basic_info.conformance.title }}{{ page.basic_info.conformance.fully.title }}: {{ page.basic_info.conformance.fully.meaning }}{{ page.basic_info.conformance.partially.title }}: {{ page.basic_info.conformance.partially.meaning }}{{ page.basic_info.conformance.partially.indicate_later }}{{ page.basic_info.conformance.non_conformant.title }}: {{ page.basic_info.conformance.non_conformant.meaning }}{{ page.basic_info.conformance.not_assessed.title }}: {{ page.basic_info.conformance.not_assessed.meaning }}{{ page.basic_info.conformance.none }}
### {{ page.basic_info.considerations.title }} {{ page.show_info }}

{{ page.basic_info.considerations.info }}{{ page.basic_info.considerations.requirements }}
### {{ page.basic_info.feedback.title }} {{ page.show_info }}

{{ page.basic_info.feedback.info }}{{ page.basic_info.feedback.title }}{{ page.basic_info.feedback.phone.title }}*{{ page.basic_info.feedback.phone.example }}*{{ page.basic_info.feedback.email.title }}*{{ page.basic_info.feedback.email.example }}*{{ page.basic_info.feedback.visitor_address.title }}*{{ page.basic_info.feedback.visitor_address.example }}*{{ page.basic_info.feedback.postal_address.title }}*{{ page.basic_info.feedback.postal_address.example }}*{{ page.basic_info.feedback.other.title }}*{{ page.basic_info.feedback.other.example }}*{{ page.basic_info.feedback.response.title }}*{{ page.basic_info.feedback.response.example }}*
### {{ page.basic_info.date.title }} {{ page.show_info }}

{{ page.basic_info.date.info }}{{ page.basic_info.date.publication_date }} {% include excol.html type="end" %} {% include excol.html type="start" %} 
## {{ page.your_efforts.title }}

{{ page.your_efforts.info }} {% include excol.html type="middle" %} 
### {{ page.your_efforts.measures.title }} {{ page.show_info }}

{{ page.your_efforts.info }}{{ page.your_efforts.measures.title }}

- {{ page.your_efforts.measures.mission_statement }}
- {{ page.your_efforts.measures.internal_policies }}
- {{ page.your_efforts.measures.procurement_practices }}
- {{ page.your_efforts.measures.accessibility_officer }}
- {{ page.your_efforts.measures.training }}
- {{ page.your_efforts.measures.targets }}
- {{ page.your_efforts.measures.methods }}
{{ page.your_efforts.measures.other_text }} 1*{{ page.your_efforts.measures.other_example }}*{{ page.your_efforts.measures.other_text }} [n] {{ page.your_efforts.measures.other_button_text }}  {% include excol.html type="end" %} {% include excol.html type="start" %} 
## {{ page.technical_info.title }}

{{ page.technical_info.info }} {% include excol.html type="middle" %} 
### {{ page.technical_info.limitations.title }} {{ page.show_info }}

{{ page.technical_info.limitations.info }}{{ page.technical_info.limitations.title }}

{{ page.technical_info.limitations.label }} {{ page.technical_info.limitations.singular }} 1{{ page.technical_info.limitations.content.title }}*{{ page.technical_info.limitations.content.example }}*{{ page.technical_info.limitations.discription.title }}*{{ page.technical_info.limitations.discription.example }}*{{ page.technical_info.limitations.reason.title }}*{{ page.technical_info.limitations.reason.example }}*{{ page.technical_info.limitations.us.title }}*{{ page.technical_info.limitations.us.example }}*{{ page.technical_info.limitations.you.title }}*{{ page.technical_info.limitations.you.example }}*{{ page.technical_info.limitations.singular }} [n]{{ page.technical_info.limitations.content.title }}{{ page.technical_info.limitations.discription.title }}{{ page.technical_info.limitations.reason.title }}{{ page.technical_info.limitations.us.title }}{{ page.technical_info.limitations.you.title }} {{ page.technical_info.limitations.add_button_text }} 
### {{ page.technical_info.user.title }} {{ page.show_info }}

{{ page.technical_info.user.info }}{{ page.technical_info.user.title }}

{{ page.technical_info.user.label }} {{ page.technical_info.user.enviroment.title }} 1*{{ page.technical_info.user.enviroment.example }}*{{ page.technical_info.user.enviroment.title }} [n]{{ page.technical_info.user.add_button_text }}
### {{ page.technical_info.incompatible.title }} {{ page.show_info }}

{{ page.technical_info.incompatible.info }}{{ page.technical_info.incompatible.title }}

{{ page.technical_info.incompatible.label }}{{ page.technical_info.user.enviroment.title }} 1*{{ page.technical_info.incompatible.example }}*{{ page.technical_info.user.enviroment.title }} [n] {{ page.technical_info.incompatible.add_button_text }} 
### {{ page.technical_info.technologies.title }} {{ page.show_info }}

{{ page.technical_info.technologies.info }} 

{{ page.technical_info.technologies.label }}{{ page.technical_info.technologies.title }}:

- HTML
- WAI-ARIA
- CSS
- JavaScript
- SMIL
- {{ page.other }} [n] {{ page.name }}
{{ page.technical_info.technologies.add_button_text }}
### {{ page.technical_info.assessment.title }} {{ page.show_info }}

{{ page.technical_info.assessment.info }}{{ page.technical_info.assessment.title }}

- {{ page.technical_info.assessment.self.title }}: {{ page.technical_info.assessment.self.meaning }}
- {{ page.technical_info.assessment.external.title }}: {{ page.technical_info.assessment.external.meaning }}
{{ page.technical_info.assessment.other_text }} 1*{{ page.technical_info.assessment.other_example }}*{{ page.technical_info.assessment.other_text }} [n]{{ page.technical_info.assessment.other_text }}
### {{ page.technical_info.evidence.title }} {{ page.show_info }}

{{ page.technical_info.evidence.info }}{{ page.technical_info.evidence.report.title }} {{ page.show_info }}*{{ page.technical_info.evidence.report.example }}*

{{ page.technical_info.evidence.report.info }}{{ page.technical_info.evidence.statement.title }} {{ page.show_info }}*{{ page.technical_info.evidence.statement.example }}*

{{ page.technical_info.evidence.statement.info }}{{ page.technical_info.evidence.other_text }} 1*{{ page.technical_info.evidence.other_example }}*{{ page.technical_info.evidence.other_text }} [n] {{ page.technical_info.evidence.add_button_text }}  {% include excol.html type="end" %} {% include excol.html type="start" %} 
## {{ page.approval_and_complaints.title }}

{{ page.approval_and_complaints.info }} {% include excol.html type="middle" %} 
### {{ page.approval_and_complaints.complaints.title }} {{ page.show_info }}

{{ page.approval_and_complaints.complaints.info }}{{ page.approval_and_complaints.complaints.label }}
### {{ page.approval_and_complaints.approval.title }} {{ page.show_info }}

{{ page.approval_and_complaints.approval.info }}{{ page.approval_and_complaints.approval.title }}{{ page.approval_and_complaints.approval.name.title }}*{{ page.approval_and_complaints.approval.name.example }}*{{ page.approval_and_complaints.approval.function.title }}*{{ page.approval_and_complaints.approval.function.example }}* {% include excol.html type="end" %} {% include box.html type="start" class="" %} [ {{ page.preview_statement }} ](#preview) {% include box.html type="end" %}  {% include box.html type="start" title=page.preview_statement class="example" %} 
## {{ page.preview.title }} 

 {{ page.preview.intro }} . 
### {{ page.preview.measures.title }}

 {{ page.preview.measures.label }} : 

### {{ page.basic_info.conformance.title }}

 {{ page.preview.conformance.definition }} {{page.defaults.WEBSITE_NAME}} {{ page.preview.conformance.text_1 }}  {{ page.preview.conformance.text_2 }} . {{ page.preview.conformance.text_3 }} . 
#### {{ page.basic_info.considerations.title }}

### {{ page.preview.feedback.title }}

 {{ page.preview.feedback.label_1 }} . {{ page.preview.feedback.label_2 }} : 

-  {{ page.basic_info.feedback.phone.title }}: 
-  {{ page.basic_info.feedback.email.title }}: [](mailto:)
-  {{ page.basic_info.feedback.visitor_address.title }}: 
-  {{ page.basic_info.feedback.postal_address.title }}: 
- 

 {{ page.preview.feedback.response }} . 
### {{ page.preview.compatibility.title }}

 {{ page.preview.compatibility.label }}: 

 {{ page.preview.compatibility.label_not }}: 

### {{ page.preview.tech.title }}

 {{ page.preview.tech.label_1 }}  {{ page.preview.tech.label_2 }}: 

{{ page.preview.tech.label_3 }}
### {{ page.preview.limitations.title }}

 {{ page.preview.limitations.label_1 }} {{page.defaults.WEBSITE_NAME}} {{ page.preview.limitations.label_2 }} 

 {{ page.preview.limitations.label_3 }} {{page.defaults.WEBSITE_NAME}}: 

### {{ page.technical_info.assessment.title }}

{{page.defaults.ORGANIZATION}} {{ page.preview.assessment.label_1 }} {{page.defaults.WEBSITE_NAME}} {{ page.preview.assessment.label_2 }}: 

### {{ page.preview.evaluation.report }}

 {{ page.preview.evaluation.label_1 }} {{page.defaults.WEBSITE_NAME}} {{ page.preview.evaluation.label_2 }}: [](). 
### {{ page.preview.evaluation.statement }}

 {{ page.preview.evaluation.label_3 }} {{page.defaults.WEBSITE_NAME}} {{ page.preview.evaluation.label_2 }}: [](). 
### {{ page.preview.evaluation.other_evidence }}

{{ page.preview.evaluation.label_4 }}  {{ page.preview.evaluation.label_2 }}:

### {{ page.approval_and_complaints.complaints.title }}

### {{ page.preview.approval.title }}

{{ page.preview.approval.label }}:

### {{ page.preview.date.title }}

 {{ page.preview.date.text_1 }}  {{ page.preview.date.text_2 }} [{{ page.preview.date.text_3 }}]({{ page.parent_path | absolute_url }}).  {% include box.html type="end" %} [{{ page.preview.back }}](#create){{ page.preview.download }} {:/}