"""The JAMB 2027 registration guide and the Updates page. Run: python3 tools/build_register.py
Facts come from JAMB's own 2027 UTME document (jamb.gov.ng, December 2026). News posts live in Assets/js/updates-database.js."""
from urllib.parse import quote
from shell import SITE, e, icon, page, write
WA = 'https://wa.me/2347051763835?text='
ASK = WA + quote('Hello OAE, I need help with my 2027 JAMB registration.')
PIN = WA + quote('Hello OAE, I need help with my 2027 JAMB e-PIN.')
SHARE = 'https://wa.me/?text=' + quote(f'JAMB 2027 registration closes on 17 January. This guide shows you what to do, step by step: {SITE}/jamb/registration/')
TICK = '<svg viewBox="0 0 30 30" aria-hidden="true"><path pathLength="1" d="M7 16l6 6L24 9"/></svg>'
STEPS = [
 ('Check your NIN', 'Look at the name and date of birth on your NIN. They must be correct, because JAMB copies them. If anything is wrong, correct it at NIMC before you go on.', ''),
 ('Get your profile code', 'Text <b>NIN</b>, a space, then your 11-digit NIN to <b>55019</b> or <b>66019</b>. Use your own SIM and have some airtime. Your code comes back on the same line. Keep it safe.', ''),
 ('Get your e-PIN by 15 January', 'You need your profile code for this. The e-PIN comes to your phone by SMS. Choose the right type, because JAMB does not refund a wrong one.', f'<a href="{PIN}">Get your e-PIN sorted faster with OAE</a>'),
 ('Fill your form at home', "Use JAMB's pre-registration app with your profile code and e-PIN. Choose your schools, your course, your four subjects and your exam town.", '<a href="/admission/subject-combinations/">Check my four subjects</a><a href="/admission/schools/">Look at a school</a>'),
 ('Go to an approved CBT centre by 17 January', "They take all ten fingerprints and your photo, so you must go yourself. The centre's charge is already inside your e-PIN, so don't pay them anything extra.", ''),
 ('Check everything, then print your slip', 'Read your name, subjects, course, schools and exam town again before you confirm. Then print your slip with your fingerprint and keep it.', ''),
]
READY = ['My NIN, with the right name and date of birth', 'A SIM that only I use', 'An email address I can open', 'My profile code', 'My e-PIN', "My O'Level result and its access code, or I am awaiting result", 'My schools and course', 'My four subjects', 'The town where I want to write the exam']
DATES = [('2027-01-15', '15 January', 'Last day to get your e-PIN'), ('2027-01-17', '17 January', 'UTME registration closes'), ('2027-01-18', '18 January to 10 March', 'Direct Entry forms', '2027-03-10'), ('2027-02-20', '20 February', 'Mock exam, if you chose it'), ('2027-03-15', '15 to 25 March', 'The 2027 UTME', '2027-03-25')]
LOST = [('I lost my profile code', 'RESEND'), ("My e-PIN didn't come", 'UTMEPIN')]
QA = [
 ('Am I old enough?', 'You should be at least 16 by 30 September 2027. If you are younger, you can still write the exam. But JAMB will only consider you for admission if you score at least 80% in each of your UTME, Post-UTME, O\'Level and a special JAMB test.'),
 ("Can I register if my O'Level result is not out?", 'Yes. Choose "awaiting result". Add your result when it comes out.'),
 ('Can I still choose the mock?', 'No. The last day to choose it was 20 December 2026. If you chose it, your mock is on 20 February.'),
 ('Do I need passport photographs?', 'No. The centre takes your photo there.'),
 ('Can my school or a cyber café register me?', 'No. Schools and groups cannot register for you, and a cyber café is not an approved centre. You must finish it yourself at an approved CBT centre.'),
 ('Which novel should I read?', 'Wounds to Wings, by Samuel Adekoya. Every candidate gets questions on it in Use of English.'),
 ('Can I use the SIM of a friend?', 'No. One phone number is for one candidate only.'),
 ('What can I take into the exam hall?', 'A pencil. Phones, wristwatches, earphones, smart glasses and pens are not allowed.'),
]
unit = lambda k, n: f'<div><b id="{k}">--</b><span>{n}</span></div>'
body = f'''<main id="main">
<div class="hero reg"><div class="wide"><div class="say"><p class="crumb"><a href="/jamb/">JAMB</a></p><h1>Register for JAMB 2027</h1><p class="lead">Six steps, from your NIN to your slip. Do it yourself, or get it done faster with us.</p>
<div class="count" id="count" role="timer" aria-live="off"><p id="what">Get your e-PIN by 15 January</p><div class="units">{unit('cd','days')}{unit('ch','hours')}{unit('cm','minutes')}{unit('cs','seconds')}</div></div>
<div class="acts"><a class="btn" href="{ASK}">{icon('brands/whatsapp')} Get it done with OAE</a><a href="#steps">See the six steps</a></div></div>
<div class="phone" id="phone" role="img" aria-label="Example: text NIN and your 11-digit NIN to 55019, and your profile code comes back"><div class="scr" aria-hidden="true"><p class="to">55019</p><p class="me show" id="sent">NIN 12345678901</p><p class="them show" id="reply">Your profile code is <b>0000000000</b></p><p class="box"><span id="typing"></span><i></i></p></div><p class="cap" aria-hidden="true">Example</p></div></div></div>
<div class="wide">
<section class="road" id="steps"><h2>The six steps</h2><ol id="road"><li class="line" aria-hidden="true"><i id="ink"></i></li>{''.join(f'<li class="st"><span class="n">{i}</span><div><h3>{a}</h3><p>{b}</p>{f"<p class=go>{g}</p>" if g else ""}</div></li>' for i, (a, b, g) in enumerate(STEPS, 1))}</ol></section>
</div>
<section class="ready"><div class="wide"><div><h2>Before you go to the centre</h2><p>Tick what you have. Your ticks stay on this phone.</p><p class="got"><b id="got">0</b> of {len(READY)} ready</p><span class="track"><i id="fill"></i></span><p id="done" class="yes" hidden>You have everything. Go and register.</p></div><ul id="ready">{''.join(f'<li><label><span>{e(x)}</span><span class="ck"><input type="checkbox" value="{i}">{TICK}</span></label></li>' for i, x in enumerate(READY))}</ul></div></section>
<div class="wide">
<section class="sec"><h2>Dates to remember</h2><ul class="dates">{''.join(f'<li data-from="{d[0]}" data-to="{d[3] if len(d) > 3 else d[0]}"><b>{d[1]}</b><span>{d[2]}</span><em></em></li>' for d in DATES)}</ul></section>
<section class="sec"><h2>If something goes wrong</h2><div><ul class="lost">{''.join(f'<li><h3>{a}</h3><p>Text <b>{b}</b> to 55019 or 66019 from the same line you used before.</p></li>' for a, b in LOST)}<li><h3>I lost my SIM</h3><p>JAMB lets you change your number, but only once. Try to get the same number back first.</p></li></ul></div></section>
<section class="sec qa"><h2>Questions students ask</h2><div>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in QA)}</div></section>
</div>
<section class="turn"><div class="wide"><h2>Get it done faster with OAE. <span>We help you get everything right before you go to the centre.</span></h2><div class="two-b"><a class="btn" href="{ASK}">{icon('brands/whatsapp')} Chat with OAE</a><a class="btn line-b" href="{SHARE}">Share with a friend</a></div></div></section>
<section class="more"><div class="wide"><a href="/quizzes/practice/?exam=jamb">Take a full mock<small>180 questions, 2 hours</small></a><a href="/jamb/syllabus/">Open the 2027 syllabus<small>25 subjects</small></a><a href="/admission/updates/">News and updates<small>JAMB and school news</small></a></div></section>
</main>'''
write('jamb/registration/index.html', page('How to register for JAMB 2027, step by step', 'JAMB 2027 registration closes on 17 January. Six simple steps from your NIN and profile code to your slip, with a checklist, dates and help.', '/jamb/registration/', body, ['syllabus', 'jamb-page', 'register'], ['register']))

news = f'''<main id="main">
<div class="hero plain"><div class="wide"><h1>News and updates</h1><p class="lead">JAMB dates, Post-UTME forms and cut-off marks, in simple words.</p></div></div>
<div class="wide feed"><div class="filters" id="filters" role="group" aria-label="Choose a topic"><button type="button" data-f="" aria-pressed="true">All</button><button type="button" data-f="JAMB" aria-pressed="false">JAMB</button><button type="button" data-f="Post-UTME" aria-pressed="false">Post-UTME</button><button type="button" data-f="Cut-Off" aria-pressed="false">Cut-off marks</button><button type="button" data-f="General" aria-pressed="false">Advice</button></div>
<p id="none" role="status"></p><ol id="now"></ol><section id="oldbox" hidden><h2>Older news</h2><p>These are from past admission years. Check the dates.</p><ol id="old"></ol></section><noscript><p>Turn on JavaScript in your browser to read the news.</p></noscript></div>
<section class="turn"><div class="wide"><h2>Hear it first. <span>Join OAE on Telegram.</span></h2><a class="btn" href="https://t.me/OAECONNECT">Join the channel</a></div></section>
</main>'''
write('admission/updates/index.html', page('News and updates: JAMB, Post-UTME and cut-off marks', 'The latest JAMB dates, Post-UTME forms and cut-off marks for students in Nigeria, in simple words.', '/admission/updates/', news, ['syllabus', 'jamb-page', 'register'], ['updates-database', 'updates']))
