// node tools/admission/test.mjs : checks the formulas against published examples, then every cut-off and subject rule
import { createRequire } from 'node:module'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const A = createRequire(import.meta.url)('../../Assets/js/admission.js'), J = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const eq = (id, v, want) => assert.equal(A.work(id, v).total, want, id + ' gave ' + A.work(id, v).total + ', not ' + want);
eq('unilag', { jamb: 300, putme: 22, grades: ['A1', 'A1', 'B2', 'B3', 'B2'] }, 77.9);
eq('oau', { jamb: 295, putme: 32, grades: ['C6', 'C4', 'C4', 'B3', 'B2'] }, 76.08);
eq('unizik', { jamb: 285, grades: ['B3', 'A1', 'C4', 'B2'], sitting: 1 }, 292.5); eq('unizik', { jamb: 285, grades: ['B3', 'A1', 'C4', 'B2'], sitting: 2 }, 289.5);
eq('fuhsi', { jamb: 273, grades: ['B2', 'C5', 'C6', 'B2', 'C6'] }, 63.93);
eq('fuoye', { jamb: 260, grades: ['A1', 'B2', 'B3', 'B2', 'A1'], sitting: 1 }, 75);
eq('unn', { jamb: 260, putme: 280 }, 268); eq('abu', { jamb: 260, putme: 60 }, 250); eq('uniben', { jamb: 250, putme: 70 }, 66.25); eq('uniport', { jamb: 250, putme: 80 }, 71.25);
eq('kwasu', { jamb: 240, grades: ['A1', 'B2', 'B3', 'B2', 'C4'] }, 65); eq('delsu', { jamb: 260, grades: ['A1', 'B2', 'B3', 'C4', 'C6'] }, 66.5); eq('futa', { jamb: 280, grades: ['A1', 'B2', 'B3', 'B2', 'C4'] }, 74.56); eq('rsu', { jamb: 200, putme: 25 }, 50);
for (const id in A.SCHOOLS) { const s = A.SCHOOLS[id], top = A.work(id, { jamb: 400, putme: s.pm, grades: Array(5).fill('A1'), sitting: 1 }); assert(top.total <= s.of && top.total >= s.of * .97, id + ' tops out at ' + top.total); assert.equal(top.missing.length, 0); }
// The Post-UTME mark we ask for must really reach the target, and a little less must not
for (const id of ['unilag', 'ui', 'oau', 'unn', 'abu']) for (let t = 40; t < 90; t += 1.7) { const v = { jamb: 251, grades: ['A1', 'B3', 'C4', 'B2', 'C6'] }, T = t * A.SCHOOLS[id].of / 100, n = A.need(id, v, T); assert(A.work(id, { ...v, putme: n }).total >= T - .006); if (n > 1) assert(A.work(id, { ...v, putme: n - (A.SCHOOLS[id].pm <= 50 ? .11 : 1.1) }).total < T); }
const C = J('Assets/data/cutoffs.json'); let n = 0;
for (const k in C) for (const c of C[k].c) { n++; assert(c[2][0] >= 40 && c[2][0] <= 100, k + c[0]); for (const s in c[3]) assert(c[3][s] <= c[2][0]); }
const ui = C.ui.c.find((c) => c[0].startsWith('Medicine')); assert(A.stateMark(ui, 'Lagos') != null && A.stateMark(ui, 'Kogi') != null && A.stateMark(ui, 'Anambra') === null);
const S = J('Assets/data/course-subjects.json'), find = (x) => S.find((c) => c[0] === x);
for (const c of S) { assert.equal(c.length, 4, c[0]); const pick = []; for (const s of c.slice(1)) { assert(A.allowed(s).every((x) => A.SUBJECTS[x]), c[0]); pick.push(A.allowed(s).find((x) => !pick.includes(x))); } assert.equal(A.fit(c, pick).n, 3, c[0]); }
assert.equal(A.fit(find('Medicine and Surgery'), ['BIO', 'CHE', 'PHY']).n, 3); assert.equal(A.fit(find('Medicine and Surgery'), ['BIO', 'CHE', 'MAT']).n, 2); assert.equal(A.fit(find('Law'), ['LIT', 'GOV', 'CRS']).n, 3); assert.equal(A.fit(find('Law'), ['GOV', 'CRS', 'ECO']).n, 2);
console.log('All admission tests passed.', Object.keys(A.SCHOOLS).length, 'formulas,', n, 'cut-offs,', S.length, 'courses');
