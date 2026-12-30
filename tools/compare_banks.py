#!/usr/bin/env python3
"""Compare two question banks by what students see:  python3 tools/compare_banks.py old_folder new_folder"""
import collections, json, os, sys
def load(root):
    out = {}
    for d, _, fs in os.walk(root):
        for f in fs:
            if f == 'index.json': continue
            j = json.load(open(os.path.join(d, f), encoding='utf-8')); school = 'subjects' in j
            for sid, qs in (j['subjects'] if school else {j['subject']: j['questions']}).items():
                ps = j.get('passages', {}); name = os.path.relpath(os.path.join(d, f), root) + ' ' + sid
                out[name] = collections.Counter(json.dumps([q['q'], q['o'], q['a'], q['e'], q['level'], q.get('year'), None if school else [q.get('topic'), q.get('part'), q.get('note'), q.get('gap')], q.get('tag'), q.get('img'), ps.get(q.get('passage'))], ensure_ascii=False) for q in qs)
                out[name + ' theory'] = collections.Counter(json.dumps([t['q'], t['a'], t.get('marks'), t.get('topic')], ensure_ascii=False) for t in j.get('theory', []))
    return out
a, b = load(sys.argv[1]), load(sys.argv[2]); bad = 0
for k in sorted(set(a) | set(b)):
    x, y = a.get(k, collections.Counter()), b.get(k, collections.Counter())
    for sign, diff in (('missing', x - y), ('new or changed', y - x)):
        for q in list(diff)[:3]: print(sign, k, q[:300])
        bad += sum(diff.values())
print('differences:', bad, '| compared', sum(sum(c.values()) for c in a.values()), 'with', sum(sum(c.values()) for c in b.values())); sys.exit(bool(bad))
