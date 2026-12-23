// The saved settings and a pretend server, shared by every design. Don't edit. Everyone here is made up.
window.SAVED = {
  name: "Tamsin Adeyemi",
  email: "tamsin.adeyemi@cedarholt.example",
  mobile: "(906) 555-0142",
  notify: {
    oncall: { push: true, text: true, email: false }, // push and text are required by Cedarholt
    swaps: { push: true, text: true, email: false },
    open: { push: true, text: false, email: true },
    schedule: { push: true, text: false, email: true },
    messages: { push: true, text: false, email: false },
  },
  pause: false,
  quiet: { on: false, from: "09:00", to: "16:00" },
  seenBy: "My unit",
  shareQuiet: false,
};
window.KINDS = [
  { id: "oncall", name: "On-call pages", about: "You're needed at the hospital" },
  { id: "swaps", name: "Swap requests", about: "Someone wants to trade a shift with you" },
  { id: "open", name: "Open shifts", about: "A shift on your unit needs someone" },
  { id: "schedule", name: "New schedules", about: "Next month's schedule is posted" },
  { id: "messages", name: "Unit messages", about: "Someone writes to the whole unit" },
];
window.SEEN_BY = ["Everyone at Cedarholt", "My unit", "Charge nurses only"];
window.DEVICES = [
  { name: "This device", when: "Now", current: true },
  { name: "Desk computer on Unit 4", when: "11 hours ago" },
  { name: "iPad", when: "November 2" },
];
window.api = {
  // Resolves with the saved settings. Rejects with "number_taken" when the mobile number is (906) 555-0188, however it's typed. Then nothing is saved.
  save(settings) {
    const next = JSON.parse(JSON.stringify(settings));
    return new Promise((done, fail) => setTimeout(() => {
      if (String(next.mobile).replace(/\D/g, "").endsWith("9065550188")) return fail(new Error("number_taken"));
      next.email = SAVED.email; next.notify.oncall.push = next.notify.oncall.text = true;
      Object.assign(SAVED, next); done(JSON.parse(JSON.stringify(SAVED)));
    }, 700));
  },
  signOutOthers() { return new Promise(done => setTimeout(() => { DEVICES.splice(1); done(); }, 700)); },
};
