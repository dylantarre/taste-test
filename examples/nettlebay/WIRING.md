# Wiring, the same for every design

Load the people and the pretend server with `<script src="members.js"></script>`. The file is already in `out/`; read it before you start. It defines `TODAY`, `ROLES`, `PEOPLE`, and `api`: `setRole(ids, role)`, `remove(ids)`, `resend(ids)`, `invite(email, role)`, and `saveSettings({name, defaultRole, twoStep})`. Each returns a promise that settles in about 0.7 seconds. Two calls reject, with a code as the error message; the comments say when. Never use `alert`, `confirm`, or `prompt`.

Test hooks let us reach the same state in every design. Put each `data-t` on the real control:

| data-t | goes on |
|---|---|
| `search` | the search input |
| `filter-role`, `filter-status` | the filters |
| `sort-name`, `sort-active` | the sort controls |
| `row` | each person's row or card |
| `select-mode` | the button that turns selecting on, only if you have one |
| `pick`, `pick-all` | a row's checkbox, and select all |
| `role` | a row's role control |
| `more` | a row's menu button, only if resend, remove, or the role live inside it |
| `resend`, `remove` | send a new invite, and remove this person |
| `bulk-role`, `bulk-remove` | the actions for the selected people |
| `remove-confirm` | the button that really removes, after asking |
| `invite` | opens the invite form, only if it isn't always open |
| `invite-email`, `invite-role`, `invite-send` | the invite form |
| `ws-name`, `ws-role`, `ws-2fa`, `save` | the settings |
| `delete`, `delete-name`, `delete-confirm` | delete workspace: the first button, the name field, the final button |

Roles and filters can be native selects or menus you build. Native option values must be the exact strings in `members.js` ("Viewer", "Invite expired"). In a menu you build, give each choice `data-v="Viewer"`, `data-v="Invite expired"`, and so on.

Choosing a role saves it right away, for one person or for several.
