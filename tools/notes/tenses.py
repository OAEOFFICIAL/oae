"""Tenses. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import ex, m, p, rules, sec, solve, story, table, turn
NAME, OLD = 'Tenses', 'tense-and-aspect-all-12-forms present-tenses past-tenses future-forms'
TITLE = 'Tenses: all 12 explained simply, with examples and 20 questions'
DESC = 'All 12 English tenses explained in very simple English for JAMB and WAEC students. See each one on a time line, learn how to build it, then answer 20 questions.'
LEAD = 'Tense tells us <b>when</b> something happens: before now, now, or later.'
HERO = '''<div class="play tl"><p>Tap the buttons. Watch the sentence and the picture change.</p><div class="line" id="sent">I eat rice.</div>
<div class="time" aria-hidden="true"><i class="rail"></i><i class="tk" style="left:20%"></i><i class="tk now" style="left:50%"></i><i class="tk" style="left:80%"></i><i class="dot" data-x="8"></i><i class="dot" data-x="29"></i><i class="dot" data-x="50"></i><i class="dot" data-x="71"></i><i class="dot" data-x="92"></i><i class="pipe" id="pipe"></i><i class="ev" id="ev"></i><span style="left:20%">past</span><span style="left:50%">now</span><span style="left:80%">future</span></div>
<p class="say" id="say" aria-live="polite"></p><div class="pick" id="when"><button type="button">Past</button><button type="button">Present</button><button type="button">Future</button></div><div class="pick four4" id="how"><button type="button">Simple</button><button type="button">Continuous</button><button type="button">Perfect</button><button type="button">Perfect continuous</button></div></div>
<style>.time{position:relative;height:84px;margin:10px 0 4px}.time i,.time span{position:absolute}.rail{left:0;right:0;top:32px;height:4px;background:#cfdccf;border-radius:2px}.tk{top:22px;width:3px;height:24px;background:#8fa58f;transform:translateX(-50%)}.tk.now{background:var(--ink);top:14px;height:40px}.time span{top:58px;transform:translateX(-50%);font-size:15px;color:var(--mute)}.dot,.ev{background:var(--gold);border:3px solid var(--ink);border-radius:20px}.dot{width:20px;height:20px;top:24px;margin-left:-10px;opacity:0;transform:scale(0);transition:opacity .25s,transform .35s cubic-bezier(.3,1.7,.5,1)}.dots .dot{opacity:1;transform:none}.ev{top:20px;height:28px;transition:left .55s cubic-bezier(.2,.8,.3,1),width .55s cubic-bezier(.2,.8,.3,1),opacity .25s}.dots .ev{opacity:0}.ev.going{background:repeating-linear-gradient(-45deg,#ffc62b 0 10px,#ffe08a 10px 20px);background-size:28px 28px;animation:go 1s linear infinite}@keyframes go{to{background-position:28px 0}}.pipe{top:32px;height:4px;background:var(--ink);width:0;transition:left .55s,width .55s}.four4{display:grid;grid-template-columns:1fr 1fr}.tl .pick button{padding:6px}.tl .line{display:block;font-size:clamp(1.5rem,7.2vw,2.8rem);min-height:1.25em}.tl .line b{background:#ffe08a;border-radius:6px;padding:0 .15em}.tl .say{min-height:4.6em}@media(min-width:640px){.four4{grid-template-columns:repeat(4,1fr)}.tl .say{min-height:3.2em}}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),T=[20,50,80],still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const S=[[['ate','It happened before now, and it is finished.'],['was eating','At a time in the past, the eating was going on.'],['had eaten','Something else happened in the past. The eating finished before it.'],['had been eating','The eating went on for some time before another thing happened in the past.']],
[['eat','It happens again and again. Each dot is one meal.'],['am eating','It is going on now.'],['have eaten','The eating finished before now, and it still matters now: I am not hungry.'],['have been eating','The eating started before now and has been going on for some time.']],
[['will eat','It will happen later.'],['will be eating','At a time in the future, the eating will be going on.'],['will have eaten','Before a time in the future, the eating will be finished.'],['will have been eating','At a time in the future, the eating will have been going on for some time.']]];
let w=1,h=0;const box=document.querySelector('.time'),ev=$('ev'),pipe=$('pipe'),A=[...$('when').children],B=[...$('how').children];
document.querySelectorAll('.dot').forEach((d,i)=>{d.style.left=d.dataset.x+'%';d.style.transitionDelay=i*60+'ms'});
const draw=()=>{const t=T[w],s=S[w][h],put=(e,l,r)=>{e.style.left=l+'%';e.style.width=r};
 $('sent').innerHTML='I <b>'+s[0]+'</b> rice.';$('say').textContent=s[1];box.classList.toggle('dots',w===1&&h===0);ev.classList.toggle('going',h===1||h===3);
 if(h===0){put(ev,t-3.5,'28px');put(pipe,t,'0')}if(h===1){put(ev,t-9,'18%');put(pipe,t,'0')}if(h===2){put(ev,t-17,'28px');put(pipe,t-13,'13%')}if(h===3){put(ev,t-18,'18%');put(pipe,t,'0')}
 A.forEach((b,i)=>b.setAttribute('aria-pressed',i===w));B.forEach((b,i)=>b.setAttribute('aria-pressed',i===h))};
let touched=false;A.forEach((b,i)=>{b.onclick=()=>{touched=true;w=i;draw()}});B.forEach((b,i)=>{b.onclick=()=>{touched=true;h=i;draw()}});draw();
if(!still)[[1,1],[1,2],[0,0],[2,0],[1,0]].forEach((x,i)=>setTimeout(()=>{if(!touched&&scrollY<300){[w,h]=x;draw()}},2400*(i+1)));
}</script>'''
look = lambda t: [('e', '<b>Words that often come with it:</b> ' + t)]
how = lambda t: [('e', '<b>How to build it:</b> ' + t)]
PRES = [('Present tenses', [
 ('Present simple', 'Use it for something that is always true, or something that happens again and again.', how('use the plain verb. Add S for he, she, it, or one name.'),
  [('r', 'She [walks] to school every day. (A habit.)'), ('r', 'The sun [rises] in the east. (Always true.)'), ('r', 'The bus [leaves] at 7. (A timetable.)'), ('w', 'She walk to school every day.')],
  'To ask a question or to say no, use "do" or "does" with the plain verb.', [('r', "She [doesn't walk] to school."), ('r', '[Does] she [walk] to school?'), ('w', 'Does she walks to school?')], look('always, usually, often, sometimes, never, every day'),
  'My father (drink/drinks) tea every morning.', 'My father [drinks] tea every morning. It is a habit, and he is one person.'),
 ('Present continuous', 'Use it for something that is going on <b>now</b>, or for a short time around now. You can also use it for a plan you have already made.', how('use am, is or are, then a verb with -ing.'),
  [('r', 'She [is cooking] now.'), ('r', 'I [am staying] with my aunt this month. (Only for a short time.)'), ('r', 'We [are travelling] on Friday. (We have planned it.)'), ('w', 'She cooking now. (Where is "is"?)')],
  'Some verbs are not actions. They tell us what we know, feel or own. We don\'t usually put -ing on them: <b>know, believe, like, love, hate, want, need, own, belong, understand</b>.', [('r', 'I [know] him.'), ('w', 'I am knowing him.')], look('now, at the moment, this week, Look! Listen!'),
  'Listen! Somebody (knocks/is knocking) at the door.', 'Listen! Somebody [is knocking] at the door. "Listen!" tells you it is going on now.'),
 ('Present perfect', 'Use it for something that happened <b>before now</b> and still matters <b>now</b>. You don\'t say exactly when it happened.', how('use have or has, then the third form of the verb.'),
  [('r', "I [have lost] my key. (So I can't enter my room now.)"), ('r', 'She [has visited] Ghana twice. (At any time in her life until now.)'), ('r', 'We [have lived] here since 2015. (We still live here.)'), ('r', 'She [has gone] home.'), ('w', 'She has went home.')],
  'Never use it with a time that is finished, like <b>yesterday, last week, in 2019</b> or <b>two hours ago</b>. Use the past simple.', [('r', 'I [saw] him yesterday.'), ('w', 'I have seen him yesterday.')], look('just, already, yet, ever, never, so far, since, for'),
  'They (have finished/finished) their work an hour ago.', 'They [finished] their work an hour ago. "An hour ago" is a finished time.'),
 ('Present perfect continuous', 'Use it for something that started <b>before now</b> and has been going on for some time. It may still be going on, or it may have just stopped.', how('use have been or has been, then a verb with -ing.'),
  [('r', 'It [has been raining] since morning.'), ('r', 'I [have been waiting] for two hours.'), ('r', 'Your eyes are red. [Have] you [been crying]?'), ('w', 'It is raining since morning.')],
  '<b>Since</b> gives the starting point: since Monday, since 2020, since morning. <b>For</b> gives the length of time: for three days, for two years.', [('r', 'I have been here <b>since</b> 8 o\'clock.'), ('r', 'I have been here <b>for</b> two hours.'), ('w', 'I have been here since two hours.')],
  'She (is working/has been working) here since 2020.', 'She [has been working] here since 2020. "Since 2020" tells you when it started, and it is still going on.'),
]),
('Past tenses', [
 ('Past simple', 'Use it for something that happened at a time that is now over.', how('use the past form. Most verbs add -ed, but some change: go, went.'),
  [('r', 'He [called] me yesterday.'), ('r', 'She [went] to Kano last year.'), ('w', 'I go to Kano last year.')],
  'To ask a question or to say no, use "did" with the <b>plain</b> verb. "Did" already shows the past, so the next verb does not show it again.', [('r', "I [didn't see] him."), ('w', "I didn't saw him."), ('r', '[Did] you [eat]?'), ('w', 'Did you ate?')], look('yesterday, last week, two days ago, in 2019, when I was young'),
  'Did she (came/come) to class yesterday?', '[Did] she [come] to class yesterday? "Did" has already shown the past.'),
 ('Past continuous', 'Use it for something that was <b>going on</b> at a time in the past. Often, a short action enters while the long one is going on.', how('use was or were, then a verb with -ing.'),
  [('r', 'I [was cooking] when the light went off. (The cooking was going on. Then the light went off.)'), ('r', 'At 8 o\'clock last night, we [were watching] a match.'), ('r', 'While I [was reading], my sister [was sleeping]. (Both were going on together.)')],
  'So the <b>long</b> action takes "was" or "were" with -ing. The <b>short</b> action takes the past simple.', look('while, when, at 8 o\'clock last night'),
  'They (are playing/were playing) when it started to rain.', 'They [were playing] when it started to rain. Playing was the long action.'),
 ('Past perfect', 'Use it when <b>two</b> things happened in the past and you want to show which one happened <b>first</b>.', how('use had, then the third form of the verb.'),
  [('r', 'When I got to the station, the train [had left]. (First, the train left. Then I got there. I missed it.)'), ('r', 'She [had eaten] before we came. (First, she ate. Then we came.)')],
  'If you are talking about only one thing in the past, you don\'t need "had".', [('r', 'I [saw] him yesterday.'), ('w', 'I had seen him yesterday.')], look('by the time, before, after, already'),
  'By the time the doctor came, the patient (has died/had died).', 'By the time the doctor came, the patient [had died]. The death happened first. Both things are in the past.'),
 ('Past perfect continuous', 'Use it to show <b>how long</b> something had been going on before another thing happened in the past.', how('use had been, then a verb with -ing.'),
  [('r', 'She [had been waiting] for two hours when he came.'), ('r', 'He was tired because he [had been running].')],
  'Compare these two:', [('r', 'I [have been waiting] for an hour. (I am still at the bus stop, telling you now.)'), ('r', 'I [had been waiting] for an hour when the bus came. (I am telling you a story about the past.)')],
  'His clothes were wet because he (has been/had been) walking in the rain.', 'His clothes were wet because he [had been walking] in the rain. "Were" tells you the whole story is in the past.'),
]),
('Future tenses', [
 ('Future simple', 'Use it for what you think will happen, for a promise, or for something you decide as you are speaking.', how('use will, then the plain verb.'),
  [('r', 'It [will rain] tomorrow. (I think so.)'), ('r', 'I [will call] you tonight. (A promise.)'), ('r', 'The phone is ringing. I [will answer] it. (I am deciding now.)'), ('w', 'She will goes tomorrow.')],
  'Use <b>going to</b> when you already have a plan, or when you can see a sign that something is about to happen.', [('r', 'I [am going to study] Law. (I have already planned it.)'), ('r', 'Look at those clouds! It [is going to rain]. (I can see the sign.)')], look('tomorrow, tonight, next week, soon'),
  'He will (comes/come) tomorrow.', 'He [will come] tomorrow. After "will", use the plain verb.'),
 ('Future continuous', 'Use it for something that will be <b>going on</b> at a time in the future.', how('use will be, then a verb with -ing.'),
  [('r', 'This time tomorrow, I [will be writing] my exam.'), ('r', "Don't call me at midnight. I [will be sleeping].")], look('this time tomorrow, this time next week, at 9 tomorrow'),
  'This time next week, she (will be flying/was flying) to London.', 'This time next week, she [will be flying] to London. At that time, the flight will be going on.'),
 ('Future perfect', 'Use it for something that will be <b>finished</b> before a time in the future.', how('use will have, then the third form of the verb.'),
  [('r', 'By 2030, she [will have graduated]. (In 2030 or before it.)'), ('r', 'I [will have finished] this work before you come back.')],
  'The word <b>by</b> is a big clue. "By Friday" means on Friday or before it.', look('by Friday, by 2030, by next month, before you come'),
  'By next month, they (have built/will have built) the bridge.', 'By next month, they [will have built] the bridge. It will be finished before then.'),
 ('Future perfect continuous', 'Use it to show how long something will have been going on when we reach a time in the future.', how('use will have been, then a verb with -ing.'),
  [('r', 'By June, I [will have been teaching] for ten years.'), ('r', 'By 6 o\'clock, they [will have been playing] for three hours.')],
  'People don\'t use this one often. But learn how it looks, because it can come out in an exam.', look('by June ... for ten years, by 6 o\'clock ... for three hours'),
  'By December, she (has been/will have been) living here for five years.', 'By December, she [will have been living] here for five years. "By December" is a time in the future.'),
])]
MORE = [('', [
 ('"I saw" or "I have seen"?', 'Ask yourself: am I saying <b>when</b> it happened? If yes, use the past simple. If no, and it still matters now, use the present perfect.',
  [('r', 'I [saw] her on Monday. (I said when.)'), ('r', 'I [have seen] her. (I didn\'t say when.)')],
  'I (have bought/bought) this phone in 2024.', 'I [bought] this phone in 2024. "In 2024" says when.'),
 ('"I used to" and "I am used to"', '<b>Used to</b> with a plain verb means that something happened often or was true before, but not now.', [('r', 'I [used to play] football. (I don\'t play now.)'), ('r', 'We [used to live] in Jos. (We don\'t live there now.)')],
  '<b>Am used to, is used to</b> and <b>are used to</b> mean that something is normal for you. After them, use a noun or a verb with -ing.', [('r', 'I [am used to] noise. (Noise does not worry me.)'), ('r', 'She [is used to] waking up early.'), ('w', 'She is used to wake up early.')],
  'For a habit you still have, don\'t say "I use to". Say "I usually".', [('r', 'I usually [eat] at 8. (I still do it.)'), ('w', 'I use to eat at 8.')],
  'My uncle (used to/is used to) drive a taxi, but he sold it.', 'My uncle [used to drive] a taxi, but he sold it. He did it before, and he has stopped.'),
 ('No "will" after "when" and "if"', 'You may be talking about the future. But after <b>when, if, before, after, until</b> and <b>as soon as</b>, use the present, not "will". Put "will" in the other part of the sentence.',
  [('r', 'When he [comes], I [will tell] him.'), ('w', 'When he will come, I will tell him.'), ('r', 'If it [rains], we [will stay] at home.')],
  'Be careful with one thing. "I don\'t know when he <b>will come</b>" is correct. Here, "when he will come" is not giving the time of another action. It is the thing I don\'t know.', [('r', 'I don\'t know when he [will come].'), ('r', 'Ask her if she [will help] us.')],
  'I will wait until she (arrives/will arrive).', 'I will wait until she [arrives]. After "until", don\'t use "will".'),
 ('When you report what someone said', 'If the first verb is in the past, like "said" or "told", the next verb usually moves back to the past too.',
  [('r', 'Ada said, "I <b>am</b> tired." Ada said that she [was] tired.'), ('r', 'He said, "I <b>will</b> come." He told me that he [would] come.')],
  'But if it is always true, you can leave it in the present.', [('r', 'Our teacher said that the earth [is] round.')],
  'He promised that he (will/would) call me.', 'He promised that he [would call] me. "Promised" is in the past, so "will" becomes "would".'),
 ('"It is time we left" and "I wish I had"', 'After <b>it is time, it is high time</b> and <b>I wish</b>, we often use the past form, even when we are talking about now. Here the past form does not mean "before". It means "this is not happening yet" or "this is not true".',
  [('r', 'It is high time we [left]. (We have not left yet.)'), ('w', 'It is high time we leave.'), ('r', 'I wish I [had] a car. (I don\'t have one.)')],
  'You can also say "It is time <b>to leave</b>". That is correct too.',
  'It is high time you (start/started) reading.', 'It is high time you [started] reading.'),
 ('Sentences with "if"', 'There are three main kinds. Look at what each one means.',
  [('r', 'If I [have] money, I [will travel]. (It is possible.)'), ('r', 'If I [had] money, I [would travel]. (I don\'t have money now. I am only imagining it.)'), ('r', 'If I [had had] money last year, I [would have travelled]. (It is too late. Last year is gone.)')],
  'If she had called me, I (would come/would have come).', 'If she had called me, I [would have come]. She didn\'t call, and it is too late now.'),
])]
VERBS = [('play', 'played', 'played'), ('eat', 'ate', 'eaten'), ('go', 'went', 'gone'), ('come', 'came', 'come'), ('see', 'saw', 'seen'), ('do', 'did', 'done'), ('take', 'took', 'taken'), ('write', 'wrote', 'written'), ('break', 'broke', 'broken'), ('drink', 'drank', 'drunk'), ('begin', 'began', 'begun'), ('run', 'ran', 'run'), ('buy', 'bought', 'bought'), ('teach', 'taught', 'taught'), ('cut', 'cut', 'cut')]
BODY = (
 sec('What does it mean?', 'Think about your day. You <b>woke up</b> this morning. You <b>are reading</b> now. You <b>will sleep</b> tonight.', 'Look at those three verbs again:',
  table(['When', 'Sentence', 'Name'], [('Before now', 'I [woke up].', '<b>Past</b>'), ('Now', 'I [am reading].', '<b>Present</b>'), ('Later', 'I [will sleep].', '<b>Future</b>')]),
  'Nobody told you the time, but you still know when each one happens. The <b>verb</b> told you. That is what tense does. When the time changes, the verb changes.', turn('I (cooked/will cook) tomorrow.', 'I [will cook] tomorrow. Tomorrow has not come, so it is the future.'))
 + sec('Two questions give you all 12 tenses', 'Twelve sounds like a lot. But you don\'t need to fear them. They all come from two questions.',
  '<ol class="steps"><li><div><b class="q">When is it?</b>Past, present or future. That is three answers.</div></li><li><div><b class="q">What is the action doing?</b>There are four answers, and they are below.</div></li></ol>',
  ex([('e', '<b>Simple:</b> we only say that it happens.'), ('e', '<b>Continuous:</b> it is going on at that time.'), ('e', '<b>Perfect:</b> it happened before that time, and it matters at that time.'), ('e', '<b>Perfect continuous:</b> it started before that time and has been going on for a while.')]),
  'Past, present and future each have these four kinds. Three times four is 12, so there are 12 tenses. Go back to the picture at the top and try all of them.',
  table(['', 'Past', 'Present', 'Future'], [('<b>Simple</b>', 'I ate', 'I eat', 'I will eat'), ('<b>Continuous</b>', 'I was eating', 'I am eating', 'I will be eating'), ('<b>Perfect</b>', 'I had eaten', 'I have eaten', 'I will have eaten'), ('<b>Perfect continuous</b>', 'I had been eating', 'I have been eating', 'I will have been eating')], 'grid'))
 + sec('First, know the forms of a verb', 'A verb has a plain form, a past form and a third form. Teachers call the third form the <b>past participle</b>. Many verbs just add -ed. Others change, and you have to learn them.',
  table(['Plain', 'Past', 'Third form'], VERBS), 'Now learn these three small rules. You will use them in almost every tense.',
  ex([('r', 'After <b>have, has</b> or <b>had</b>, use the third form: I have [gone].'), ('w', 'I have went.'), ('r', 'After <b>am, is, are, was</b> or <b>were</b>, use -ing when the action is going on: She is [eating].'), ('w', 'She is eat.'), ('r', 'After <b>will, do, does</b> or <b>did</b>, use the plain verb: Did he [go]?'), ('w', 'Did he went?')]),
  turn('He has (drank/drunk) all the water.', 'He has [drunk] all the water. After "has", use the third form.'), turn('We have (begun/began) the lesson.', 'We have [begun] the lesson. After "have", use the third form.'))
 + sec('The 12 tenses', "Don't read all 12 today. Take two or three, answer the questions under them, then rest. The verb is [yellow] in every example.", rules(PRES), id='tenses')
 + sec('Six places where people get confused', 'These are not new tenses. They show you how to use the 12 tenses well.', rules(MORE, 12), id='confused')
 + sec('Mistakes we hear every day', 'Many people say these. Check if you say any of them too.', table(['People say', 'Say this'], [
  ('I have went there before.', 'I have been there before.'), ('She has came.', 'She has come.'), ("I didn't saw him.", "I didn't see him."), ('Did you went?', 'Did you go?'), ('I am here since morning.', 'I have been here since morning.'), ('I have done it yesterday.', 'I did it yesterday.'), ('I am having a car.', 'I have a car.'), ('When he will come, call me.', 'When he comes, call me.'), ('I use to read at night.', 'I usually read at night.'), ('He suppose to be here.', 'He is supposed to be here.')], 'say2'))
 + sec('Let us solve five together', 'Cover the steps with your hand first, and try each one yourself. Look for the word that gives you the time.', solve([
  ('By the time we arrived, the match (finish).', ['The clue is "by the time we arrived". "Arrived" is in the past.', 'Which one happened first? The match finished. Then we arrived.', 'The one that happened first takes "had": By the time we arrived, the match [had finished].']),
  ('She (work) here since 2020.', ['The clue is "since 2020". That is when it started.', 'Is she still working here? Yes.', 'It started before now and is still going on: She [has been working] here since 2020. "She [has worked] here since 2020" is also correct.']),
  ('This time tomorrow, I (fly) to Abuja.', ['The clue is "this time tomorrow". That is the future.', 'At that time, I will be inside the plane. The flying will be going on.', 'So: This time tomorrow, I [will be flying] to Abuja.']),
  ('I (not see) him yesterday.', ['The clue is "yesterday". That time is over, so use the past simple.', 'The sentence says it did <b>not</b> happen, so we need "did not".', 'After "did", use the plain verb: I [did not see] him yesterday.']),
  ('He usually (go) to bed at ten, but tonight he (watch) a film.', ['There are two verbs, so look for two clues.', '"Usually" shows a habit, so the first one is present simple: goes.', '"Tonight" shows something happening only this time: is watching.', 'So: He usually [goes] to bed at ten, but tonight he [is watching] a film.'])]))
 + sec('Choose the right words in this story', 'Tap the correct word each time.', story("Yesterday, I (woke*/wake) up late. I (ran*/run) to the bus stop, but the bus (had left*/has left). While I (was waiting*/am waiting) for another one, it (began*/begun) to rain. I didn't (have*/had) an umbrella, so my clothes got wet. Now I have (caught*/catch) a cold. If I (feel*/will feel) better tomorrow, I will go back to school."))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Tense', 'How to build it', 'Clue words'], [
  ('<b>Present simple</b>', 'plain verb, or verb with S', 'every day, always'), ('<b>Present continuous</b>', 'am, is, are + <span class="nb">-ing</span>', 'now, Listen!'), ('<b>Present perfect</b>', 'have, has + third form', 'just, already, since'), ('<b>Present perfect continuous</b>', 'have been, has been + <span class="nb">-ing</span>', 'since, for'),
  ('<b>Past simple</b>', 'past form', 'yesterday, ago'), ('<b>Past continuous</b>', 'was, were + <span class="nb">-ing</span>', 'while, when'), ('<b>Past perfect</b>', 'had + third form', 'by the time, before'), ('<b>Past perfect continuous</b>', 'had been + <span class="nb">-ing</span>', 'for two hours when'),
  ('<b>Future simple</b>', 'will + plain verb', 'tomorrow, soon'), ('<b>Future continuous</b>', 'will be + <span class="nb">-ing</span>', 'this time tomorrow'), ('<b>Future perfect</b>', 'will have + third form', 'by Friday, by 2030'), ('<b>Future perfect continuous</b>', 'will have been + <span class="nb">-ing</span>', 'by June, for ten years')], 'sum')))
QUIZ = [
 ('She ___ to the market every Saturday.', ['go', 'goes', 'have gone', 'are going'], 1, '"Every Saturday" shows a habit. She is one person, so the verb takes S.'),
 ('Keep quiet! The baby ___.', ['sleeps', 'slept', 'is sleeping', 'has slept'], 2, '"Keep quiet!" shows that it is going on now.'),
 ('I ___ my homework, so I can play now.', ['have finished', 'had finished', 'finish', 'was finishing'], 0, 'It happened before now and it matters now: I am free to play.'),
 ('We ___ in this house since 2018.', ['live', 'are living', 'lived', 'have lived'], 3, '"Since 2018" shows when it started, and it is still true.'),
 ('He ___ his leg two weeks ago.', ['has broken', 'broke', 'breaks', 'had broken'], 1, '"Two weeks ago" is a finished time, so use the past simple.'),
 ('They were eating when the visitor ___.', ['arrive', 'has arrived', 'was arriving', 'arrived'], 3, 'Eating was the long action. The short action takes the past simple.'),
 ('When we got to the hall, the exam ___.', ['had already started', 'has already started', 'already starts', 'is already starting'], 0, 'Two things happened in the past. The exam started first, so it takes "had".'),
 ('This time next week, I ___ on the beach.', ['relax', 'have relaxed', 'will be relaxing', 'relaxed'], 2, '"This time next week" shows that it will be going on at that time.'),
 ('By 2030, the company ___ ten new schools.', ['builds', 'will have built', 'has built', 'built'], 1, '"By 2030" shows that it will be finished before then.'),
 ('I will tell him as soon as he ___.', ['will come', 'came', 'comes', 'would come'], 2, 'After "as soon as", use the present, not "will".'),
 ('Did you ___ the letter?', ['wrote', 'written', 'writes', 'write'], 3, 'After "did", use the plain verb.'),
 ('She has ___ three glasses of water.', ['drank', 'drunk', 'drink', 'drinking'], 1, 'After "has", use the third form: drink, drank, drunk.'),
 ('It is high time the boy ___ to bed.', ['goes', 'has gone', 'will go', 'went'], 3, 'After "it is high time", use the past form.'),
 ('The road is wet. It ___.', ['has been raining', 'rains', 'will rain', 'had been raining'], 0, 'The rain went on before now, and we can see the result now.'),
 ('I ___ him for ten years, and he is still my friend.', ['know', 'am knowing', 'have known', 'had known'], 2, 'It started before now and is still true. We don\'t put -ing on "know".'),
 ('If I had known about the test, I ___ for it.', ['will read', 'would have read', 'would read', 'read'], 1, 'It is too late to change it. "If I had known" goes with "would have".'),
 ('My grandfather ___ smoke, but he stopped.', ['use to', 'is used to', 'was used to', 'used to'], 3, 'He did it many times before, and he has stopped.'),
 ('He said that he ___ me the next day.', ['would call', 'will call', 'calls', 'has called'], 0, '"Said" is in the past, so "will" becomes "would".'),
 ('By next month, she ___ here for five years.', ['works', 'has been working', 'will have been working', 'is working'], 2, '"By next month" is the future, and "for five years" shows how long.'),
 ('Look at those dark clouds! It ___.', ['rained', 'is going to rain', 'rains', 'has rained'], 1, 'You can see the sign, so use "going to".'),
]
