// Tests for the exam core:  node tools/test_exam.mjs
import { createRequire } from 'module';
import fs from 'fs';
import assert from 'assert';
import vm from 'vm';
const root = new URL('..', import.meta.url).pathname, ctx = { module: { exports: {} }, console };
vm.runInNewContext(fs.readFileSync(root + 'Assets/js/exam/core.js', 'utf8'), Object.assign(ctx, { Math, Map, Set, JSON, Date, Object, String, Error }));
const X = ctx.module.exports, bank = n => JSON.parse(fs.readFileSync(`${root}quizzes/bank/${n}.json`));
const index = bank('index'), count = (l, f) => l.reduce((o, q) => (o[f(q)] = (o[f(q)] || 0) + 1, o), {});
const textOf = (b, id) => { const q = b.questions.find(q => q.id === id); return q.o[q.a]; };

// JAMB English follows the syllabus every time, and every passage question has its passage
const en = bank('english');
for (let i = 0; i < 400; i++) {
  const s = X.setSubject(en, { n: 60, pattern: 'jamb' });
  assert.equal(s.items.length, 60); assert.equal(new Set(s.items.map(q => q.id)).size, 60);
  const c = count(s.items, q => q.part), novel = !!c.novel;
  assert.deepEqual(c, { comprehension: novel ? 5 : 10, cloze: 10, ...(novel ? { novel: 10 } : {}), interpretation: 5, antonym: 5, synonym: 5, grammar: novel ? 10 : 15, vowel: 2, consonant: 2, rhyme: 2, stress: 2, emphatic: 2 });
  s.items.forEach(q => { if (q.passage) assert(s.passages[q.passage].text.length > 0, q.id); assert.equal(q.o[q.a], textOf(en, q.id)); });
  assert.deepEqual(s.items.filter(q => q.part === 'cloze').map(q => q.gap), [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
}
// Every subject: right number, no repeats, right answer still right after the options are mixed
for (const id of Object.keys(index.subjects)) {
  const b = bank(id);
  for (let i = 0; i < 60; i++) {
    const s = X.setSubject(b, { n: 40 });
    assert.equal(s.items.length, Math.min(40, id === 'english' ? 40 : b.questions.length), id);
    assert.equal(new Set(s.items.map(q => q.q + q.o.slice().sort())).size, s.items.length, id);
    s.items.forEach(q => assert.equal(q.o[q.a], textOf(b, q.id)));
  }
  for (const level of ['easy', 'medium', 'hard']) { const s = X.setSubject(b, { n: 40, level }); assert(s.items.length >= 5); if (s.note !== 'level') s.items.forEach(q => assert.equal(q.level, level)); }
  for (const topic of Object.keys(index.subjects[id].topics)) assert(X.setSubject(b, { n: 40, topic }).items.every(q => q.topic === topic && (!q.passage || b.passages[q.passage])));
}
// New questions come before ones already met
{ const b = bank('physics'), used = {}; const met = new Set(); for (let i = 0; i < 5; i++) X.setSubject(b, { n: 40 }, Math.random, used).items.forEach(q => { met.add(q.id); used[q.id] = (used[q.id] || 0) + 1; }); assert(met.size > 180, 'physics freshness ' + met.size); }
// Marking: all right, all wrong, half, blank, and small subjects are fair
const mk = (n, id = 'x') => ({ id, name: id, items: Array.from({ length: n }, (_, i) => ({ id: 'q' + i, q: 'q', o: ['a', 'b'], a: 1, topic: 't' + i % 2 })) });
const ans = (subs, f) => Object.fromEntries(subs.flatMap(s => s.items.map((q, i) => [X.key(s, q), f(q, i, s)])));
{ const four = [mk(60, 'english'), mk(40, 'a'), mk(40, 'b'), mk(40, 'c')];
  assert.equal(X.mark(four, ans(four, q => q.a)).totalMarks, 400); assert.equal(X.mark(four, ans(four, () => 0)).totalMarks, 0); assert.equal(X.mark(four, {}).answered, 0);
  const r = X.mark(four, ans(four, (q, i, s) => s.id === 'a' ? 1 : 0)); assert.equal(r.totalMarks, 100); assert.equal(r.subjects[1].marks, 100); assert.equal(r.subjects[2].marks, 0);
  assert.equal(X.mark([mk(10)], ans([mk(10)], (q, i) => i < 5 ? 1 : 0)).totalMarks, 50); }
// Post-UTME: every school and faculty gets a full paper with no repeats
const schools = fs.readFileSync(root + 'Assets/js/post-utme-prep.js', 'utf8').match(/^ {4}(\w+): \{/gm).map(x => x.trim().split(':')[0]);
for (const sc of schools) for (const f of ['science', 'arts', 'commercial']) {
  const own = index.schools[sc] ? bank('post-utme/' + sc).subjects : {};
  for (const { id, n } of X.schoolPlan(sc, f)) {
    const s = X.setSubject(bank(id), { n, first: (own[id] || []).filter(q => !q.tag || q.tag === 'general' || q.tag === f), tag: f });
    assert.equal(s.items.length, n, `${sc} ${f} ${id} ${s.items.length}/${n}`); assert.equal(new Set(s.items.map(q => q.q + q.o.slice().sort())).size, n, `${sc} ${id} repeat`);
  }
}
// OAE's own questions: kept apart, always labelled, and never hidden among past questions
for (const [id, s] of Object.entries(index.oae)) {
  const past = bank(id), own = bank('oae/' + id), run = (kind, want) => { const r = X.withOurs(past, kind === 'past' ? null : own, kind, want, Math.random, {}); return X.setSubject(r.bank, r.want, Math.random, {}).items; };
  assert.equal(own.questions.length, s.count); assert(own.questions.every(q => q.oae && !q.year && (!q.n || own.notes[q.n])), id);
  const all = new Map(past.questions.concat(own.questions).map(q => [q.id, q])); assert.equal(all.size, past.questions.length + own.questions.length, id + ' ids');
  for (let i = 0; i < 40; i++) {
    for (const level of ['', 'easy', 'medium', 'hard']) {
      const need = Math.min(40, own.questions.filter(q => !q.basic && (!level || q.level === level)).length), a = run('oae', { n: 40, level }), b = run('both', { n: 40, level }), ids = x => new Set(x.map(q => q.id)).size;
      assert.equal(a.length, need); assert(a.every(q => q.oae && !q.basic && (!level || q.level === level))); assert(b.length >= need, id + level); assert.equal(ids(b), b.length); assert(b.some(q => q.oae));
      a.concat(b).forEach(q => { const o = all.get(q.id); assert.equal(q.o[q.a], o.o[o.a]); });
    }
    assert(run('past', { n: 40 }).every(q => !q.oae));
  }
  for (const [topic, n] of s.topics) { const r = run('oae', { n: 100, topic }); assert.equal(r.length, n, topic); }
}
console.log('All exam tests passed.', schools.length, 'schools,', Object.keys(index.subjects).length, 'subjects');
