/* Checks the CGPA maths. Run: node tools/test_cgpa.mjs */
import { createRequire } from 'module'; import assert from 'assert';
const C = createRequire(import.meta.url)('../Assets/js/cgpa.js');
assert.equal(C.sum(5, [[3, 'A'], [2, 'B']]).gpa, 4.6);
assert.equal(C.sum(5, [[2, 'A'], [3, 'B'], [3, 'B'], [2, 'A']]).gpa, 4.4);
assert.equal(C.sum(4, [[3, 'A'], [3, 'E'], [2, 'F']]).gpa, 1.5);
assert.equal(C.sum(5, [[3, 'A']], { cgpa: 3, units: 27 }).gpa, 3.2);
assert.equal(C.sum(5, []).gpa, 0);
for (const [s, g, k] of [[5, 4.5, 'First class'], [5, 4.49, 'Second class upper'], [5, 3.5, 'Second class upper'], [5, 2.4, 'Second class lower'], [5, 2.39, 'Third class'], [5, 1, 'Pass'], [5, .99, ''], [4, 3.5, 'First class'], [4, 3.49, 'Second class upper'], [4, 2, 'Second class lower'], [4, 1, 'Third class'], [4, .9, '']]) assert.equal(C.klass(s, g), k, s + ' ' + g);
// Reaching the average it asks for is always enough, and a little less is not
for (const s of [4, 5]) for (let i = 0; i < 4000; i++) {
  const units = 1 + Math.floor(Math.random() * 120), now = { units, points: Math.floor(Math.random() * units * s) }, left = 1 + Math.floor(Math.random() * 90), t = C.SCALES[s].classes[i % 4][1], n = C.need(now, left, t);
  const end = x => (now.points + left * x) / (units + left); assert(end(n) >= t - 1e-7); assert(end(n - .011) < t);
}
console.log('All CGPA tests passed');
