"""Study guide to the JAMB novel. The words are in tools/novel/wounds-to-wings/<chapter>.txt
Edit them there, then run: python3 tools/build_novel.py"""
import json, re
from build_notes import LEVELS, contents
from shell import e, page, write
BOOK, AUTHOR, YEAR, HOME = 'Wounds to Wings', 'Samuel Adekoya', 2027, '/quizzes/study-notes/english/wounds-to-wings/'
CSS = '''<style>.top h1{font-size:clamp(2.3rem,11vw,4.6rem)}.top .ch{font-weight:700;margin:0}section h3{font-size:1.3rem;margin:30px 0 8px}section h3+table,section h3+p{margin-top:8px}section>ul:not(.ex),section>ol{padding-left:1.25em;display:grid;gap:8px;margin:14px 0 0}section li::marker{color:var(--g);font-weight:700}section li p{margin:0}table+h3,ul+h3{margin-top:34px}
blockquote{margin:20px 0 0;padding:16px 18px;background:#fff6d9;border-radius:8px}blockquote:before{content:"Be careful";display:block;font-weight:800;margin-bottom:2px}blockquote+*{margin-top:20px}table+ul,table+table{margin-top:18px}
.own{margin-top:20px!important;background:var(--soft);padding:14px 16px;border-radius:8px}.chs{list-style:none;margin:30px 0 0;padding:0!important}.chs a{display:grid;grid-template-columns:52px 1fr;gap:2px 12px;padding:18px 0;border-top:1px solid var(--line);text-decoration:none;color:var(--ink)}.chs b{font:800 2.4rem/1 Archivo;color:var(--g);grid-row:1/4}.chs strong{font-size:1.3rem;line-height:1.2;letter-spacing:-.01em}.chs a:hover strong{text-decoration:underline}.chs small{font-size:16px;color:var(--mute)}.chs .rd{color:var(--g);font-weight:700}.chs li{display:block}</style>'''
OWN = f'<p class="own">This guide is written by OAE in our own words. It is not the novel. Read {BOOK} itself first, because JAMB can ask about small details.</p>'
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
<div class="w end"><button type="button" class="done" id="done" data-s="wtw-{n}" data-k="oaeNovelRead">Mark as read</button>{go(n + 1, "Next")}{go(n - 1, "Previous")}<a href="{HOME}">All 11 chapters</a></div></main>
<script type="application/json" id="qdata">{js}</script>'''
    write(f'{HOME[1:]}chapter-{n}/index.html', page(f'{BOOK} Chapter {n}: {c["title"]}, summary and 30 questions', f'{BOOK} Chapter {n} ({c["title"]}) for JAMB {YEAR}: summary, characters, exact details, themes, vocabulary and 30 questions with explanations.', f'{HOME}chapter-{n}/', b, ['note'], ['note']))
def index():
    l = ''.join(f'<li><a href="{HOME}chapter-{c["n"]}/" data-r="wtw-{c["n"]}"><b>{c["n"]}</b><strong>{c["title"]}</strong><span>{sentence(c)}</span><small>Pages {c["a"]} to {c["b"]}. 30 questions. <span class="rd"></span></small></a></li>' for c in C)
    b = f'''{CSS}<main id="main"><div class="top"><div class="w"><p class="from"><a href="/quizzes/study-notes/english/">English notes</a></p><h1>{BOOK}</h1><p class="lead">The JAMB {YEAR} novel, by {AUTHOR}. It carries 10 of the 60 questions in Use of English. Here is every chapter explained in simple English, with {len(C) * 30} questions to test you.</p></div></div>
<div class="w">{OWN}<section><h2>Choose a chapter</h2><ul class="chs">{l}</ul></section></div><div class="w end"><a href="/quizzes/study-notes/english/jamb-english-guide/">How the 60 questions are shared</a><a href="/quizzes/practice/?subject=english">Practise Use of English</a></div></main>
<script>try{{const r=JSON.parse(localStorage.oaeNovelRead||'[]');document.querySelectorAll('[data-r]').forEach(a=>{{if(r.includes(a.dataset.r))a.querySelector('.rd').textContent='Read'}})}}catch{{}}</script>'''
    write(f'{HOME[1:]}index.html', page(f'{BOOK} by {AUTHOR}: JAMB {YEAR} novel summary and questions', f'{BOOK}, the JAMB {YEAR} novel: all 11 chapters explained in simple English, with characters, themes, vocabulary and {len(C) * 30} practice questions.', HOME, b, ['note'], []))
if __name__ == '__main__':
    for c in C: make(c)
    index(); print(len(C), 'chapters,', sum(len(q) for c in C for q in c['quiz'].values()), 'questions')
