"""Builds the JAMB syllabus pages. Edit tools/syllabus/jamb.json, then run: python3 tools/build_syllabus.py"""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
D = json.load(open('tools/syllabus/jamb.json', encoding='utf-8')); YEAR = 2027; e = html.escape
GROUPS = [('core', 'For everyone'), ('sci', 'Sciences'), ('soc', 'Business and social sciences'), ('art', 'Arts'), ('lan', 'Languages')]
def icon(name, cls='ic'):
    s = open(f'tools/syllabus/icons/{name}.svg', encoding='utf-8').read()
    return f'<svg class="{cls}" viewBox="{re.search("viewBox=.(.*?)\"", s)[1]}" aria-hidden="true">{re.search("<path.*?/>", s)[0]}</svg>'
LENS = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" style="fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round"><circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5.5 5.5"/></svg>'
def page(title, desc, url, body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | OAE</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0b4a2d">
<link rel="icon" href="/oae.png">
<link rel="stylesheet" href="/Assets/css/syllabus.css">
<script>document.documentElement.className='js'</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="wide"><a href="/" aria-label="OAE home"><img src="/Assets/img/oae-logo-small.webp" width="99" height="50" alt="OAE home"></a><nav aria-label="Main"><a href="/jamb/">JAMB</a><a href="/quizzes/study-notes/">Notes</a><a href="/quizzes/">Practice</a></nav></div></header>
{body}
<footer><div class="wide"><a href="/jamb/syllabus/">JAMB syllabus</a><a href="/jamb/registration/">Registration</a><a href="/quizzes/">Practice</a><a href="/volunteer/">Volunteer</a><a href="/contact/">Contact</a><a href="/legal/privacy-policy.html">Privacy</a><p>OAE, Oluwatosin Academy of Excellence. Learn. Grow. Succeed.</p></div></footer>
<script src="/Assets/js/syllabus.js"></script>
</body>
</html>
'''
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w', encoding='utf-8').write(text)
def ul(xs): return '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'
def sid(t): return re.sub(r'[^a-z0-9]+', '-', re.sub(r'^(Part|Section) \w+: ', '', t).lower()).strip('-')
def topics(d): return [t for s in d['sections'] for t in s['topics']]
def subject(k):
    d = D[k]; n = 0; T = topics(d); base = f'/jamb/syllabus/{d["slug"]}/'; many = len(d['sections']) > 1
    facts = [(d['questions'], 'questions')] + ([(len(T), 'topics')] if d['slug'] != 'english' else [(3, 'sections')])
    if d['setBooks']: facts.append((sum(len(l['items']) for s in d['setBooks'] for l in s['lists']), 'set texts'))
    own = d['practice'] != '/quizzes/jamb/'
    acts = (f'<a class="btn" href="{d["practice"]}">Practise {e(d["name"])}</a>' if own else '') + ('<a href="/quizzes/study-notes/english/">Read the notes</a>' if d['slug'] == 'english' else '')
    b = f'''<main id="main"><div class="hero subj"><div class="wide">{icon(d["icon"], "big")}<p class="crumb"><a href="/jamb/">JAMB</a> / <a href="/jamb/syllabus/">Syllabus</a></p><h1>{e(d["name"])}</h1><p class="lead">What JAMB expects you to know for the {YEAR} UTME. Tick each topic when you have covered it.</p><div class="facts">{"".join(f"<div><b>{a}</b><span>{c}</span></div>" for a, c in facts)}</div>{f'<div class="acts">{acts}</div>' if acts else ''}</div></div>
<div class="prog"><div class="wide"><output id="count">0 of {len(T)} covered</output><span class="track"><i id="fill"></i></span><button type="button" id="openall">Open all</button></div></div>
<div class="wide body">'''
    jump = ([('paper', 'The paper')] if d.get('paper') else []) + ([('set-books', 'Set books')] if d['setBooks'] else []) + ([(sid(s['title']), re.sub(r'^(Part|Section) \w+: ', '', s['title'])) for s in d['sections']] if many else []) + [('books', 'Books')]
    if len(jump) > 2: b += '<nav class="jump" aria-label="On this page">' + ''.join(f'<a href="#{i}">{e(t)}</a>' for i, t in jump) + '</nav>'
    if d['changes']: b += f'<section class="news"><h2>New for {YEAR}</h2>{ul(d["changes"])}</section>'
    if d.get('paper'): b += '<section class="sec" id="paper"><h2>The paper</h2><table>' + ''.join(f'<tr{" class=s" if r[0].startswith(("Section", "Total")) else ""}><td>{e(r[0])}</td><td>{r[1]}</td></tr>' for r in d['paper']) + '</table></section>'
    if d['setBooks']:
        b += '<section class="sec" id="set-books"><h2>Set books</h2><div class="set">' + ''.join(f'<div><h3>{e(s["title"])}</h3>' + ''.join((f'<h4>{e(l["title"])}</h4>' if l['title'] else '') + ul(l['items']) for l in s['lists']) + '</div>' for s in d['setBooks']) + '</div></section>'
    b += f'<div id="topics" data-slug="jamb-{d["slug"]}">'
    for s in d['sections']:
        b += f'<section class="sec" id="{sid(s["title"])}"><h2>{e(s["title"])}</h2><ol>'
        for t in s['topics']:
            n += 1; notes = ''.join(f'<a href="{h}">{e(x)}</a>' for h, x in t.get('notes', []))
            b += f'<li class="t" id="t{n}"><details><summary><span>{n}</span><span>{e(t["title"])}</span></summary><div class="in"><div><h4>What to study</h4>{ul(t["study"])}</div><div><h4>You should be able to</h4>{ul(t["can"])}</div>{f"<div class=read><h4>Read the notes</h4>{notes}</div>" if notes else ""}</div></details><label class="ck"><input type="checkbox" value="{e(t["title"])}" aria-label="Covered: {e(t["title"])}"><svg viewBox="0 0 30 30" aria-hidden="true"><path pathLength="1" d="M7 16l6 6L24 8"/></svg></label></li>\n'
        b += '</ol></section>'
    bk = d['books']; few = bk[:8]; rest = bk[8:]
    b += f'</div><section class="sec books" id="books"><h2>{"Other books" if d["setBooks"] else "Recommended books"}</h2><div>{ul(few)}{f"<details><summary>Show {len(rest)} more</summary>{ul(rest)}</details>" if rest else ""}</div></section></div>'
    p, x = D[k - 1], D[(k + 1) % len(D)]
    b += f'<nav class="more" aria-label="Other subjects"><div class="wide"><a href="/jamb/syllabus/{p["slug"]}/"><small>Previous subject</small>{e(p["name"])}</a><a href="/jamb/syllabus/{x["slug"]}/"><small>Next subject</small>{e(x["name"])}</a></div></nav></main>'
    write(f'jamb/syllabus/{d["slug"]}/index.html', page(f'JAMB {d["name"]} syllabus {YEAR}', f'JAMB {d["name"]} syllabus for the {YEAR} UTME: every topic, what to study, what you should be able to do, and recommended books.', base, b))
def index():
    rows = [(70, 200), (115, 168), (160, 214), (205, 150), (250, 190), (295, 120)]
    sheet = '<svg class="sheet" viewBox="0 0 430 330" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><g class="pg"><rect class="paper" x="40" y="10" width="350" height="360" rx="8"/><rect class="title" x="72" y="34" width="130" height="14" rx="3"/>' + ''.join(f'<rect class="num" x="72" y="{y}" width="26" height="26" rx="5"/><path class="rule" style="--i:{i}" pathLength="1" d="M122 {y+13}h{w}"/>' for i, (y, w) in enumerate(rows)) + ''.join(f'<path class="tick" style="--i:{i}" pathLength="1" d="M78 {y+13}l8 9L107 {y-5}"/>' for i, (y, w) in enumerate(rows[:5])) + '</g></svg>'
    b = f'''<main id="main"><div class="hero home"><div class="wide"><div class="say"><p class="crumb"><a href="/jamb/">JAMB</a></p><h1>JAMB syllabus {YEAR}</h1><p class="lead">Every topic in all {len(D)} subjects. Open yours and tick off what you have covered.</p><div class="find">{LENS}<input id="q" type="search" placeholder="Search a subject or topic" aria-label="Search a subject or topic" autocomplete="off"></div></div>{sheet}</div></div>
<div class="wide"><section class="hits" id="hits" hidden><h2 id="hits-title" aria-live="polite"></h2><ul id="found"></ul></section><div id="list">'''
    for g, name in GROUPS:
        b += f'<section class="group"><h2>{name}</h2><ul class="subs">'
        for d in D:
            if d['group'] != g: continue
            c = f'{d["questions"]} questions, compulsory' if d['slug'] == 'english' else f'{len(topics(d))} topics'
            tag = '<span class="new">Changed</span>' if d['changes'] else ''
            b += f'<li><a href="/jamb/syllabus/{d["slug"]}/">{icon(d["icon"])}<span><b>{e(d["name"])}</b><small>{c}</small></span>{tag}</a></li>'
        b += '</ul></section>'
    data = json.dumps([dict(n=d['name'], s=d['slug'], t=[[t['title'], t['study']] for t in topics(d)]) for d in D], ensure_ascii=False).replace('<', '\\u003c')
    b += f'</div></div></main><script type="application/json" id="topic-data">{data}</script>'
    write('jamb/syllabus/index.html', page(f'JAMB syllabus {YEAR} for all subjects', f'The JAMB syllabus for the {YEAR} UTME, in simple words. All {len(D)} subjects, with every topic, set books and what changed this year.', '/jamb/syllabus/', b))
for k in range(len(D)): subject(k)
index(); print(len(D), 'subjects,', sum(len(topics(d)) for d in D), 'topics')
