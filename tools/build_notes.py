"""Full-length notes, one page per topic. The words are in tools/notes/<topic>.py.
Run: python3 tools/build_notes.py            (live pages)
     python3 tools/build_notes.py tenses out.html   (one file to check before it goes live)
In the text, {words} are the subject (green), [words] are the verb (yellow) and ~words~ are red."""
import base64, importlib, json, re, sys
_here = sys.path.pop(0); import fractions, statistics; sys.path.insert(0, _here)  # Python's own fractions, not tools/fractions.py
from shell import page, write, e
sys.path[:0] = ['tools/notes', 'tools/notes/maths', 'tools/notes/biology', 'tools/notes/chemistry', 'tools/notes/physics', 'tools/notes/government', 'tools/notes/economics', 'tools/notes/commerce', 'tools/notes/accounting', 'tools/notes/literature']
LIVE_MATHS = ['number-bases', 'fractions-and-percentages', 'indices-logarithms-and-surds', 'sets', 'polynomials', 'variation', 'inequalities', 'progression', 'binary-operations', 'matrices-and-determinants', 'angles-polygons-and-circles', 'mensuration', 'loci', 'coordinate-geometry', 'trigonometry', 'counting-and-place-value', 'the-four-operations', 'factors-multiples-and-primes', 'differentiation', 'uses-of-differentiation', 'integration', 'charts-and-tables', 'mean-median-and-mode', 'range-variance-and-standard-deviation', 'permutation-and-combination', 'probability', 'fractions-from-zero', 'decimals-from-zero', 'money-and-change', 'telling-the-time', 'length-weight-and-capacity', 'shapes-and-symmetry', 'perimeter-and-area-from-zero', 'pictures-and-simple-charts', 'word-problems', 'directed-numbers', 'estimating-and-rounding', 'ratio-rate-and-percentage-from-zero', 'simple-interest-discount-and-bills', 'algebra-from-zero', 'simple-equations', 'word-problems-that-become-equations', 'graphs-of-straight-lines', 'angles-and-plane-shapes', 'construction-with-ruler-and-compasses', 'solid-shapes', 'pythagoras-from-zero', 'base-two', 'collecting-data', 'chance', 'logic-and-truth-tables', 'functions', 'rational-functions-and-partial-fractions', 'the-binomial-theorem', 'sequences-series-and-recurrence', 'linear-transformations', 'compound-and-multiple-angles', 'trigonometric-equations', 'circles-and-parabolas', 'more-differentiation', 'more-integration', 'correlation', 'binomial-and-poisson-distributions', 'vectors', 'forces-and-friction', 'motion-momentum-and-projectiles']
LIVE_MATHS = [x for x in LIVE_MATHS if __import__('os').path.exists(f'tools/notes/maths/{x}.py')]
SCI = {s: sorted(x[:-3] for x in __import__('os').listdir(f'tools/notes/{s}') if x.endswith('.py') and not x.endswith('kit.py')) for s in ('biology', 'chemistry', 'physics', 'government', 'economics', 'commerce', 'accounting', 'literature')}  # a science topic opens when its file is there
LIVE = ['concord', 'tenses', 'synonyms-and-antonyms', 'vowels', 'consonants', 'word-stress', 'rhymes-and-emphatic-stress', 'comprehension', 'cloze', 'sentence-interpretation', 'prepositions', 'question-tags-and-reported-speech', 'conditionals', 'comparison', 'spelling-and-punctuation', 'nouns-pronouns-and-articles', 'adjectives-adverbs-and-conjunctions', 'verbs-and-voice', 'clauses-and-sentences', 'figures-of-speech', 'essay-writing', 'letters-and-speeches', 'summary-writing', 'word-building', 'common-mistakes', 'intonation', 'reading-from-zero', 'first-sentences', 'jamb-english-guide']
MATH = False  # True while a mathematics page is being built
SYM = {'times': '×', 'div': '÷', 'le': '≤', 'ge': '≥', 'ne': '≠', 'cup': '∪', 'cap': '∩', 'in': '∈', 'notin': '∉', 'sub': '⊂', 'nsub': '⊄', 'empty': '∅', 'equiv': '≡', 'approx': '≈', 'pm': '±', 'dots': '…', 'so': '∴', 'deg': '°', 'pi': 'π', 'xi': 'ξ', 'U': '𝒰', 'N': '₦', 'to': '→', 'quad': '&emsp;', '%': '%', 'x': '×', 'dot': '·', '{': '{', '}': '}', 'inf': '∞', 'int': '<span class="ig">∫</span>', 'sum': 'Σ', 'sigma': 'σ', 'Phi': 'Φ', 'delta': 'δ', 'mu': 'μ', 'lambda': 'λ', 'phi': 'φ', 'and': '∧', 'or': '∨', 'then': '⇒', 'iff': '⇔', 'circ': '∘', 'ln': 'ln', 'sec': 'sec', 'cosec': 'cosec', 'cot': 'cot', 'R': 'ℝ', 'Z': 'ℤ'}
def tex(s):
    """A small maths writer: \\frac{a}{b}, \\sqrt{x}, \\sqrt[3]{x}, x^2, x^{-1}, a_2, \\times and so on."""
    out, i = '', 0
    def group(i):
        if s[i] != '{':
            if s[i] == '\\': k = re.match(r'\\([a-zA-Z]+|.)', s[i:])[0]; return tex(k), i + len(k)
            return tex(s[i]), i + 1
        d, j = 0, i
        while True:
            d += (s[j] == '{') - (s[j] == '}'); j += 1
            if not d: return tex(s[i + 1:j - 1]), j
    while i < len(s):
        c = s[i]
        if c == '\\':
            k = re.match(r'\\([a-zA-Z]+|.)', s[i:])[1]; i += len(k) + 1
            if k in ('pi', 'theta', 'alpha', 'beta', 'delta', 'mu', 'lambda', 'phi', 'sigma', 'omega', 'rho', 'eta', 'epsilon', 'tau', 'nu') and re.match(r' [a-zA-Z]', s[i:]): i += 1
            if k == 'frac': a, i = group(i); b, i = group(i); out += f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
            elif k == 'sqrt':
                n = ''
                if s[i] == '[': j = s.index(']', i); n = f'<sup class="rn">{s[i + 1:j]}</sup>'; i = j + 1
                a, i = group(i); out += f'<span class="rt">{n}<svg class="rs" viewBox="0 0 10 20" preserveAspectRatio="none" aria-hidden="true"><path d="M0 12.5l2-1.2L5.5 19.5 10 0"/></svg><span class="ro">{a}</span></span>'
            elif k in ('mat', 'dt'):
                d, j = 1, i + 1
                while d: d += (s[j] == '{') - (s[j] == '}'); j += 1
                rows = [r.split(',') for r in s[i + 1:j - 1].split(';')]; i = j
                out += f'<span class="mt {k}" style="grid-template-columns:repeat({len(rows[0])},auto)">' + ''.join(f'<span>{tex(c.strip())}</span>' for r in rows for c in r) + '</span>'
            elif k == 'dint': a, i = group(i); b, i = group(i); out += f'<span class="ig">∫</span><span class="lm"><span>{b}</span><span>{a}</span></span>'
            elif k == 'br': c, i = group(i); a, i = group(i); b, i = group(i); out += f'<span class="nw"><span class="sb">[</span>{c}<span class="sb">]</span><span class="lm"><span>{b}</span><span>{a}</span></span></span>'
            elif k == 'lim': a, i = group(i); out += f'<span class="li"><span>lim</span><span>{a}</span></span> '
            elif k == 'sum' and s[i:i + 2] == '_{':
                a, i = group(i + 1); b = ''
                if s[i:i + 1] == '^': b, i = group(i + 1)
                out += f'<span class="sg"><span>{b}</span><b>Σ</b><span>{a}</span></span>'
            elif k == 'vec': a, i = group(i); out += f'<b class="ve">{plain(a)}</b>'
            elif k == 'hat': a, i = group(i); out += f'<b class="ve hv">{plain(a)}</b>'
            elif k == 'bar': a, i = group(i); out += f'<span class="ov">{a}</span>'
            elif k == 'text': j = s.index('}', i); t = s[i + 1:j].replace('\\%', '%'); out += '\u00a0' + t[1:] if t[:1] == ' ' and len(t) < 7 else t; i = j + 1
            else: out += ('\u2009' if k in ('sin', 'cos', 'tan', 'log', 'ln', 'sec', 'cosec', 'cot') and out[-1:].isalnum() or k in ('sin', 'cos', 'tan', 'log', 'ln', 'sec', 'cosec', 'cot') and out.endswith(('</i>', '</sup>', '</span>')) else '') + (SYM.get(k) or {' ': '&nbsp;', ',': ' ', 'log': 'log', 'alpha': 'α', 'beta': 'β', 'gamma': 'γ', 'Delta': 'Δ', 'propto': '∝', 'ast': '∗', 'oplus': '⊕', 'theta': 'θ', 'omega': 'ω', 'rho': 'ρ', 'eta': 'η', 'epsilon': 'ε', 'Omega': 'Ω', 'tau': 'τ', 'nu': 'ν', 'sin': 'sin', 'cos': 'cos', 'tan': 'tan'}[k])
            if k in ('sin', 'cos', 'tan', 'sec', 'cosec', 'cot', 'ln') and s[i:i + 1] == ' ': out += '\u00a0\u2060'; i += 1
        elif c == '(' and '\\frac' in s[i:close(s, i)]:
            j = close(s, i); out += f'<span class="pb">(</span>{tex(s[i + 1:j - 1])}<span class="pb">)</span>'; i = j
        elif c in '^_': a, i = group(i + 1); out += f'{chr(0x2060) if c == "^" and out else ""}<{"sup" if c == "^" else "sub"}>{chr(0x2060) if c == "^" and out and "fr" in a else ""}{a}</{"sup" if c == "^" else "sub"}>'
        elif c == '-': out += '−'; i += 1
        elif c == "'": out += '′'; i += 1
        elif c == '*': out += '×'; i += 1
        elif c == '<': out += '&lt;'; i += 1
        elif c == '>': out += '&gt;'; i += 1
        elif c.isascii() and c.isalpha():
            w = re.match(r'[a-zA-Z]+', s[i:])[0]; i += len(w); out += f'<i>{w}</i>' if len(w) < 4 and w not in ('in', 'of', 'or', 'is', 'to', 'and', 'mod', 'for', 'but', 'two', 'ten', 'six', 'log', 'cm', 'kg', 'km') else w
        elif c in '{}': i += 1
        else: out += c; i += 1
    return out
def close(s, i):
    """The place just after the bracket that closes the one at i."""
    d, j = 1, i + 1
    while d and j < len(s): d += (s[j] == '(') - (s[j] == ')'); j += 1
    return j
def plain(s): return re.sub('<[^>]+>', '', s)
def mathed(fn):
    """Keeps $...$ away from the other marks, then puts the finished maths back."""
    def g(t):
        t = t.replace("\\'", "'"); box = []
        if MATH: t = re.sub(r'\(([−-]?[\d.a-z]{1,4}), ([−-]?[\d.a-z]{1,4})\)', '(\\1,\u00a0\\2)', t); t = re.sub(r'\b([xy])-axis', r'<span class="nw">\1-axis</span>', t); t = re.sub(r'(\d) (?=\d{3}(?!\d))', '\\1\u00a0', t); t = re.sub(r'(\d) (?=(?:cm|m|km|mm|g|kg|N|J)\b)', '\\1\u00a0', t); t = re.sub(r'\b(\d) × (?=\d\b)', '\\1\u00a0×\u00a0', re.sub(r'\b([A-Z]|\d+) : (?=[A-Z]\b|\d)', '\\1\u00a0:\u00a0', t))
        def take(k): h = tex(k[1]); box.append(f'<span class="mx{" nw" if len(plain(h)) < 20 else ""}">{h}</span>'); return f'\x00{len(box) - 1}\x01'
        r = fn(re.sub(r'\$([^$]+)\$', take, t)); return re.sub('\x00(\\d+)\x01', lambda k: box[int(k[1])], r)
    return g
def quads(s):
    o = [tex(x) for x in s.split(r'\quad')]; return '&emsp; '.join(f'<span class="qn">{x}</span>' if len(plain(x)) < 26 and len(o) > 1 else x for x in o)
def eq(*lines):
    """Lines of working. Each line is maths, or (maths, a short reason)."""
    return '<div class="eq">' + ''.join(f'<p><span class="mx">{quads(l if isinstance(l, str) else l[0])}</span>{"" if isinstance(l, str) else "<small>" + m(l[1]) + "</small>"}</p>' for l in lines) + '</div>'
def fo(t):
    if t in ('Mr', 'Ar', 'Rf'): return f'<i>{t[0]}</i><sub>{t[1]}</sub>'
    t = re.sub(r'\^(\d*[+-])', lambda k: '<sup>' + k[1].replace('-', '−') + '</sup>', t); t = re.sub(r'(?<=[A-Za-z)\]])(\d+)', r'<sub>\1</sub>', t)
    return f'<span class="cf">{t.replace("<=>", "⇌").replace("->", "→")}</span>'
def form(t): return re.sub(r'‹(.+?)›', lambda k: fo(k[1]), t)
@mathed
def ip(t): return form(t) if MATH else re.sub(r'\^([^^]+)\^', r'<span class="ipa">/\1/</span>', t)
def hear(k):
    a = k[1].split('|'); w = re.sub('<.*?>', '', a[-1]); return f'<button type="button" class="hear" data-t="{w}" aria-label="Hear {w}">{a[0]}</button>'
def W(t): return ' '.join(f'%{x}%' for x in t.split())
@mathed
def m(t): return mark(t) if MATH else re.sub(r'(?<=[\s>(])-(\w+)', r'<span class="nb">-\1</span>', ip(re.sub(r'%([^%\s][^%]*)%', hear, mark(t))))
def mark(t): return re.sub(r'\{(.+?)\}', r'<b class="s">\1</b>', form(t)) if MATH else re.sub(r'~(.+?)~', r'<b class="op">\1</b>', re.sub(r'\[(.+?)\]', r'<b class="v">\1</b>', re.sub(r'\{(.+?)\}', r'<b class="s">\1</b>', t)))
def ex(l):
    w = {'r': 'Right', 'w': 'Wrong'}
    return '<ul class="ex">' + ''.join(f'<li class="{k}"><i>{w[k]}</i><span>{m(t)}</span></li>' if k in w else f'<li><span>{m(t)}</span></li>' for k, t in l) + '</ul>' if l else ''
def p(t): return f'<p>{m(t)}</p>' if t else ''
def turn(q, a, label='Your turn'): return f'<details class="try"><summary><small>{label}</small>{ip(q)}</summary><p>{m(a)}</p></details>'
def rules(groups, n=0):
    h = ''
    for g, l in groups:
        h += f'<h3 class="grp">{g}</h3>' if g else ''
        for t, *parts, q, a in l:
            n += 1; h += f'<article class="rule" id="r{n}"><h4><span>{n}</span><div>{ip(t)}</div></h4>' + ''.join(ex(x) if isinstance(x, list) else x if x.startswith(("<table", "<ol", "<div")) else p(x) for x in parts) + turn(q, a) + '</article>'
    return h
def table(head, rows, cls=''): return f'<table class="{cls}"><tr>' + ''.join(f'<th>{ip(x)}</th>' for x in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{m(x)}</td>' for x in r) + '</tr>' for r in rows) + '</table>'
def solve(l): return ''.join(f'<article class="solve"><h3>{ip(q)}</h3><ol>{"".join(f"<li>{m(x)}</li>" for x in s)}</ol></article>' for q, s in l)
def story(t):
    n = iter([0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0])
    def pair(k): o = (k[1], k[2]) if next(n) else (k[2], k[1]); return f'<span class="ch" data-a="{e(k[1])}">' + ''.join(f'<button type="button">{x}</button>' for x in o) + '</span>'
    return '<div class="story">' + re.sub(r'\(([^()/]+)\*/([^()]+)\)', pair, t) + '</div><p class="tell" aria-live="polite"></p>'
def sec(title, *parts, id=''): return f'<section{f" id={id}" if id else ""}><h2>{title}</h2>' + ''.join(x if x.startswith('<') else p(x) for x in parts) + '</section>'
def work(l, n=0):
    """Worked examples: (question, [steps], answer). The reader opens the steps one at a time."""
    h = ''
    for x in l:
        n += 1; q, s, a = x; h += f'<article class="wk"><h4><span class="no">Example {n}</span>{ip(q)}</h4><ol>' + ''.join(f'<li>{y if y.startswith("<div") else m(y)}</li>' for y in s) + f'</ol><p class="an"><b>Answer</b> {m(a)}</p></article>'
    return h
def steps(l): return '<ol class="steps">' + ''.join(f'<li><div><b class="q">{ip(a) if MATH else a}</b>{ip(b) if MATH else b}</div></li>' for a, b in l) + '</ol>'
def bank(l):
    """(word, sentence, meaning) cards with a button that covers the meanings."""
    return '<button type="button" class="cover" aria-pressed="false">Hide the answers and test me</button><div class="bank">' + ''.join(f'<article><h4>{w}</h4><p>{s}</p><div class="mean"><i>Meaning</i><span><b class="s">{a}</b></span></div></article>' for w, s, a in l) + '</div>'
def asker(seed):
    """Makes questions. The right answer goes to A, B, C and D equally often."""
    import random; r, pos = random.Random(seed), []
    def q(s, right, others, why, ok=True):
        assert ok, ('WRONG ANSWER', s, right)
        if isinstance(why, (list, tuple)): why = ''.join(f'<span class="st">{x}</span>' for x in why)
        if not pos: pos.extend(r.sample(range(4), 4))
        i = pos.pop(); o = r.sample(others, 3); o.insert(i, right); assert len(set(o)) == 4, s; return (s, o, i, why)
    return q
def count(groups): return sum(len(l) for _, l in groups)
def game(title, rounds):
    """A small opening game: (sentence, [choices], right index, reason, effect). The effect is a class that moves the sentence."""
    H = f'<div class="play pk"><p>{title}</p><div class="pkb"><p id="pkq" aria-live="polite"></p></div><div class="opts" id="pko"></div><p class="say" id="pks" aria-live="polite"></p></div>'
    return H, '<script>{const G=' + json.dumps(rounds, ensure_ascii=False).replace('<', chr(92) + 'u003c') + ''',$=i=>document.getElementById(i);let i=0,busy=false;
const show=()=>{const g=G[i];$('pkq').innerHTML=g[0];$('pkq').className='';$('pks').textContent='';$('pko').textContent='';g[1].forEach((t,k)=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>{if(busy)return;if(k!==g[2]){b.className='no';b.disabled=true;$('pks').textContent='Not that one. Look again.';return}
busy=true;b.className='ok';$('pkq').className=g[4]||'good';$('pks').innerHTML=g[3];setTimeout(()=>{i=(i+1)%G.length;show();busy=false},4300)};$('pko').append(b)})};show()}</script>'''
# a passage is (title, [paragraphs]); in a cloze passage __3__ is gap number 3
def gaps(t): return re.sub(r'__(\d+)__', r'<b class="gp" data-g="\1">\1</b>', t)
def passage(title, paras): return f'<div class="pass"><h3>{title}</h3>' + ''.join(f'<p>{gaps(x)}</p>' for x in paras) + '</div>'
def gapq(P, k, n, right, others, why, rnd):
    """A cloze question: shows the sentence around gap n. right = {gap: answer} for this passage."""
    s = next(x for t in P[k][1] for x in re.split(r'(?<=[.!?])\s+', t) if f'__{n}__' in x)
    s = re.sub(r'__(\d+)__', lambda g: '<b class="blank">?</b>' if int(g[1]) == n else f'<u>{right[int(g[1])]}</u>' if int(g[1]) < n else f'({g[1]})', s)
    o = [right[n], *others]; rnd.shuffle(o); return (f'Gap {n}. {s}', o, o.index(right[n]), why, k, n)
def contents(h):
    """Gives every section an id and lists them at the top of the page."""
    n, l = iter(range(1, 99)), []
    def f(x):
        i = x[1] or f'sec{next(n)}'; l.append((i, x[2])); return f'<section id="{i}"><h2>{x[2]}</h2>'
    h = re.sub(r'<section(?: id="?([^">]+)"?)?><h2>(.*?)</h2>', f, h)
    return '<details class="toc"><summary>What is on this page</summary><ol>' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in l + [('test', 'Now test yourself')]) + '</ol></details>' + h
LEVELS = {'Easy': 'Start here. These check that you understood the note.', 'Medium': 'These are like most exam questions.', 'Hard': 'These are difficult and tricky. Take a pen and a paper, and do not rush.'}
def body(N):
    if hasattr(N, 'LEVELS'): N.QUIZ = [q for k in LEVELS for q in N.LEVELS[k]]
    PS = getattr(N, 'PASS', []); js = lambda x: json.dumps(x, ensure_ascii=False).replace('<', chr(92) + 'u003c')
    for q in N.QUIZ:
        if PS and isinstance(q[5], list): assert q[5] and all(any(x in t for t in PS[q[4]][1]) for x in q[5]), q
    S = SUB; lv = '' if not hasattr(N, 'LEVELS') else '<div class="lv" id="lv" role="group" aria-label="Level">' + ''.join(f'<button type="button" data-n="{len(N.LEVELS[k])}" data-t="{v}"><b>{k}</b><small>{len(N.LEVELS[k])} questions</small></button>' for k, v in LEVELS.items()) + '</div><p class="lt" id="lt"></p>'
    return f'''<main id="main"><div class="top"><div class="w"><p class="from"><a href="/learn/{S[0]}/">{S[1]} notes</a></p><h1>{N.NAME}</h1><p class="lead">{N.LEAD}</p>{N.HERO}</div></div>
<div class="w">{contents(N.BODY)}</div>
<div class="quiz" id="test"><div class="w"><h2>Now test yourself</h2><p>OAE wrote these {f'{len(PS)} passages and ' if PS else ''}{len(N.QUIZ)} questions{getattr(N, 'STYLE', ' in the JAMB style')}. They are not past {'passages' if PS else 'questions'}.</p>{lv}{'<div class="read"><div class="pass" id="ps" tabindex="-1"></div>' if PS else ''}<div id="q"><p class="n" id="qn"></p><h3 id="qt" tabindex="-1"></h3><div class="o" id="qo"></div><p class="why" id="qy" aria-live="polite"></p><button class="go" id="next" type="button" hidden>Next question</button></div>{'</div>' if PS else ''}</div></div>
<div class="w end"><button type="button" class="done" id="done" data-s="{N.OLD}" data-k="{S[2]}">Mark as read</button>{getattr(N, "NEXT", "")}<a href="/learn/{S[0]}/">All {S[1]} topics</a><a href="/quizzes/practice/?subject={S[0]}">Practise {S[3]}</a></div></main>
<script type="application/json" id="qdata">{js([(ip(a), [ip(x) for x in b], c, m(d), *r) for a, b, c, d, *r in N.QUIZ])}</script>{f'<script type="application/json" id="pdata">{js([(t, [gaps(x) for x in l]) for t, l in PS])}</script>' if PS else ''}{N.SCRIPT}'''
SUBJECTS = {'english': ('english', 'English', 'oaeEnglishRead', 'Use of English'), 'mathematics': ('mathematics', 'Mathematics', 'oaeMathsRead', 'Mathematics'), 'biology': ('biology', 'Biology', 'oaeBiologyRead', 'Biology'), 'chemistry': ('chemistry', 'Chemistry', 'oaeChemistryRead', 'Chemistry'), 'physics': ('physics', 'Physics', 'oaePhysicsRead', 'Physics'), 'government': ('government', 'Government', 'oaeGovernmentRead', 'Government'), 'economics': ('economics', 'Economics', 'oaeEconomicsRead', 'Economics'), 'commerce': ('commerce', 'Commerce', 'oaeCommerceRead', 'Commerce'), 'accounting': ('accounting', 'Accounting', 'oaeAccountingRead', 'Accounting'), 'literature': ('literature', 'Literature', 'oaeLiteratureRead', 'Literature')}
SUB = SUBJECTS['english']
def build(name, subject='english'):
    global SUB, MATH; SUB = SUBJECTS[subject]; MATH = subject != 'english'
    if subject in ('government', 'economics', 'commerce', 'accounting', 'literature'):  # two subjects may have a topic with the same name
        import importlib.util as iu; sp = iu.spec_from_file_location(f'{subject}__{name}', f'tools/notes/{subject}/{name}.py'); N = iu.module_from_spec(sp); sp.loader.exec_module(N)
    else: N = importlib.import_module(name)
    if subject == 'english': import hard; hard.add(name, N)
    ids = re.findall(r'\bid="?([\w-]+)', re.sub(r'<script.*?</script>', '', (b := body(N)), flags=re.S)); assert len(ids) == len(set(ids)), ('the same id twice', [x for x in ids if ids.count(x) > 1])
    r = N, page(N.TITLE, N.DESC, f'/learn/{subject}/{name}/', b, ['note'], ['note']); MATH = False; SUB = SUBJECTS['english']; return r
if __name__ == '__main__':
    if len(sys.argv) > 2:
        N, h = build(*sys.argv[1].split('/')[::-1]) if '/' in sys.argv[1] else build(sys.argv[1], 'mathematics' if sys.argv[1] in LIVE_MATHS else next((s for s in SCI if sys.argv[1] in SCI[s]), 'english')); rd = lambda f: open(f, encoding='utf-8').read()
        font = 'data:font/woff2;base64,' + base64.b64encode(open('Assets/fonts/archivo-latin.woff2', 'rb').read()).decode()
        h = re.sub(r'<header class="bar">.*?</header>|<footer.*?</footer>|<link [^>]*>|<a class="skip".*?</a>|<p class="from">.*?</p>', '', h, flags=re.S)
        h = re.sub(r'<a href="/quizzes[^>]*>.*?</a>', '', h)
        h = h.replace('</title>', f'</title>\n<meta name="claude:search" content="{e(N.DESC)} A full study note with examples, short exercises and a quiz, in green and gold on white.">\n<style>{rd("Assets/css/note.css").replace("/Assets/fonts/archivo-latin.woff2", font)}</style>', 1).replace('<script src="/Assets/js/note.js"></script>', f'<script>{rd("Assets/js/note.js")}</script>')
        write(sys.argv[2], h)
    else:
        import maths_index; maths_index.make(build, LIVE_MATHS, write)
        import science_index; science_index.make(build, SCI, write)
        import arts_index; arts_index.make(build, SCI, write)
        F = 'learn/english/index.html'; h = open(F, encoding='utf-8').read()
        for n in LIVE:
            N, out = build(n); u = f'/learn/english/{n}/'; write(u[1:] + 'index.html', out); print(n)
            # the short notes on the big page become links to the full one
            for old_id in N.OLD.split():
                a = h.index(f'<article id="{old_id}"'); b = h.index('</article>', a); old = h[a:b]; nav = re.search(r'<nav class="pn".*?</nav>', old, re.S)[0]; h1 = re.search(r'<h1.*?</h1>', old)[0]; where = re.search(r'<p class="where">.*?</p>', old)[0]
                h = h[:a] + f'<article id="{old_id}" data-full="{u}" hidden>{where}{h1}\n<p>{N.DESC}</p><p><a href="{u}"><b>Open the full note</b></a></p>\n{nav}' + h[b:]
        if "a.dataset.full);return}" not in h: h = h.replace("const go=()=>{const id=location.hash.slice(1),a=arts.find(x=>x.id===id);\n", "const go=()=>{const id=location.hash.slice(1),a=arts.find(x=>x.id===id);\nif(a&&a.dataset.full){location.replace(a.dataset.full);return}\n")
        write(F, h)
