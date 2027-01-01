"""Puts a short "not ready yet" page where a note has not been written. Run: python3 tools/build_soon.py
It only touches files that are empty or that it made itself (they carry <meta name="oae" content="soon">).
To publish a real note, replace the whole file with the note. This script will then leave it alone."""
import json, os, re, sys
from shell import e, icon, page, write
MARK = '<meta name="oae" content="soon">'
SYL = {d['slug']: d['name'] for d in json.load(open('tools/syllabus/jamb.json', encoding='utf-8'))}
AS = {'accounting': 'accounts', 'financial-accounting': 'accounts', 'principles-of-account': 'accounts', 'general-mathematics': 'mathematics', 'further-mathematics': 'mathematics', 'numeracy': 'mathematics', 'visual-arts': 'art', 'health-education': 'physical-and-health-education', 'physical-education': 'physical-and-health-education', 'health-and-environment': 'physical-and-health-education', 'home-management': 'home-economics', 'food-and-nutrition': 'home-economics', 'catering-craft': 'home-economics', 'nigerian-history': 'history', 'history-basics': 'history', 'digital-technologies': 'computer-studies', 'data-processing': 'computer-studies', 'business-studies': 'commerce', 'marketing': 'commerce'}
BANK = {'accounts': 'accounting'}
COUNT = {k: v['count'] for k, v in json.load(open('quizzes/bank/index.json', encoding='utf-8'))['subjects'].items()}
SMALL = {'and', 'of', 'the', 'in', 'to', 'with', 'for', 'on', 'a'}; UP = {'crs': 'CRS', 'irs': 'IRS', 'hcf': 'HCF', 'lcm': 'LCM', 'ict': 'ICT', 'dna': 'DNA', 'rna': 'RNA', 'ph': 'pH', 'nigerian': 'Nigerian', 'nigeria': 'Nigeria', 'african': 'African', 'africa': 'Africa', 'english': 'English', 'french': 'French', 'arabic': 'Arabic', 'christian': 'Christian', 'islamic': 'Islamic', 'bible': 'Bible', 'biblical': 'Biblical', 'god': 'God', 'jesus': 'Jesus', 'christ': 'Christ', 'quran': "Qur'an", 'muhammad': 'Muhammad', 'islam': 'Islam'}
def name(slug):
    w = [UP.get(x, x) for x in slug.split('-')]; w[0] = w[0][0].upper() + w[0][1:]; return ' '.join(w)
def title(slug): return ' '.join(UP.get(w, w if i and w in SMALL else w.capitalize()) for i, w in enumerate(slug.split('-')))
def soon(path, covers=''):
    bits = path.split('/')[1:-1]                              # notes/science/physics/friction/index.html
    maths = bits[0] == 'mathematics'; subj = 'mathematics' if maths else bits[1]; topic = bits[-1] if len(bits) > (1 if maths else 2) else ''
    sname = title(subj); syl = AS.get(subj, subj); syl = syl if syl in SYL else ''; bank = BANK.get(syl, syl)
    if subj in ('english-language', 'language-learning'): syl = 'english'; bank = 'english'
    here = os.path.dirname(path); kids = [] if topic else sorted(k for k in os.listdir(here) if os.path.isdir(os.path.join(here, k))) if os.path.isdir(here) else []
    links = []
    if syl == 'english' or subj == 'literature': links.append(('/quizzes/study-notes/english/', 'pen-nib', 'Read our English notes', '93 topics, ready now' if syl == 'english' else 'Poetry, drama and prose are inside'))
    if syl: links.append((f'/jamb/syllabus/{syl}/', 'list-check', f'See the JAMB {SYL[syl]} syllabus', 'Every topic and what you should know'))
    else: links.append(('/jamb/syllabus/', 'list-check', 'See the JAMB syllabus', 'Every topic in 25 subjects'))
    if COUNT.get(bank, 0) >= 40: links.append((f'/quizzes/practice/?subject={bank}', 'graduation-cap', f'Practise {SYL.get(syl, sname)}', 'Past questions with corrections'))
    links.append(('https://t.me/OAECONNECT', 'brands/telegram', 'Join our Telegram', "We'll tell you when new notes are out"))
    head = name(topic) if topic else f'{sname} notes'
    main = f'''<main id="main"><div class="hero plain"><div class="wide"><div><p class="crumb"><a href="/notes/">Notes</a> / {f'<a href="{"/notes/mathematics/" if maths else "/" + "/".join(path.split("/")[:3]) + "/"}">{e(sname)}</a>' if topic else e(title(bits[0]))}</p><h1>{e(head)}</h1><p class="lead">{"This note isn't" if topic else "These notes aren't"} ready yet. We're still writing {"it" if topic else "them"}.</p></div></div></div>
<div class="wide"><section class="group"><h2>Use these for now</h2><ul class="subs">{"".join(f'<li><a href="{u}">{icon(i)}<span><b>{e(a)}</b><small>{e(b)}</small></span></a></li>' for u, i, a, b in links)}</ul></section>
{f'<section class="group"><h2>What it will cover</h2><p>{e(covers)}</p></section>' if covers else ''}{'<section class="group"><h2>Topics we plan to write</h2><p>' + e(', '.join(name(k) for k in kids)) + '.</p></section>' if kids else ''}</div></main>'''
    t = f'{name(topic)} ({sname})' if topic else f'{sname} notes'
    write(path, page(t, f'{t} on OAE. Not ready yet.', '/' + path, main, head='\n<meta name="robots" content="noindex">\n' + MARK + (f'\n<meta name="covers" content="{e(covers)}">' if covers else ''), js=()))
def school(path, full):
    main = f'''<main id="main"><div class="hero plain"><div class="wide"><div><p class="crumb"><a href="/admission/schools/">Schools</a></p><h1>{e(full)}</h1><p class="lead">We don't have a guide for this school yet.</p></div></div></div>
<div class="wide"><section class="group"><h2>Use these for now</h2><ul class="subs"><li><a href="/admission/subject-combinations/">{icon('list-check')}<span><b>Subject checker</b><small>The right JAMB subjects for your course</small></span></a></li><li><a href="/admission/aggregate-calculator/?school=general">{icon('calculator')}<span><b>Aggregate calculator</b><small>Work out your score</small></span></a></li><li><a href="/admission/schools/">{icon('building-columns')}<span><b>See other schools</b><small>Guides we already have</small></span></a></li></ul></section></div></main>'''
    write(path, page(full + ' admission guide', full + ' admission guide on OAE. Not ready yet.', '/' + path, main, head='\n<meta name="robots" content="noindex">\n' + MARK, js=()))
if __name__ == '__main__':
    n = 0
    for d, _, files in os.walk('notes'):
        for f in files:
            p = os.path.join(d, f).replace(os.sep, '/')
            if not p.endswith('index.html') or p.count('/') < 2: continue
            t = open(p, encoding='utf-8', errors='ignore').read()
            if len(t) < 5 or MARK in t: m = re.search('name="covers" content="(.*?)"', t); import html; soon(p, html.unescape(m[1]) if m else ''); n += 1
    print(n, 'notes still to write')
