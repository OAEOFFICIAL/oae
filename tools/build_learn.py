"""Builds the Learn page: every subject, what is ready and what is coming. Run: python3 tools/build_learn.py
The counts and the search list are read from the subject pages, so they are always true.
When a new subject opens: take it out of SOON and add it to READY."""
import html, json, re
from shell import e, icon, page, write, LENS
BANK = json.load(open('quizzes/bank/index.json', encoding='utf-8'))['subjects']
import os
# address, icon, name, one line
READY = [('english', 'pen-nib', 'English', 'Grammar, vocabulary, oral English, essays and linguistics.'),
         ('mathematics', 'square-root-variable', 'Mathematics', 'From counting 1, 2, 3 to calculus.'),
         ('biology', 'dna', 'Biology', 'From one small cell to a whole forest.'),
         ('chemistry', 'flask', 'Chemistry', 'What everything is made of.'),
         ('physics', 'atom', 'Physics', 'Why a ball falls and a bulb shines.'),
         ('government', 'landmark', 'Government', 'Who decides, who obeys, and why.'),
         ('economics', 'chart-line', 'Economics', 'Why prices jump and choices hurt.'),
         ('commerce', 'store', 'Commerce', 'How goods travel from the farm to you.'),
         ('accounting', 'calculator', 'Accounting', 'Did the business make money?'),
         ('literature', 'book-open', 'Literature', 'Plays, novels and poems.')]
# group: (name, icon, JAMB syllabus, question bank)
SOON = [('Arts and humanities', [('History', 'clock-rotate-left', 'history', 'history'), ('Christian Religious Studies', 'book-bible', 'crs', 'crs'), ('Islamic Studies', 'book-quran', 'irs', 'irs'), ('Civic Education', 'scale-balanced', '', ''), ('Citizenship and Heritage', 'flag', '', ''), ('Fine Art', 'palette', 'art', 'fine-arts'), ('Music', 'music', 'music', 'music'), ('Current Affairs', 'newspaper', '', '')]),
        ('Commercial and social sciences', [('Geography', 'earth-africa', 'geography', 'geography'), ('Marketing', 'bullhorn', '', ''), ('Insurance', 'umbrella', '', ''), ('Office Practice', 'briefcase', '', ''), ('Shorthand', 'file-pen', '', ''), ('Entrepreneurship', 'lightbulb', '', '')]),
        ('Languages', [('Yoruba', 'drum', 'yoruba', 'yoruba'), ('Igbo', 'comments', 'igbo', 'igbo'), ('Hausa', 'language', 'hausa', 'hausa'), ('French', 'book-open-reader', 'french', 'french'), ('Arabic', 'feather-pointed', 'arabic', 'arabic')]),
        ('Science, home and technical', [('Agricultural Science', 'seedling', 'agricultural-science', 'agricultural-science'), ('Computer Studies', 'computer', 'computer-studies', ''), ('Data Processing', 'table', '', ''), ('Physical and Health Education', 'person-running', 'physical-and-health-education', 'physical-health-education'), ('Health Education', 'heart-pulse', '', ''), ('Food and Nutrition', 'utensils', '', ''), ('Home Economics', 'house-chimney', 'home-economics', 'home-economics'), ('Catering Craft', 'bell-concierge', '', ''), ('Technical Drawing', 'compass-drafting', '', '')]),
        ('Junior secondary', [('Basic Science', 'microscope', '', ''), ('Basic Technology', 'screwdriver-wrench', '', ''), ('Social Studies', 'people-group', '', ''), ('Business Studies', 'file-invoice-dollar', '', ''), ('Digital Technologies', 'laptop-code', '', '')]),
        ('University', [('GST courses', 'building-columns', '', ''), ('Statistics', 'chart-column', '', ''), ('SIWES and projects', 'clipboard-list', '', '')])]
clean = lambda s: ' '.join(html.unescape(re.sub('<[^>]+>', ' ', s)).split())
def read(slug):
    """Returns how many topics are ready, how many are planned, and the ready topics with their addresses."""
    m = re.search(r'<main.*?</main>', open(f'learn/{slug}/index.html', encoding='utf-8').read(), re.S)[0]
    if slug == 'english':
        t = [(clean(n), f'/learn/english/#{u}') for s in re.findall(r'<section class="level".*?</section>', m, re.S) for u, n in re.findall(r'<li><a href="#([^"]+)">(.*?)</a>', s)]
        return len(t), len(t), t
    t = [(clean(n), u) for u, n in re.findall(rf'<li><a href="(/learn/{slug}/[^"]+/)"><b>\d+</b><span>(.*?)<small>', m, re.S)]
    return len(t), len(t) + len(re.findall(r'<li class="wait">', m)), t
rows, find, total = '', [], 0
for slug, ic, name, line in READY:
    n, of, topics = read(slug); total += n; find += [[t, u, name] for t, u in topics]
    say = f'<b data-n="{n}">{n}</b> topics ready' if n == of else f'<b data-n="{n}">{n}</b> of {of} topics ready'
    rows += f'<li><a href="/learn/{slug}/">{icon(ic)}<span class="lr-n"><b>{name}</b><small>{line}</small></span><span class="lr-c">{say}<i class="lr-bar"><i style="--w:{max(n / of, .02):.3f}"></i></i></span>{icon("arrow-right", "lr-go")}</a></li>'
soon, count = '', 0
for g, subs in SOON:
    li = ''
    for name, ic, syl, bank in subs:
        count += 1; links = ''
        if syl: assert os.path.isfile(f'jamb/syllabus/{syl}/index.html'), syl; links += f'<a href="/jamb/syllabus/{syl}/" aria-label="JAMB syllabus for {name}">JAMB syllabus</a>'
        if BANK.get(bank, {}).get('count', 0) >= 20: links += f'<a href="/quizzes/practice/?subject={bank}" aria-label="Practise {name}">Practise</a>'
        li += f'<li data-s="{name.lower()}">{icon(ic)}<div><h4>{name}</h4><p class="lr-tag">Coming soon</p>{f"<p class=lr-l>{links}</p>" if links else ""}</div></li>'
    soon += f'<section class="lr-g"><h3>{g}</h3><ul class="lr-soon">{li}</ul></section>'
picks = ''.join(f'<button type="button" data-k="{s}" aria-pressed="false">{n}</button>' for s, _, n, _ in READY)
body = f'''<main id="main"><div class="hero lr-hero"><div class="wide"><div><h1>Learn</h1><p class="lead">Start any subject from the very beginning, in simple English, and go as far as you want.</p>
<div class="find">{LENS}<input type="search" id="q" placeholder="Search for a topic" aria-label="Search for a topic or subject" autocomplete="off"></div><ul class="lr-hits" id="hits" aria-live="polite"></ul></div>
<div class="lr-draw"><svg viewBox="0 0 400 300" aria-hidden="true"><path id="line" d="M200 88C160 54 96 48 44 60L44 232C96 220 160 226 200 260C240 226 304 220 356 232L356 60C304 48 240 54 200 88L200 260"/><circle id="tip" cx="200" cy="260" r="9"/></svg><div class="lr-pick" role="group" aria-label="Choose a drawing">{picks}</div></div></div></div>
<div class="wide"><section class="lr-now"><h2>Ready now</h2><p class="lr-p">{total} topics you can read today. Every subject keeps growing.</p><ul class="lr-ready">{rows}</ul></section>
<section class="lr-next" id="coming"><h2>Coming soon</h2><p class="lr-p">{count} more subjects are on the way. While you wait, you can use the JAMB syllabus and practise questions where we have them.</p>{soon}</section></div></main>'''
write('learn/index.html', page('Learn: free notes in every subject', 'Free notes for students in Nigeria, from the first step to university. English, Mathematics, the sciences, Government, Economics, Commerce, Accounting and Literature are open, and more subjects are coming.', '/learn/', body, ('syllabus', 'learn'), ('learn',)))
write('Assets/data/learn-topics.json', json.dumps(find, ensure_ascii=False, separators=(',', ':')))
print(total, 'topics ready,', count, 'subjects coming,', len(find), 'topics in the search')
