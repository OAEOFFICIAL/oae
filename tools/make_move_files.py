#!/usr/bin/env python3
"""One-time job: put the current questions in files that the Google Sheet can import (quizzes/data/move/)."""
import html, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_questions as B
OUT = f'{B.ROOT}/quizzes/data/move'
COLS = ['Approved?', 'Exam', 'Year', 'Question', 'A', 'B', 'C', 'D', 'E', 'Answer', 'Explanation', 'Topic', 'Passage', 'Instruction', 'School', 'Department', 'Picture', 'Level', 'Notes', 'ID']
removed = []
real_leave, real_unique = B.leave, B.unique
def leave(subject, q, why): removed.append((subject, q, why)); return real_leave(subject, q, why)
def unique(items, subject):
    n = len(B.report); out = real_unique(items, subject); why = {r[1]: r[2] for r in B.report[n:] if not r[2].startswith('repeat')}
    seen = set()
    for c in items:
        if c['id'] in why and c['id'] not in seen: seen.add(c['id']); removed.append((subject, c, why[c['id']]))
    return out
B.leave, B.unique = leave, unique

def cell(h, chem=False, gaps=False):
    """The easiest text to read in the Sheet that still gives exactly the same thing on the website."""
    h = h or ''; same = lambda s: B.text(s, chem, False, gaps) == h
    plain = html.unescape(re.sub(r'</?su[bp]>', '', h))
    small = html.unescape(re.sub(r'<sub>(.*?)</sub>', r'_{\1}', re.sub(r'<sup>(-?\w+)</sup>(?!\w)', r'^\1', h)))
    full = html.unescape(re.sub(r'<sub>(.*?)</sub>', r'_{\1}', re.sub(r'<sup>(.*?)</sup>', r'^{\1}', h)))
    for s in (plain, small, full, html.unescape(h), h):
        if same(s): return s
    sys.exit(f'Cannot move this text: {h}')

def main():
    B.main(); shutil.rmtree(OUT, ignore_errors=True)
    bank = lambda n: json.load(open(f'{B.OUT}/{n}.json', encoding='utf-8'))
    en = bank('english'); codes = {pid: f'P{i:03}' for i, pid in enumerate(en['passages'], 1)}; index = bank('index'); schools = {s: bank('post-utme/' + s)['subjects'] for s in index['schools']}
    tabs = {}
    def row(sid, c, exam, school='', yes='Yes', note=''):
        chem, gaps = sid in B.CHEM, sid not in B.NO_GAPS; o = [cell(x, chem) for x in c['o']] + [''] * 5
        r = {'Approved?': yes, 'Exam': exam, 'Year': str(c.get('year') or ''), 'Question': f'Gap {c["gap"]}' if c.get('gap') else cell(c['q'], chem, gaps), **dict(zip('ABCDE', o)), 'Answer': 'ABCDE'[c['a']],
             'Explanation': cell(c['e'], chem), 'Topic': B.SHEET_PARTS[c['part']] if c.get('part') else c.get('topic', ''), 'Passage': codes.get(c.get('passage'), ''), 'Instruction': cell(c.get('note')),
             'School': school.upper(), 'Department': c.get('tag', '').title(), 'Picture': c.get('img', ''), 'Level': c['level'].title(), 'Notes': note, 'ID': c['id']}
        tabs.setdefault(sid, []).append(r)
    for sid in B.NAMES:
        ul = {q['id'].replace('unilag-english-', 'UL-') for q in schools['unilag']['english']}
        for c in bank(sid)['questions'] if sid != 'general-paper' else []:
            if c['id'].startswith('UL-'):
                if c['id'] not in ul: sys.exit(c['id'])
                row(sid, {**c, 'id': c['id']}, 'JAMB + Post-UTME', 'unilag'); ul.discard(c['id'])
            else: row(sid, c, 'JAMB')
        for sch, subs in schools.items():
            for c in subs.get(sid, []):
                if sch == 'unilag' and sid == 'english' and c['id'].replace('unilag-english-', 'UL-') not in ul: continue
                row(sid, c, 'Post-UTME', sch)
    done = set()
    for sid, q, why in removed:
        i = str(q.get('id'))
        if (sid, i) in done or i.startswith('UL-'): continue
        done.add((sid, i)); m = re.match(r'(?:unilag|oau|ui|abu|lasu|futa|unn|buk|uniben|unilorin|uniport|funaab)(?=-)', i); school = m[0] if m else ''
        if 'q' in q: row(sid, q, 'Post-UTME' if school else 'JAMB', school, '', why); tabs[sid][-1]['ID'] = 'X-' + i; continue
        o = [str(x) for x in (q.get('options') or [])][:5]; a = q.get('answer'); a = o.index(a) if isinstance(a, str) and a in o else a
        r = dict.fromkeys(COLS, ''); r.update({'Exam': 'Post-UTME' if school else 'JAMB', 'School': school.upper(), 'Year': str(B.year(q.get('year')) or ''), 'Question': str(q.get('question') or ''), **dict(zip('ABCDE', o)),
            'Answer': 'ABCDE'[a] if isinstance(a, int) and 0 <= a < len(o) else '', 'Explanation': str(q.get('explanation') or ''), 'Topic': 'Comprehension' if q.get('type') == 'comprehension' else '' if sid == 'english' else re.split(r' - |: ', str(q.get('topic') or ''))[0],
            'Passage': codes.get(q.get('passageId'), ''), 'Level': str(q.get('level') or '').title() if q.get('level') in ('easy', 'medium', 'hard') else '', 'Notes': 'Removed: ' + why, 'ID': 'X-' + i}); tabs.setdefault(sid, []).append(r)
    for sid, rows in tabs.items():
        ids = [r['ID'] for r in rows]
        if len(set(ids)) < len(ids): sys.exit(f'{sid}: an ID is used twice {[i for i in ids if ids.count(i) > 1][:4]}')
        B.write(f'{OUT}/{sid}.json', {'columns': COLS, 'rows': [[r[c] for c in COLS] for r in rows]})
    B.write(f'{OUT}/passages.json', {'columns': ['Code', 'Title', 'Passage'], 'rows': [[codes[k], cell(p['title']), cell(re.sub(r'<b class="gap" data-gap="\d+">(.*?)</b>', r'\1', p['text']))] for k, p in en['passages'].items()]})
    B.write(f'{OUT}/theory.json', {'columns': ['Approved?', 'Exam', 'Subject', 'Year', 'Question', 'Model answer', 'Marks', 'Topic', 'ID'],
        'rows': [['Yes', 'WAEC', sid, '', t['q'], t['a'], str(t.get('marks') or ''), t.get('topic') or '', t['id']] for sid in B.NAMES for t in bank(sid)['theory']]})
    yes = sum(r['Approved?'] == 'Yes' for x in tabs.values() for r in x); print('approved', yes, 'to correct', sum(map(len, tabs.values())) - yes, {k: len(v) for k, v in tabs.items()})
main()
