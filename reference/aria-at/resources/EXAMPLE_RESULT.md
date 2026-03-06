---
source: aria-at
path: resources/EXAMPLE_RESULT.html
type: general
---

Checkbox role, name and state are communicated when navigating to a checkbox.
# Checkbox role, name and state are communicated when navigating to a checkbox.

## Test result: FAIL

###  After user performs task "read the first checkbox" in reading mode, the following behavior was observed: 

| PASS | The role 'checkbox' is spoken | 

-  Passed for commands: X / Shift+X, Tab / Shift+Tab, Control+Insert+X to see a list of checkboxes; then use the Up/Down arrows to select a checkbox; then press Enter to navigate to that checkbox, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 
-  Incomplete or no information supplied for commands: Up Arrow / Down Arrow, Left Arrow / Right Arrow (with Smart Navigation on). 

| | PASS | The name 'Lettuce' is spoken | 

-  Passed for commands: X / Shift+X, Tab / Shift+Tab, Up Arrow / Down Arrow, Left Arrow / Right Arrow (with Smart Navigation on), Control+Insert+X to see a list of checkboxes; then use the Up/Down arrows to select a checkbox; then press Enter to navigate to that checkbox, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | PASS | The state of the checkbox (not checked) is conveyed | 

-  Passed for commands: X / Shift+X, Tab / Shift+Tab, Up Arrow / Down Arrow, Left Arrow / Right Arrow (with Smart Navigation on), Control+Insert+X to see a list of checkboxes; then use the Up/Down arrows to select a checkbox; then press Enter to navigate to that checkbox, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | FAIL | After command, JAWS is in Forms Mode | 

- Incorrect information supplied after commands: Tab / Shift+Tab.
 |

The following unwanted behaviors were observed:

| Assistive technology produced irrelevent and distracting output. | This behavior occured after the following commands: Insert+Up (or CapsLock+I) |
###  After user performs task "read the first checkbox" in interaction mode, the following behavior was observed: 

| FAIL | The role 'checkbox' is spoken | 

-  Incorrect information supplied after commands: Tab / Shift+Tab, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | PASS | The name 'Lettuce' is spoken | 

-  Passed for commands: Tab / Shift+Tab, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | PASS | The state of the checkbox (not checked) is conveyed | 

-  Passed for commands: Tab / Shift+Tab, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 
 |

The following unwanted behaviors were observed:

| Assistive technology produced irrelevent and distracting output. | This behavior occured after the following commands: Insert+Up (or CapsLock+I) |
###  After user performs task "navigate to the first checkbox (which is now checked)" in reading mode, the following behavior was observed: 

| PASS | The role 'checkbox' is spoken | 

-  Passed for commands: X / Shift+X, Tab / Shift+Tab, Up Arrow / Down Arrow, Left Arrow / Right Arrow (with Smart Navigation on), Control+Insert+X to see a list of checkboxes; then use the Up/Down arrows to select a checkbox; then press Enter to navigate to that checkbox, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | PASS | The name 'Lettuce' is spoken | 

-  Passed for commands: X / Shift+X, Tab / Shift+Tab, Up Arrow / Down Arrow, Left Arrow / Right Arrow (with Smart Navigation on), Control+Insert+X to see a list of checkboxes; then use the Up/Down arrows to select a checkbox; then press Enter to navigate to that checkbox, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | PASS | The state of the checkbox (checked) is conveyed | 

-  Passed for commands: X / Shift+X, Tab / Shift+Tab, Up Arrow / Down Arrow, Left Arrow / Right Arrow (with Smart Navigation on), Control+Insert+X to see a list of checkboxes; then use the Up/Down arrows to select a checkbox; then press Enter to navigate to that checkbox, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | FAIL | After command, JAWS is in Forms Mode | 

- Incorrect information supplied after commands: Tab / Shift+Tab.
 |
###  After user performs task "navigate to the first checkbox (which is now checked)" in interaction mode, the following behavior was observed: 

| PASS | The role 'checkbox' is spoken | 

-  Passed for commands: Tab / Shift+Tab, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | PASS | The name 'Lettuce' is spoken | 

-  Passed for commands: Tab / Shift+Tab, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 

| | PASS | The state of the checkbox (checked) is conveyed | 

-  Passed for commands: Tab / Shift+Tab, Insert+Tab (or CapsLock+Tab), Insert+Up (or CapsLock+I). 
 |