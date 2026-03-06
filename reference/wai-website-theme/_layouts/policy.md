---
source: wai-website-theme
path: _layouts/policy.html
type: general
---

{%- assign pagelang = 'en' -%} {%- if page.lang -%} {%- assign pagelang = page.lang -%} {%- endif -%} {%- if pagelang == 'en' -%} {%- assign enpage = page -%} {%- else -%} {%- assign enpage=site.documents | where:"ref", page.ref | where: "lang", "en" | first -%} {%- unless enpage.ref -%} {%- assign enpage=site.pages | where:"ref", page.ref | where: "lang", "en" | first -%} {%- endunless -%} {%- endif -%} {%- assign englishpageurl = enpage.url %} {% assign translations=site.documents | where:"ref", page.ref | where_exp:"item", "item.lang != 'en'" | sort: 'lang' %} {%- unless translations[0].ref -%} {% assign translations=site.pages | where:"ref", page.ref | where_exp:"item", "item.lang != 'en'" | sort: 'lang' %} {%- endunless -%}  {%- assign timestamp = site.time | date: '%s%N' -%} {%- assign timestamp = '?' | append: timestamp -%} {%- include_cached head.html type="start" timestamp=timestamp -%} {%- if site.data.lang[pagelang].rtl -%}  W3C | {{ site.title | escape }} | {{ page.title | escape }} {%if page.doc-note-type == "archived" %}[{% include t.html t="Archived" %}]{% endif%}{%if page.doc-note-type == "draft" %}[{% include t.html t="Draft" %}]{% endif%} {%- else -%} {%if page.doc-note-type == "archived" %}[{% include t.html t="Archived" %}]{% endif%}{%if page.doc-note-type == "draft" %}[{% include t.html t="Draft" %}]{% endif%} {{ page.title | escape }} | {{ site.title | escape }} | W3C {%- endif -%} {% if page.ext_css %}{% endif %} {%- if page.inline_css %}{% endif -%} {%- capture seo -%} {%- seo title=false -%} {%- endcapture -%} {{- seo | replace: '', '' -}} {%- unless page.image -%}{%- if site.twitter.image -%}{% assign twimage = site.twitter.image -%}{%- else -%}{% assign twimage = '/assets/images/social-sharing-default.jpg' -%}{%- endif -%}  {%- endunless -%} {% include_cached head.html type="end" %}  {% include header.html translations=translations %}  {% include sidenav.html %} 
# {% include multilang-title.html title=page.country %}

**Last Updated**: {{page.last_updated | date: "%-d %B %Y" }}{%if page.updatemsg%} – {{page.updatemsg}}{%endif%} {% include toc.html type="start" title="Page Contents" %} 
 {% for p in page.policies %} {% for title in p.title limit: 1 %} {% assign policy-slug = title[1] | slugify %} {% endfor %} 
- [{% include multilang-policy-title.html title=p.title %}](#{{ policy-slug }}) {% endfor %} 
 {% include toc.html type="end" %} {% if page.relatedpages %}{% for r in page.relatedpages %}

Related page: [{{r.title}}]({{r.url}}){% endfor %}{% endif %} {% for p in page.policies %} {% for title in p.title limit: 1 %} {% assign policy-slug = title[1] | slugify %} {% endfor %} 
##  {% include multilang-policy-title.html title=p.title %} 
{% assign urlsize = p.url | size %} 
### Official law/policy page{% if urlsize > 1 %}s{% endif %}
 {% include multilang-list-policy-links.html title=p.title url=p.url external="true" wrap="h2" class="policy-heading" %} 
### Details

- Date enacted: {{p.enactdate}}
- Responsible {%if p.ministries.size == 1%}Entity (Agency, Ministry, etc.){%else%}Entities (Agencies, Ministries, etc.){%endif%}: 
 {% for m in p.ministries %}
  - {% include multilang-list.html title=m.title url=m.url external="true" %}{% endfor %} 

- Type: {{p.type}}
- Scope: {{p.scope}}
- Web only: {%if p.webonly == true %}yes{% else %}no{%endif%}
- WCAG Version Used: {{p.wcagver}} {% if p.standard %} {% unless p.standard == "None" or p.standard == "none" or p.standard == false %} {% if p.standard %} 
- Relevant Standard{%if p.standard.size > 1 %}s{%endif%}: 
 {% for d in p.standard %}
  - 
{% include multilang-list.html title=d.title url=d.url external="true" %}{%if d.desc %}{{d.desc}}{%endif%}{%endfor%} 
 {% endif %} {% endunless %} {% endif %} {% if p.documents %} 
- Relevant Documents: 
 {% for d in p.documents %}
  - 
{% include multilang-list.html title=d.title url=d.url external="true" %}{%if d.desc %}{{d.desc}}{%endif%}{%endfor%} 
 {% endif %} 
 {% endfor %} {% if page.disclaimer %} {% include box.html type="start" title="Disclaimer" %} {{ page.disclaimer }} {% include box.html type="end" %} {% endif %} {% include_cached backtotop.html lang=page.lang %}  {% include footer.html lang=pagelang %}