// Sample people and a pretend server, shared by every design. Don't edit. Everyone here is made up.
window.TODAY = "2026-12-22";
window.ROLES = [
  { name: "Owner", can: "Everything, including billing and deleting the workspace" },
  { name: "Admin", can: "Manages people and settings" },
  { name: "Member", can: "Reads and answers messages" },
  { name: "Viewer", can: "Reads messages only" },
];
// name | email before the @ | role | branch | status | last active, or the day they were invited
window.PEOPLE = `
Abena Osei|abena.osei|Member|Main Street|Active|2026-12-22
Alejandra Featherstonehaugh-Villanueva de la Cruz|alejandra.featherstonehaugh-villanueva|Admin|Riverside|Active|2026-12-21
Amir Haddad|amir.haddad|Member|Main Street|Active|2026-12-22
Andrew Lee|andrew.lee|Member|Main Street|Active|2026-12-20
Andrew Lee|andrew.lee.2|Viewer|Riverside|Active|2026-09-02
Anjali Deshpande|anjali.deshpande|Member|Old Mill|Invite expired|2026-11-30
Ben Okafor|ben.okafor|Member|Riverside|Suspended|2026-08-14
|c.moreau|Viewer|Old Mill|Invited|2026-12-19
Carmen Ruiz|carmen.ruiz|Member|Main Street|Active|2026-12-22
Dana Whitlock|dana.whitlock|Owner|Main Street|Active|2026-12-22
Daniel Kowalczyk|daniel.kowalczyk|Member|Old Mill|Active|2026-12-18
Dolores Grant|dolores.grant|Viewer|Main Street|Active|2026-12-15
Edith Marlowe|edith.marlowe|Admin|Main Street|Active|2026-12-22
Elias Brandt|elias.brandt|Member|Riverside|Active|2026-12-21
Esi Mensah|esi.mensah|Member|Riverside|Active|2026-12-19
Farid Rahmani|farid.rahmani|Member|Old Mill|Active|2026-12-22
Fiona Byrne|fiona.byrne|Viewer|Old Mill|Active|2026-11-27
Grace Adeyemi|grace.adeyemi|Member|Main Street|Active|2026-12-21
Hannah Weiss|hannah.weiss|Member|Riverside|Active|2026-12-22
Hiroshi Tanabe|hiroshi.tanabe|Member|Main Street|Active|2026-12-17
Imogen Clarke|imogen.clarke|Viewer|Riverside|Active|2026-10-08
Ines Carvalho|ines.carvalho|Member|Main Street|Active|2026-12-22
Jamal Whitaker|jamal.whitaker|Member|Old Mill|Active|2026-12-20
Joanna Pike|joanna.pike|Member|Riverside|Invite expired|2026-12-02
Jonas Lindgren|jonas.lindgren|Admin|Old Mill|Active|2026-12-22
Kavita Rao|kavita.rao|Member|Main Street|Invited|2026-12-17
Keisha Barnes|keisha.barnes|Member|Riverside|Active|2026-12-21
Leo Marchetti|leo.marchetti|Member|Main Street|Active|2026-12-22
Lucia Ferrante|lucia.ferrante|Viewer|Riverside|Active|2026-12-09
Magnus Dahl|magnus.dahl|Viewer|Old Mill|Suspended|2025-11-18
Marguerite Duval|marguerite.duval|Member|Main Street|Active|2026-12-22
Mei-Ling Zhao|meiling.zhao|Member|Riverside|Active|2026-12-22
Miriam Katz|miriam.katz|Member|Old Mill|Active|2026-12-16
Nadia Petrova|nadia.petrova|Member|Main Street|Active|2026-12-21
Nguyễn Thị Hồng Nhung|nhung.nguyen|Member|Riverside|Active|2026-12-22
Noor Al-Sayed|noor.alsayed|Member|Main Street|Active|2026-12-20
Oluwaseun Adebayo|oluwaseun.adebayo|Member|Old Mill|Active|2026-12-22
Owen Price|owen.price|Viewer|Main Street|Active|2026-07-23
Paloma Reyes|paloma.reyes|Member|Riverside|Active|2026-12-21
Priya Raman|priya.raman|Admin|Riverside|Active|2026-12-22
Quentin Boyd|quentin.boyd|Viewer|Old Mill|Active|2026-03-02
Rosa Iglesias|rosa.iglesias|Member|Main Street|Active|2026-12-22
Samuel Achterberg|samuel.achterberg|Viewer|Riverside|Invite expired|2026-11-12
Siobhán Kelleher|siobhan.kelleher|Member|Main Street|Active|2026-12-19
Suda|suda|Member|Old Mill|Active|2026-12-22
Tomás Herrera|tomas.herrera|Member|Riverside|Active|2026-12-20
Wren Halloway|wren.halloway|Viewer|Main Street|Invited|2026-12-21
Zoë Lindqvist|zoe.lindqvist|Member|Old Mill|Active|2026-12-22
`.trim().split("\n").map((line, i) => {
  const [name, box, role, branch, status, day] = line.split("|");
  const waiting = status.startsWith("Invite");
  return { id: i + 1, name: name || null, email: box + "@quillmoor.example", role, branch, status,
    lastActive: waiting ? null : day, invited: waiting ? day : null };
});
// Every call returns a promise that settles in about 0.7 seconds.
// Two calls fail, with a code as the error message: "timeout" the first time Amir Haddad's role is changed,
// and "already_member" for an invite to an address that's already here.
window.api = (() => {
  const taken = new Set(PEOPLE.map(p => p.email)), wait = go => new Promise((ok, no) => setTimeout(() => { try { ok(go()) } catch (e) { no(e) } }, 700));
  let amir = false, next = PEOPLE.length + 1;
  return {
    setRole: (ids, role) => wait(() => { if ([].concat(ids).includes(3) && !amir) { amir = true; throw new Error("timeout") } return { ids: [].concat(ids), role } }),
    remove: ids => wait(() => { PEOPLE.filter(p => [].concat(ids).includes(p.id)).forEach(p => taken.delete(p.email)); return { ids: [].concat(ids) } }),
    resend: ids => wait(() => ({ ids: [].concat(ids), status: "Invited", invited: TODAY })),
    invite: (email, role) => wait(() => {
      const address = email.trim().toLowerCase();
      if (taken.has(address)) throw new Error("already_member");
      taken.add(address);
      return { id: next++, name: null, email: address, role, branch: null, status: "Invited", lastActive: null, invited: TODAY };
    }),
    saveSettings: values => wait(() => values),
  };
})();
