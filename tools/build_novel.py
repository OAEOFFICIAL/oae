"""Study guide to the JAMB novel. The words are in tools/novel/wounds-to-wings/<chapter>.txt
Edit them there, then run: python3 tools/build_novel.py
More questions are in bank-1.txt to bank-4.txt in the same folder, one on each line:
  level (E, M or H)|page|question|right answer|wrong|wrong|wrong|why
Then run python3 tools/build_questions.py to send them all to the mock exam."""
import glob, json, random, re
from build_notes import LEVELS, contents
from shell import e, page, write
BOOK, AUTHOR, YEAR, HOME = 'Wounds to Wings', 'Samuel Adekoya', 2027, '/quizzes/study-notes/english/wounds-to-wings/'
CSS = '''<style>.top h1{font-size:clamp(2.3rem,11vw,4.6rem)}.top .ch{font-weight:700;margin:0}section h3{font-size:1.3rem;margin:30px 0 8px}section h3+table,section h3+p{margin-top:8px}section>ul:not(.ex),section>ol{padding-left:1.25em;display:grid;gap:8px;margin:14px 0 0}section li::marker{color:var(--g);font-weight:700}section li p{margin:0}table+h3,ul+h3{margin-top:34px}
blockquote{margin:20px 0 0;padding:16px 18px;background:#fff6d9;border-radius:8px}blockquote:before{content:"Be careful";display:block;font-weight:800;margin-bottom:2px}blockquote+*{margin-top:20px}table+ul,table+table{margin-top:18px}
.big{margin:22px 0 0!important;font-size:18px}.big b{display:block;font:800 clamp(52px,15vw,84px)/1 Archivo,system-ui,sans-serif;letter-spacing:-.03em}.num{font-variant-numeric:tabular-nums}.own{margin-top:20px!important;background:var(--soft);padding:14px 16px;border-radius:8px}.chs{list-style:none;margin:30px 0 0;padding:0!important}.chs a{display:grid;grid-template-columns:52px 1fr;gap:2px 12px;padding:18px 0;border-top:1px solid var(--line);text-decoration:none;color:var(--ink)}.chs b{font:800 2.4rem/1 Archivo;color:var(--g);grid-row:1/4}.chs strong{font-size:1.3rem;line-height:1.2;letter-spacing:-.01em}.chs a:hover strong{text-decoration:underline}.chs small{font-size:16px;color:var(--mute)}.chs .rd{color:var(--g);font-weight:700}.chs li{display:block}.go2{margin-top:26px}.go2 a{display:block;width:max-content;max-width:100%;background:var(--gold);color:#1f1a08;font-weight:800;text-decoration:none;padding:14px 22px;border-radius:8px;margin-bottom:10px}</style>'''
OWN = f'<p class="own">This guide is written by OAE in our own words. It is not the novel. Read {BOOK} itself first, because JAMB can ask about small details.</p>'
TEST = '/quizzes/practice/?mode=novel'
txt = lambda s: re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', s)).strip()
def chapter(n):
    h = open(f'tools/novel/wounds-to-wings/{n}.txt', encoding='utf-8').read()
    k = re.match(rf'<p>(?:In )?Chapter {n}, “(.+?)” \(pages (\d+) to (\d+)\), (.*?)</p>\n<p>Read the chapter.*?</p>\n', h, re.S); assert k, n
    notes, rest = h[k.end():].split('<h2>Practice questions</h2>'); ask, ans = rest.split('<h2>Answers and explanations</h2>'); quiz = {}
    for L in LEVELS:
        a = re.search(rf'<h3>{L}</h3>(.*?)(?=<h3>|$)', ask, re.S)[1]; b = re.search(rf'<h3>{L}</h3>.*?</table>', ans, re.S)[0]
        key = {int(r[0]): r[1:] for r in (re.findall(r'<td>(.*?)</td>', x, re.S) for x in re.findall(r'<tr>(.*?)</tr>', b, re.S)) if r}
        qs = re.findall(r'<p><strong>(\d+)\.</strong>\s*(.*?)</p>\s*<p><strong>A\.</strong>(.*?)</p>', a, re.S); quiz[L] = []
        for no, q, o in qs:
            o = [x.strip() for x in re.split(r'<strong>[BCD]\.</strong>', o)]; right, why, pg = key[int(no)]; assert len(o) == len(set(o)) == 4, (n, no, o)
            quiz[L].append((q.strip(), o, 'ABCD'.index(txt(right)), f'{why} <span style="white-space:nowrap">(Page{"s" if re.search("[,t]", pg) else ""} {pg})</span>' if pg.strip() else why))
        assert len(quiz[L]) == len(key) == 10, (n, L, len(quiz[L]), len(key))
    s = re.sub(r'<h2>(.*?)</h2>(.*?)(?=<h2>|$)', r'<section><h2>\1</h2>\2</section>', notes, flags=re.S); lead = k[4][0].upper() + k[4][1:]
    return dict(n=n, title=k[1], a=k[2], b=k[3], lead=lead, body=s, quiz=quiz)
C = [chapter(n) for n in range(1, 12)]
def whole():
    """Every question on the novel, for the mock exam. Each one must make sense alone, because tests pick at random."""
    out, r, name = [], random.Random(2027), {c['n']: c['title'] for c in C}
    def add(i, ch, level, q, o, a, why): out.append({'id': i, 'chapter': ch, 'question': q, 'options': o, 'answer': a, 'explanation': why, 'topic': 'Reading text', 'level': level, 'year': 'OAE practice', 'instruction': f'{BOOK}, Chapter {ch}: {name[ch]}' if ch else f'{BOOK}: the whole novel'})
    for c in C:
        for L in LEVELS:
            for k, (q, o, a, why) in enumerate(c['quiz'][L], 1): add(f'WTW-{c["n"]:02}-{L[0]}{k:02}', c['n'], L.lower(), q, o, a, txt(why))
    for f in sorted(glob.glob('tools/novel/wounds-to-wings/bank-*.txt')):
        ch = 0
        for n, l in enumerate(open(f, encoding='utf-8').read().split('\n'), 1):
            if l.startswith('#'): ch = int(l[1:]); continue
            if not l.strip(): continue
            p = l.split('|'); assert len(p) == 8 and p[0] in 'EMH' and len(set(p[3:7])) == 4, (f, n, l)
            o = p[3:7]; r.shuffle(o); pg = f' (Page {p[1]})' if p[1] else ''
            i = 'WTW-' + __import__('hashlib').md5(p[2].encode()).hexdigest()[:8]; add(i, ch, {'E': 'easy', 'M': 'medium', 'H': 'hard'}[p[0]], p[2], o, o.index(p[3]), p[7] + pg)
    seen = {}
    for q in out: k = q['question'].lower(); assert k not in seen, ('the same question twice', q['id'], seen.get(k), q['question']); seen[k] = q['id']
    return out
BANK = whole()
def sentence(c):
    """'Shows a trip...' needs a subject when it stands alone; 'Ade is now a doctor...' does not."""
    l = c['lead']; return 'This chapter ' + l[0].lower() + l[1:] if re.match(r'(Shows|Confirms|Follows|Is) ', l) else l
def make(c):
    n = c['n']; Q = [q for L in LEVELS for q in c['quiz'][L]]; js = json.dumps(Q, ensure_ascii=False).replace('<', chr(92) + 'u003c')
    lv = '<div class="lv" id="lv" role="group" aria-label="Level">' + ''.join(f'<button type="button" data-n="{len(c["quiz"][L])}" data-t="{v}"><b>{L}</b><small>{len(c["quiz"][L])} questions</small></button>' for L, v in LEVELS.items()) + '</div><p class="lt" id="lt"></p>'
    go = lambda k, t: f'<a href="{HOME}chapter-{k}/">{t} chapter: {C[k - 1]["title"]}</a>' if 1 <= k <= len(C) else ''
    b = f'''{CSS}<main id="main"><div class="top"><div class="w"><p class="from"><a href="{HOME}">{BOOK}</a></p><p class="ch">Chapter {n}, pages {c["a"]} to {c["b"]}</p><h1>{c["title"]}</h1><p class="lead">{sentence(c)}</p></div></div>
<div class="w">{OWN}{contents(c["body"])}</div>
<div class="quiz" id="test"><div class="w"><h2>Now test yourself</h2><p>OAE wrote these {len(Q)} questions in the JAMB style. They are not past questions.</p>{lv}<div id="q"><p class="n" id="qn"></p><h3 id="qt" tabindex="-1"></h3><div class="o" id="qo"></div><p class="why" id="qy" aria-live="polite"></p><button class="go" id="next" type="button" hidden>Next question</button></div></div></div>
<div class="w end"><button type="button" class="done" id="done" data-s="wtw-{n}" data-k="oaeNovelRead">Mark as read</button>{go(n + 1, "Next")}{go(n - 1, "Previous")}<a href="{TEST}">Random test on the whole novel</a><a href="{HOME}">All 11 chapters</a></div></main>
<script type="application/json" id="qdata">{js}</script>'''
    write(f'{HOME[1:]}chapter-{n}/index.html', page(f'{BOOK} Chapter {n}: {c["title"]}, summary and 30 questions', f'{BOOK} Chapter {n} ({c["title"]}) for JAMB {YEAR}: summary, characters, exact details, themes, vocabulary and 30 questions with explanations.', f'{HOME}chapter-{n}/', b, ['note'], ['note']))
# The label is the true total rounded down to a hundred ("1,500+"), so it always stays true. It counts up when it comes into view.
ROUND = len(BANK) // 100 * 100
LABEL = f'{ROUND:,}+'
NUM = f'<span class="num" data-to="{ROUND}">{LABEL}</span>'
COUNT = '''<script id="count-up">(()=>{const a=document.querySelectorAll('.num[data-to]');if(!('IntersectionObserver'in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;const o=new IntersectionObserver(l=>l.forEach(e=>{if(!e.isIntersecting)return;o.unobserve(e.target);const n=e.target,t=+n.dataset.to,s=performance.now();const f=w=>{const p=Math.min(1,Math.max(0,(w-s)/1600));n.textContent=Math.round(t*(1-(1-p)**3)).toLocaleString('en-US')+(p<1?'':'+');if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}));a.forEach(n=>o.observe(n))})()</script>'''
def index():
    l = ''.join(f'<li><a href="{HOME}chapter-{c["n"]}/" data-r="wtw-{c["n"]}"><b>{c["n"]}</b><strong>{c["title"]}</strong><span>{sentence(c)}</span><small>Pages {c["a"]} to {c["b"]}. 30 questions. <span class="rd"></span></small></a></li>' for c in C)
    b = f'''{CSS}<main id="main"><div class="top"><div class="w"><p class="from"><a href="/quizzes/study-notes/english/">English notes</a></p><h1>{BOOK}</h1><p class="lead">The JAMB {YEAR} novel, by {AUTHOR}. It carries 10 of the 60 questions in Use of English. Here is every chapter explained in simple English.</p><p class="big"><b>{NUM}</b> questions to test you</p></div></div>
<div class="w">{OWN}<p class="go2"><a href="{TEST}">Take a random test</a> It picks from {LABEL} questions on the whole novel, so each test is different.</p><section><h2>Choose a chapter</h2><ul class="chs">{l}</ul></section></div><div class="w end"><a href="/quizzes/study-notes/english/jamb-english-guide/">How the 60 questions are shared</a><a href="{TEST}">Random test on the novel</a></div></main>
<script>try{{const r=JSON.parse(localStorage.oaeNovelRead||'[]');document.querySelectorAll('[data-r]').forEach(a=>{{if(r.includes(a.dataset.r))a.querySelector('.rd').textContent='Read'}})}}catch{{}}</script>{COUNT}'''
    write(f'{HOME[1:]}index.html', page(f'{BOOK} by {AUTHOR}: JAMB {YEAR} novel summary and questions', f'{BOOK}, the JAMB {YEAR} novel: all 11 chapters explained in simple English, with characters, themes, vocabulary and {LABEL} practice questions.', HOME, b, ['note'], []))
if __name__ == '__main__':
    for c in C: make(c)
    index(); write('quizzes/data/extra/novel.json', json.dumps(BANK, ensure_ascii=False, indent=0))
    F = 'quizzes/study-notes/english/index.html'; h = open(F, encoding='utf-8').read(); h = re.sub(r'<script id="count-up">.*?</script>', '', h)
    h = re.sub(r'(<a class="novel".*?<span>).*?(</span></a>)', lambda m: f'{m[1]}All 11 chapters explained, with {NUM} questions{m[2]}', h)
    write(F, h.replace('</body>', COUNT + '</body>'))
    print(len(C), 'chapters,', len(BANK), 'questions')
