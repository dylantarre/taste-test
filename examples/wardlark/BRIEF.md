# Wardlark: settings screen

One screen of an app for hospital staff. Nurses use Wardlark to see their shifts, swap them, and get paged when they're on call. Tamsin Adeyemi works nights on the heart unit at Cedarholt Hospital and sleeps from 9:00 in the morning to 4:00 in the afternoon. Swap requests keep waking Tamsin up. Today's job: stop them, be certain on-call pages still get through, and go to bed.

This is a settings screen, NOT a landing page or a showpiece. No design system governs it; type, color, and layout are open. Have a point of view.

## What's on it

**Around it.** The product name, Wardlark. Links to the app's other screens: Schedule, Swaps, and Messages. The links don't need to work.

**Profile.**
- Name: Tamsin Adeyemi
- Work email: tamsin.adeyemi@cedarholt.example. It can't be changed here, because Cedarholt manages it.
- Mobile number: (906) 555-0142

**Notifications.** Each kind can arrive by push, text, email, or any mix of them:

| | Push | Text | Email |
|---|---|---|---|
| On-call pages | always on | always on | off |
| Swap requests | on | on | off |
| Open shifts | on | off | on |
| New schedules | on | off | on |
| Unit messages | on | off | off |

- On-call push and text can't be turned off, because Cedarholt requires them. On-call email is Tamsin's choice.
- **Pause notifications:** off. While it's on, nothing arrives except on-call pages by push and text. Turning it off brings back the same choices as before.
- **Quiet hours:** off, set to 9:00 AM to 4:00 PM. When it's on, it does the same thing as pausing, every day between those times.

**Sign-in.**
- Password: last changed March 3, with a button to change it. The button doesn't need to work.
- Two-step login: on. It can't be turned off, because Cedarholt requires it.
- Signed in on three devices: this one, the desk computer on Unit 4 (11 hours ago), and an iPad (November 2). One button signs out the other two.

**Privacy.**
- Who can see my mobile number: Everyone at Cedarholt, My unit, or Charge nurses only. It's set to My unit.
- Show my quiet hours to my unit: off. It only does something when quiet hours is on.

**Saving.** Nothing is saved until Tamsin presses Save. Unsaved changes can also be discarded. Signing out the other devices is the exception: it happens right away.

## What gets awkward

These happen on this screen. Design each one.
- **Fifteen notification choices on a phone.**
- **Unsaved changes.** Hard to miss from anywhere on the screen.
- **A save that comes back with a problem.** If the mobile number is changed to (906) 555-0188, the save is refused: someone else at Cedarholt already uses that number. Nothing is saved, and nothing Tamsin changed is lost. The field may be far off screen when it happens.
- **Pausing.** It has to be plain what stops, what still comes through, and that the choices underneath aren't lost.
- **Things that can't be changed.** Work email, on-call push and text, and two-step login each say why, right there.
- **A setting that depends on another.** Sharing quiet hours while quiet hours is off.

Write the messages yourself. Don't add other features, data, or claims.

## Requirements

Easy to read. Works on a phone (390 x 844) and on a laptop (1280 x 800), with a finger, a mouse, a keyboard, and a screen reader. The page scrolls.
