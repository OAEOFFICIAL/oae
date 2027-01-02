"""Builds the schools directory (admission/schools/index.html), a page for every school that has no guide of its own, and the school search list.
To add a school: add one line to tools/schools/new-schools.txt, then run: python3 tools/build_schools.py
Older guides are never touched. They are listed in tools/schools/old-guides.json."""
import html, json, os, re, collections
from shell import page, write, e, icon
H = 'admission/schools/'; D = 'tools/schools/'
OWN = {'F': 'Federal', 'S': 'State', 'P': 'Private', '': ''}
# key: (one school, many, tab name, who approves it, short name of the approver)
KIND = {'university': ('university', 'universities', 'Universities', 'National Universities Commission', 'NUC'),
        'polytechnic': ('polytechnic', 'polytechnics', 'Polytechnics', 'National Board for Technical Education', 'NBTE'),
        'education': ('college of education', 'colleges of education', 'Colleges of Education', 'National Commission for Colleges of Education', 'NCCE'),
        'nursing': ('nursing school', 'nursing schools', 'Nursing Schools', 'Nursing and Midwifery Council of Nigeria', 'NMCN'),
        'health': ('college of health technology', 'colleges of health technology', 'Health Technology', 'National Board for Technical Education', 'NBTE'),
        'agriculture': ('college of agriculture', 'colleges of agriculture', 'Agriculture', 'National Board for Technical Education', 'NBTE'),
        'specialised': ('specialised institution', 'specialised institutions', 'Specialised', 'National Board for Technical Education', 'NBTE'),
        'innovation': ('innovation and vocational institute', 'innovation and vocational institutes', 'Innovation and Vocational', 'National Board for Technical Education', 'NBTE')}
ICON = {'university': 'fa-university', 'polytechnic': 'fa-cogs', 'education': 'fa-chalkboard-teacher', 'nursing': 'fa-user-nurse', 'health': 'fa-heart-pulse', 'agriculture': 'fa-seedling', 'specialised': 'fa-landmark', 'innovation': 'fa-laptop-code'}
slug = lambda t: re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t.lower().replace("'", ''))).strip('-')
place = lambda s: 'the FCT, Abuja' if s == 'FCT Abuja' else f'{s} State'

def load():
    old = json.load(open(D + 'old-guides.json', encoding='utf-8')); S = [dict(x, old=1) for x in old]; used = {x['id'] for x in old}; kind = None
    for l in open(D + 'new-schools.txt', encoding='utf-8'):
        l = l.strip()
        if l.startswith('## '): kind = l[3:]; continue
        if not l or l[0] == '#': continue
        n, st, y, o = l.split('|'); i = slug(n)
        if i in used: raise SystemExit('Two schools share the address ' + i)
        used.add(i); S.append({'id': i, 'name': n, 'state': st, 'year': y, 'own': o, 'kind': kind, 'abbr': ''})
    return S

def need(s):
    k = s['kind']
    if k == 'university': return ['At least 5 credits in WAEC, NECO or NABTEB, with English Language and the subjects your course needs. Most courses also need Mathematics.', "A JAMB score of 150 or more. That is JAMB's main mark for universities. Popular courses ask for more.", 'The right four JAMB subjects for your course.', 'The Post-UTME or screening, if the school holds one.']
    if k == 'polytechnic': return ['For ND, at least 4 credits that fit your course. Most courses want English Language and Mathematics, and many schools ask for 5 credits.', "A JAMB score of 100 or more. That is JAMB's main mark for polytechnics.", 'The right JAMB subjects for your course.', 'For HND, an ND in the same course, plus your one-year industrial training.']
    if k == 'education': return ['For NCE, at least 4 credits in the subjects your course asks for.', "You don't need a UTME score for NCE if you have those credits, but you must still register with JAMB.", 'English Language for Arts and Social Science courses, and Mathematics for Science and Technical courses.', 'If the college also runs degree courses with a university, those need 5 credits and a JAMB score.']
    if k == 'nursing': return ['5 credits: English Language, Mathematics, Biology, Chemistry and Physics.', 'Many nursing schools now admit through JAMB for the ND in Nursing. Ask this school for its JAMB score before you apply.', 'The school\'s own entrance test or interview.', 'Post-basic schools are different. They only take people who are already registered nurses or midwives.']
    if k == 'health': return ['Most ND courses want credits in English Language, Mathematics, Biology, Chemistry and Physics. Some shorter courses accept fewer.', 'Ask the school if your course needs a JAMB score, because it is not the same for every course.', 'The school\'s own screening or interview.', 'Check that the body for your profession accepts the course too, not only NBTE.']
    if k == 'agriculture': return ['For ND, credits in Chemistry, Biology or Agricultural Science, Mathematics and English Language are the usual ones.', 'Ask the school if your course needs a JAMB score, because it is not the same for every course.', 'For HND, an ND in the same course, plus your industrial training.', 'Be ready for practical work on a farm, in a forest or by the water.']
    if k == 'specialised': return ['The rules depend on the course. For ND, most schools want 4 or 5 credits that fit it, with English Language.', 'Ask the school if your course needs a JAMB score.', 'Some of these schools train workers or members of the armed forces, and they may not take every applicant.', 'For HND, an ND in the same course.']
    return ['The rules depend on the course. For the National Innovation Diploma (NID), schools usually ask for O\'Level credits.', 'Short skill courses may not ask for O\'Level results at all.', 'Ask which certificate you will get at the end, and whether NBTE approved that course.', 'An NID is not the same paper as an ND. Ask how employers or universities you have in mind treat it.']
STUDY = {'university': 'A university awards degrees, such as B.Sc., B.A., B.Eng. and LL.B. Most take 4 to 6 years.', 'polytechnic': 'A polytechnic awards the National Diploma (ND) after 2 years and the Higher National Diploma (HND) after another 2 years. The training is practical.', 'education': 'A college of education trains teachers. It awards the Nigeria Certificate in Education (NCE) after 3 years. Some also run degree courses with a university.',
         'nursing': 'Nursing schools train nurses and midwives. After training, you write the council\'s exam to become registered. Ask whether the school runs basic nursing, midwifery or post-basic courses.', 'health': 'These colleges train health workers such as community health workers, laboratory, pharmacy and health information technicians. Most courses end with an ND, an HND or a professional certificate.', 'agriculture': 'These colleges teach farming, animals, fishing, forestry and food. Most courses end with an ND or an HND.', 'specialised': 'A specialised institution teaches one field, such as surveying, journalism, statistics or the sea. Most award an ND or an HND.', 'innovation': 'These institutes teach practical skills for work. Some award the National Innovation Diploma (NID) and others give vocational certificates.'}
# Schools that are not on the approving body's list we used. Their page says so, in place of "Approved by".
NOT_LISTED = {'ogun-state-polytechnic-ipokia'}
AFTER = {'nursing': 'nursing', 'health': 'nursing'}

def school(s, S):
    one, many, _, body, short = KIND[s['kind']]; own = OWN[s['own']]; n = s['name']; st = s['state']
    what = (own.lower() + ' ' if own else '') + one; a = 'an' if what[0] in 'aeio' else 'a'
    lead = f"{n} is {a} {what} in {place(st)}." + (f" It started in {s['year']}." if s['year'] else '')
    fact = [('Type', (own + ' ' if own else '') + one if own else one[0].upper() + one[1:]), ('State', st)] + ([('Started', s['year'])] if s['year'] else []) + ([] if s['id'] in NOT_LISTED else [('Approved by', short)])
    near = [x for x in S if x['state'] == st and x['kind'] == s['kind'] and x['id'] != s['id']]; k = next((i for i, x in enumerate(near) if x['name'] > n), 0); near = (near[k:] + near[:k])[:8]
    li = lambda l: '<ul class="dots">' + ''.join(f'<li>{e(x)}</li>' for x in l) + '</ul>'
    tools = [('/admission/subject-combinations/', 'list-check', 'Subject checker', 'Get the right JAMB subjects for your course'), ('/admission/career-advisor/', 'compass-drafting', 'Career advisor', 'Find a course that suits you'), ('/jamb/registration/', 'pen-nib', 'JAMB registration', 'How to register, step by step'), ('/admission/after-jamb/', 'flag', 'After JAMB', 'What to do when your score is out')]
    ic = lambda i: next((icon(x) for x in (i, 'book-open') if os.path.exists(f'tools/syllabus/icons/{x}.svg')), '')
    main = f'''<main id="main"><div class="wide head"><p class="crumb"><a href="/admission/schools/">All schools</a></p><h1>{e(n)}</h1><p>{e(lead)}</p></div>
<div class="wide sch"><dl class="facts">{''.join(f'<div><dt>{a}</dt><dd>{e(b)}</dd></div>' for a, b in fact)}</dl>
<div class="cols"><section><h2>What you can study</h2><p>{e(STUDY[s['kind']])}</p><p>Courses change, so ask the school for its list and check that {short} approved the one you want.</p></section>
<section><h2>What you need to get in</h2>{li(need(s))}</section>
<section><h2>How to apply</h2><ol class="nums"><li>Choose your course and check its subjects.</li><li>{'Register with JAMB and choose this school.' if s['kind'] in ('university', 'polytechnic', 'education') else 'Ask the school how it admits: through JAMB, or with its own form.'}</li><li>Watch for the screening or Post-UTME notice.</li><li>{'Upload your O&#x27;Level result on JAMB CAPS and accept your admission there.' if s['kind'] in ('university', 'polytechnic', 'education') else 'Keep your results, birth certificate and receipts safe.'}</li></ol></section>
<section class="care"><h2>Before you pay</h2><p>{f'We did not find this school on the 2025 {short} list.' if s['id'] in NOT_LISTED else 'Approval can change, and it is given course by course.'} Confirm with the school and with the {body} ({short}) before you pay any fee.</p></section></div>
{f'<section class="near"><h2 class="h">Other {many} in {e(place(st))}</h2><ul class="marks">' + ''.join(f'<li><a href="/{H}{x["id"]}.html">{e(x["name"])}</a></li>' for x in near) + f'</ul><p><a class="txt" href="/admission/schools/?state={st.replace(" ", "+")}">See every school in {e(place(st))}</a></p></section>' if near else ''}</div>
<section class="next"><div class="wide"><h2>What to do next</h2><ul>{''.join(f'<li><a href="{u}">{ic(i)}<span><b>{t}</b>{d}</span></a></li>' for u, i, t, d in tools)}</ul></div></section></main>'''
    hide = '\n<meta name="robots" content="noindex,follow">' if not s['year'] and not s['own'] else ''
    desc = f"{lead} See what you need to get in, how to apply and other schools in {place(st)}."
    write(H + s['id'] + '.html', page(f'{n}: admission guide', desc, f"/{H}{s['id']}/", main, css=('tools', 'school-page'), js=(), head=hide))

SECT = [('federal', 'Federal Universities', 'Owned by the Federal Government. Many people apply, so aim high.', 'university', 'F'), ('state', 'State Universities', 'Owned by state governments. People from the state often pay less.', 'university', 'S'), ('private', 'Private Universities', 'Owned by churches, mosques, companies or people. Fees are higher.', 'university', 'P'),
        ('polytechnic', 'Federal Polytechnics', 'ND and HND courses, owned by the Federal Government.', 'polytechnic', 'F'), ('polytechnic', 'State Polytechnics', 'ND and HND courses, owned by state governments.', 'polytechnic', 'S'), ('polytechnic', 'Private Polytechnics', 'ND and HND courses in private schools.', 'polytechnic', 'P'),
        ('college', 'Federal Colleges of Education', 'They train teachers for the NCE.', 'education', 'F'), ('college', 'State Colleges of Education', 'They train teachers for the NCE.', 'education', 'S'), ('college', 'Private and Other Colleges of Education', 'They train teachers for the NCE.', 'education', 'P'),
        ('nursing', 'Nursing and Midwifery Schools', 'Schools on the nursing council\'s approved list. University nursing departments are on their university\'s page.', 'nursing', None), ('health', 'Colleges of Health Technology', 'They train health workers such as laboratory, pharmacy and community health staff.', 'health', None),
        ('agriculture', 'Colleges of Agriculture', 'Farming, animals, fishing and forestry.', 'agriculture', None), ('specialized', 'Specialised Institutions', 'Each one teaches a single field, such as surveying, journalism or statistics. Military and uniformed schools are here too.', 'specialised', None), ('innovation', 'Innovation and Vocational Institutes', 'Practical skills for work, such as film, computing, catering and shipping.', 'innovation', None)]
CHIP = [('federal', 'Federal Universities'), ('state', 'State Universities'), ('private', 'Private Universities'), ('polytechnic', 'Polytechnics'), ('college', 'Colleges of Education'), ('nursing', 'Nursing Schools'), ('health', 'Health Technology'), ('agriculture', 'Agriculture'), ('specialized', 'Specialised Institutions'), ('innovation', 'Innovation and Vocational')]

def index(S):
    f = H + 'index.html'; t = open(f, encoding='utf-8').read(); out, count, seen = [], collections.Counter(), 0
    for cat, title, desc, kind, own in SECT:
        L = sorted((s for s in S if s['kind'] == kind and (own is None or s['own'] == own or (own == 'P' and not s['own']))), key=lambda s: s['name'].lower()); count[cat] += len(L); seen += len(L)
        cards = ''.join(f'''
                <a href="/{H}{s['id']}.html" class="school-card" data-id="{e(s.get('key') or s['id'])}" data-state="{e(s['state'])}">
                    <span class="school-abbr">{e(s['abbr'] or s['state'])}</span>
                    <span class="school-name">{e(s['name'])}</span>
                </a>''' for s in L)
        out.append(f'''        <div class="school-category-section" data-category="{cat}">
            <h2><i class="fas {ICON[kind]}"></i> {title}</h2>
            <p class="category-description">{e(desc)}</p>
            <div class="school-grid">{cards}
            </div>
        </div>
''')
    if seen != len(S): raise SystemExit(f'{len(S) - seen} schools are in no section')
    a = t.index('        <!-- Federal Universities -->'); b = t.index('    <!-- FOOTER -->'); n = len(S); uni = sum(count[x] for x in ('federal', 'state', 'private'))
    note = f'''        <div class="directory-note">
            <h3>About this list</h3>
            <p>There are {n:,} schools here. We built the list from the records of NUC for universities, NBTE for polytechnics, health, agriculture, specialised and innovation schools, NCCE for colleges of education, and NMCN for nursing schools. We are still confirming a few of the older entries. New schools open and approvals change, so confirm with the school and the approving body before you pay.</p>
        </div>
    </div>

'''
    t = t[:a] + '        <!-- Federal Universities -->\n' + '\n'.join(out) + '\n' + note + t[b:]
    stat = ''.join(f'''
            <div class="stat">
                <div class="stat-number" data-count="{v}">{v:,}</div>
                <div class="stat-label">{l}</div>
            </div>''' for v, l in ((n, 'Schools Listed'), (uni, 'Universities'), (count['polytechnic'], 'Polytechnics'), (count['college'], 'Colleges of Education')))
    t = re.sub(r'<div class="stats-bar">.*?\n        </div>', lambda m: f'<div class="stats-bar">{stat}\n        </div>', t, count=1, flags=re.S)
    chips = ''.join(f'\n            <button type="button" class="category-filter-btn{" active" if k == "all" else ""}" data-type="{k}" aria-pressed="{"true" if k == "all" else "false"}">{l} <span class="chip-count">{c:,}</span></button>' for k, l, c in [('all', 'All', n)] + [(k, l, count[k]) for k, l in CHIP])
    t = re.sub(r'(<nav class="category-filter-nav"[^>]*>).*?(\n        </nav>)', lambda m: m[1] + chips + m[2], t, count=1, flags=re.S)
    title, desc = 'Every school in Nigeria: universities, polytechnics and colleges', f'Find {n:,} Nigerian schools by name, state or type: federal, state and private universities, polytechnics, colleges of education, nursing and health schools.'
    t = re.sub(r'<title>.*?</title>', f'<title>{title} | OAE</title>', t, count=1); t = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + desc, t, count=1)
    t = re.sub(r'(<meta (?:property="og|name="twitter):title" content=")[^"]*', lambda m: m[1] + title + ' | OAE', t); t = re.sub(r'(<meta (?:property="og|name="twitter):description" content=")[^"]*', lambda m: m[1] + desc, t); t = re.sub(r'("description": ")[^"]*', lambda m: m[1] + desc, t, count=1)
    t = re.sub(r'(<div class="hero-container">\s*<h1>).*?(</h1>\s*<p>).*?(</p>)', lambda m: m[1] + 'Find Any School in Nigeria' + m[2] + 'Search by name, or choose a state and a school type. Tap a school to see what it is, who owns it and what you need to get in.' + m[3], t, count=1, flags=re.S)
    write(f, t); return count

if __name__ == '__main__':
    S = load(); new = [s for s in S if not s.get('old')]
    for s in new: school(s, S)
    c = index(S); json.dump([[s['id'], html.unescape(s['name']), s['abbr']] for s in S], open('Assets/data/school-list.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(S), 'schools,', len(new), 'pages built.', dict(c)); print('Lagos:', sum(s['state'] == 'Lagos' for s in S))
