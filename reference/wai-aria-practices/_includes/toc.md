---
source: wai-aria-practices
path: _includes/toc.html
type: general
---

1. [1. Introduction](#intro)
2. [2. Read Me First](#read_me_first)

  1. [2.1 No ARIA is better than Bad ARIA](#no_aria_better_bad_aria)
  2. [2.2 Browser and Assistive Technology Support](#browser_and_AT_support)
  3. [2.3 Mobile and Touch Support](#mobile_and_touch_support)

3. [3. Design Patterns and Widgets](#aria_ex)

  1. [3.1 Accordion (Sections With Show/Hide Functionality)](#accordion)
  2. [3.2 Alert](#alert)
  3. [3.3 Alert and Message Dialogs](#alertdialog)
  4. [3.4 Breadcrumb](#breadcrumb)
  5. [3.5 Button](#button)
  6. [3.6 Carousel (Slide Show or Image Rotator)](#carousel)
  7. [3.7 Checkbox](#checkbox)
  8. [3.8 Combobox](#combobox)
  9. [3.9 Dialog (Modal)](#dialog_modal)
  10. [3.10 Disclosure (Show/Hide)](#disclosure)
  11. [3.11 Feed](#feed)
  12. [3.12 Grids : Interactive Tabular Data and Layout Containers](#grid)
  13. [3.13 Link](#link)
  14. [3.14 Listbox](#Listbox)
  15. [3.15 Menu or Menu bar](#menu)
  16. [3.16 Menu Button](#menubutton)
  17. [3.17 Meter](#meter)
  18. [3.18 Radio Group](#radiobutton)
  19. [3.19 Slider](#slider)
  20. [3.20 Slider (Multi-Thumb)](#slidertwothumb)
  21. [3.21 Spinbutton](#spinbutton)
  22. [3.22 Table](#table)
  23. [3.23 Tabs](#tabpanel)
  24. [3.24 Toolbar](#toolbar)
  25. [3.25 Tooltip Widget](#tooltip)
  26. [3.26 Tree View](#TreeView)
  27. [3.27 Treegrid](#treegrid)
  28. [3.28 Window Splitter](#windowsplitter)

4. [4. Landmark Regions](#aria_landmark)

  1. [4.1 HTML Sectioning Elements](#html-sectioning-elements)
  2. [4.2 General Principles of Landmark Design](#general-principles-of-landmark-design)
  3. [4.3 Landmark Roles](#landmark-roles)

    1. [4.3.1 Banner](#aria_lh_banner)
    2. [4.3.2 Complementary](#aria_lh_complementary)
    3. [4.3.3 Contentinfo](#aria_lh_contentinfo)
    4. [4.3.4 Form](#aria_lh_form)
    5. [4.3.5 Main](#aria_lh_main)
    6. [4.3.6 Navigation](#aria_lh_navigation)
    7. [4.3.7 Region](#aria_lh_region)
    8. [4.3.8 Search](#aria_lh_search)

5. [5. Providing Accessible Names and Descriptions](#names_and_descriptions)

  1. [5.1 What ARE Accessible Names and Descriptions?](#names_and_descriptions_definition)
  2. [5.2 How Are Name and Description Strings Derived?](#names_and_descriptions_derivation)
  3. [5.3 Accessible Names](#accessible_names)

    1. [5.3.1 Cardinal Rules of Naming](#naming_cardinal_rules)

      1. [5.3.1.1 Rule 1: Heed Warnings and Test Thoroughly](#naming_rule_heed_warnings)
      2. [5.3.1.2 Rule 2: Prefer Visible Text](#naming_rule_visible_text)
      3. [5.3.1.3 Rule 3: Prefer Native Techniques](#naming_rule_native_techniques)
      4. [5.3.1.4 Rule 4: Avoid Browser Fallback](#naming_rule_avoid_fallback)
      5. [5.3.1.5 Rule 5: Compose Brief, Useful Names](#naming_rule_brief_names)

    2. [5.3.2 Naming Techniques](#naming_techniques)

      1. [5.3.2.1 Naming with Child Content](#naming_with_child_content)
      2. [5.3.2.2 Naming with a String Attribute Via `aria-label`](#naming_with_aria-label)
      3. [5.3.2.3 Naming with Referenced Content Via `aria-labelledby`](#naming_with_aria-labelledby)
      4. [5.3.2.4 Naming Form Controls with the Label Element](#naming_with_labels)
      5. [5.3.2.5 Naming Fieldsets with the Legend Element](#naming_with_legends)
      6. [5.3.2.6 Naming Tables and Figures with Captions](#naming_with_captions)
      7. [5.3.2.7 Fallback Names Derived from Titles and Placeholders](#naming_with_fallback)

    3. [5.3.3 Composing Effective and User-friendly Accessible Names](#naming_effectively)
    4. [5.3.4 Accessible Name Guidance by Role](#naming_role_guidance)
    5. [5.3.5 Accessible name calculation](#name_calculation)

      1. [5.3.5.1 Examples of non-recursive accessible name calculation](#name_calculation_non-recursive_ex)
      2. [5.3.5.2 Examples of recursive accessible name calculation](#name_calculation_recursive_ex)

  4. [5.4 Accessible Descriptions](#accessible_descriptions)

    1. [5.4.1 Describing Techniques](#describing_techniques)

      1. [5.4.1.1 Describing by referencing content with `aria-describedby`](#describing_with_aria-describedby)
      2. [5.4.1.2 Describing Tables and Figures with Captions](#describing_with_captions)
      3. [5.4.1.3 Descriptions Derived from Titles](#describing_with_title)

    2. [5.4.2 Accessible description calculation](#description_calculation)

6. [6. Developing a Keyboard Interface](#keyboard)

  1. [6.1 Fundamental Keyboard Navigation Conventions](#kbd_generalnav)
  2. [6.2 Discernible and Predictable Keyboard Focus](#kbd_focus_discernable_predictable)
  3. [6.3 Focus VS Selection and the Perception of Dual Focus](#kbd_focus_vs_selection)
  4. [6.4 Deciding When to Make Selection Automatically Follow Focus](#kbd_selection_follows_focus)
  5. [6.5 Keyboard Navigation Between Components (The Tab Sequence)](#kbd_general_between)
  6. [6.6  Keyboard Navigation Inside Components](#kbd_general_within)

    1. [6.6.1 Managing Focus Within Components Using a Roving tabindex](#kbd_roving_tabindex)
    2. [6.6.2 Managing Focus in Composites Using aria-activedescendant](#kbd_focus_activedescendant)

  7. [6.7 Focusability of disabled controls](#kbd_disabled_controls)
  8. [6.8 Key Assignment Conventions for Common Functions](#kbd_common_conventions)
  9. [6.9 Keyboard Shortcuts](#kbd_shortcuts)

    1. [6.9.1 Designing the Scope and Behavior of Keyboard Shortcuts](#kbd_shortcuts_behavior_design)

      1. [6.9.1.1 Ensure Basic Access Via Navigation ](#kbd_shortcuts_design_basic)
      2. [6.9.1.2 Choose Appropriate Shortcut Behavior](#kbd_shortcuts_design_choose_behavior)
      3. [6.9.1.3 Choose Where to Add Shortcuts ](#kbd_shortcuts_design_where)

    2. [6.9.2 Assigning Keyboard Shortcuts](#kbd_shortcuts_assigning)

      1. [6.9.2.1 Operating System Key Conflicts](#kbd_shortcuts_assignments_opsys_conflicts)
      2. [6.9.2.2 Assistive Technology Key Conflicts](#kbd_shortcuts_assignments_assistivetech_conflicts)
      3. [6.9.2.3 Browser Key Conflicts](#kbd_shortcuts_assignments_browser_conflicts)
      4. [6.9.2.4 Intentional Key Conflicts](#kbd_shortcuts_assignments_intentional_conflicts)

7. [7. Grid and Table Properties](#gridAndTableProperties)

  1. [7.1 Using `aria-rowcount` and `aria-rowindex`](#gridAndTableProperties_rows)
  2. [7.2 Using `aria-colcount` and `aria-colindex`](#gridAndTableProperties_cols)

    1. [7.2.1 Using `aria-colindex` When Column Indices Are Contiguous](#gridAndTableProperties_cols_contiguous)
    2. [7.2.2 Using `aria-colindex` When Column Indices Are Not Contiguous](#gridAndTableProperties_cols_noncontiguous)

  3. [7.3 Defining cell spans using `aria-colspan` and `aria-rowspan`](#gridAndTableProperties_spans)
  4. [7.4 Indicating sort order with `aria-sort`](#gridAndTableProperties_sort)

8. [8. Communicating Value and Limits for Range Widgets](#range_related_properties)

  1. [8.1 Using `aria-valuemin`, `aria-valuemax` and `aria-valuenow`](#range_related_properties_using_aria-valuemin_aria-valuemax_and_aria-valuenow)
  2. [8.2 Using `aria-valuetext`](#range_related_properties_using_aria-valuetext)
  3. [8.3 Range properties with meter](#range_related_properties_meter_role)
  4. [8.4 Range properties with progress bars](#range_related_properties_progressbar_role)
  5. [8.5 Range properties with scrollbars](#range_related_properties_scrollbar_role)
  6. [8.6 Range properties with sliders](#range_related_properties_slider_role)
  7. [8.7 Range properties with spin buttons](#range_related_properties_spinbutton_role)

9. [9. Intentionally Hiding Semantics with the `presentation` Role](#presentation_role)

  1. [9.1  Effects of Role `presentation`](#presentation_role_effects)
  2. [9.2  Conditions That Cause Role `presentation` to be Ignored ](#presentation_role_ignored)
  3. [9.3  Example Demonstrating Effects of the `presentation` Role ](#presentation_role_examples)

10. [10. Roles That Automatically Hide Semantics by Making Their Descendants Presentational](#children_presentational)
11. [11. Structural Roles](#structural_roles)
12. [A. Indexes](#indexes)
13. [B. Change History](#change_log)
14. [C. Acknowledgements](#acknowledgements)

  1. [C.1 Major Contributors to Version 1.1](#major-contributors-to-version-1-1)
  2. [C.2 Participants active in the ARIA Authoring Practices Task Force](#participants-active-in-the-aria-authoring-practices-task-force)
  3. [C.3 Other commenters and contributors to Version 1.1](#other-commenters-and-contributors-to-version-1-1)

15. [D. References](#references)

  1. [D.1  Informative references ](#informative-references)