"""Builds the homepage and the JAMB page. Change the words here, then run: python3 tools/build_home.py"""
import glob, html, json, re
from shell import LENS, e, icon, page, write

# The school list for the search box comes from the schools page
S = {}
for f, n in re.findall(r'href="/admission/schools/([\w-]+)\.html"[^>]*>\s*<span class="school-abbr">.*?</span>\s*<span class="school-name">(.*?)</span>', open('admission/schools/index.html', encoding='utf-8').read(), re.S):
    if 'name="oae" content="soon"' not in open(f'admission/schools/{f}.html', encoding='utf-8').read(): S.setdefault(f, html.unescape(re.sub(r'\s+', ' ', n).strip()))
ABBR = dict(re.findall(r'href="/admission/schools/([\w-]+)\.html"[^>]*>\s*<span class="school-abbr">(.*?)</span>', open('admission/schools/index.html', encoding='utf-8').read(), re.S))
write('Assets/data/school-list.json', json.dumps([[f, n, html.unescape(ABBR[f]).strip()] for f, n in S.items()], ensure_ascii=False, separators=(',', ':')))
Q = [('Biology', 'biology', 'The vector of the malaria parasite is the', ['Female Aedes mosquito', 'Female Anopheles mosquito', 'Male Culex mosquito', 'Female Culex mosquito'], 1, 'Only the female Anopheles mosquito carries malaria. She bites because she needs blood for her eggs.'),
     ('Mathematics', 'mathematics', 'What is each interior angle of a regular hexagon?', ['60°', '30°', '120°', '45°'], 2, 'The angles add up to (6 − 2) × 180° = 720°. Share that among 6 angles and you get 120°.'),
     ('Government', 'government', 'An election held to fill a vacant seat in a legislature is called a', ['By-election', 'General election', 'Referendum', 'Plebiscite'], 0, 'A by-election fills one empty seat before the next general election.'),
     ('Physics', 'physics', 'A piece of wood is floating on water. The forces acting on it are', ['Upthrust and reaction', 'Weight and reaction', 'Weight and upthrust', 'Upthrust and viscosity'], 2, 'Its weight pulls it down and the upthrust pushes it up. The two are equal, so it floats.'),
     ('Economics', 'economics', 'If demand increases while supply stays the same, the equilibrium price will', ['Rise', 'Fall', 'Remain constant', 'Become zero'], 0, 'More people want the same quantity of goods, so the price goes up.')]

# Numbers on the page are counted from the site's own files, then rounded down
COUNT = sum(len(json.load(open(f, encoding='utf-8'))['questions']) for f in glob.glob('quizzes/bank/*.json') if not f.endswith(('index.json', 'general-paper.json'))) // 500 * 500
TOPICS = sum(len(s['topics']) for d in json.load(open('tools/syllabus/jamb.json', encoding='utf-8')) for s in d['sections']) // 10 * 10
GUIDES = len(S) // 10 * 10
def li(rows): return ''.join(rows)
EX = [('JAMB', '/jamb/', f'Full mocks, {COUNT:,}+ questions, the 2027 syllabus and how to register.', ''), ('Post-UTME', '/quizzes/post-utme/', 'Practice papers for UNILAG, UI, OAU and other schools.', ''), ('WAEC', '/waec/', 'Objective and theory past questions.', 'Coming soon'), ('NECO', '/neco/', 'Objective and theory past questions.', 'Coming soon'), ('GCE', '/gce/', 'Objective and theory past questions.', 'Coming soon')]
SUB = [('Use of English', 'english'), ('Mathematics', 'mathematics'), ('Physics', 'physics'), ('Chemistry', 'chemistry'), ('Biology', 'biology'), ('Government', 'government'), ('Economics', 'economics'), ('Literature', 'literature'), ('CRS', 'crs'), ('Accounts', 'accounting')]
TECH = [('brands/html5', 'HTML and CSS', 'Build your first web page.'), ('brands/js', 'JavaScript', 'Make your pages do things.'), ('brands/python', 'Python', 'Solve problems and work with data.'), ('database', 'SQL', 'Store information and ask it questions.'), ('mobile-screen-button', 'Mobile apps', 'Build for Android and iPhone.'), ('laptop-code', 'Real projects', 'Plan it, build it and show it.')]
opts = ''.join(f'<li><button type="button"><i>{"ABCD"[i]}</i><span>{e(x)}</span><svg viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="m4 13 6 6L20 5"/></svg></button></li>' for i, x in enumerate(Q[0][3]))
# The tools wall: each tool has a small scene that plays when it comes into view
TICK = '<svg class="tk" viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="m4 13 6 6L20 5"/></svg>'
SCENE = {
 'mock': '<div class="s-mock"><b id="clock">2:00:00</b><div>' + ''.join(f'<i style="--i:{i}"></i>' for i in range(30)) + '</div></div>',
 'agg': '<div class="s-agg"><b data-n="71" data-plain>71</b><p><i></i></p></div>',
 'chance': '<svg class="s-chance" viewBox="0 0 120 66"><path class="a" d="M10 60a50 50 0 0 1 100 0"/><path class="b" pathLength="1" d="M10 60a50 50 0 0 1 100 0"/><path class="c" d="M60 60V22"/><circle cx="60" cy="60" r="5"/></svg>',
 'ticks': '<ul class="s-ticks">' + ''.join(f'<li style="--i:{i}">{TICK}<i style="width:{w}%"></i></li>' for i, w in enumerate((82, 60, 74))) + '</ul>',
 'combo': '<p class="s-combo">' + ''.join(f'<i style="--i:{i}">{x}</i>' for i, x in enumerate(('English', 'Maths', 'Physics', 'Chemistry'))) + '</p>',
 'school': f'<p class="s-school">{LENS}<span id="typed">UNILAG</span></p>',
 'notes': '<div class="s-notes">' + ''.join(f'<i style="--i:{i}"><u>{x}</u></i>' for i, x in enumerate(('ABC', 'Grammar', 'Essays', 'Degree', 'PhD'))) + '</div>',
 'cut': '<div class="s-cut">' + ''.join(f'<i style="--i:{i};height:{h}%"></i>' for i, h in enumerate((45, 62, 54, 88, 70))) + '<u></u></div>',
 'career': '<p class="s-career">' + ''.join(f'<i style="--i:{i}">{icon(x)}</i>' for i, x in enumerate(('flask', 'chart-line', 'palette', 'laptop-code'))) + '</p>',
 'post': '<p class="s-post">' + ''.join(f'<i style="--i:{i}">{x}</i>' for i, x in enumerate(('UNILAG', 'UI', 'OAU', 'LASU', 'UNN', 'ABU', 'UNIBEN', 'FUTA'))) + '</p>',
 'subject': '<p class="s-sub">' + ''.join(f'<i style="--i:{i}">{icon(x)}</i>' for i, x in enumerate(('atom', 'dna', 'square-root-variable', 'building-columns'))) + '</p>',
 'novel': '<div class="s-book"><i></i><i></i><i></i></div>'}
WALL = [('mock', 'JAMB CBT mock', '180 questions in 2 hours, like the real exam', '/quizzes/practice/?exam=jamb', 'two green'), ('agg', 'Aggregate calculator', 'Work out your score', '/admission/aggregate-calculator/index.html', ''), ('chance', 'Admission chances', 'Is your score safe?', '/admission/chance-predictor/index.html', 'gold'),
        ('ticks', 'Syllabus tracker', 'Tick what you have covered', '/jamb/syllabus/', ''), ('combo', 'Subject checker', 'The right four for your course', '/admission/subject-combinations/index.html', 'pale'), ('school', 'School finder', '{} school guides to read'.format(f'{GUIDES}+'), '/admission/schools/index.html', 'two'),
        ('notes', 'English notes', '93 topics, from the alphabet to PhD', '/quizzes/study-notes/english/', 'two pale'), ('cut', 'Cut-off marks', 'See what your course asks for', '/admission/cut-off-marks/index.html', ''), ('career', 'Career advisor', 'Find a course that fits you', '/admission/career-advisor/index.html', 'green'),
        ('post', 'Post-UTME practice', 'Practise for the school you chose', '/quizzes/post-utme/', 'two ink'), ('subject', 'One-subject practice', 'Every answer explained', '/quizzes/practice/?subject=physics', 'pale'), ('novel', 'Exam novels', 'Summaries and characters', '/novel/', '')]
wall = ''.join(f'<li class="{c}"><a href="{u}"><div class="scene" aria-hidden="true">{SCENE[k]}</div><h3>{n}</h3><p>{t}</p></a></li>' for k, n, t, u, c in WALL)
# "Where are you now?": the steps for each kind of student, in the order to do them
WAYS = [('Getting ready for JAMB', [('Register', 'Get your NIN and profile code, then go to a CBT centre.', '/jamb/registration/'), ('Check your four subjects', 'The wrong ones can cost you the course.', '/admission/subject-combinations/'), ('Study the syllabus', 'Tick each topic when you have covered it.', '/jamb/syllabus/'), ('Take a full mock', '180 questions in 2 hours, with corrections.', '/quizzes/practice/?exam=jamb')]),
        ('Done with JAMB', [('See what comes next', 'What to do after your result, in order.', '/admission/post-jamb/'), ('Check the cut-off mark', 'Know the score your course asks for.', '/admission/cut-off-marks/'), ('Practise Post-UTME', 'Papers for the school you chose.', '/quizzes/post-utme/'), ('Work out your aggregate', 'Put your scores together for your school.', '/admission/aggregate-calculator/')]),
        ('Still choosing a course', [('Answer a few questions', 'The career advisor finds courses that fit you.', '/admission/career-advisor/'), ('See the subjects it needs', 'Check JAMB and O\'Level subjects.', '/admission/subject-combinations/'), ('Find a school', 'Read the guide for each one you like.', '/admission/schools/'), ('Check your chances', 'See if your score is safe.', '/admission/chance-predictor/')]),
        ('Still in secondary school', [('Start with English', 'From the alphabet up, in simple words.', '/quizzes/study-notes/english/'), ('Build your Maths', 'Begin from the level you understand.', '/quizzes/study-notes/mathematics/'), ('Try one subject', 'Every answer is explained.', '/quizzes/practice/?subject=english'), ('See what JAMB will ask', 'Starting early makes it easier.', '/jamb/syllabus/')])]
ways = '<div class="who" role="group" aria-label="Choose where you are">' + ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (n, _) in enumerate(WAYS)) + '</div>' + ''.join(f'<ol class="way{" on" if i == 0 else ""}" aria-label="{n}">' + ''.join(f'<li style="--i:{k}"><a href="{u}"><span class="no"><b>{k + 1}</b><svg viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="m4 13 6 6L20 5"/></svg></span><span><strong>{e(a)}</strong><span>{e(b)}</span><em></em></span></a></li>' for k, (a, b, u) in enumerate(s)) + '</ol>' for i, (n, s) in enumerate(WAYS))
BAR = '<header class="bar"><div class="w"><a href="/" aria-label="OAE home"><img src="/Assets/img/oae-logo-small.webp" width="99" height="50" alt="OAE home"></a><nav aria-label="Main"><a class="wide" href="#start">Start here</a><a href="#exams">Exams</a><a href="#admission">Admission</a><a href="#tools">Tools</a><a class="wide" href="#tech">Tech</a><a class="wide" href="#about">About</a><a class="wide" href="/volunteer/">Volunteer</a></nav></div></header>'
home = f'''<main id="main">
<section class="hero"><div class="w"><div><h1 id="lines"><button type="button" class="on">Pass your exams.</button> <button type="button">Gain admission.</button> <button type="button">Learn tech.</button></h1>
<p class="lead">OAE helps students in Nigeria do all three, in simple words and for free.</p>
<div class="acts"><a class="btn" href="/quizzes/practice/">Start practising</a><a class="txt" href="#start">Show me where to start</a></div><p class="since"><b data-n="15000">15,000+</b> learners since 2023</p></div>
<div class="stage" id="stage">
<section class="pane on try" aria-label="Try a question"><div class="top"><b id="qs">{Q[0][0]}</b><span id="qn">Question 1 of {len(Q)}</span></div><h2 id="qt">{e(Q[0][2])}</h2><ol id="qo">{opts}</ol><div class="fb"><p id="qe" role="status">Pick an answer.</p><button type="button" id="qnext" hidden>Next question</button><a id="qmore" href="/quizzes/practice/" hidden>Take a full mock</a></div></section>
<section class="pane agg" aria-label="Work out your aggregate"><div class="top"><b>UNILAG aggregate</b><span>Move the sliders</span></div><output id="ag">71.00</output>
<label>JAMB score <b id="v0">280</b><input type="range" min="200" max="400" value="280"></label><label>Post-UTME, out of 30 <b id="v1">20</b><input type="range" min="0" max="30" value="20"></label><label>O'Level, out of 20 <b id="v2">16</b><input type="range" min="0" max="20" value="16"></label><a class="more" href="/admission/aggregate-calculator/index.html">Try another school</a></section>
<section class="pane code" aria-label="A small Python program"><div class="top"><b>Python</b><span>Your first loop</span></div><pre id="src"></pre><div class="out"><span>Result</span><pre id="res"></pre></div></section>
</div></div></section>

<section class="sec start" id="start"><div class="w"><h2><span id="hi">Welcome.</span> Where are you now?</h2><p class="lead">Tap the one that sounds like you. We'll show you what to do first, and what comes after it.</p>{ways}<p class="again" id="again" role="status"></p></div></section>

<section class="sec tools" id="tools"><div class="w"><h2>12 free tools, ready to use</h2><p class="lead">You don't need an account. Tap one and start.</p><ul class="wall">{wall}</ul></div></section>

<section class="sec" id="exams"><div class="w"><h2>Pass your exams</h2><p class="lead">Choose your exam, practise with past questions, and read notes when you get stuck.</p>
<ul class="exams">{li(f'<li><a href="{u}"><b>{n}</b><span>{t}</span>{f"<i>{s}</i>" if s else ""}</a></li>' for n, u, t, s in EX)}</ul>
<div class="two"><div><h3>Practise one subject</h3><p class="links">{li(f'<a href="/quizzes/practice/?subject={i}">{n}</a>' for n, i in SUB)}</p></div>
<div><h3>Study</h3><ul class="rows"><li><a href="/quizzes/study-notes/english/">{icon('pen-nib')}<span><b>English notes</b>93 topics, from the alphabet to PhD level</span></a></li><li><a href="/jamb/syllabus/">{icon('list-check')}<span><b>JAMB syllabus 2027</b>All 25 subjects. Tick off what you've covered</span></a></li><li><a href="/notes/">{icon('book-open')}<span><b>Notes for other subjects</b>We're writing more subjects now</span></a></li></ul></div></div></div></section>

<section class="sec tint" id="admission"><div class="w"><h2>Gain admission</h2><p class="lead">Find out what your school wants before you apply.</p>
<div class="two"><div><h3>Find your school</h3><p>Admission guides for {GUIDES}+ universities, polytechnics and colleges.</p><div class="find">{LENS}<input id="sq" type="search" placeholder="Type a name, like UNILAG" aria-label="Find a school" autocomplete="off"></div><p id="sr" role="status"></p><ul id="sl"></ul></div>
<div><h3>Check yourself</h3><ul class="rows"><li><a href="/admission/aggregate-calculator/index.html">{icon('calculator')}<span><b>Aggregate calculator</b>Work out your score for your school</span></a></li><li><a href="/admission/subject-combinations/index.html">{icon('clipboard-list')}<span><b>Subject combinations</b>See the right subjects for your course</span></a></li><li><a href="/admission/cut-off-marks/index.html">{icon('percent')}<span><b>Cut-off marks</b>See the score your course asks for</span></a></li><li><a href="/admission/chance-predictor/index.html">{icon('magnifying-glass-chart')}<span><b>Admission chances</b>See if your score is safe</span></a></li></ul></div></div></div></section>

<section class="sec" id="tech"><div class="w"><h2>Learn tech <i>Coming soon</i></h2><p class="lead">Learn a skill you can use, step by step, even if you have never written code.</p>
<ul class="tech">{li(f'<li>{icon(i)}<h3>{n}</h3><p>{t}</p></li>' for i, n, t in TECH)}</ul></div></section>

<section class="about" id="about"><div class="w"><h2>Education goes beyond the classroom.</h2><div class="say"><p>Oluwatosin Academy of Excellence (OAE) started in Nigeria in 2023. We help students pass their exams, get into school and learn skills they can use after school.</p><p>We teach in simple words, because anyone can understand a topic when it is explained well.</p><a href="/about/">Read our story</a></div>
<dl><div><dt>learners since 2023</dt><dd data-n="15000">15,000+</dd></div><div><dt>practice questions</dt><dd data-n="{COUNT}">{COUNT:,}+</dd></div><div><dt>JAMB topics listed</dt><dd data-n="{TOPICS}">{TOPICS}+</dd></div><div><dt>school guides</dt><dd data-n="{GUIDES}">{GUIDES}+</dd></div></dl></div></section>

<section class="sec" id="why"><div class="w two lop"><h2>Why students choose OAE</h2><div class="why"><div><h3>It looks like the real exam</h3><p>You practise on a CBT screen with the same number of questions and the same time as JAMB.</p></div><div><h3>Every answer is explained</h3><p>You don't only see that you were wrong. You see why.</p></div><div><h3>It works well on your phone</h3><p>Every page is made for small screens first.</p></div><div><h3>You're not alone</h3><p>Ask questions and study with other students in our groups.</p></div></div></div></section>

<section class="sec tint" id="community"><div class="w"><h2>Learn with other people</h2><div class="two"><div class="big">{icon('users')}<h3>OAE Connect</h3><p>Our community of students and teachers. Share ideas, ask questions and grow together.</p><p class="acts"><a class="btn" href="https://t.me/OAECONNECT">Join on Telegram</a><a class="txt" href="/Universities/">See all our groups</a></p></div><div class="big">{icon('tv')}<h3>OAE Media TV <i>Coming soon</i></h3><p>Short lessons, motivation and campus life, in videos you will enjoy watching.</p><p class="acts"><a class="txt" href="https://youtube.com/@oaeofficial123">Follow us on YouTube</a></p></div></div></div></section>

<section class="sec" id="plans"><div class="w two lop"><div><h2>Free now. Small plans later.</h2><p class="lead">Everything you see today is free. Later, a paid plan will open extra help.</p></div><table><caption>Premium <i>Coming soon</i></caption><tr><th scope="row">1 month</th><td>$0.50</td></tr><tr><th scope="row">3 months</th><td>$1</td></tr><tr><th scope="row">1 year</th><td>$2</td></tr></table></div></section>

<section class="turn"><div class="w"><h2>Someone once helped you understand. Now it's your turn.</h2><a class="btn inv" href="/volunteer/">Volunteer with us</a></div></section>
</main>
<script type="application/json" id="qdata">{json.dumps(Q, ensure_ascii=False)}</script>'''
PWA = '\n<meta name="google-site-verification" content="FlovV3ZFbtnL8TVZQkU3MoHU75L_XVEsFXE2GIHCFaM" />\n<link rel="manifest" href="/manifest.json">\n<link rel="apple-touch-icon" href="/oae.png">\n<meta property="og:title" content="OAE: Pass your exams. Gain admission. Learn tech.">\n<meta property="og:description" content="Free practice, notes, school guides and admission tools for students in Nigeria.">\n<meta property="og:type" content="website">\n<meta property="og:url" content="https://official-oae.vercel.app/">'
write('index.html', page('Pass your exams, gain admission, learn tech', 'Oluwatosin Academy of Excellence (OAE). Free JAMB and Post-UTME practice, simple notes, admission tools and school guides for students in Nigeria.', '/', home, ['home'], ['home'], PWA, BAR, motion=False))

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
write('jamb/index.html', page('JAMB UTME 2027: registration, syllabus and practice', 'Get ready for the 2027 JAMB UTME, free. How to register, the syllabus for 25 subjects, past questions and full CBT mocks.', '/jamb/', jamb, ['syllabus', 'jamb-page'], ['home']))
print(len(S), 'schools')
