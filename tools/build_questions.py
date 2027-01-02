#!/usr/bin/env python3
"""Build the clean question bank the website uses.

  python3 tools/build_questions.py

Reads   quizzes/data/        (where people add and correct questions)
Writes  quizzes/bank/        (what the website loads; never edit by hand)
        tools/question-report.md  (what was left out, and why)
When quizzes/data/sheet/MAIN exists, every question comes from the OAE Questions Google Sheet
(tools/sync_sheet.py copies it to quizzes/data/sheet/questions.json).
Stops with an error if any question in the finished bank is broken.
"""
import fractions as drawn, oae_questions, question_notes, hashlib, collections, difflib, glob, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(ROOT, 'quizzes/data'), os.path.join(ROOT, 'quizzes/bank')
NOVEL = {'title': 'Wounds to Wings', 'author': 'Samuel Adekoya', 'exam': 2027}
NAMES = {'english': 'Use of English', 'mathematics': 'Mathematics', 'physics': 'Physics', 'chemistry': 'Chemistry', 'biology': 'Biology',
         'economics': 'Economics', 'accounting': 'Accounting', 'government': 'Government', 'literature': 'Literature in English', 'crs': 'CRS',
         'irs': 'IRS', 'geography': 'Geography', 'history': 'History', 'agricultural-science': 'Agricultural Science',
         'further-mathematics': 'Further Mathematics', 'commerce': 'Commerce', 'french': 'French', 'yoruba': 'Yoruba', 'igbo': 'Igbo',
         'hausa': 'Hausa', 'music': 'Music', 'fine-arts': 'Fine Arts', 'arabic': 'Arabic', 'home-economics': 'Home Economics',
         'physical-health-education': 'Physical & Health Education', 'general-paper': 'General Paper'}
TOPICS = {'Heat and Thermodynamics': 'Heat', 'Heat & Thermodynamics': 'Heat', 'Thermodynamics': 'Heat', 'Optics': 'Light', 'Waves & Optics': 'Waves',
          'Electricity and Heat': 'Electricity', 'Physics': 'General Physics', 'Non-Profit': 'Non-Profit Organizations', 'Public Sector': 'Public Sector Accounting',
          'Development Economics': 'Economic Development', 'International Economics': 'International Trade', 'Number Bases': 'Number & Numeration',
          'Arithmetic': 'Number & Numeration', 'Logarithms': 'Number & Numeration', 'Indices': 'Number & Numeration', 'Surds': 'Number & Numeration',
          'Trigonometry': 'Geometry & Trigonometry', 'Geometry': 'Geometry & Trigonometry', 'Coordinate Geometry': 'Geometry & Trigonometry',
          'Mensuration': 'Geometry & Trigonometry', 'Variation': 'Algebra', 'Sequence and Series': 'Algebra', 'Probability': 'Statistics'}

# Questions a student cannot answer, or whose saved answer is clearly wrong. Checked by reading them.
LEAVE_OUT = {**{f'PHY-JAMB-{n}': 'needs a diagram we do not have' for n in ('183', '190', '198', '240', '289', '321', '324')},
             'MATH-JAMB-183': 'needs a diagram we do not have',
             **{f'MATH-JAMB-{n}': 'the saved answer is wrong (another copy is right)' for n in ('088', '304', '311', '317', '339', '344', '348')},
             'MATH-JAMB-243': 'the working gives 8.1, not the saved answer',
             'GOV-JAMB-714': 'the other copy is more exact', 'unilag-math-037': 'the saved answer is wrong (another copy is right)',
             'ENG-JAMB-021': 'asks about text that is not in the passage', 'ENG-JAMB-095': 'the marked word was never recorded',
             'ENG-JAMB-041': 'the saved answer looks wrong', 'ENG-JAMB-166': 'the saved answer looks wrong'}

# The words that are underlined in the real paper
UNDERLINE = {'029': 'bore', '030': 'concurrently', '031': 'symmetry', '032': 'insolvent', '037': 'an optimist', '038': 'go into', '044': 'stared', '153': 'brief and to the point',
 '154': 'aversion', '155': 'taken in', '158': 'difficult to believe', '160': 'trudge along', '165': 'gesticulates', '168': 'siren', '169': 'big', '170': 'took a quick look at',
 '229': 'penury', '230': 'prodigal', '232': 'Colossal', '257': 'freelance', '258': 'jaundiced', '262': 'immune to', '265': 'review', '266': 'ostracized', '267': 'flanked',
 '268': 'unseemly', '379': 'bring up', '380': 'jealous', '381': 'officious', '382': 'regrets', '383': 'souvenirs', '384': 'jaundiced', '386': 'ostracized', '387': 'manifested',
 '388': 'wholesome', '231': 'innocuous', '389': 'gentle', '390': 'lightly', '391': 'bleak', '025': 'dark horse', '026': 'small fry', '027': 'with his heart in his mouth',
 '028': 'leader', '033': 'fell through', '034': 'broke even', '035': 'put the recruits through', '036': 'a breakthrough', '039': 'held up', '040': 'has a heart of stone',
 '043': 'neck and neck', '045': 'presented a bold front', '046': 'at close quarters', '047': "the poor woman's hair stood on end", '156': 'crux of the matter',
 '161': 'a standing ovation', '162': 'wide of the mark', '163': 'answer for', '164': 'take the part of', '259': 'point blank', '260': 'did not ring true',
 '261': 'a cock and bull story', '263': 'lost ground', '385': 'point-blank'}

NOTE = {'synonym': 'Choose the option nearest in meaning to the underlined word or phrase.', 'antonym': 'Choose the option opposite in meaning to the underlined word.',
        'interpretation': 'Choose the option that best explains the information in the sentence.', 'idiom': 'Choose the option that best explains the underlined expression.',
        'grammar': 'Choose the option that best completes the gap.',
        'vowel': 'Choose the option that has the same vowel sound as the one represented by the underlined letter(s).',
        'consonant': 'Choose the option that has the same consonant sound as the one represented by the underlined letter(s).',
        'rhyme': 'Choose the option that rhymes with the given word.', 'stress': 'Choose the option with the correct stress. The stressed syllable is in capital letters.',
        'emphatic': 'The word in capital letters has the emphatic stress. Choose the question to which the sentence is the right answer.'}
PART_TOPIC = {'comprehension': 'Comprehension', 'cloze': 'Cloze passage', 'novel': 'Reading text', 'synonym': 'Synonyms', 'antonym': 'Antonyms',
              'interpretation': 'Sentence interpretation', 'grammar': 'Basic grammar', 'vowel': 'Oral forms', 'consonant': 'Oral forms', 'rhyme': 'Oral forms',
              'stress': 'Oral forms', 'emphatic': 'Oral forms'}
ELEMENTS = set('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Cr Mn Fe Co Ni Cu Zn Br Ag Sn I Ba Pt Au Hg Pb Rb Sr Cd U'.split())

# Explanations that admit the saved answer does not fit
DOUBT = re.compile(r"\bnot match(?:ing)?\b(?! the RMM| in administrative)|\bgiven options|not (?:in|among) (?:the )?(?:given )?options|that's not|closest (?:is|given|option)|\bwait\b|let me|recalc|"
                   r"answer (?:given|key)|plausible|jamb key|original (?:had|jamb|may|might|question)|i'll keep|suggest\w* (?:a )?different|error in (?:the )?(?:question|original)|incorrect\. but|"
                   r"none correctly|cannot determine|\?\s*(?:actually|but|no,|if|the answer|jamb|convert|a straight|assum)|= ?[^=?]{1,20}\? |likely an error|if his name|both .{3,40} are correct\?", re.I)

CHEM = ('chemistry', 'biology')
NO_GAPS = ('mathematics', 'further-mathematics', 'physics', 'chemistry', 'accounting')

report = []
def leave(subject, q, why): report.append((subject, str(q.get('id')), why, re.sub(r'\s+', ' ', str(q.get('question', '')))[:90]))

def read(path):
    with open(path, encoding='utf-8-sig') as f: d = json.load(f)
    return d if isinstance(d, list) else d.get('questions', [])

def opened(items):
    """Open groups: some entries hold a list of questions inside them."""
    for q in items:
        if 'questions' in q and 'question' not in q: yield from opened(q['questions'])
        else: yield q

def key(text): return re.sub(r'[^\w%+\-=/^.<>√²³°]+', ' ', re.sub(r'</?\w+>|\*', '', str(text)).lower()).strip(' .')

def formula(m):
    parts = re.findall(r'[A-Z][a-z]?', m[0])
    return re.sub(r'(?<=[A-Za-z)])(\d+)', r'<sub>\1</sub>', m[0]) if all(p in ELEMENTS for p in parts) else m[0]

def text(value, chem=False, underlined=False, gaps=False):
    """Plain text with a few safe tags. Maths inside $...$ or \\(...\\) is left for MathJax."""
    s, kept = str(value if value is not None else ''), []
    def keep(m): kept.append(m[0]); return f'\x01{len(kept)-1}\x02'
    s = re.sub(r'\\\[.*?\\\]|\$\$.*?\$\$|\\\(.*?\\\)|\$[^$\n]+?\$', keep, s, flags=re.S)
    s = re.sub(r'\s*\(REPLACEMENT\b[^)]*\)?', '', s)
    s = re.sub(r'\s*From (?:the (?:words? )?(?:list of words )?(?:lettered )?|options? )A to D,.*$', '', s, flags=re.S)
    s = re.sub(r'\s*From the (?:list of )?words lettered A to D.*$', '', s, flags=re.S)
    s = re.sub(r'(?<!&)#(?=\d)', '₦', s); s = re.sub(r'&(?!#?\w+;)', '&amp;', s)
    s = re.sub(r'<(?!/?(?:b|i|u|em|strong|sub|sup|br)\s*/?>)', '&lt;', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<u>\1</u>' if underlined else r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?![\s*])([^*]+?)\*(?!\w)', r'<i>\1</i>', s)
    s = re.sub(r'\^\(([^()]+)\)', r'<sup>\1</sup>', s); s = re.sub(r'\^\{([^}]+)\}', r'<sup>\1</sup>', s); s = re.sub(r'\^(-?\w+)', r'<sup>\1</sup>', s)
    s = re.sub(r'_\{([^}]+)\}', r'<sub>\1</sub>', s); s = re.sub(r'(?<=[A-Za-z])_(\w)\b', r'<sub>\1</sub>', s)
    if chem:
        s = re.sub(r'CnH2n(\+[12]|-2)?', lambda m: 'C<sub>n</sub>H<sub>2n' + (m[1] or '') + '</sub>', s)
        s = re.sub(r'(?<![A-Za-z])(?=[A-Za-z()]*\d)(?:[A-Z][a-z]?\d*|\((?:[A-Z][a-z]?\d*)+\)\d*)+(?![\w])', formula, s)
    if gaps: s = re.sub(r'(?<!\d)(?:\.{3,}|…+\.*|_{3,}|\.{2}\s*(?=\w))', ' ______ ', s); s = re.sub(r'[ \t]{2,}', ' ', s)
    return re.sub(r'\x01(\d+)\x02', lambda m: kept[int(m[1])], s).strip()

def year(value):
    m = re.search(r'(19|20)\d\d', str(value or ''))
    return int(m[0]) if m else None

def clean(q, subject, prefix='', checked=False):
    """One raw question -> one clean question, or None with a reason in the report."""
    raw, o, a = str(q.get('question') or ''), q.get('options'), q.get('answer')
    if q.get('id') in LEAVE_OUT: return leave(subject, q, LEAVE_OUT[q['id']])
    if not raw.strip(): return leave(subject, q, 'no question text')
    if not isinstance(o, list) or len(o) < 2: return leave(subject, q, 'no options')
    o = [str(x).strip() for x in o]
    if isinstance(a, str): a = int(a) if a.isdigit() and a not in o else o.index(a.strip()) if a.strip() in o else None
    if a is None: return leave(subject, q, 'no answer saved')
    if not 0 <= a < len(o): return leave(subject, q, 'the saved answer matches no option')
    if len({key(x) or x for x in o}) < len(o) and len(set(o)) < len(o): return leave(subject, q, 'two options are the same')
    why = str(q.get('explanation') or '')
    if not checked and (subject != 'english' and DOUBT.search(why) or subject == 'english' and re.search(r'incorrect\. but|\bwait\b|not in options', why, re.I)): return leave(subject, q, 'the explanation says the saved answer does not fit')
    chem, und = subject in CHEM, 'underlin' in raw.lower()
    c = {'id': prefix + str(q.get('id')), 'q': text(raw, chem, und, subject not in NO_GAPS), 'o': [text(x, chem) for x in o], 'a': a, 'e': text(re.sub(r'^\[Explanation needed.*?\]$', '', str(q.get('explanation') or '')), chem)}
    t = re.split(r' - |: ', str(q.get('topic') or ''))[0].strip()
    if t: c['topic'] = TOPICS.get(t, t)
    c['level'] = q.get('level') if q.get('level') in ('easy', 'medium', 'hard') else 'medium'
    if year(q.get('year')): c['year'] = year(q['year'])
    if 'generated' in str(q.get('year')).lower() or 'practice' in str(q.get('year')).lower(): c['oae'] = True; c.pop('year', None)
    if q.get('instruction'): c['note'] = text(q['instruction'])
    img = q.get('image') or q.get('diagramUrl')
    if img: c['img'] = img
    return c

def same_answer(a, b):
    x, y = key(a['o'][a['a']]), key(b['o'][b['a']])
    return x == y or len(x) > 20 and (' not ' in x) == (' not ' in y) and difflib.SequenceMatcher(None, x, y).ratio() > .93

def unique(items, subject):
    """Drop repeats, drop questions saved with two different answers, and make sure every ID is used once."""
    groups, ids, out, gone = collections.defaultdict(list), set(), [], set()
    for n, c in enumerate(items): groups[(c['q'] if c.get('part') in ('vowel', 'consonant', 'emphatic') else key(c['q']), c.get('passage'), c.get('part'))].append(n)
    for same in groups.values():
        while len(same) > 1:
            first = items[same[0]]; mine = {key(x) for x in first['o']}
            twins = [n for n in same if len(mine & {key(x) for x in items[n]['o']}) * 2 >= len(mine)] or same[:1]
            same = [n for n in same if n not in twins]
            if len(twins) < 2: continue
            if not all(same_answer(first, items[n]) for n in twins):
                for n in twins:
                    gone.add(n); report.append((subject, items[n]['id'], 'saved with two different answers', f"{items[n]['q'][:80]} -> {items[n]['o'][items[n]['a']][:60]}"))
            else:
                best = max(twins, key=lambda n: (bool(items[n]['e']), -n))
                for n in twins:
                    if n != best: gone.add(n); report.append((subject, items[n]['id'], 'repeat of ' + items[best]['id'], items[n]['q'][:90]))
    for n, c in enumerate(items):
        if n in gone: continue
        base, k = c['id'], 2
        while c['id'] in ids: c['id'] = f'{base}-{k}'; k += 1
        ids.add(c['id']); out.append(c)
    return out

def english(passages):
    raw = list(opened(read(f'{SRC}/english.json')))
    full = {}
    for q in raw:
        t = str(q.get('passageText') or '')
        if q.get('passageId') and len(t) > len(full.get(q['passageId'], '')): full[q['passageId']] = t
    for q in raw:
        kind, pid, n = q.get('type'), q.get('passageId'), str(q.get('id'))[-3:]
        if pid and len(full.get(pid, '')) < 200: leave('english', q, 'the passage was never saved'); continue
        c = clean(q, 'english')
        if not c: continue
        if pid:
            title = str(q.get('passageTitle') or '')
            passages[pid] = {'title': '' if full[pid].startswith(title) else text(title), 'text': text(full[pid])}
            c.update(passage=pid, part='comprehension')
        else:
            gap = '____' in c['q']
            c['part'] = {'synonym': 'synonym', 'antonym': 'antonym', 'interpretation': 'interpretation', 'idiom': 'interpretation'}.get(kind, 'grammar')
            if gap: c['part'] = 'grammar'
            if q['id'].startswith('ENG-JAMB') and n in UNDERLINE:
                if UNDERLINE[n] not in c['q']: sys.exit(f'Underline not found in {q["id"]}: {UNDERLINE[n]}')
                c['q'] = c['q'].replace(UNDERLINE[n], f'<u>{UNDERLINE[n]}</u>', 1)
            c['note'] = NOTE['idiom' if kind == 'idiom' and not gap else c['part']]
            if kind == 'register': c['note'] = 'Choose the word that names the offence or idea described.'
            if kind == 'phrasal-verb' and not gap or kind == 'fill-in' and not gap: c.pop('note')
        yield c
    for q in read(f'{SRC}/post-utme/unilag/english.json'):          # OAE's own words and grammar questions, useful for JAMB too
        if 'generated' not in str(q.get('year')): continue
        r = q['question']; c = clean(q, 'english', 'UL-')
        if not c: continue
        low = r.lower()
        c['part'] = 'antonym' if re.search(r'antonym|opposite', low) else 'synonym' if re.search(r'similar in meaning|nearest in meaning|underlined word', low) else \
            'interpretation' if re.search(r'idiom|phrase|this means', low) else 'grammar'
        yield c
    extra = json.load(open(f'{SRC}/extra/english-practice.json', encoding='utf-8'))
    for p in extra['cloze']:
        passages[p['id']] = {'title': p['title'], 'text': re.sub(r'\{(\d+)\}', r'<b class="gap" data-gap="\1">(\1) ______</b>', p['text']), 'cloze': True}
        for i, (o, e) in enumerate(p['gaps'], 1):
            yield {'id': f'{p["id"]}-{i}', 'q': f'Choose the best option for gap <b>({i})</b>.', 'o': o, 'a': 0, 'e': e, 'level': 'medium', 'part': 'cloze', 'passage': p['id'], 'gap': i, 'oae': True}
    for i, q in enumerate(extra['questions'], 1):
        c = {'id': f'ORAL-{i:03}', 'q': q['q'], 'o': q['o'], 'a': 0, 'e': q['e'], 'level': 'medium', 'part': q['part'], 'oae': True}
        if not q.get('full'): c['note'] = NOTE[q['part']]
        yield c
    yield from novel()

def novel():
    """The current JAMB novel. tools/build_novel.py writes this file from tools/novel/."""
    if not os.path.exists(f'{SRC}/extra/novel.json'): return
    for q in read(f'{SRC}/extra/novel.json'):
        c = clean(q, 'english', checked=True)
        if c: c['part'], c['ch'] = 'novel', q['chapter']; yield c

def check(name, questions, passages):
    ids = set()
    for c in questions:
        bad = not c['q'] or len(c['o']) < 2 or not 0 <= c['a'] < len(c['o']) or any(not x for x in c['o']) or c['id'] in ids or (c.get('passage') and c['passage'] not in passages)
        if bad: sys.exit(f'Broken question in {name}: {c}')
        ids.add(c['id'])

# ---- the Google Sheet ----
SHEET_PARTS = {'comprehension': 'Comprehension', 'cloze': 'Cloze passage', 'synonym': 'Synonyms', 'antonym': 'Antonyms', 'interpretation': 'Sentence interpretation', 'grammar': 'Basic grammar',
               'vowel': 'Vowels', 'consonant': 'Consonants', 'rhyme': 'Rhymes', 'stress': 'Word stress', 'emphatic': 'Emphatic stress'}
PART_OF = {v.lower(): k for k, v in SHEET_PARTS.items()}
PAPER_EXAMS = ('WAEC', 'NECO', 'GCE', 'NABTEB')
def slug(name): return re.sub(r'[^a-z]+', '-', str(name).lower()).strip('-')

def sheet_passages(rows):
    out = {}
    for p in rows:
        t = text(p['text']); cloze = len(re.findall(r'\(\d+\) ?_{3,}', t)) >= 5
        if cloze: t = re.sub(r'\((\d+)\) ?_{3,}', r'<b class="gap" data-gap="\1">(\1) ______</b>', t)
        out[p['code']] = {'title': text(p.get('title')), 'text': t, **({'cloze': True} if cloze else {})}
    return out

def sheet_question(q, sid, passages):
    raw = {'id': q['id'], 'question': q['question'], 'options': q['options'], 'answer': q['answer'], 'explanation': q.get('explanation'), 'topic': q.get('topic'),
           'level': q.get('level'), 'year': q.get('year'), 'instruction': q.get('instruction'), 'image': q.get('picture')}
    c = clean(raw, sid, checked=True)
    if not c: return None
    code = q.get('passage')
    if code:
        if code not in passages: return leave(sid, raw, f'there is no passage with the code {code}')
        c['passage'] = code
    if re.match(r'UL-unilag-eng-|ORAL-|CLZ-', c['id']): c['oae'] = True    # OAE wrote these. They are not past questions
    if q.get('department'): c['tag'] = q['department'].lower()
    if sid == 'english':
        part = 'novel' if q['exam'] == 'JAMB novel' else PART_OF.get(str(q.get('topic') or '').lower()) or ('comprehension' if code else 'grammar')
        c['part'], c['topic'] = part, PART_TOPIC[part]
        if part == 'cloze':
            n = re.search(r'\d+', q['question'])
            if not n or not code: return leave(sid, raw, 'a cloze question needs its passage code and gap number')
            c['gap'] = int(n[0]); c['q'] = f'Choose the best option for gap <b>({n[0]})</b>.'
        if 'note' not in c and part in ('vowel', 'consonant', 'rhyme', 'stress', 'emphatic') and '?' not in c['q']: c['note'] = NOTE[part]
    return c

def from_sheet(tabs):
    """The same bank as main(), made only from the Sheet."""
    index = {'novel': NOVEL, 'subjects': {}, 'schools': {}, 'papers': []}; passages = sheet_passages(tabs['Passages']); schools, papers = {}, {}
    theory = [{'id': t['id'], 'subject': slug(t['subject']), 'exam': t.get('exam'), 'year': t.get('year'), 'marks': int(t['marks']) if str(t.get('marks')).isdigit() else None, 'topic': t.get('topic') or None, 'q': t['question'], 'a': t['answer']} for t in tabs['Theory']]
    for sid, name in NAMES.items():
        bank = []
        for q in next((rows for tab, rows in tabs.items() if slug(tab) == sid), []):
            c = sheet_question(q, sid, passages)
            if not c: continue
            exam, sch = q['exam'], str(q.get('school') or '').lower()
            if exam in ('JAMB', 'JAMB novel', 'JAMB + Post-UTME'): bank.append(c)
            if 'Post-UTME' in exam and sch:
                schools.setdefault(sch, {}).setdefault(sid, []).append({k: v for k, v in c.items() if k not in ('part', 'note', 'passage')} if sid == 'english' else dict(c))
                if sid == 'general-paper' and sch == 'unilag' and not re.search(r'unilag|university of lagos|akoka', c['q'] + str(c['o']), re.I): bank.append({**c, 'tag': c.get('tag', 'general')})
            if exam in PAPER_EXAMS and c.get('year'): papers.setdefault((exam.lower(), sid, c['year']), []).append(c)
        if sid == 'english': bank += novel()                          # these are not in the Sheet
        bank = unique(bank, sid); notes = question_notes.match(sid, bank); drawn.draw_all(sid, bank); used = {c['passage'] for c in bank if c.get('passage')}; ps = {k: v for k, v in passages.items() if k in used}
        check(sid, bank, ps); th = [{k: v for k, v in t.items() if k not in ('subject', 'exam', 'year')} for t in theory if t['subject'] == sid and not t['year']]
        write(f'{OUT}/{sid}.json', {'subject': sid, 'name': name, 'passages': ps, **({'notes': notes} if notes else {}), 'questions': bank, 'theory': th})
        index['subjects'][sid] = subject_index(name, bank, th)
    for sch, subs in sorted(schools.items()):
        subs = {sid: unique(qs, sid) for sid, qs in subs.items()}
        for sid, qs in subs.items(): drawn.draw_all(sid, qs); check(f'{sch} {sid}', qs, {})
        write(f'{OUT}/post-utme/{sch}.json', {'school': sch, 'subjects': subs}); index['schools'][sch] = {k: len(v) for k, v in subs.items()}
    for t in theory:
        if t['year'] and t['exam'] in PAPER_EXAMS: papers.setdefault((t['exam'].lower(), t['subject'], int(t['year'])), [])
    for (exam, sid, y), qs in sorted(papers.items()):
        qs = unique(qs, sid); ps = {c['passage']: passages[c['passage']] for c in qs if c.get('passage')}
        th = [{k: v for k, v in t.items() if k not in ('subject', 'exam', 'year')} for t in theory if (str(t['exam']).lower(), t['subject'], str(t['year'])) == (exam, sid, str(y))]
        if len(qs) < 10 and len(th) < 3: continue                      # a year opens when there is enough to practise
        name = f'papers/{exam}-{sid}-{y}.json'; check(name, qs, ps); write(f'{OUT}/{name}', {'exam': exam, 'subject': sid, 'year': y, 'passages': ps, 'questions': qs, 'theory': th})
        index['papers'].append({'exam': exam, 'subject': sid, 'year': y, 'file': name, 'count': len(qs), 'theory': len(th)})
    return index

def subject_index(name, qs, th):
    return {'name': name, 'count': len(qs), 'past': sum(not c.get('oae') for c in qs), 'theory': len(th), 'levels': dict(collections.Counter(c['level'] for c in qs)),
            'topics': dict(collections.Counter(c['topic'] for c in qs if c.get('topic')).most_common()), 'years': sorted({c['year'] for c in qs if c.get('year')}, reverse=True)}

def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f: json.dump(data, f, ensure_ascii=False, separators=(',', ':'))

def main():
    shutil.rmtree(OUT, ignore_errors=True)
    if os.path.exists(f'{SRC}/sheet/MAIN'): finish(from_sheet(json.load(open(f'{SRC}/sheet/questions.json', encoding='utf-8'))['tabs']))
    else: finish(from_files())

def from_files():
    theory = json.load(open(f'{SRC}/extra/theory-practice.json', encoding='utf-8'))
    index = {'novel': NOVEL, 'subjects': {}, 'schools': {}, 'papers': []}
    for sid, name in NAMES.items():
        passages = {}
        if sid == 'english': qs = list(english(passages))
        elif sid == 'general-paper':
            qs = []
            for q in read(f'{SRC}/post-utme/unilag/general-paper.json'):
                if re.search(r'unilag|university of lagos|akoka', str(q.get('question')) + str(q.get('options')), re.I): continue
                c = clean(q, sid)
                if c: c['tag'] = str(q.get('tag') or 'general').lower(); qs.append(c)
        else: qs = [c for c in (clean(q, sid) for q in opened(read(f'{SRC}/{sid}.json'))) if c]
        for c in qs:
            if c.get('part'): c['topic'] = PART_TOPIC[c['part']]
        qs = unique(qs, sid); check(sid, qs, passages)
        th = [{'id': f'{sid}-T{i}', 'oae': True, **t} for i, t in enumerate(theory.get(sid, []), 1)]
        write(f'{OUT}/{sid}.json', {'subject': sid, 'name': name, 'passages': passages, 'questions': qs, 'theory': th})
        index['subjects'][sid] = subject_index(name, qs, th)
    for folder in sorted(glob.glob(f'{SRC}/post-utme/*/')):
        school, subjects = os.path.basename(folder[:-1]), {}
        for path in sorted(glob.glob(folder + '*.json')):
            sid = os.path.basename(path)[:-5]; qs = []
            for q in opened(read(path)):
                c = clean(q, sid, f'{school}-{sid}-')
                if c and q.get('tag'): c['tag'] = str(q['tag']).lower()
                if c: qs.append(c)
            subjects[sid] = unique(qs, sid); check(path, subjects[sid], {})
        if subjects:
            write(f'{OUT}/post-utme/{school}.json', {'school': school, 'subjects': subjects})
            index['schools'][school] = {k: len(v) for k, v in subjects.items()}
    for path in sorted(glob.glob(f'{SRC}/papers/*/*.json')):       # real past papers: quizzes/data/papers/waec/biology-2024.json
        exam = os.path.basename(os.path.dirname(path)); m = re.fullmatch(r'([a-z-]+)-(\d{4})', os.path.basename(path)[:-5])
        if not m: sys.exit(f'Name this paper like biology-2024.json: {path}')
        d = json.load(open(path, encoding='utf-8-sig')); sid, y = m[1], int(m[2])
        qs = [c for c in (clean({'id': f'{exam}-{sid}-{y}-{i}', 'year': y, **q}, sid) for i, q in enumerate(d.get('objective', []), 1)) if c]; check(path, qs, {})
        th = [{'id': f'{exam}-{sid}-{y}-T{i}', 'q': str(t['question']), 'a': str(t.get('answer') or ''), 'marks': t.get('marks'), 'topic': t.get('topic')} for i, t in enumerate(d.get('theory', []), 1)]
        name = f'papers/{exam}-{sid}-{y}.json'; write(f'{OUT}/{name}', {'exam': exam, 'subject': sid, 'year': y, 'passages': {}, 'questions': qs, 'theory': th})
        index['papers'].append({'exam': exam, 'subject': sid, 'year': y, 'file': name, 'count': len(qs), 'theory': len(th)})
    return index

CHECKED = set()
def finish(index):
    # Some small subjects have 10 basic questions with one 'year' each, 2019 down to 2010. Nobody has checked them against real papers,
    # so the year is left off until somebody does. Nothing changes in the Google Sheet. Add a subject to CHECKED when its years are confirmed.
    for sid, s in index['subjects'].items():
        if s['count'] == 10 and len(s['years']) == 10 and sid not in CHECKED:
            path = f'{OUT}/{sid}.json'; data = json.load(open(path, encoding='utf-8'))
            for c in data['questions']: c.pop('year', None)
            s['years'] = []; write(path, data)
    # The ScoreForge app uses 'v' to know which subjects changed
    for sid, s in index['subjects'].items(): s['v'] = hashlib.md5(open(f'{OUT}/{sid}.json', 'rb').read()).hexdigest()[:10]
    banks = {sid: json.load(open(f'{OUT}/{sid}.json', encoding='utf-8'))['questions'] for sid in index['subjects']}
    index['oae'], left = oae_questions.build(OUT, NAMES, banks, write, check)
    for sid, page, code, why, t in left:
        if why != 'already in the bank': report.append((sid, f'{code} ({page})', 'an OAE question that cannot stand alone', t[:90]))
    write(f'{OUT}/index.json', index)
    by = collections.defaultdict(list)
    for r in report: by['Repeats' if r[2].startswith('repeat') else r[2][0].upper() + r[2][1:]].append(r)
    with open(os.path.join(ROOT, 'tools/question-report.md'), 'w', encoding='utf-8') as f:
        f.write('# Questions left out of the website\n\nMade by `tools/build_questions.py`. Fix a question in `quizzes/data/` and run it again to bring it back.\n')
        for why, rows in sorted(by.items(), key=lambda x: x[0] == 'Repeats'):
            f.write(f'\n## {why} ({len(rows)})\n\n')
            for s, i, w, t in rows: f.write(f'- {s} `{i}`: {t}' + (f' ({w})' if why == 'Repeats' else '') + '\n')
    total = sum(s['count'] for s in index['subjects'].values())
    print(f'{total} questions in {len(NAMES)} subjects;', {k: v['count'] for k, v in index['subjects'].items()})
    print(sum(s['count'] for s in index['oae'].values()), 'OAE practice questions;', {k: v['count'] for k, v in index['oae'].items()})
    print('schools', index['schools']); print('left out', {k: len(v) for k, v in by.items()})

if __name__ == '__main__': main()
