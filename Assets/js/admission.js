/* The maths behind the aggregate calculator, admission chances and subject checker.
   Every school's formula lives in SCHOOLS, so a change is made once, here.
   j = points JAMB can give, p = points Post-UTME can give, pm = the mark Post-UTME is scored over,
   g = points for A1 B2 B3 C4 C5 C6, n = how many O'Level subjects count, k = what the O'Level total is multiplied by,
   s = points for one sitting and for two, of = the total, ok = we have confirmed the formula. */
(function (root, make) { if (typeof module === 'object') module.exports = make(); else root.OAE = make(); })(this, function () {
  'use strict';
  var W = 'https://whatsapp.com/channel/', T10 = [10, 9, 8, 7, 6, 5], T8 = [8, 7, 6, 5, 4, 3], T6 = [6, 5, 4, 3, 2, 1], T4 = [4, 3.6, 3.2, 2.8, 2.4, 2], T2 = [2, 1.8, 1.6, 1.4, 1.2, 1];
  var SCHOOLS = {
    unilag: { a: 'UNILAG', name: 'University of Lagos', j: 50, p: 30, pm: 30, g: T4, ok: 1, ch: '0029VbA5AY4I1rcbqvQE0J31' },
    ui: { a: 'UI', name: 'University of Ibadan', j: 50, p: 50, pm: 100, ok: 1, ch: '0029VbApRRo30LKJcV3UNj2M' },
    oau: { a: 'OAU', name: 'Obafemi Awolowo University', j: 50, p: 40, pm: 40, g: T2, ok: 1, ch: '0029VbAfy2mIN9iuQOBiZ41T' },
    lasu: { a: 'LASU', name: 'Lagos State University', j: 60, g: T8, ok: 1, ch: '0029VbAryZU60eBZibqNYu0N' },
    unn: { a: 'UNN', name: 'University of Nigeria, Nsukka', j: 240, p: 160, pm: 400, of: 400, ok: 1, ch: '0029VbAkzM9A2pL8tUzNV72m' },
    abu: { a: 'ABU', name: 'Ahmadu Bello University', j: 200, p: 200, pm: 100, of: 400, ok: 1, ch: '0029Vb6RzZXJuyAKUH0YUC3k' },
    unizik: { a: 'UNIZIK', name: 'Nnamdi Azikiwe University', j: 280, g: [90, 80, 70, 60, 55, 50], n: 4, k: .3, s: [3, 0], of: 400, ok: 1, ch: '0029VbAOV3SCnA7o1ccft639' },
    uniben: { a: 'UNIBEN', name: 'University of Benin', j: 50, p: 50, pm: 100, ok: 1, ch: '0029VbATZs28F2pDTQWAqY1x' },
    uniport: { a: 'UNIPORT', name: 'University of Port Harcourt', j: 50, p: 50, pm: 100, ok: 1, ch: '0029Vb5obYTK0IBf0q5al437' },
    fuoye: { a: 'FUOYE', name: 'Federal University Oye-Ekiti', j: 60, g: T6, s: [10, 6], ok: 1, ch: '0029VbAXFbVHgZWhJlxbzz3l' },
    fuhsi: { a: 'FUHSI', name: 'Federal University of Health Sciences, Ila-Orangun', j: 80, g: T6, k: 2 / 3, ok: 1, ch: '0029Vb6M5RMC1FuGCQfnPf1p' },
    unilorin: { a: 'UNILORIN', name: 'University of Ilorin', j: 50, p: 30, pm: 100, g: T4, ch: '0029Vb5ZFhcB4hdZCwDj0U2N' },
    futa: { a: 'FUTA', name: 'Federal University of Technology, Akure', j: 75, g: [80, 72, 67, 62, 57, 52], k: 1 / 16, ch: '0029Vb5k1dr3wtbAOzzfNq45' },
    futminna: { a: 'FUTMINNA', name: 'Federal University of Technology, Minna', j: 50, p: 50, pm: 100 },
    uniosun: { a: 'UNIOSUN', name: 'Osun State University', j: 60, g: T8, ch: '0029Vb5C7EE8vd1WGYRQfG1b' },
    oou: { a: 'OOU', name: 'Olabisi Onabanjo University', j: 50, p: 50, pm: 100, ch: '0029VbB4tDhCXC3BIaNKy635' },
    kwasu: { a: 'KWASU', name: 'Kwara State University', j: 70, g: T6, ch: '0029Vb5WeS9BPzjafElsFW0e' },
    delsu: { a: 'DELSU', name: 'Delta State University', j: 70, g: [6, 5, 4, 3, 3, 3], ch: '0029VbAr06N4NVih70Bzm30P' },
    unical: { a: 'UNICAL', name: 'University of Calabar', j: 50, p: 50, pm: 100, ch: '0029VbBBTkgDzgT2xRHcpb2A' },
    rsu: { a: 'RSU', name: 'Rivers State University', j: 50, p: 50, pm: 50, ch: '0029VbBGQzVKbYMUqZAJPb1z' },
    ebsu: { a: 'EBSU', name: 'Ebonyi State University', j: 50, p: 50, pm: 100, ch: '0029Vb61i6hK0IBhNmrByH1t' },
    lasued: { a: 'LASUED', name: 'Lagos State University of Education', j: 50, p: 50, pm: 100, ch: '0029Vb65Mdt1dAwB7K3AB31W' },
    afit: { a: 'AFIT', name: 'Air Force Institute of Technology', j: 50, p: 50, pm: 100, ch: '0029VbB35VN5q08UbtsW1F0l' },
    yabatech: { a: 'YABATECH', name: 'Yaba College of Technology', j: 50, g: [8, 7.2, 6.4, 5.6, 4.8, 4], s: [10, 5], ch: '0029Vb6n1qqL2AU0rRd5pI2D' },
    fedpolyilaro: { a: 'Ilaro Poly', name: 'Federal Polytechnic, Ilaro', j: 60, g: T8, ch: '0029Vb7AzKYBPzjSBTiSPV2P' },
    general: { a: 'Any school', name: 'JAMB and Post-UTME, half and half', j: 50, p: 50, pm: 100, other: 1 },
    generalo: { a: 'Any school', name: "JAMB and O'Level, half and half", j: 50, g: T10, other: 1 }
  };
  Object.keys(SCHOOLS).forEach(function (i) { var s = SCHOOLS[i]; s.id = i; s.of = s.of || 100; if (s.g) { s.n = s.n || 5; s.k = s.k || 1; s.o = +(s.g[0] * s.n * s.k).toFixed(4); } s.ch = s.ch ? W + s.ch : W + '0029VakYvdGBPzja0pE8OC3G'; });
  var GRADES = ['A1', 'B2', 'B3', 'C4', 'C5', 'C6'];
  function round(x) { return Math.round((x + 1e-9) * 100) / 100; }

  /* v = { jamb, putme, grades: ['A1', ...], sitting: 1 or 2 }. Anything not filled in counts as 0 and is listed in missing. */
  function work(id, v) {
    var s = SCHOOLS[id], miss = [], parts = [], has = function (x) { return typeof x === 'number' && !isNaN(x); };
    if (!has(v.jamb)) miss.push('jamb'); parts.push({ k: 'JAMB', v: has(v.jamb) ? v.jamb / 400 * s.j : 0, max: s.j });
    if (s.p) { if (!has(v.putme)) miss.push('putme'); parts.push({ k: 'Post-UTME', v: has(v.putme) ? v.putme / s.pm * s.p : 0, max: s.p }); }
    if (s.g) {
      var g = (v.grades || []).slice(0, s.n).filter(Boolean); if (g.length < s.n) miss.push('grades');
      parts.push({ k: "O'Level", v: g.reduce(function (t, x) { return t + s.g[GRADES.indexOf(x)]; }, 0) * s.k, max: s.o });
      if (s.s) parts.push({ k: 'Sitting', v: s.s[v.sitting === 2 ? 1 : 0], max: s.s[0] });
    }
    return { total: round(parts.reduce(function (t, x) { return t + x.v; }, 0)), of: s.of, parts: parts, missing: miss };
  }
  /* The Post-UTME mark needed to reach a target. null when the school has no Post-UTME. */
  function need(id, v, target) {
    var s = SCHOOLS[id]; if (!s.p) return null;
    var left = target - work(id, { jamb: v.jamb, putme: 0, grades: v.grades, sitting: v.sitting }).total, m = left / s.p * s.pm, step = s.pm <= 50 ? 10 : 1;
    return Math.max(0, Math.ceil(m * step - 1e-6) / step);
  }

  /* Which cut-off applies to a state. UI groups states; the others list them one by one. */
  var SW = ['Ekiti', 'Lagos', 'Ogun', 'Ondo', 'Osun', 'Oyo'], ELDS = ['Adamawa', 'Bauchi', 'Bayelsa', 'Benue', 'Borno', 'Cross River', 'Ebonyi', 'Gombe', 'Jigawa', 'Kaduna', 'Kano', 'Katsina', 'Kebbi', 'Kogi', 'Kwara', 'Nasarawa', 'Niger', 'Plateau', 'Rivers', 'Sokoto', 'Taraba', 'Yobe', 'Zamfara'];
  function stateMark(c, state) { var m = c[3]; if (!state) return null; if (m[state] != null) return m[state]; if (m.Catchment != null && SW.indexOf(state) > -1) return m.Catchment; if (m.ELDS != null && ELDS.indexOf(state) > -1) return m.ELDS; return null; }

  /* Subjects. @A is any Arts subject, @S Social Science, @C Science, * anything. */
  var SUBJECTS = { MAT: 'Mathematics', PHY: 'Physics', CHE: 'Chemistry', BIO: 'Biology', AGR: 'Agricultural Science', GEO: 'Geography', ECO: 'Economics', GOV: 'Government', COM: 'Commerce', ACC: 'Principles of Accounts', LIT: 'Literature in English', HIS: 'History', CRS: 'CRS', IRS: 'IRS', ART: 'Fine Art', MUS: 'Music', YOR: 'Yoruba', IGB: 'Igbo', HAU: 'Hausa', FRE: 'French', ARA: 'Arabic', CMP: 'Computer Studies', HEC: 'Home Economics', PHE: 'Physical and Health Education' };
  var GROUP = { '@A': ['LIT', 'GOV', 'HIS', 'CRS', 'IRS', 'ART', 'MUS', 'YOR', 'IGB', 'HAU', 'FRE', 'ARA'], '@S': ['ECO', 'GOV', 'GEO', 'COM', 'ACC'], '@C': ['MAT', 'PHY', 'CHE', 'BIO', 'AGR', 'GEO', 'CMP'], '*': Object.keys(SUBJECTS) };
  function allowed(slot) { var r = []; slot.split('|').forEach(function (x) { (GROUP[x] || [x]).forEach(function (y) { if (r.indexOf(y) < 0) r.push(y); }); }); return r; }
  /* How many of the picked subjects can each take a different place in the course, and which places stay open */
  function fit(course, picks) {
    var best = { n: -1 }, slots = course.slice(1).map(allowed);
    (function go(i, used, put) {
      if (i === slots.length) { var n = put.filter(Boolean).length; if (n > best.n) best = { n: n, put: put.slice() }; return; }
      picks.forEach(function (x) { if (used.indexOf(x) < 0 && slots[i].indexOf(x) > -1) go(i + 1, used.concat(x), put.concat(x)); });
      go(i + 1, used, put.concat(null));
    })(0, [], []);
    return best;
  }
  function slotName(slot) {
    if (slot === '*') return 'Any other subject'; if (slot === '@S') return 'Any Social Science subject'; if (slot === '@A') return 'Any Arts subject'; if (slot === '@C') return 'Any other Science subject';
    if (slot === '@A|@S') return 'Any Arts or Social Science subject'; if (slot === '@S|@C') return 'Any Science or Social Science subject';
    var a = slot.split('|').map(function (x) { return SUBJECTS[x]; }); return a.length < 2 ? a[0] : a.slice(0, -1).join(', ') + ' or ' + a[a.length - 1];
  }
  return { SCHOOLS: SCHOOLS, GRADES: GRADES, SUBJECTS: SUBJECTS, GROUP: GROUP, STATES: SW.concat(ELDS, ['Abia', 'Akwa Ibom', 'Anambra', 'Delta', 'Edo', 'Enugu', 'FCT', 'Imo']).sort(), round: round, work: work, need: need, stateMark: stateMark, allowed: allowed, fit: fit, slotName: slotName };
});
