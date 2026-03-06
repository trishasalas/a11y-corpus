---
source: html-aria
path: results/implementation-results.html
type: general
---

Implementation Report
# Implementation Report

Last updated 19 August 2021

 Status of checks against the [ARIA in HTML](https://www.w3.org/TR/html-aria/) rules in the following implementations: 

- [W3C HTML checker](https://validator.w3.org/nu/)
- [ARC Toolkit](https://www.tpgi.com/arc-platform/arc-toolkit/)
- [IBM Accessibility Checker](https://www.ibm.com/able/toolkit/tools/#verification-tools)

## Conformance Checker Rule Implementations

 The following tables provide a breakdown of the implementation of the rules for ARIA attribute usage by HTML element by conformance checkers which actively refer to the ARIA in HTML specification. These conformance checkers have either implemented the rules of ARIA in HTML, or are in process of accepting implementation gaps, and rolling out updates. 

As of 06-26-2021 all features have been verified to have at least two implementations. There are no features at risk.

**Note:** IBM presently does not return errors/warnings when explicit roles are specified on elements which natively expose that role implicitly.

| Rules of ARIA attribute usage by HTML element   HTML element  | 

 Implicit ARIA semantics (explicitly assigning these in markup is *NOT RECOMMENDED*) | ARIA roles, states and properties which *MAY* be used  | Test Case | Implemented in [W3C Validator](https://validator.w3.org/nu/) | Implemented in [ARC Toolkit](https://www.tpgi.com/arc-platform/arc-toolkit/) | Implemented in [IBM Accessibility Checker](https://www.ibm.com/able/toolkit/tools/#verification-tools) |
|---|
| `a` with `href` | `role=link` | 

 Roles: `button`, `checkbox`, `menuitem`, `menuitemcheckbox`, `menuitemradio`, `option`, `radio`, `switch`, `tab` or `treeitem`

 DPub Roles: `doc-backlink`, `doc-biblioref`, `doc-glossref`, or `doc-noteref`

 Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles. 

| It is NOT RECOMMENDED to use `aria-disabled="true"` on an `a` element with an `href` attribute. If a link needs to be "disabled", remove the `href` attribute. | [test 1 - a-href](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/ahref-test.html)[test 2 - aria-disabled](https://w3c.github.io/html-aria/tests/ahref-aria-disabled.html) |  test 1 - **yes**test 2 - **yes** - [issue 1112](https://github.com/validator/validator/issues/1112) |  test 1 - **yes** - [issue 16](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/16)test 2 - **yes** - [issue 27](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/27) |  test 1 - **yes**test 2 - not yet implemented - [issue 358](https://github.com/IBMa/equal-access/issues/358) | `a` without `href` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [a-no-href](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/anohref-test.html) | **yes** | **yes** - [issue 17](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/17) | **yes** | `abbr` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [abbr](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/abbr-test.html) | **yes** | **yes** | **yes** | `address` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [address](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/address-test.html) | **yes** - [issue #637](https://github.com/validator/validator/issues/637) | **yes** | **yes** | `area` | `role=link` (with `href`) or no corresponding role (without `href`)  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `link` role.  | [area](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/area-test.html) | **yes** - note: same expectations for `area` with or without `href` | **yes** - note: same expectations for `area` with or without `href` | **yes** - note: same expectations for `area` with or without `href` | `article` | `role=article` | 

 Roles: `application`, `document`, `feed`, `main`, `none`, `presentation` or `region`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [article](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/article-test.html) | **yes** | **yes** | **yes** | `aside` | `role=complementary` | 

 Roles: `feed`, `none`, `note`, `presentation`, `region` or `search`. 

 DPub Roles: `doc-dedication`, `doc-example`, `doc-footnote`, `doc-pullquote`, `doc-tip`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [aside](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/aside-test.html) | **yes** | **yes** | **yes** | `audio` |  No corresponding role  | 

 Role: `application`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `application` role.  | [audio](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/audio-test.html) | **yes** | **yes** | **yes** |  autonomous custom element  |  Role exposed from author defined `ElementInternals`. Otherwise no corresponding role.  | 

If role defined by `ElementInternals`, **no `role`**.

 Otherwise, **any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [no declared elementInternals role](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/autonomouscustomelement-test.html) no test case for custom element with role declared via elementInternals | **yes** | **yes** | **yes** | `b` |  No corresponding role  | 

**Any**`role`

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [b](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/b-test.html) | **yes** | **yes** | **yes** | `base` |  No corresponding role  | **No `role` or `aria-*` attributes** | [base](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/base-test.html) | **yes** | **yes** | **yes** | `bdi` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [bdi](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/bdi-test.html) | **yes** | **yes** | **yes** | `bdo` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [bdo](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/bdo-test.html) | **yes** | **yes** | **yes** | `blockquote` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [blockquote](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/blockquote-test.html) | **yes** | **yes** | **yes** | `body` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `document` role.  | [body](https://w3c.github.io/html-aria/tests/body-head-test.html) | **yes** | **yes**- [issue 30](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/30) | **yes** | `br` |  No corresponding role  | 

 Roles: `presentation` or `none`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [br](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/br-test.html) | **yes**- [issue 1097](https://github.com/validator/validator/issues/1097) | **yes** - [pull request](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/pull/10) | **yes**- [issue 334](https://github.com/IBMa/equal-access/issues/334) | `button` | `role=button` | 

 Roles: `checkbox`, `link`, `menuitem`, `menuitemcheckbox`, `menuitemradio`, `option`, `radio`, `switch` or `tab`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [button](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/button-test.html) | **yes** - [issue #639](https://github.com/validator/validator/issues/639) | **yes** | **yes** | `canvas` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [canvas](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/canvas-test.html) | **yes** | **yes** | **yes** | `caption` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes  | [caption](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/caption-test.html) | **yes** - [issue #640](https://github.com/validator/validator/issues/640) | **yes** | **yes** | `cite` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [cite](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/cite-test.html) | **yes** | **yes** | **yes** | `code` |  No corresponding role  | 

**Any**`role`

|

|

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [code](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/code-test.html) | **yes** | **yes** | **yes** | `col` |  No corresponding role  | **No `role` or `aria-*` attributes** | [col](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/col-test.html) | **yes** - [issue #646](https://github.com/validator/validator/issues/646) | **yes** | **yes** | `colgroup` |  No corresponding role  | **No `role` or `aria-*` attributes** | [colgroup](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/colgroup-test.html) | **yes** - [issue #645](https://github.com/validator/validator/issues/645) | **yes** | **yes** | `data` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [data](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/data-test.html) | **yes** | **yes** | **yes** | `datalist` | `role=listbox` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `listbox` role.  | [datalist](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/datalist-test.html) | **yes** - [issue #653](https://github.com/validator/validator/issues/653) | **yes** | **yes** | `dd` | `role=definition` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `definition` role.  | [dd](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/dd-test.html) | **yes** - [issue #659](https://github.com/validator/validator/issues/659) | **yes** | **yes** | `del` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [del](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/del-test.html) | **yes** | **yes** | **yes** | `dfn` | `role=term` | **Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [dfn](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/dfn-test.html) | **yes**- [issue 1093](https://github.com/validator/validator/issues/1093) | **yes** | **yes** | `details` | `role=group` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `group` role.  | [details](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/details-test.html) | **yes** | **yes** | **yes** | `dialog` | `role=dialog` | 

 Role: `alertdialog`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `dialog` role.  | [dialog ](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/dialog-test.html) | **yes** | **yes** | **yes** | `div` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [div](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/div-test.html) | **yes** | **yes** | **yes** | `dl` |  No corresponding role  | 

 Roles: `group`, `list`, `presentation` or `none`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [dl](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/dl-test.html) | **yes** - [issue 671](https://github.com/validator/validator/issues/671) | **yes** | **yes** | `dt` | `role=term` | 

 Role: `listitem`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [dt](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/ruby-test.html) | **yes** - [issue 672](https://github.com/validator/validator/issues/672) | **yes**- [issue 18](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/18) | **yes** | `em` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [em](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/em-test.html) | **yes** | **yes** | **yes** | `embed` |  No corresponding role  | 

 Roles: `application`, `document`, `img`, `presentation` or `none`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [embed](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/embed-test.html) | **yes** | **yes** | **yes** | `fieldset` | `role=group` | 

 Roles: `none`, `presentation` or `radiogroup`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [fieldset](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/fieldset-test.html) | **yes** - [issue 674](https://github.com/validator/validator/issues/674) | **yes** | **yes** - [issue 333](https://github.com/IBMa/equal-access/issues/333) | `figcaption` |  No corresponding role  | 

 Roles: `group`, `presentation` or `none`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [figcaption](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/figcaption-test.html) | **yes** - [issue 673](https://github.com/validator/validator/issues/673) | **yes** | **yes** | `figure` | `role=figure` | 

 If the `figure` has no `figcaption` descendant: **Any**`role`

 If the `figure` has a `figcaption` descendant: **No `role`**. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  |  test 1 - [figure no figcaption](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/figurenofigcaption-test.html) test 2 - [figure with figcaption](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/figurewithfigcaption-test.html) | **yes**- [issue 1108](https://github.com/validator/validator/issues/1108) | **yes**- [issue 21](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/21) | **yes**- [issue 335](https://github.com/IBMa/equal-access/issues/335) | `footer` |  If not a descendant of an `article`, `aside`, `main`, `nav` or `section` element, or an element with `role=article`, `complementary`, `main`, `navigation` or `region` then `role=contentinfo`. Otherwise no corresponding role.  | 

 Roles: `group`, `none` or `presentation`. 

 DPub Roles: `doc-footnote`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [footer](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/footer-test.html) | **yes** | **yes** | **yes** | `form` |  If the `form` element has an accessible name: `role=form`. Otherwise, no corresponding role.  | 

 Roles: `search`, `none` or `presentation`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [form](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/form-test.html) | **yes** | **yes** | **yes** |  form-associated custom element  |  Role exposed from author defined `ElementInternals`. Otherwise no corresponding role.  | 

If role defined by `ElementInternals`, **no `role`**.

Otherwise, form-related roles: `button`, `checkbox`, `combobox`, `group`, `listbox`, `progressbar`, `radio`, `radiogroup`, `searchbox`, `slider`, `spinbutton`, `switch` or `textbox`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | cannot be tested at this time | cannot be tested at this time | cannot be tested at this time | cannot be tested at this time | `h1 to h6` | `role=heading`, with the `aria-level` = positive integer.  | 

 Roles: `none`, `presentation` or `tab`. 

 DPub Role: `doc-subtitle`

 Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | 

- [`<h1>`](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/h1-test.html)
- `[<h2>](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/h2-test.html)`
- `[<h3>](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/h3-test.html)`
- `[<h4>](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/h4-test.html)`
- `[<h5>](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/h5-test.html)`
- `[<h6>](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/h6-test.html)`[](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/h6-test.html)

|
| | **yes** | **yes** | **yes** | `head` |  No corresponding role  | **No `role` or `aria-*` attributes** | [head](https://w3c.github.io/html-aria/tests/body-head-test.html) | **yes** | **yes** | **yes** | `header` |  If not a descendant of an `article`, `aside`, `main`, `nav` or `section` element, or an element with `role=article`, `complementary`, `main`, `navigation` or `region` then `role=banner`. Otherwise no corresponding role  | 

 Roles: `group`, `none` or `presentation`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [header](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/header-test.html) | **yes** | **yes** | **yes** | `hgroup` | No corresponding role | 

**Any**`role`.

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [hgroup](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/hgroup-test.html) | **yes** | **yes** | **yes**- [issue 336](https://github.com/IBMa/equal-access/issues/336) | `hr` | `role=separator` | 

 Roles: `none` or `presentation`. 

 DPub Role: `doc-pagebreak`

|

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `separator` role.  | [hr](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/hr-test.html) | **yes** | **yes** | **yes** | `html` | `role=document` | **No `role` or `aria-*` attributes** | [html](https://w3c.github.io/html-aria/tests/body-head-test.html) | **yes** | **yes**- [issue 30](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/30) | **yes** | `i` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [i](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/i-test.html) | **yes** | **yes** | **yes** | `iframe` |  No corresponding role  | 

 Roles: `application`, `document`, `img`, `none` or `presentation`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [iframe](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/iframe-test.html) | **yes** | **yes** | **yes** | `img` with `alt="some text"` | `role=img` | 

 Roles: `button`, `checkbox`, `link`, `menuitem`, `menuitemcheckbox`, `menuitemradio`, `option`, `progressbar`, `scrollbar`, `separator`, `slider`, `switch`, `tab` or `treeitem`

 DPub Role: `doc-cover`. 

|

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [img with alt="some text"](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/img-test.html) | **yes** | **yes** |  not yet implemented -  allows any role except `presentation` or `none` - [issue 392](https://github.com/IBMa/equal-access/issues/392) | `img` with `alt=""` | `role=presentation` | **No `role` or `aria-*` attributes** except `aria-hidden="true"`.  | [`img` with `alt=""`](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/img-emptyalt-noARIA-test.html) | **yes** - [issue 1137](https://github.com/validator/validator/issues/1137) | **yes** - [issue 36](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/36) |  partial implementation - does not flag `role=none`, `presentation` as invalid - [issue 391](https://github.com/IBMa/equal-access/issues/391) | `img` without `alt` attribute  | `role=img` | 

 If no author-defined accessible name is provided by other methods: **No `role`**, and **no `aria-*` attributes** except `aria-hidden`. 

| Otherwise, if the `img` has an author defined accessible name, see `img alt="some text"`.  | [img no alt](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/img-noalt-test.html) | **yes** | **yes** - [issue 36](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/36) | **yes** | `input type=button` | `role=button` | 

 Roles: `link`, `menuitem`, `menuitemcheckbox`, `menuitemradio`, `option`, `radio`, `switch` or `tab`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [type=button](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-button-test.html) | **yes** | **yes** | **yes** | `input type=checkbox` | 

`role=checkbox` | 

 Roles: `menuitemcheckbox`, `option` or `switch`; `button` if used with `aria-pressed`. 

 Authors *SHOULD NOT* use the `aria-checked` attribute on `input type=checkbox` elements. 

 Otherwise, any global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles. 

|**Note:** the HTML `checked` attribute may be used instead of the `aria-checked` attribute for `menuitemcheckbox`, `option` or `switch` when used on `type=checkbox`.  |  test 1: [type=checkbox](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-checkbox-test.html)test 2: see [`aria-checked` test](#att-checked) | **yes**- [issue 1109](https://github.com/validator/validator/issues/1109) | **yes**- [issue 24](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/24) | **yes** - [issue 337](https://github.com/IBMa/equal-access/issues/337) | `input type=color` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes  | [type=color](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-color-test.html) | **yes** | **yes** | **yes** | `input type=date` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=date](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-date-test.html) | **yes** | **yes** | **yes** | `input type=datetime-local` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=datetime-local](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-datetime-test.html) | **yes** | **yes** | **yes** - [issue 341](https://github.com/IBMa/equal-access/issues/341) | `input type=email` with no `list` attribute  | `role=textbox` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=email](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Email-test.html) | **yes** | **yes** | **yes** | `input type=file` |  No corresponding role  | 

**No `role`**

|

| Global `aria-*` attributes  | [type=file](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-File-test.html) | **yes** | **yes** | **yes** | `input type=hidden` |  No corresponding role  | **No `role` or `aria-*` attributes** | [type=hidden](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Hidden-test.html) | **yes** - [issue 679](https://github.com/validator/validator/issues/679) | **yes** | not implemented- [issue 338](https://github.com/IBMa/equal-access/issues/338) | `input type=image` | `role=button` | 

 Roles: `link`, `menuitem`, `menuitemcheckbox`, `menuitemradio`, `radio` or `switch`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [type=image](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Image-test.html) | **yes** | **yes** | **yes** | `input type=month` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=month](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Month-test.html) | **yes** | **yes** | **yes** | `input type=number` | `role=spinbutton` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `spinbutton` role.  | [type=number](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Number-test.html) | **yes** | **yes** | **yes** | `input type=password` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=password](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Password-test.html) | **yes** | **yes**- [issue 22](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/22) | **yes** | `input type=radio` | `role=radio` | 

 Role: `menuitemradio`

 Authors *SHOULD NOT* use the `aria-checked` attribute on `input type=radio` elements. 

 Otherwise, any global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles. 

|**Note:** the HTML `checked` attribute may be used instead of the `aria-checked` attribute for `menuitemradio` when used on `type=radio`.  | test 1: [type=radio](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Radio-test.html)test 2: see [`aria-checked` test](#att-checked) | **yes**- [issue 1109](https://github.com/validator/validator/issues/1109) | **yes** - [issue 24](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/24) | **yes** | `input type=range` | `role=slider` | 

**No `role`**

 Authors *SHOULD NOT* use the `aria-valuemax` or `aria-valuemin` attributes on`input type=range` elements. 

| Otherwise, any global `aria-*` attributes and any other `aria-*` attributes applicable to the `slider` role.  | [type=range](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Range-test.html) | **yes** | **yes** | **yes** | `input type=reset` | `role=button` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `button` role.  | [type=reset](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Reset-test.html) | **yes** | **yes** | **yes** | `input type=search`, with no`list` attribute  | `role=searchbox` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `searchbox` role.  | [type=search](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Search-test.html) | **yes** | **yes** | **yes** | `input type=submit` | `role=button` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `button` role.  | [type=submit](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Submit-test.html) | **yes** | **yes** | **yes** | `input type=tel`, with no `list` attribute  | `role=textbox` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=tel](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Tel-test.html) | **yes** | **yes** | **yes** | `input type=text` or with a missing or invalid `type`, with no `list` attribute  | `role=textbox` | 

 Roles: `combobox`, `searchbox` or `spinbutton`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [type=text](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Text-test.html) | **yes** | **yes** | **yes** | `input type=text`, `search`, `tel`, `url`, `email`, or with a missing or invalid `type`, **with a `list` attribute** | `role=combobox` | 

**No `role`**

 Authors *SHOULD NOT* use the `aria-haspopup` attribute on the indicated `input`s with a `list` attribute. 

 Otherwise, any global `aria-*` attributes and any other `aria-*` attributes applicable to the `combobox` role.  | 

- [search+list](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-search-test-list.html)
- [text+list](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Text-test-list.html)
- [url+list](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-url-test-list.html)
- [email+list](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-email-test-list.html)
- [NoType+list](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-NoType--test-list.html)

| | **yes** - [issue #1117](https://github.com/validator/validator/issues/1117) | **yes** - [issue #39](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/39) | partial implementation (does not warn about aria-haspopup use) [issue #357](https://github.com/IBMa/equal-access/issues/357) | `input type=time` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=time](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Time-test.html) | **yes** | **yes** | **yes** | `input type=url` with no `list` attribute  | `role=textbox` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=url](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/input-Url-test.html) | **yes** | **yes** | **yes** | `input type=week` |  No corresponding role  | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [type=week | **yes** | **yes** | **yes** | `ins` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [ins](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/ins-del-test.html) | **yes** | **yes** | **yes** | `kbd` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [kbd](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/kbd-test.html) | **yes** | **yes** | **yes** | `label` |  No corresponding role  | 

**No `role`**

| global `aria-*` attributes  | [label](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/label-test.html) | **yes** | **yes** | **yes** | `legend` |  No corresponding role  | 

**No `role`**

| global `aria-*` attributes  | [legend](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/legend-test.html) | **yes** | **yes** | **yes** | `li` | `role=listitem` | 

 Roles: `menuitem`, `menuitemcheckbox`, `menuitemradio`, `option`, `none`, `presentation`, `radio`, `separator`, `tab` or `treeitem`

 DPub Roles: `doc-biblioentry`, `doc-endnote`. 

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [li](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/li-test.html) | **yes** | **yes** | **yes** | `link` |  No corresponding role  | **No `role` or `aria-*` attributes** | [link](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/link-test.html) | **yes** | **yes** | **yes** | `main` | `role=main` | 

**No `role`**

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the `main` role.  | [main](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/main-test.html) | **yes** | **yes** | **yes** | `map` |  No corresponding role  | **No `role` or `aria-*` attributes** | [map](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/map-test.html) | **yes** | **yes** | **yes** | `math` | `role=math` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `math` role.  | [math](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/math-test.html) | **yes** | **yes** | **yes** | `mark` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [mark](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/mark-test.html) | **yes** | **yes** | **yes** | `menu` | `role=list` | 

 Roles: `directory`, `group`, `listbox`, `menu`, `menubar`, `none`, `presentation`, `radiogroup`, `tablist`, `toolbar` or `tree`. 

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [menu](https://w3c.github.io/html-aria/tests/menu-test.html) | **yes** | **yes** | **yes**- [issue 339](https://github.com/IBMa/equal-access/issues/339) | `meta` |  No corresponding role  | **No `role` or `aria-*` attributes** | [meta](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/meta-test.html) | **yes** | **yes** | **yes** | `meter` |  No corresponding role  | 

**No `role`**

 Authors SHOULD NOT use the [`aria-valuemax`](#att-max) or [`aria-valuemin`](#att-min) attributes on `meter` elements. 

| Otherwise, any global `aria-*` attributes.  | [meter](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/meter-test.html) | **yes** | **yes** | **yes** | `nav` | `role=navigation` | 

 Roles: `menu`, `menubar` or `tablist`. 

 DPub Roles: `doc-index`, `doc-pagelist`, `doc-toc`. 

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [nav](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/nav-test.html) | **yes**- [issue 1110](https://github.com/validator/validator/issues/1110) | **yes**- [issue 25](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/25) | **yes**- [issue 342](https://github.com/IBMa/equal-access/issues/342) | `noscript` |  No corresponding role  | **No `role` or `aria-*` attributes** | [noscript](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/noscript-test.html) | **yes** | **yes** | **yes** - [issue 340 (results are browser dependent)](https://github.com/IBMa/equal-access/issues/340) | `object` |  No corresponding role  | 

 Roles: `application`, `document` or `img`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [object](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/object-test.html) | **yes** | **yes** | **yes** | `ol` | `role=list` | 

 Roles: `directory`, `group`, `listbox`, `menu`, `menubar`, `none`, `presentation`, `radiogroup`, `tablist`, `toolbar` or `tree`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [ol](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/ol-test.html) | **yes** | **yes** | **yes** | `optgroup` | `role=group` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `group` role.  | [optgroup](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/optgroup-test.html) | **yes** | **yes** | **yes** | `option` element that is in a list of options or that represents a suggestion in a `datalist` | `role=option` | 

**No `role`**

 Authors *SHOULD NOT* use the `aria-selected` attribute on the `option` element. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `option` role.  | test 1: [option](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/option-test.html) test 2: [option aria-selected](https://w3c.github.io/html-aria/tests/option-aria-select.html) |  test 1: **yes** test 2: **yes** - [issue 1111](https://github.com/validator/validator/issues/1111) |  test 1: **yes** test 2: **yes** - [issue 26](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/26) |  test 1: **yes** - [issue 343](https://github.com/IBMa/equal-access/issues/343) test 2: not yet implemented- [issue 344](https://github.com/IBMa/equal-access/issues/344) | `output` | `role=status` | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [output](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/output-test.html) | **yes** | **yes** | **yes** | `p` |  No corresponding role  | 

**Any**`role`

|
|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [p](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/p-test.html) | **yes** | **yes** | **yes** | `param` |  No corresponding role  | **No `role` or `aria-*` attributes** | [param](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/param-test.html) | **yes** | **yes** | **yes** | `picture` |  No corresponding role  | **No `role` or `aria-*` attributes** | [picture](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/picture-test.html) | **yes** | **yes** | **yes** | `pre` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [pre](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/pre-test.html) | **yes** | **yes** | **yes** | `progress` | `role=progressbar` | 

**No `role`**

 Authors SHOULD NOT use the [`aria-valuemax`](#att-max) attribute on `progress` elements. 

| Global `aria-*` attributes and any other `aria-*` attributes applicable to the `progressbar` role.  | [progress](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/progress-test.html) | **yes** | **yes** | **yes** | `q` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [q](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/q-test.html) | **yes** | **yes** | **yes** | `rp` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [rp](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/rp-test.html) | **yes** | **yes** | **yes** | `rt` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [rt](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/rt-test.html) | **yes** | **yes** | **yes** | `ruby` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [ruby](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/ruby-test.html) | **yes** | **yes** | **yes** | `s` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [s](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/s-test.html) | **yes** | **yes** | **yes** | `samp` |  No corresponding role  | 

**Any**`role`

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [samp](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/samp-test.html) | **yes** | **yes** | **yes** | `script` |  No corresponding role  | **No `role` or `aria-*` attributes** | [script](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/script-test.html) | **yes** | **yes** | **yes** | `section` | `role=region` if the `section` element has an accessible name. Otherwise, no corresponding role.  | 

 Roles: `alert`, `alertdialog`, `application`, `banner`, `complementary`, `contentinfo`, `dialog`, `document`, `feed`, `log`, `main`, `marquee`, `navigation`, `none`, `note`, `presentation`, `search`, `status` or `tabpanel`

 DPub Roles: `doc-abstract`, `doc-acknowledgments`, `doc-afterword`, `doc-appendix`, `doc-bibliography`, `doc-chapter`, `doc-colophon`, `doc-conclusion`, `doc-credit`, `doc-credits`, `doc-dedication`, `doc-endnotes`, `doc-epigraph`, `doc-epilogue`, `doc-errata`, `doc-example`, `doc-foreword`, `doc-glossary`, `doc-index`, `doc-introduction`, `doc-notice`, `doc-pagelist`, `doc-part`, `doc-preface`, `doc-prologue`, `doc-pullquote`, `doc-qna`, `doc-toc`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [section](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/section-test.html) | **yes** | **yes** | **yes** | `select` (with NO `multiple` attribute and NO `size` attribute having value greater than `1`)  | `role=combobox` | 

 Role: `menu`

Authors *SHOULD NOT* use the `aria-multiselectable` attribute on a `select` element.

| Otherwise, any global `aria-*` attributes and any other `aria-*` attributes applicable to the `combobox` or `menu` role.  |  test 1 - [select w/out multiple](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/select-test.html) test 2 - [aria-multiselectable](https://w3c.github.io/html-aria/tests/select-multiselectable.html) |  test 1 - **yes** test 2 - not yet implemented- [issue 1094](https://github.com/validator/validator/issues/1094) |  test 1 - **yes** test 2 - **yes** |  test 1 - **yes** test 2 - **yes** | `select` (with a `multiple` attribute or a `size` attribute having value greater than `1`)  | `role=listbox` | 

**No `role`**

Authors *SHOULD NOT* use the `aria-multiselectable` attribute on a `select` element.

|
| Otherwise, any global `aria-*` attributes and any other `aria-*` attributes applicable to the `listbox` role.  |  test 1 - [select w/multiple](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/select-2-test.html) test 2 - [aria-multiselectable](https://w3c.github.io/html-aria/tests/select-multiselectable.html) |  test 1 - **yes** test 2 - **yes**- [issue 1094](https://github.com/validator/validator/issues/1094) | test 1 - **yes** - [issue 31](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/31) test 2 - **yes** |  test 1 - **yes** test 2 - not yet implemented - [issue 345](https://github.com/IBMa/equal-access/issues/345) | `slot` | No corresponding role | **No `role` or `aria-*` attributes** | A `slot` element is not exposed in browsers. | - | - | - | `small` |  No corresponding role  | 

**Any**`role`

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [small](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/small-test.html) | **yes** | **yes** | **yes** | `source` |  No corresponding role  | **No `role` or `aria-*` attributes** | [source](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/source-test.html) | **yes** | **yes** | **yes** | `span` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [span](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/span-test.html) | **yes** | **yes** | **yes** | `strong` |  No corresponding role  | 

**Any**`role`

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [strong](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/strong-test.html) | **yes** | **yes** | **yes** | `style` |  No corresponding role  | **No `role` or `aria-*` attributes** | [style](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/style-test.html) | **yes** | **yes** | **yes** | `SVG` | `role=graphics-document` as defined by SVG AAM  | 

**Any Role**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [svg](https://w3c.github.io/html-aria/tests/svg-test.html) | **yes**- [issue 1096](https://github.com/validator/validator/issues/1096) | **yes**- [pull request](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/pull/11) | **yes**- [issue 346](https://github.com/IBMa/equal-access/issues/346) | `sub` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [sub](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/sub-test.html) | **yes** | **yes** | **yes** | `summary` | `role=button` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `button` role.  | [summary](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/summary-test.html) | **yes** | **yes**- [issue 32](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/32) | **yes** | `sup` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [sup](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/sup-test.html) | **yes** | **yes** | **yes** | `table` | `role=table` | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [table](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/table-test.html) | **yes** | **yes** | **yes** | `tbody` | `role=rowgroup` | 

**Any**`role`

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [tbody](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/tbody-test.html) | **yes** | **yes** | **yes** | `template` |  No corresponding role  | **No `role` or `aria-*` attributes** | [template](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/template-test.html) | **yes** | **yes** | **yes** | `textarea` | `role=textbox` | 

**No `role`**

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `textbox` role.  | [textarea](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/textarea-test.html) | **yes** | **yes** | **yes** | `tfoot` | `role=rowgroup` | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [tfoot](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/tfoot-test.html) | **yes** | **yes** | **yes** | `thead` | `role=rowgroup` | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [thead](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/thead-test.html) | **yes** | **yes** | **yes** | `time` |  No corresponding role  | 

**Any**`role`

|
| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [time](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/time-test.html) | **yes** | **yes** | **yes** | `title` |  No corresponding role  | **No `role` or `aria-*` attributes** | [title](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/title-test.html) | **yes** | **yes** | **yes** | `td` | 

`role=cell` if the ancestor `table` element is exposed as a `role=table`. 

`role=gridcell` if the ancestor `table` element is exposed as a `role=grid` or `treegrid`. 

[No corresponding role]() if the ancestor `table` element is not exposed as a `role=table`, `grid` or `treegrid`.  | 

**No `role`** if the ancestor `table` element has `role=table`, `grid`, or `treegrid`; otherwise **any**`role`. 

 Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | 

- [test 1: td - no role](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/td-test.html)
- [test 2 - no role in role=table](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/td-table-test.html)
- [test 3 - no role in role=grid](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/td-grid-test.html)
- [test 4 - no role in role=treegrid](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/td-treegrid-test.html)
- [test 5: td - any role](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/td-any-test.html)
 | **yes** - [issue 1125](https://github.com/validator/validator/issues/1125) | 

- 
test 1 - **yes**- [issue 38](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/38)
- test 2 - **yes**
- test 3 - **yes**
- test 4 - **yes**
- test 5 - **yes**
 | 

- 
test 1 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 2 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 3 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 4 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- test 5 - **yes**

| | `th` | 

`role=columnheader`, `rowheader` or `cell` if the ancestor `table` element is exposed as a `role=table`. 

`role=columnheader`, `rowheader` or `gridcell` if the ancestor `table` element is exposed as a `role=grid` or `treegrid`. 

[No corresponding role]() if the ancestor `table` element is not exposed as a `role=table`, `grid` or `treegrid`.  | 

**No `role`** if the ancestor `table` element has `role=table`, `grid`, or `treegrid`; otherwise **any**`role`. 

 Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | 

- [test 1: th - no role](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/th-test.html)
- [test 2 - no role in role=table](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/th-table-test.html)
- [test 3 - no role in role=grid](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/th-grid-test.html)
- [test 4 - no role in role=treegrid](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/th-treegrid-test.html)
- [test 5: th - any role](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/th-any-test.html)
 | 

- 
test 1 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- 
test 2 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- 
test 3 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- 
test 4 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- test 5 - **yes**
 | 

- 
test 1 - **yes**- [issue 38](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/38)
- test 2 - **yes**
- test 3 - **yes**
- test 4 - **yes**
- test 5 - **yes**
 | 

- 
test 1 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 2 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 3 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 4 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- test 5 - **yes**

| | `tr` | `role=row` | 

**No `role`** if the ancestor `table` element has `role=table`, `grid`, or `treegrid`; otherwise **any**`role`. 

 Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | 

- [test 1: tr - no role](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/tr-test.html)
- [test 2 - no role in role=table](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/tr-table-test.html)
- [test 3 - no role in role=grid](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/tr-grid-test.html)
- [test 4 - no role in role=treegrid](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/tr-treegrid-test.html)
- [test 5: tr - any role](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/tr-any-test.html)
 | 

- 
test 1 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- 
test 2 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- 
test 3 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- 
test 4 - not yet implemented - [issue 1125](https://github.com/validator/validator/issues/1125)
- test 5 - **yes**
 | 

- 
test 1 - **yes**- [issue 38](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/38)
- test 2 - **yes**
- test 3 - **yes**
- test 4 - **yes**
- test 5 - **yes**
 | 

- 
test 1 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 2 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 3 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- 
test 4 - not yet implemented - [issue 372](https://github.com/IBMa/equal-access/issues/372)
- test 5 - **yes**

|
| | `track` |  No corresponding role  | **No `role` or `aria-*` attributes** | [track](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/track-test.html) | **yes** | **yes** | **yes** | `u` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [u](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/u-test.html) | **yes** | **yes** | **yes** | `ul` | `role=list` | 

 Roles: `directory`, `group`, `listbox`, `menu`, `menubar`, `none`, `presentation`, `radiogroup`, `tablist`, `toolbar` or `tree`. 

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [ul](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/ul-test.html) | **yes** | **yes** | **yes** | `var` |  No corresponding role  | 

**Any**`role`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  | [var](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/var-test.html) | **yes** | **yes** | **yes** | `video` |  No corresponding role  | 

 Role: `application`

| Global `aria-*` attributes and any `aria-*` attributes applicable to the `application` role.  | [video](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/video-test.html) | **yes** | **yes** | **yes** | `wbr` |  No corresponding role  | 

**Any**`role`

 Global `aria-*` attributes and any `aria-*` attributes applicable to the allowed roles.  NOTE: these rules will be updated in the next version of ARIA in HTML  | [wbr](https://thepaciellogroup.github.io/aria-test-builder/dist/testcases/wbr-test.html) | **yes** | **yes** | **yes** |

| Rules of ARIA attribute usage by HTML feature   HTML feature  | 

 Implicit ARIA semantics  |  HTML feature and `aria-*` attribute author guidance  | Test Case | Implemented in [W3C Validator](https://validator.w3.org/nu/) | Implemented in [ARC Toolkit](https://www.tpgi.com/arc-platform/arc-toolkit/) | Implemented in [IBM Accessibility Checker](https://www.ibm.com/able/toolkit/tools/#verification-tools) |
|---|
|  Any element where the `checked` attribute is allowed  | `aria-checked="true"` | 

 Use the `checked` attribute on any element that is allowed the `checked` attribute in HTML. 

 Authors *SHOULD NOT* use the `aria-checked` attribute on any element where the checkedness of the element can be in opposition to the current value of the `aria-checked` attribute. 

| Authors *MAY* use the `aria-checked` attribute on any other element with a WAI-ARIA role which allows the attribute.  | [checked (2 tests)](https://w3c.github.io/html-aria/tests/checked-test.html) | **yes**- [issue 1122](https://github.com/validator/validator/issues/1122) | **yes**- [issue 28](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/28) | not yet implemented- [issue 347](https://github.com/IBMa/equal-access/issues/347) |  Any element where the `disabled` attribute is allowed, including `option disabled` and `optgroup disabled` | `aria-disabled="true"` | 

 Use the `disabled` attribute on any element that is allowed the `disabled` attribute in HTML. 

 Authors *MAY* use the `aria-disabled` attribute on any element that is allowed the `disabled` attribute in HTML, or any element with a WAI-ARIA role which allows the `aria-disabled` attribute. 

 Authors *SHOULD NOT* use `aria-disabled="true"` on any element which also has a `disabled` attribute. 

| Authors *MUST NOT* use `aria-disabled="false"` on any element which also has a `disabled` attribute.  | [disabled (3 tests)](https://w3c.github.io/html-aria/tests/disabled-test.html) | **yes**- [issue 1106](https://github.com/validator/validator/issues/1106) | **yes**- [issue 20](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/20) | partial implementation: passes tests 1 & 3 (of 3)- [issue 348](https://github.com/IBMa/equal-access/issues/348) |  Any element with a `hidden` attribute  | `aria-hidden="true"` | 

 Authors MAY use the `aria-hidden` attribute on any HTML element that allows global `aria-*` attributes, with the following exceptions: 

 Authors SHOULD NOT use the `aria-hidden="true"` attribute on any element which also has a `hidden` attribute.  | 

- [test 1](https://w3c.github.io/html-aria/tests/aria-hidden-invalid-element-test.html)
- [test 2](https://w3c.github.io/html-aria/tests/aria-hidden-all-elements.html)
- [test 3](https://w3c.github.io/html-aria/tests/aria-hidden-and-hidden.html)
 | 

- test 1 - **yes** - [issue 1115](https://github.com/validator/validator/issues/1115)
- test 2 - **yes**
- test 3 - **yes** with exception: `math` reported as not allowing `aria-hidden` - [issue 1114](https://github.com/validator/validator/issues/1114)

 | **yes** - [issue 29](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/29) | 

- test 1 - partial implementation. does not flag errors for `input type=hidden`, `noscript`, `script`, `slot`, `template`
- test 2 - **yes**
- test 3 - not implemented

|[issue 350](https://github.com/IBMa/equal-access/issues/350) and [issue 349](https://github.com/IBMa/equal-access/issues/349) |  Any element where the `placeholder` attribute is allowed  | `aria-placeholder="..."` | 

 Use the `placeholder` attribute on any element that is allowed the `placeholder` attribute in HTML. 

 Authors *MAY* use the `aria-placeholder` attribute on any element that is allowed the `placeholder` attribute in HTML, or any element with a WAI-ARIA role which allows the `aria-placeholder` attribute. 

| Authors *MUST NOT* use the `aria-placeholder` attribute on any element which also has a `placeholder` attribute.  | [placeholder (2 tests)](https://w3c.github.io/html-aria/tests/placeholder-test.html) | **yes**- [issue 1098](https://github.com/validator/validator/issues/1098) | **yes** - [issue 12](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/12) | partial implementation  test 1 - throws errors for 4 of 8 inputs with `aria-placeholder` - [issue 351](https://github.com/IBMa/equal-access/issues/351). test 2 - properly throws errors for all 8 inputs. |  Any element where the `max` attribute is allowed: meter, progress, and input.  | `aria-valuemax="..."` | 

 Use the `max` attribute on any element that is allowed the `max` attribute in HTML. 

 Authors MAY use the `aria-valuemax` attribute on any other element with a WAI-ARIA role which allows the attribute. 

 Authors SHOULD NOT use `aria-valuemax` on any element which allows the `max` attribute. Use the `max` attribute instead. 

| Authors MUST NOT use `aria-valuemax` on any element which also has a `max` attribute, even if the values of each attribute match.  | [aria-valuemax (2 tests)](https://w3c.github.io/html-aria/tests/max-test.html) | **yes** - [issue 1119](https://github.com/validator/validator/issues/1119) | **yes**- [issue 34](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/34) | **yes** with 3 exceptions- flags error for all but `type=number`, `type=range` and `progress`- [issue 359](https://github.com/IBMa/equal-access/issues/359) |  Any element where the `min` attribute is allowed: meter, and input.  | `aria-valuemin="..."` | 

 Use the `min` attribute on any element that is allowed the `min` attribute in HTML. 

 Authors MAY use the `aria-valuemin` attribute on any other element with a WAI-ARIA role which allows the attribute. 

 Authors SHOULD NOT use `aria-valuemin` on any element which allows the `min` attribute. Use the `min` attribute instead. 

| Authors MUST NOT use `aria-valuemin` on any element which also has a `min` attribute, even if the values of each attribute match.  | [aria-valuemin (2 tests)](https://w3c.github.io/html-aria/tests/min-test.html) | **yes**- [issue 1120](https://github.com/validator/validator/issues/1120) | **yes** - [issue 35](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/35) | **yes** with 2 exceptions - flags error for all but type=number, and type=range  - [issue 360](https://github.com/IBMa/equal-access/issues/360) |  Any `input` element which allows the `readonly` attribute, or form-associated custom element which allows the `readonly` attribute.  | `aria-readonly="true"` | 

 Use the `readonly` attribute on any element that is allowed the `readonly` attribute in HTML. 

 Authors *MAY* use the `aria-readonly` attribute on any element with a WAI-ARIA role which allows the `aria-readonly` attribute. 

 Authors *SHOULD NOT* use the `aria-readonly="true"` on any element which also has a `readonly` attribute. 

| Authors *MUST NOT* use `aria-readonly="false"` on any element which also has a `readonly` attribute.  | [input[readonly] (2 tests)](https://w3c.github.io/html-aria/tests/readonly-test.html)**Note:** no test for faces readonly. | **yes**sufficiently implemented - marks all use of `aria-readonly` on tested inputs as not allowed. | **yes** - [issue 13](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/13) | partially implemented test 1 - flags `input type=password, date, month, week, time` as invalid use of `aria-readonly` - [issue 352](https://github.com/IBMa/equal-access/issues/352) test 2 - **yes** | 

 Element with `contenteditable="true"`; or Element without `contenteditable` attribute whose closest ancestor with a `contenteditable` attribute has `contenteditable="true"`. 

|**Note:** this is equivalent to the `isContentEditable` IDL attribute.  | `aria-readonly="false"` |  Authors *MUST NOT* set `aria-readonly="true"` on an element that has `isContentEditable="true"`.  | [aria-readonly test](https://w3c.github.io/html-aria/tests/contenteditable-readonly-test.html) | **yes**- [issue 1105](https://github.com/validator/validator/issues/1105) | **yes**- [issue 19](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/19) | not yet implemented- [issue 353](https://github.com/IBMa/equal-access/issues/353) |  Any element where the `required` attribute is allowed: `input`, `textarea`, and `select` | `aria-required="true"` | 

 Use the `required` attribute on any element that is allowed the `required` attribute in HTML. 

 Authors *MAY* use the `aria-required` attribute on any element that is allowed the `required` attribute in HTML, or any element with a WAI-ARIA role which allows the `aria-required` attribute. 

 Authors *SHOULD NOT* use the `aria-required="true"` on any element which also has a `required` attribute. 

| Authors *MUST NOT* use `aria-required="false"` on any element which also has a `required` attribute.  | [required (3 tests)](https://w3c.github.io/html-aria/tests/required-test.html) | **yes** - [issue 1118](https://github.com/validator/validator/issues/1118) | **yes**- [issue 33](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/33) |  test 1 - partial implementation - states 7 inputs that allow for `required` do not allow for `aria-required` test 2 - no warning surfaced test 3 - **yes** - [issue 361](https://github.com/IBMa/equal-access/issues/361) |  Any element where the `colspan` attribute is allowed: `td` and `th` | `aria-colspan="..."` | 

 Use the `colspan` attribute on any element that is allowed the `colspan` attribute in HTML. 

 Authors *SHOULD NOT* use the `aria-colspan` attribute on any element which also has a `colspan` attribute. 

| Authors *MUST NOT* use `aria-colspan` on any element which also has a `colspan` attribute, and the values of each attribute do not match.  | [colspan (2 tests)](https://w3c.github.io/html-aria/tests/colspan-test.html) | **yes**- [issue 1107](https://github.com/validator/validator/issues/1107) | **yes** - [issue 14](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/14) | Not yet implemented: - [issue 354](https://github.com/IBMa/equal-access/issues/354) |  Any element where the `rowspan` attribute is allowed: `td` and `th` | `aria-rowspan="..."` | 

 Use the `rowspan` attribute on any element that is allowed the `rowspan` attribute in HTML. 

 Authors *SHOULD NOT* use the `aria-rowspan` attribute on any element which also has a `rowspan` attribute. 

 Authors *MUST NOT* use `aria-rowspan` on any element which also has a `rowspan` attribute, and the values of each attribute do not match.  | [rowspan (2 tests)](https://w3c.github.io/html-aria/tests/rowspan-test.html) | **yes**- [issue 1107](https://github.com/validator/validator/issues/1107) | **yes** - [issue 15](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/15) | Not yet implemented: - [issue 354](https://github.com/IBMa/equal-access/issues/354) |

 Case requirements for ARIA role, state and property attributes  Scenario | Test Case | Expectation | Implemented in [W3C Validator](https://validator.w3.org/nu/) | Implemented in [ARC Toolkit](https://www.tpgi.com/arc-platform/arc-toolkit/) | Implemented in [IBM Accessibility Checker](https://www.ibm.com/able/toolkit/tools/#verification-tools) |
|---|
|
| Non-lowercase role | [role casing test](https://w3c.github.io/html-aria/tests/casing-role.html) | Error or warn that role value is not lowercased | **yes** | **yes** | not implemented | Non-lowercase attribute token value | [attribute casing test](https://w3c.github.io/html-aria/tests/casing-attribute.html) | Error or warn that attribute token value is not lowercased | **yes** | **yes** - [issue 40](https://github.com/ThePacielloGroup/WAI-ARIA-Usage/issues/40) | **yes** |