---
source: wcag-act-rules
path: _layouts/act_rule.html
type: act-rule
---

--- layout: standalone_resource --- 

This is {% if page.rule_meta.rule_type == "atomic" %}an {% else %}a {% endif -%} **{{ page.rule_meta.rule_type | capitalize }} rule** {%- if page.rule_meta.scs_tested %} to test {%- for sc in page.rule_meta.scs_tested %} **{{ sc.num }}: {{ sc.handle }} (Level {{ sc.level }})**{% if forloop.last == false %}, {% endif %} {%- endfor %} {%- endif %} {%- if page.rule_meta.composite_rules.size > 0 -%} . Its outcome is used in the following composite rule {%- if page.rule_meta.composite_rules.size > 1 -%} s {%- endif %}: {%- endif %}  {%- if page.rule_meta.composite_rules and page.rule_meta.composite_rules.size > 0 %} 
 {%- for compositeRule in page.rule_meta.composite_rules %} 
- [{{compositeRule[1] }}]({{
      '/standards-guidelines/act/rules/' | append: compositeRule[0] | append: '/proposed' | relative_url 
    }}) {%- endfor %} 
 {%- endif %}  {%- if page.deprecated %} 
## Deprecated
 {{ page.deprecated | markdownify }} {%- endif %} 
## Description
 {{ page.rule_meta.description | markdownify }} {{ content }} {%- assign ruleId = page.rule_meta.id %} {%- assign siteData = site.data.wcag-act-rules %} {%- if ruleId %} 
## Rule Versions
 {%- assign ruleVersions = siteData.rule-versions[ruleId] %} {% if ruleVersions %} 
 {%- for ruleVersion in ruleVersions %} {%- if ruleVersion.isoDate < ruleVersions[forloop.index].isoDate %}{% continue %}{% endif %} 
1.  {%- capture versionTitle %} {%- if ruleVersion.file contains 'proposed' %} Proposed version, {{ ruleVersion.w3cDate }} {%- elsif ruleVersion.file contains 'index' %} Latest version, {{ ruleVersion.w3cDate }} {%- else %} Previous version, {{ ruleVersion.w3cDate }} {%- endif %} {%- endcapture %} {%- if page.github.path contains ruleVersion.file %} {{ versionTitle }} {%- else %} [{{ versionTitle }}]({{
        '/standards-guidelines/act/rules/' | append: ruleVersion.url | relative_url
      }}) {%- endif %} {%- unless forloop.last %} {%- assign baseUrl = 'https://www.w3.org/WAI/standards-guidelines/act/rules/' %} {%- assign doc1 = baseUrl | append: ruleVersions[forloop.index].url | url_encode %} {%- assign doc2 = baseUrl | append: ruleVersions[forloop.index0].url | url_encode %} ([compare]({{ 'https://services.w3.org/htmldiff?doc1='
        | append: doc1 | append: '&doc2=' | append: doc2
      }})) {%- endunless %} {%- if ruleVersion.changes %}
 {%- for change in ruleVersion.changes %} 
  - {{ change }} {%- endfor %} 
{% endif %}  {%- endfor %} 
 {%- else %} 

This is the first version of this ACT rule. {%- endif %} {%- endif %} {%- if ruleId and page.github.path contains "/index.md" or page.github.path contains "/proposed.md" %} {%- assign implementations = siteData.act-implementations | sort: "name" %} {%- comment %}{% endcomment %} {%- capture implementationString %} {%- for implementation in implementations %} {%- assign report = siteData.implementations[implementation.uniqueKey] %} {%- assign ruleMapping = report.actRuleMapping | where: "ruleId", ruleId | first %} {%- if ruleMapping.consistency %} {{- implementation.uniqueKey }}, {%- endif %} {%- endfor %} {%- endcapture %} {%- assign implementationKeys = implementationString | split: "," | compact %} {%- unless page.deprecated %} 
## Implementations
 {%- if implementationKeys.size == 0 %} 

There are currently no known implementations for this rule. If you would like to contribute an implementation, please read the [ ACT Implementations page ]({{ '/standards-guidelines/act/implementations/' | relative_url }}) for details.  {%- else %} 

This section is not part of the official rule. It is populated dynamically and not accounted for in the change history or the last modified date.

| Implementation | Type | Consistency | Report |
|---|
| {%- for implementationKey in implementationKeys %} {%- assign report = siteData.implementations[implementationKey] %} {%- assign ruleMapping = report.actRuleMapping | where: "ruleId", ruleId | first %} {%- assign implementation = implementations | where: "uniqueKey", implementationKey | first %}  {{ implementation.name }} {%- if report.version %} {{ report.version }}{% else %} {{ implementation.version }}{% endif -%}  | {{ implementation.type }} | {% if ruleMapping.consistency == 'complete' %} Consistent {% else %} Partial {% endif %} | []({{
              '/standards-guidelines/act/implementations/'
                | append: implementation.uniqueKey
                | append: ) | {%- endfor %}  {%- endif %} {%- endunless %} {%- endif %} 
## Useful Links

- [ Github issues related to this rule ](https://github.com/act-rules/act-rules.github.io/issues?utf8=%E2%9C%93&q=is%3Aissue+is%3Aopen+{{ ruleId }}+)
- [ Open a new issue ](https://github.com/act-rules/act-rules.github.io/issues/new?title=%20[{{ ruleId }}]) {%- if page.rule_meta.original_file %} 
- [ Propose a change to the rule ](https://github.com/act-rules/act-rules.github.io/edit/develop/_rules/{{ page.rule_meta.original_file }}) {%- endif %}