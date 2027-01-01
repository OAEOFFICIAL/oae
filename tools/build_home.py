"""Builds the homepage and the JAMB page. Change the words here, then run: python3 tools/build_home.py"""
import html, json, re
from shell import LENS, e, icon, page, write

# The school list for the search box comes from the schools page
S = {}
for f, n in re.findall(r'href="/admission/schools/([\w-]+)\.html"[^>]*>\s*<span class="school-abbr">.*?</span>\s*<span class="school-name">(.*?)</span>', open('admission/schools/index.html', encoding='utf-8').read(), re.S): S.setdefault(f, html.unescape(re.sub(r'\s+', ' ', n).strip()))
ABBR = dict(re.findall(r'href="/admission/schools/([\w-]+)\.html"[^>]*>\s*<span class="school-abbr">(.*?)</span>', open('admission/schools/index.html', encoding='utf-8').read(), re.S))
write('Assets/data/school-list.json', json.dumps([[f, n, html.unescape(ABBR[f]).strip()] for f, n in S.items()], ensure_ascii=False, separators=(',', ':')))
Q = [('Biology', 'biology', 'The vector of the malaria parasite is the', ['Female Aedes mosquito', 'Female Anopheles mosquito', 'Male Culex mosquito', 'Female Culex mosquito'], 1, 'Only the female Anopheles mosquito carries malaria. She bites because she needs blood for her eggs.'),
     ('Mathematics', 'mathematics', 'What is each interior angle of a regular hexagon?', ['60°', '30°', '120°', '45°'], 2, 'The angles add up to (6 − 2) × 180° = 720°. Share that among 6 angles and you get 120°.'),
     ('Government', 'government', 'An election held to fill a vacant seat in a legislature is called a', ['By-election', 'General election', 'Referendum', 'Plebiscite'], 0, 'A by-election fills one empty seat before the next general election.'),
     ('Physics', 'physics', 'A piece of wood is floating on water. The forces acting on it are', ['Upthrust and reaction', 'Weight and reaction', 'Weight and upthrust', 'Upthrust and viscosity'], 2, 'Its weight pulls it down and the upthrust pushes it up. The two are equal, so it floats.'),
     ('Economics', 'economics', 'If demand increases while supply stays the same, the equilibrium price will', ['Rise', 'Fall', 'Remain constant', 'Become zero'], 0, 'More people want the same quantity of goods, so the price goes up.')]
def row(href, ic, name, text, tag=''): return f'<li><a href="{href}">{icon(ic)}<span><b>{name}</b><small>{text}</small></span>{f"<span class=new>{tag}</span>" if tag else ""}</a></li>'
def opts(o): return ''.join(f'<li><button type="button"><i>{"ABCD"[i]}</i><span>{e(x)}</span><svg viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="m4 13 6 6L20 5"/></svg></button></li>' for i, x in enumerate(o))
LEVELS = [('Foundation', 'The alphabet, first sentences'), ('Grammar', 'Verbs, tenses, punctuation'), ('Exam English', 'Comprehension, oral English, essays'), ('University', 'Linguistics, literature'), ('PhD', 'Research and thesis writing')]
q = Q[0]
home = f'''<main id="main">
<div class="hero front"><div class="wide"><div class="say"><h1>From JAMB form to admission letter.</h1>
<p class="lead">Practise past questions, read simple notes and find out what your school wants. It's free.</p>
<div class="acts"><a class="btn" href="/quizzes/practice/">Start practising</a><a href="/quizzes/study-notes/">Read notes</a></div>
<p class="since"><b>15,000+</b> learners since 2023</p></div>
<section class="try" aria-label="Try a question"><div class="top"><b id="qs">{q[0]}</b><span id="qn">Question 1 of {len(Q)}</span></div>
<h2 id="qt">{e(q[2])}</h2><ol id="qo">{opts(q[3])}</ol>
<div class="fb"><p id="qe" role="status">Pick an answer.</p><button type="button" id="qnext" hidden>Next question</button><a id="qmore" href="/quizzes/practice/" hidden>Take a full mock</a></div></section></div></div>
<div class="wide">
<section class="group"><h2>Choose your exam</h2><ul class="subs">
{row('/jamb/', 'pen-nib', 'JAMB', 'Full mocks, 3,000+ questions and the 2027 syllabus')}
{row('/quizzes/post-utme/', 'building-columns', 'Post-UTME', 'Practice papers for UNILAG, UI, OAU and other schools')}
{row('/waec/', 'scroll', 'WAEC', 'Objective and theory', 'Coming soon')}
{row('/neco/', 'clipboard-list', 'NECO', 'Objective and theory', 'Coming soon')}
{row('/gce/', 'feather-pointed', 'GCE', 'Objective and theory', 'Coming soon')}</ul></section></div>
<section class="school"><div class="wide"><div><h2>Which school do you want?</h2><p>See the admission guide for any of {len(S) // 10 * 10}+ universities, polytechnics and colleges.</p>
<div class="find">{LENS}<input id="sq" type="search" placeholder="Type a name, like UNILAG" aria-label="Find a school" autocomplete="off"></div><div id="sr" role="status"></div><ul id="sl"></ul></div>
<ul class="tools"><li><a href="/admission/aggregate-calculator/index.html">{icon('calculator')}<span>Work out my aggregate</span></a></li><li><a href="/admission/subject-combinations/index.html">{icon('list-check')}<span>Check the subjects for my course</span></a></li><li><a href="/admission/cut-off-marks/index.html">{icon('percent')}<span>See cut-off marks</span></a></li><li><a href="/admission/chance-predictor/index.html">{icon('magnifying-glass-chart')}<span>Check my chances</span></a></li></ul></div></section>
<section class="climb"><div class="wide"><h2>English, from A to PhD</h2><p class="lead">93 topics in simple words, with examples and quick checks. Start from where you are.</p>
<ol id="climb">{''.join(f'<li style="--i:{i}"><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(LEVELS))}</ol>
<div class="acts"><a class="btn" href="/quizzes/study-notes/english/">Open the English notes</a><a href="/notes/index.htm">Notes for other subjects</a></div></div></section>
<div class="wide"><section class="group last"><h2>What we're building next</h2><div class="next"><div><h3>Tech lessons</h3><p>HTML, CSS, JavaScript, Python and SQL, from the beginning.</p></div><div><h3>OAE Media TV</h3><p>Short video lessons and campus life.</p></div><div><h3>OAE Connect</h3><p>A place for students and teachers to learn together.</p></div><p class="tg"><a href="https://t.me/OAECONNECT">Join our Telegram</a> and we'll tell you when they open.</p></div></section></div>
<section class="turn"><div class="wide"><h2>Someone once helped you understand. <span>Now it's your turn.</span></h2><a class="btn" href="/volunteer/">Join the team</a></div></section>
</main>
<script type="application/json" id="qdata">{json.dumps([[a, b, c, d, n, x] for a, b, c, d, n, x in Q], ensure_ascii=False)}</script>'''
PWA = '\n<link rel="manifest" href="/manifest.json">\n<link rel="apple-touch-icon" href="/oae.png">\n<meta property="og:title" content="OAE: from JAMB form to admission letter">\n<meta property="og:description" content="Free JAMB and Post-UTME practice, simple notes and school guides.">\n<meta property="og:type" content="website">\n<meta property="og:url" content="https://official-oae.vercel.app/">'
write('index.html', page('JAMB and Post-UTME practice, notes and school guides', 'Oluwatosin Academy of Excellence (OAE). Free JAMB and Post-UTME practice, simple notes, the 2027 JAMB syllabus and admission guides for Nigerian schools.', '/', home, ['home'], ['home'], PWA))

SUBS = [('english', 'english', 'Use of English', 'pen-nib'), ('mathematics', 'mathematics', 'Mathematics', 'square-root-variable'), ('physics', 'physics', 'Physics', 'atom'), ('chemistry', 'chemistry', 'Chemistry', 'flask'), ('biology', 'biology', 'Biology', 'dna'), ('government', 'government', 'Government', 'building-columns'), ('economics', 'economics', 'Economics', 'chart-line'), ('literature', 'literature', 'Literature in English', 'feather-pointed'), ('crs', 'crs', 'Christian Religious Studies', 'book-bible'), ('accounting', 'accounts', 'Principles of Accounts', 'calculator')]
STEPS = [('Register', 'Get your NIN and profile code, then register at a CBT centre.', [('How to register', '/jamb/registration/')]),
         ('Choose the right four subjects', 'Use of English and three others. The wrong three can cost you the course.', [('Check my subjects', '/admission/subject-combinations/index.html')]),
         ('Learn what JAMB will ask', 'Every topic in all 25 subjects. Tick each one when you have covered it.', [('Open the 2027 syllabus', '/jamb/syllabus/')]),
         ('Practise until it feels normal', 'The same kind of screen, the same timing, and every correction at the end.', [('Take a full mock', '/quizzes/practice/?exam=jamb'), ('Read English notes', '/quizzes/study-notes/english/')]),
         ('Get ready for your school', 'After JAMB comes Post-UTME, your aggregate and the cut-off mark.', [('What to do after JAMB', '/admission/post-jamb/index.html'), ('Post-UTME practice', '/quizzes/post-utme/'), ('Work out my aggregate', '/admission/aggregate-calculator/index.html')])]
def cells(a, n): return ''.join(f'<i style="--n:{a + k}"></i>' for k in range(n))
grid, at = '', 0
for name, n in (('Use of English', 60), ('Your second subject', 40), ('Your third subject', 40), ('Your fourth subject', 40)):
    grid += f'<div><p>{name} <b>{n}</b></p><div class="cells">{cells(at, n)}</div></div>'; at += n
jamb = f'''<main id="main">
<div class="hero front utme"><div class="wide"><div class="say"><h1>JAMB UTME 2027</h1><p class="lead">One exam, four subjects. Here is how to get ready for it, from registration to your Post-UTME.</p>
<div class="facts"><div><b>180</b><span>questions</span></div><div><b>2 hours</b><span>on a computer</span></div><div><b>400</b><span>marks</span></div></div>
<div class="acts"><a class="btn" href="/quizzes/practice/?exam=jamb">Take a full mock</a><a href="/jamb/syllabus/">Open the syllabus</a></div></div>
<div class="paper180" role="img" aria-label="The 180 questions: 60 in Use of English and 40 in each of your other three subjects">{grid}</div></div></div>
<div class="wide"><section class="steps"><h2>Do it in this order</h2><ol>{''.join(f'<li><span class="n">{i}</span><div><h3>{a}</h3><p>{b}</p><p class="go">{"".join(f"<a href={chr(34)}{u}{chr(34)}>{t}</a>" for t, u in l)}</p></div></li>' for i, (a, b, l) in enumerate(STEPS, 1))}</ol></section>
<section class="group last"><h2>Practise by subject</h2><div><ul class="pick">{''.join(f'<li>{icon(i)}<div><b>{n}</b><small data-bank="{b}">Past questions with corrections</small></div><p><a href="/quizzes/practice/?subject={b}">Practise<span class="vh"> {n}</span></a><a href="/jamb/syllabus/{s}/">Syllabus<span class="vh"> for {n}</span></a></p></li>' for b, s, n, i in SUBS)}</ul><p class="tg">Not your subject? <a href="/quizzes/practice/?exam=jamb">See every practice subject</a>. Some have only a few questions for now.</p></div></section></div>
<section class="turn"><div class="wide"><h2>Stuck on a question? <span>Ask in our JAMB group.</span></h2><a class="btn" href="https://t.me/OAEjambHub">Join on Telegram</a></div></section>
</main>'''
write('jamb/index.html', page('JAMB UTME 2027: registration, syllabus and practice', 'Get ready for the 2027 JAMB UTME, free. How to register, the syllabus for 25 subjects, past questions and full CBT mocks.', '/jamb/', jamb, ['home'], ['home']))
print(len(S), 'schools')
