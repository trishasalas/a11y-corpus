---
source: wai-arrm
path: content/tasks.md
type: general
---

{::nomarkdown}
{% include box.html type="start" title="Summary" class="" %}
{:/}

This page provides an approach to addressing accessibility requirements in WCAG as tasks for specific roles.

{::nomarkdown}
{% include box.html type="end" %}
{:/}

{::options toc_levels="2,3" /}
{::nomarkdown}
{% include toc.html type="start" title="Page Contents" %}
{:/}

- This will be replaced by an automatically generated TOC when using Markdown formatting.
{:toc}

{::nomarkdown}
{% include toc.html type="end" %}
{:/}

## Introduction

{::nomarkdown}
{% include box.html type="start" title="Important" icon="warning" %}
{:/}

This is not a definitive or complete list of accessibility tasks.

{::nomarkdown}
{% include box.html type="end" %}
{:/}

These tasks offer a starting point for a role-based approach to addressing Web Content Accessibility Guidelines ([WCAG](/standards-guidelines/wcag/)) 2.1 success criteria (SC). A later iteration will include the success criteria added in WCAG 2.2.

This information is also available to download as a [single CSV file]({{ "/content-assets/wai-arrm/arrm-all-tasks.csv" | relative_url }}).

{% include showhidebutton.html showtext="Show navigation" hidetext="Show tables full width, hide navigation" target=".sidenav" default="show" %}

## Images and Graphs

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "IMG-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>

## Semantic Structure

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "SEM-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>

## Input Modalities

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "INP-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>

## Form Interactions

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "FRM-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>

## CSS and Presentation

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "CSS-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>


## Navigation

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "NAV-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>


## Data Tables

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "TAB-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>


## Animation and Movement

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "ANM-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>


## Static Content

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "SCT-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>


## Dynamic Interactions

<table>
  <thead>
    <tr>
      <!-- Only include specific columns in the header - exclude: Starter List -->
      <th>ID</th>
      <th style="white-space:nowrap;">WCAG SC</th>
      <th>Task</th>
      <th>Primary Ownership</th>
      <th>Secondary Ownership</th>
      <th>Contributor</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.arrm.arrm-all-tasks %}
      <!-- Only display rows where 'Starter List' is not null or empty -->
      {% assign content_type = row["ID"] %}
      {% assign wcag_entry = site.data.wcag22.successcriteria | find: "num", row["WCAG SC"] %}
      {% if content_type contains "DYN-" %}
        <tr>
          <td style="white-space:nowrap;">{{ row["ID"] }}</td>
          <td style="white-space:nowrap;">
            {%- if wcag_entry -%}
              <a href="https://www.w3.org/WAI/WCAG22/Understanding/{{ wcag_entry.id }}">
            {%- endif -%}
            {{ row["WCAG SC"] }} ({{ row["Level"] }})
            {%- if wcag_entry -%}</a>{%- endif %}
          </td>
          <td>{{ row["Task"] }}</td>
          <td>{{ row["Primary Ownership"] }}</td>
          <td>{{ row["Secondary Ownership"] }}</td>
          <td>{{ row["Contributor"] }}</td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>