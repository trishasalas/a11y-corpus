---
source: wcag-act-rules
path: _layouts/act_implementation.html
type: act-rule
---

--- layout: standalone_resource --- {%- assign implementations = site.data.wcag-act-rules.implementations %} {%- assign requirements = site.data.wcag-act-rules.requirements %} {%- assign implementation = implementations[page.implementation_key] %} {%- assign implementationInfo = site.data.wcag-act-rules.act-implementations | where: "uniqueKey", page.implementation_key | first %} 

 {% if implementationInfo.homepage -%} [ {{- implementationInfo.name -}} ]({{ implementationInfo.homepage }}) {%- else %} {{ implementationInfo.name }} {%- endif %} {%- unless implementation.versionDate %} version {% if implementation.version %}{{ implementation.version }}{% else %}{{ implementationInfo.version }}{% endif %} {%- endunless %} {% if implementationInfo.type == "Linter" %} is a linter {% else %} is an {{ implementationInfo.type }} {%- endif%} {%- if implementationInfo.vendorHomepage %} by [ {{- implementationInfo.vendor -}} ]({{ implementationInfo.vendorHomepage }}). {%- else %} by {{ implementationInfo.vendor }}. {%- endif %} {%- if implementation.lastModified %} The test results were last updated {{ implementation.lastModified }}. {%- endif %} {% if implementation.versionDate %} version {% if implementation.version %}{{ implementation.version }}{% else %}{{ implementationInfo.version }}{% endif %} was published on {{ implementation.versionDate | date: '%e %B %Y' }}. {% endif %} This ACT implementation tests for {% for standard in implementationInfo.standards %} {%- if forloop.first == true -%} {{ standard }} {%- elsif forloop.last == false -%} , {{ standard }} {%- else -%} , and {{ standard }} {%- endif -%} {%- endfor %}. See [understanding ACT consistency](../#understanding-act-consistency). 

|
|
|Number of Rules Implemented  | Consistent | Partially consistent | WCAG 2 rules | {{ implementation.approvedRules.complete }} | {{ implementation.approvedRules.partial | plus: implementation.approvedRules.minimal }} | Proposed rules | {{ implementation.proposedRules.complete }} | {{ implementation.proposedRules.partial | plus: implementation.proposedRules.minimal }} |
## Implemented Rules

| Rule Name | Type | Consistency |
|---|
| {% for ruleMapping in implementation.actRuleMapping %} {% if ruleMapping.consistency != null %}  [ {{ ruleMapping.ruleName | remove: '`' }} ](#breakdown-{{ ruleMapping.ruleId }}) | {% if ruleMapping.ruleApproved %} WCAG 2 Rule {% else %} Proposed Rule {% endif %} | {% if ruleMapping.consistency == 'complete' %} Consistent {% else %} Partial {% endif %} | {% endif %} {% endfor %} 
## About {{ implementationInfo.name }} Results
 {% if implementationInfo.description -%} {{- implementationInfo.description | markdownify }} {%- endif %} 

 Results in this page are taken from a public [test report]({{ implementationInfo.jsonReport }}) published by {{ implementationInfo.vendor }}. Data is published using the [EARL+JSON-LD data format](https://act-rules.github.io/pages/implementations/earl-reports/). 
## Implementation Details
 {% for ruleMapping in implementation.actRuleMapping %} {%- if ruleMapping.consistency != null %} {%- assign coverage = ruleMapping.coverage %} 
### {{ ruleMapping.ruleName | remove: '`' }}

 This rule is implemented by {{ implementation.name }} using the {% for procedure in ruleMapping.procedureNames %} {%- if forloop.first == true -%} `{{ procedure }}` {%- elsif forloop.last == false -%} , `{{ procedure }}` {%- else -%} , and `{{ procedure }}` {%- endif -%} {% endfor %} procedure{% if ruleMapping.procedureNames.size > 1 %}s{% endif %}. {%- if ruleMapping.procedureNames.size > 1 %} Failed examples should be failed by *at least one* of these procedures. {%- endif %} The implementation is {% if ruleMapping.consistency == 'complete' %} fully {% else %} partially {% endif %} consistent with the {%- capture ruleUrl -%} /standards-guidelines/act/rules/{{ ruleMapping.ruleId }} {%- unless ruleMapping.ruleApproved -%} /proposed/ {%- endunless -%} {%- endcapture %} [{{ ruleMapping.ruleName | remove: '`' }}]({{ ruleUrl | relative_url }}) {% if ruleMapping.ruleApproved -%} WCAG 2 rule. {% else %} proposed rule. {%- endif %} {%- if coverage.covered == coverage.testCaseTotal %} It covers all {{ coverage.testCaseTotal }} examples. {%- else %} It covers {{ coverage.covered }} of the {{ coverage.testCaseTotal }} examples. {%- endif %} {%- if coverage.cantTell > 0 %} On {{ coverage.cantTell }} example{% if coverage.cantTell > 1 %}s{%endif%} the implementation cannot tell the outcome. This is often because of technical limitations in tools. {% endif %} {% if coverage.untested > 0 %} For {{ coverage.untested }} example{% if coverage.untested > 1 %}s{%endif%} no results were reported. This can happen when examples are newer then the test results. {% endif %} {% if ruleMapping.accessibilityRequirements.correct == false %} The implementation reports different success criteria as failed from what is expected by this rule. {% elsif ruleMapping.accessibilityRequirements.reported.size > 0 %} The implementation correctly reports which success criteria are failed by this rule. {% else %} The implementation correctly reports no success criteria are failed by this rule. {% endif %} See [understanding ACT consistency](../#understanding-act-consistency).  {% if ruleMapping.accessibilityRequirements %} 

|
|Success Criteria Expected | Reported |  {% if ruleMapping.accessibilityRequirements.expected.size > 0 %} 
{% for requirementKey in ruleMapping.accessibilityRequirements.expected %} 
-  {{ requirements[requirementKey].num }} {{ requirements[requirementKey].handle }}  {% endfor %}
 {% else %} None {% endif %}  |  {% if ruleMapping.accessibilityRequirements.reported.size > 0 %} 
{% for requirementKey in ruleMapping.accessibilityRequirements.reported %} 
-  {{ requirements[requirementKey].num }} {{ requirements[requirementKey].handle }}  {% endfor %}
 {% else %} None {% endif %}  | {% endif %} 

|Test Results  | {%- for procedureName in ruleMapping.procedureNames %}  {{ procedureName }} | {%- endfor %} 
|---|
| {%- for result in ruleMapping.testCaseResults %}  [{{ result.testCaseName }}]({{ result.testCaseUrl }}) {%- if ruleMapping.ruleApproved and result.testCaseApproved == false %} * {%- endif %}  | {%- for procedureResult in result.procedureResults %} {%- assign outcome = procedureResult.outcomes | uniq | join: ", " %}  {{ outcome | replace: "cantTell", "cannot tell" }} | {%- endfor %}  {%- endfor %}  {%- assign proposedCases = ruleMapping.testCaseResults | where: "testCaseApproved", false %} {%- if ruleMapping.ruleApproved == true and proposedCases.size > 0 %} 

 *: These examples are not yet approved for the rule. Results on these outcomes are not taken into consideration determining the consistency and coverage.  {%- endif %} {%- endif %} {%- endfor %}