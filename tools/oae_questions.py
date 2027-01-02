"""OAE's own practice questions, taken from the tests at the end of the study notes.

They are NOT past questions, so they stay in their own files (quizzes/bank/oae/) and the website labels every one of them.
tools/build_questions.py runs this, so a new note brings its questions with it.
A question that only makes sense beside its note, or after the question before it, is left out.
"""
import collections, glob, hashlib, html, json, os, re

# Tests that need their passage beside them, or are not about one topic
SKIP = {'english': {'comprehension', 'cloze', 'summary-writing', 'essay-writing', 'letters-and-speeches', 'jamb-english-guide'}}
# Groups on a subject's page that come before JAMB level. Students can choose these topics, but a mixed test does not use them.
BASIC = {'Beginner', 'Junior secondary', 'Foundation', 'Starting Biology'}
FURTHER = 'Further Mathematics'
# Questions found by reading that need something the student cannot see. Add a question's ID to the file to leave it out.
LEAVE_OUT = set(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oae_left_out.txt'), encoding='utf-8').read().split())

plain = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
# Words that point back to an earlier question or to the story in the note
BACK = re.compile(r"\b(?:last|previous|first|earlier) (?:question|problem|example|idea)|(?:question|example|problem) (?:above|before)|\bfrom the last\b|\bthis (?:lesson|note|topic|page)\b|\bthe (?:note|lesson|opening story)\b"
                  r"|\b(?:judged|measured) by this\b|\bas before\b|\bsame (?:\w+ )?as in the\b|\bin the story\b|\bwe (?:met|saw)\b|\bin (?:the|our) (?:table|drawing|diagram|picture|graph)\b(?! of)", re.I)
START = re.compile(r"^(?:and|so|then|now|next|again|also|still|instead|this time|here|its?|his|her|their|he|she|they|there)\b", re.I)
def lonely(subject, q):
    """Why this question cannot stand alone, or None."""
    s = plain(q)
    if subject == 'english': return 'points back' if BACK.search(s) else None     # English questions are full of quoted sentences
    if BACK.search(s): return 'points back'
    if START.search(s) and not s.lower().startswith(('now that', 'there is', 'there are')): return 'carries on from the question before it'
    if re.match(r'(?:in|on|at|for|with|from|of) (?:that|those|this|these|the same) ', s, re.I): return 'carries on from the question before it'
    if re.match(r'(?:the|a) (?:new|other|second|third) |the same \w+[:,]|\w+ such ', s, re.I): return 'carries on from the question before it'
    if len(s.split()) < 3: return 'too short to stand alone'
    return None

def groups(subject):
    page = open(f'learn/{subject}/index.html', encoding='utf-8').read().split('<main')[1]; here, out = '', {}
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>|href="/learn/' + subject + r'/([a-z0-9-]+)/"', page, re.S):
        if m[1] is not None: here = plain(m[1])
        else: out.setdefault(m[2], here)
    return out

def collect(known):
    """known: {subject: set of question texts already in the bank}. Gives {subject: {questions, notes, topics}} and a list of what was left out."""
    out, left = {}, []
    for home in sorted(glob.glob('learn/*/index.html')):
        source = home.split('/')[1]
        if source == 'novels': continue
        where = groups(source)
        for path in sorted(glob.glob(f'learn/{source}/*/index.html')):
            slug = path.split('/')[2]
            if slug in SKIP.get(source, ()): continue
            page = open(path, encoding='utf-8').read(); m = re.search(r'id="qdata">(.*?)</script>', page, re.S); sizes = [int(n) for n in re.findall(r'<button type="button" data-n="(\d+)"', page)]
            if not m or len(sizes) != 3: continue
            rows = json.loads(m[1])
            if sum(sizes) != len(rows): raise SystemExit(f'The levels do not add up in {path}')
            subject = 'further-mathematics' if where.get(slug) == FURTHER else source; title = plain(re.search(r'<h1[^>]*>(.*?)</h1>', page, re.S)[1]).rstrip('.')
            box = out.setdefault(subject, {'questions': [], 'notes': {}, 'seen': set()}); box['notes'][slug] = {'t': title, 'u': f'/learn/{source}/{slug}/'}
            for n, (q, o, a, why) in enumerate(rows):
                fix = lambda s: re.sub(r'class="fr"', 'class="nfr"', str(s)); q, o, why = fix(q), [fix(x) for x in o], fix(why)
                code = f'OAE-{hashlib.md5((slug + q + "|".join(o)).encode()).hexdigest()[:8]}'; key = (plain(q).lower(), tuple(sorted(plain(x).lower() for x in o)))
                reason = 'found by reading' if code in LEAVE_OUT else lonely(source, q) or ('already in the bank' if key in box['seen'] or key[0] in known.get(subject, ()) else None)
                if reason: left.append((subject, slug, code, reason, plain(q))); continue
                box['seen'].add(key)
                level = 'easy' if n < sizes[0] else 'medium' if n < sizes[0] + sizes[1] else 'hard'
                box['questions'].append({'id': code, 'q': q, 'o': o, 'a': a, 'e': why, 'topic': title, 'level': level, 'n': slug, 'oae': True, **({'part': 'grammar'} if subject == 'english' else {}), **({'note': 'Choose the option that best explains the sentence.'} if slug == 'sentence-interpretation' and '?' not in q else {}), **({'basic': True} if where.get(slug) in BASIC else {})})
    # Questions written straight for practice, for subjects that have no notes yet: quizzes/data/oae/geography.json
    for path in sorted(glob.glob('quizzes/data/oae/*.json')):
        subject = os.path.basename(path)[:-5]; box = out.setdefault(subject, {'questions': [], 'notes': {}, 'seen': set()})
        for x in json.load(open(path, encoding='utf-8')):
            q, o = x['question'], x['options']; code = f'OAE-{hashlib.md5((subject + q + "|".join(o)).encode()).hexdigest()[:8]}'; key = (plain(q).lower(), tuple(sorted(plain(y).lower() for y in o)))
            reason = 'found by reading' if code in LEAVE_OUT else 'already in the bank' if key in box['seen'] or key[0] in known.get(subject, ()) else None
            if reason: left.append((subject, 'written', code, reason, plain(q))); continue
            box['seen'].add(key); box['questions'].append({'id': code, 'q': q, 'o': o, 'a': x['answer'], 'e': x['explanation'], 'topic': x['topic'], 'level': x['level'], 'oae': True})
    return out, left

def build(out_dir, names, banks, write, check):
    plain_known = {sid: {plain(c['q']).lower() for c in qs} for sid, qs in banks.items()}
    found, left = collect(plain_known); index = {}
    for sid, box in found.items():
        qs = box['questions']; check(f'OAE {sid}', qs, {}); topics = collections.OrderedDict()
        for c in qs: topics.setdefault(c['topic'], [0, c.get('basic', False)])[0] += 1
        write(f'{out_dir}/oae/{sid}.json', {'subject': sid, 'name': names[sid], 'passages': {}, 'notes': box['notes'], 'questions': qs})
        index[sid] = {'count': len(qs), 'mixed': sum(not c.get('basic') for c in qs), 'levels': dict(collections.Counter(c['level'] for c in qs)), 'topics': [[t, n, b] for t, (n, b) in topics.items()]}
    return index, left
