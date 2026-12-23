# Wiring, the same for every design

Load the saved settings and the pretend server with `<script src="settings.js"></script>`. The file is already in `out/`; read it before you start. It defines `SAVED`, `KINDS`, `DEVICES`, `SEEN_BY`, and `api`: `save(settings)` and `signOutOthers()`. Each returns a promise that settles in about 0.7 seconds. `save` rejects with the message `number_taken` for the number in the brief. Never use `alert`, `confirm`, or `prompt`.

Test hooks let us reach the same state in every design. Put each `data-t` on the real control (the input or button itself):

| data-t | goes on |
|---|---|
| `name`, `mobile` | the two fields |
| `oncall-push`, `oncall-text`, `oncall-email`, and the same for `swaps-`, `open-`, `schedule-`, `messages-` | the fifteen notification choices |
| `pause` | pause notifications |
| `quiet`, `quiet-from`, `quiet-to` | quiet hours and its two times |
| `seen-by` | who can see the number: the select or menu button, or each radio button |
| `share-quiet` | show my quiet hours to my unit |
| `sign-out` | signs out the other two devices |
| `sign-out-confirm` | only if you ask first |
| `save`, `discard` | the save and discard buttons |
| `go-profile`, `go-notifications`, `go-signin`, `go-privacy` | only if a section is hidden until it's chosen: the control that shows it |
| `show-oncall`, `show-swaps`, and so on | only if a row's choices are hidden until it's opened: the control that opens it |
| `show-push`, `show-text`, `show-email` | only if you show one way at a time: the control that switches to it |

The on/off choices can be checkboxes, or buttons with `aria-checked` or `aria-pressed`. The times are `<input type="time">`. If `seen-by` is a menu you build, or radio buttons, give each choice `data-v` with the exact words from `SEEN_BY`. If a row opens a sheet or dialog, Escape has to close it.
