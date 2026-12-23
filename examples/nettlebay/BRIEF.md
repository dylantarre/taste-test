# Nettlebay: team settings page

One page of a web app. Nettlebay is a shared inbox for teams. This workspace belongs to Quillmoor Libraries, a small county library service with 48 staff at three branches. Dana Whitlock, the operations manager, opens this page about once a month to sort out one thing and leave. Today it's "Anjali says she can't get in."

This is a working page, NOT a landing page or a showpiece. No design system governs it; type, color, and layout are open. Have a point of view.

## What's on it

**Around it.** The product name, Nettlebay. The workspace, Quillmoor Libraries. Signed in as Dana Whitlock. Links to the other settings pages: Billing, Notifications, and Integrations. The links don't need to work.

**People (48).** Each person has a name, email, role, branch, status, and last active date. The six who haven't joined yet have the day they were invited instead, and sort last by last active. Dana can:
- search by name or email, filter by role and by status, and sort by name or last active. The list opens sorted by name, A to Z; people with no name yet sort by email.
- change someone's role without leaving the page
- send a new invite to someone whose invite expired
- remove someone
- select several people, then change their role or remove them
- invite someone new, with an email and a role

**Settings.**
- Workspace name: Quillmoor Libraries
- New people start as: Member
- Require two-step login: off. "17 of 48 people haven't set it up. They'll be asked to the next time they sign in." The words are fixed; they don't need to update.
- A save button

**Delete workspace.** "Deletes every message and removes all 48 people. This can't be undone."

## What goes wrong

These happen on this page. Design each one.
- **A save fails.** Changing Amir Haddad's role fails the first time. The page has to end up showing the role he really has.
- **Nothing found.** A search for "zzzz".
- **Two people are named Andrew Lee.** Removing someone asks first, and it has to be clear which one.
- **A very long name,** on a phone too.
- **Dana is the owner.** Her role can't be changed, nobody else can be made an owner here, and she can't be removed or selected, not even by "select all".
- **A bad invite.** An address that's already a member (abena.osei@quillmoor.example), and something that isn't an email address.
- **Deleting the workspace** needs its name typed in first. Nothing has to happen after the final button.

Write the messages yourself. Don't add other features, data, or claims.

## Requirements

Easy to read. Works on a laptop (1280 x 800) and on a phone (390 x 844), with a mouse, a finger, a keyboard, and a screen reader. The page scrolls. On the laptop, the top of the people list shows without scrolling.
