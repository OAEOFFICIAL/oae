// Turns Assets/js/cutoffs-db.js into a small file for the aggregate and chances pages.
// Run after changing any cut-off mark: node tools/admission/cutoffs.mjs
import fs from 'node:fs';
const w = {}; new Function('window', fs.readFileSync('Assets/js/cutoffs-db.js', 'utf8'))(w);
const KEEP = ['unilag', 'ui', 'oau', 'fuoye'], out = {};
const num = (x) => { const n = parseFloat(x); return isNaN(n) ? null : n; };
const tidy = (f) => { const t = f.replace(/^(faculty|college|school) of (the )?/i, ''); return t === t.toUpperCase() ? t.toLowerCase().replace(/\b(?!and\b|of\b|the\b)[a-z]/g, (x) => x.toUpperCase()) : t; };
for (const k of KEEP) {
  const Y = w.oaeCutOffData[k].years, years = Object.keys(Y).sort().reverse(), c = [];
  for (const f in Y[years[0]]) for (const x of Y[years[0]][f]) {
    if (num(x.mark) === null) continue;
    const past = years.map((y) => { for (const g in Y[y]) { const hit = Y[y][g].find((z) => z.course.trim() === x.course.trim()); if (hit) return num(hit.mark); } return null; });
    const s = {}; for (const a in x.catchment || {}) if (num(x.catchment[a]) !== null && num(x.catchment[a]) <= num(x.mark)) s[a] = num(x.catchment[a]);
    c.push([x.course.trim(), tidy(f), past, s]);
  }
  out[k] = { years, c };
}
fs.writeFileSync('Assets/data/cutoffs.json', JSON.stringify(out) + '\n');
for (const k in out) console.log(k, out[k].years.join(', '), out[k].c.length, 'courses');
