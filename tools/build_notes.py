"""Full-length notes, one page per topic. The words are in tools/notes/<topic>.py.
Run: python3 tools/build_notes.py            (live pages)
     python3 tools/build_notes.py tenses out.html   (one file to check before it goes live)
In the text, {words} are the subject (green), [words] are the verb (yellow) and ~words~ are red."""
import base64, importlib, json, re, sys
from shell import page, write, e
sys.path.insert(0, 'tools/notes')
LIVE = ['concord', 'tenses', 'synonyms-and-antonyms', 'vowels', 'consonants', 'word-stress', 'rhymes-and-emphatic-stress', 'comprehension', 'cloze', 'sentence-interpretation', 'prepositions', 'question-tags-and-reported-speech', 'conditionals', 'comparison', 'spelling-and-punctuation', 'nouns-pronouns-and-articles', 'adjectives-adverbs-and-conjunctions', 'verbs-and-voice', 'clauses-and-sentences', 'figures-of-speech', 'essay-writing', 'letters-and-speeches', 'summary-writing', 'word-building', 'common-mistakes', 'intonation', 'reading-from-zero', 'first-sentences', 'jamb-english-guide']
def ip(t): return re.sub(r'\^([^^]+)\^', r'<span class="ipa">/\1/</span>', t)
def hear(k):
    a = k[1].split('|'); w = re.sub('<.*?>', '', a[-1]); return f'<button type="button" class="hear" data-t="{w}" aria-label="Hear {w}">{a[0]}</button>'
def W(t): return ' '.join(f'%{x}%' for x in t.split())
def m(t): return re.sub(r'(?<=[\s>(])-(\w+)', r'<span class="nb">-\1</span>', ip(re.sub(r'%([^%\s][^%]*)%', hear, mark(t))))
def mark(t): return re.sub(r'~(.+?)~', r'<b class="op">\1</b>', re.sub(r'\[(.+?)\]', r'<b class="v">\1</b>', re.sub(r'\{(.+?)\}', r'<b class="s">\1</b>', t)))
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
def table(head, rows, cls=''): return f'<table class="{cls}"><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{m(x)}</td>' for x in r) + '</tr>' for r in rows) + '</table>'
def solve(l): return ''.join(f'<article class="solve"><h3>{ip(q)}</h3><ol>{"".join(f"<li>{m(x)}</li>" for x in s)}</ol></article>' for q, s in l)
def story(t):
    n = iter([0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0])
    def pair(k): o = (k[1], k[2]) if next(n) else (k[2], k[1]); return f'<span class="ch" data-a="{e(k[1])}">' + ''.join(f'<button type="button">{x}</button>' for x in o) + '</span>'
    return '<div class="story">' + re.sub(r'\(([^()/]+)\*/([^()]+)\)', pair, t) + '</div><p class="tell" aria-live="polite"></p>'
def sec(title, *parts, id=''): return f'<section{f" id={id}" if id else ""}><h2>{title}</h2>' + ''.join(x if x.startswith('<') else p(x) for x in parts) + '</section>'
def steps(l): return '<ol class="steps">' + ''.join(f'<li><div><b class="q">{a}</b>{b}</div></li>' for a, b in l) + '</ol>'
def bank(l):
    """(word, sentence, meaning) cards with a button that covers the meanings."""
    return '<button type="button" class="cover" aria-pressed="false">Hide the answers and test me</button><div class="bank">' + ''.join(f'<article><h4>{w}</h4><p>{s}</p><div class="mean"><i>Meaning</i><span><b class="s">{a}</b></span></div></article>' for w, s, a in l) + '</div>'
def asker(seed):
    """Makes questions. The right answer goes to A, B, C and D equally often."""
    import random; r, pos = random.Random(seed), []
    def q(s, right, others, why):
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
def body(N):
    PS = getattr(N, 'PASS', []); js = lambda x: json.dumps(x, ensure_ascii=False).replace('<', chr(92) + 'u003c')
    for q in N.QUIZ:
        if PS and isinstance(q[5], list): assert q[5] and all(any(x in t for t in PS[q[4]][1]) for x in q[5]), q
    return f'''<main id="main"><div class="top"><div class="w"><p class="from"><a href="/quizzes/study-notes/english/">English notes</a></p><h1>{N.NAME}</h1><p class="lead">{N.LEAD}</p>{N.HERO}</div></div>
<div class="w">{contents(N.BODY)}</div>
<div class="quiz" id="test"><div class="w"><h2>Now test yourself</h2><p>OAE wrote these {f'{len(PS)} passages and ' if PS else ''}{len(N.QUIZ)} questions{getattr(N, 'STYLE', ' in the JAMB style')}. They are not past {'passages' if PS else 'questions'}.</p>{'<div class="read"><div class="pass" id="ps" tabindex="-1"></div>' if PS else ''}<div id="q"><p class="n" id="qn"></p><h3 id="qt" tabindex="-1"></h3><div class="o" id="qo"></div><p class="why" id="qy" aria-live="polite"></p><button class="go" id="next" type="button" hidden>Next question</button></div>{'</div>' if PS else ''}</div></div>
<div class="w end"><button type="button" class="done" id="done" data-s="{N.OLD}">Mark as read</button>{getattr(N, "NEXT", "")}<a href="/quizzes/study-notes/english/">All English topics</a><a href="/quizzes/practice/?subject=english">Practise Use of English</a></div></main>
<script type="application/json" id="qdata">{js([(ip(a), [ip(x) for x in b], c, m(d), *r) for a, b, c, d, *r in N.QUIZ])}</script>{f'<script type="application/json" id="pdata">{js([(t, [gaps(x) for x in l]) for t, l in PS])}</script>' if PS else ''}{N.SCRIPT}'''
def build(name): N = importlib.import_module(name); return N, page(N.TITLE, N.DESC, f'/quizzes/study-notes/english/{name}/', body(N), ['note'], ['note'])
if __name__ == '__main__':
    if len(sys.argv) > 2:
        N, h = build(sys.argv[1]); rd = lambda f: open(f, encoding='utf-8').read()
        font = 'data:font/woff2;base64,' + base64.b64encode(open('Assets/fonts/archivo-latin.woff2', 'rb').read()).decode()
        h = re.sub(r'<header class="bar">.*?</header>|<footer.*?</footer>|<link [^>]*>|<a class="skip".*?</a>|<p class="from">.*?</p>', '', h, flags=re.S)
        h = re.sub(r'<a href="/quizzes[^>]*>.*?</a>', '', h)
        h = h.replace('</title>', f'</title>\n<meta name="claude:search" content="{e(N.DESC)} A full study note with examples, short exercises and a quiz, in green and gold on white.">\n<style>{rd("Assets/css/note.css").replace("/Assets/fonts/archivo-latin.woff2", font)}</style>', 1).replace('<script src="/Assets/js/note.js"></script>', f'<script>{rd("Assets/js/note.js")}</script>')
        write(sys.argv[2], h)
    else:
        F = 'quizzes/study-notes/english/index.html'; h = open(F, encoding='utf-8').read()
        for n in LIVE:
            N, out = build(n); u = f'/quizzes/study-notes/english/{n}/'; write(u[1:] + 'index.html', out); print(n)
            # the short notes on the big page become links to the full one
            for old_id in N.OLD.split():
                a = h.index(f'<article id="{old_id}"'); b = h.index('</article>', a); old = h[a:b]; nav = re.search(r'<nav class="pn".*?</nav>', old, re.S)[0]; h1 = re.search(r'<h1.*?</h1>', old)[0]; where = re.search(r'<p class="where">.*?</p>', old)[0]
                h = h[:a] + f'<article id="{old_id}" data-full="{u}" hidden>{where}{h1}\n<p>{N.DESC}</p><p><a href="{u}"><b>Open the full note</b></a></p>\n{nav}' + h[b:]
        h = h.replace("const go=()=>{const id=location.hash.slice(1),a=arts.find(x=>x.id===id);\n", "const go=()=>{const id=location.hash.slice(1),a=arts.find(x=>x.id===id);\nif(a&&a.dataset.full){location.replace(a.dataset.full);return}\n")
        write(F, h)
