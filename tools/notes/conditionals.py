"""If sentences and mood. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, ex, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'If sentences', 'conditional-sentences-if mood-and-the-subjunctive'
TITLE = 'If sentences (conditionals) and mood: simple notes and 40 questions'
DESC = 'Conditional sentences, wishes and mood explained in very simple English for JAMB and WAEC students. Learn every kind of "if" sentence with examples, then answer 40 questions.'
LEAD = 'An <b>if sentence</b> has two halves. One half is the condition. The other half is the result. Teachers also call it a <b>conditional sentence</b>.'
NEXT = '<a href="/quizzes/study-notes/english/comparison/">Next: Comparison</a>'
HERO = '''<div class="play doors"><p>Tap a kind of "if" and watch the door.</p><div class="room" id="rm" aria-hidden="true"><div class="wall"><div class="light"></div><div class="door"><i></i></div><div class="bar"></div></div></div><p class="cap" id="cp" aria-live="polite"></p><p class="say" id="sy"></p><div class="opts" id="do"></div></div>
<style>.top h1{font-size:clamp(3rem,14vw,5.6rem)}.room{height:200px;display:grid;place-items:end center;margin-top:14px;border-bottom:4px solid var(--ink);perspective:700px}.wall{position:relative;width:116px;height:182px;border:8px solid #6d4a1c;border-bottom:0;border-radius:6px 6px 0 0;background:#1d241d;perspective:600px}.light{position:absolute;inset:0;background:#ffe9a8;opacity:0;transition:opacity .6s}.door{position:absolute;inset:0;background:#b97a2d;border:3px solid #8a5a1e;transform-origin:left;transition:transform .8s cubic-bezier(.3,.7,.3,1)}.door i{position:absolute;right:10px;top:50%;width:12px;height:12px;border-radius:50%;background:var(--gold)}.bar{position:absolute;left:-22px;right:-22px;top:64px;height:18px;background:#a3211a;border-radius:4px;transform:scaleX(0);transition:transform .45s .25s}.k0 .door{transform:rotateY(-78deg)}.k0 .light,.k1 .light{opacity:1}.k1 .door{animation:sw 2.4s ease-in-out infinite alternate}@keyframes sw{from{transform:rotateY(-14deg)}to{transform:rotateY(-52deg)}}.k2 .door,.k3 .door{transform:none}.k3 .bar{transform:none}.doors .cap{font:800 1.4rem/1.25 Archivo,sans-serif;letter-spacing:-.02em;margin:16px 0 6px;min-height:3.8em}.doors .cap b{color:var(--g)}.doors .say{min-height:4.9em}.doors .opts{display:grid;grid-template-columns:1fr 1fr;gap:8px}.doors .opts button{min-height:50px;padding:6px 10px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700;line-height:1.2}.doors .opts [aria-pressed=true]{background:var(--g);color:#fff}@media(prefers-reduced-motion:reduce){.k1 .door{transform:rotateY(-35deg)}}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);
const G=[['Always true','If you <b>heat</b> ice, it <b>melts</b>.','The door is always open. It happens every time.'],['It may happen','If I <b>see</b> Ada, I <b>will tell</b> her.','The door may open. I don\\'t know yet whether I will see her.'],['Not true now','If I <b>had</b> a car, I <b>would drive</b> to school.','The door is closed today. I have no car. I am only imagining.'],['Too late','If I <b>had read</b>, I <b>would have passed</b>.','The door was locked long ago. I did not read, and I cannot change it.']];
const go=k=>{$('rm').className='room k'+k;$('cp').innerHTML=G[k][1];$('sy').textContent=G[k][2];[...$('do').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===k))};
G.forEach((g,k)=>{const b=document.createElement('button');b.type='button';b.textContent=g[0];b.onclick=()=>go(k);$('do').append(b)});go(1);
}</script>'''
IDEAS = [('The four kinds', [
 ('Always true', 'Use this for things that happen every time: facts, science and habits. Both halves are in the <b>present</b>.',
  [('e', 'If you [heat] ice, it [melts].'), ('e', 'If I [drink] cold water, I [cough].'), ('e', 'Plants [die] if they [don\'t get] water.')],
  'You can change "if" to "when", and the meaning stays the same: "<b>When</b> you heat ice, it melts." That is a good way to recognise this kind. Books call it the <b>zero conditional</b>.',
  'If you ___ red and yellow, you get orange. (mix/will mix)', 'If you {mix} red and yellow, you get orange. It happens every time, so both verbs are in the present.'),
 ('It may happen', 'Use this for something that is possible in the future. You don\'t know yet. After "if", use the <b>present</b>. In the other half, use <b>will</b> and a simple verb.',
  [('e', 'If it [rains], we [will stay] at home.'), ('e', 'If she [doesn\'t come], I [will call] her.'), ('w', 'If it will rain, we will stay at home.')],
  'The wrong one is a very common mistake. The rain is in the future, so people want to put "will" after "if". Don\'t. "Will" stays in the other half. Books call this the <b>first conditional</b>.',
  'If you ___ hard, you will pass. (will work/work)', 'If you {work} hard, you will pass.'),
 ('Not true now', 'Here you are imagining. The thing is not true today, or it is very unlikely. After "if", use the <b>past</b>. In the other half, use <b>would</b> and a simple verb.',
  [('e', 'If I [had] money, I [would buy] a laptop. {I have no money now.}'), ('e', 'If he [knew] the answer, he [would tell] us. {He doesn\'t know it.}'), ('w', 'If I have money, I would buy a laptop.')],
  'The verb is in the past, but you are not talking about the past! You are talking about <b>now</b>. The past form is only a sign that says, "This is not real." Books call it the <b>second conditional</b>.',
  'If I ___ a bird, I would fly to you. (am/were)', 'If I {were} a bird, I would fly to you. I am not a bird. I am only imagining.'),
 ('Too late', 'Use this for the past. It did not happen, and you cannot change it any more. After "if", use <b>had</b> and the third form. In the other half, use <b>would have</b> and the third form.',
  [('e', 'If she [had run], she [would have caught] the bus. {She didn\'t run, and she missed it.}'), ('e', 'If they [hadn\'t helped] me, I [would have failed]. {They helped me, and I didn\'t fail.}'), ('w', 'If she would have run, she would have caught the bus.'), ('w', 'If she had run, she would catch the bus yesterday.')],
  'To find the true story, turn both halves around. "Had run" becomes "didn\'t run". "Would have caught" becomes "didn\'t catch". Books call it the <b>third conditional</b>.',
  'If you had told me, I ___ you. (would help/would have helped)', 'If you had told me, I {would have helped} you. You didn\'t tell me, so I didn\'t help.'),
 ('When the two halves have different times', 'Sometimes the condition is in the past, but the result is <b>now</b>. So we mix the last two kinds.',
  [('e', 'If I [had eaten] this morning, I [would not be] hungry now.'), ('e', 'If he [had studied] Medicine, he [would be] a doctor today.')],
  'Look for time words like "now" and "today" in the second half. They tell you that the result is in the present, so use "would", not "would have".',
  'If you had slept last night, you ___ tired now. (would not be/would not have been)', 'You {would not be} tired now. The word "now" is the clue.')]),
('Small things that matter', [
 ('"Were" for everybody', 'We usually say "I was" and "he was". But when something is not true, we use <b>were</b> for everybody: I, he, she and it.',
  [('r', 'If I {were} you, I would apologise.'), ('r', 'If she {were} here, she would laugh.'), ('w', 'If I am you, I would apologise.')],
  'You will hear people say "If I was you". In an exam, choose "were".',
  'If he ___ my brother, I would advise him. (was/were)', 'If he {were} my brother, I would advise him.'),
 ('The halves can change places', 'You can start with the "if" half or with the other half. The meaning is the same. Only the comma changes.',
  [('r', 'If you call me, I will come. ("If" comes first, so we use a comma.)'), ('r', 'I will come if you call me. ("If" is in the middle, so we don\'t need a comma.)')],
  'When a question puts the gap first, don\'t be confused. Find the "if" half, see its verb, then choose.',
  'I ___ you if I had known. (would have called/would call)', 'I {would have called} you if I had known. The "if" half has "had known", so the other half needs "would have".'),
 ('Other helping verbs', '"Will" and "would" are not the only ones. You can also use other helping verbs, depending on your meaning.',
  table(['Kind', 'You can use', 'Example'], [('It may happen', '{will, can, may, should, must}', 'If you finish early, you can go.'), ('Not true now', '{would, could, might}', 'If I had a bicycle, I could go with you.'), ('Too late', '{would have, could have, might have}', 'If he had hurried, he might have met her.')]),
  '"Could" shows ability. "Might" shows that you are not sure.',
  'If the doctor had come early, he ___ her. (can save/could have saved)', 'He {could have saved} her. "Had come" goes with "could have".'),
 ('An order in the second half', 'The second half can be an order or a piece of advice. Then you don\'t need "will".',
  [('r', 'If you see Musa, [tell] him to call me.'), ('r', 'If the baby cries, [don\'t shout] at her.'), ('r', 'If you feel sick, [see] a doctor.')],
  '', 'If the light goes off, ___ the fan. (switch off/will switch off)', 'If the light goes off, {switch off} the fan.'),
 ('Keep "will" and "would" away from "if"', 'This is the most important small rule on this page. In an ordinary condition, never put "will" or "would" in the same half as "if".',
  [('w', 'If he will come, I will be happy.'), ('r', 'If he {comes}, I will be happy.'), ('w', 'If I would have known, I would have come.'), ('r', 'If I {had known}, I would have come.')],
  'You may hear a polite person say, "If you will follow me, please." That is a request, not a condition. Don\'t let it confuse you.',
  'Correct this: If you will tell him, he will be angry.', 'If you {tell} him, he will be angry.')]),
('Other ways to say "if"', [
 ('Unless', '<b>Unless</b> means "if not". It already has "no" inside it, so don\'t add another "not" to its half.',
  [('r', '{Unless} you hurry, you will be late. (If you don\'t hurry, you will be late.)'), ('w', 'Unless you don\'t hurry, you will be late.'), ('w', 'Unless you will hurry, you will be late.')],
  'The verb after "unless" follows the same rule as the verb after "if". No "will".',
  'You cannot enter ___ you have a ticket. (if/unless)', 'You cannot enter {unless} you have a ticket.'),
 ('Provided that, as long as, in case, otherwise', 'These words also join a condition and a result. Learn the small difference between them.',
  table(['Word', 'Meaning', 'Example'], [('<b>provided that, as long as, on condition that</b>', '{only if}', 'You can take my phone, provided that you return it today.'), ('<b>suppose, supposing</b>', '{imagine that}', 'Suppose you lost your ID card, what would you do?'), ('<b>in case</b>', '{because it may happen}', 'Take an umbrella in case it rains.'), ('<b>otherwise, or else</b>', '{if not}', 'Read your book. Otherwise, you will fail.')]),
  '"If" and "in case" are not the same. "I will buy food <b>if</b> she comes" means I wait for her first. "I will buy food <b>in case</b> she comes" means I buy it now, before I know.',
  'Carry some water ___ you get thirsty. (in case/unless)', 'Carry some water {in case} you get thirsty. You are not thirsty yet, but it may happen.'),
 ('An "if" sentence without "if"', 'In formal English, you can remove "if". But then the helping verb must jump to the front, before the person.',
  table(['With "if"', 'Without "if"'], [('If I had known, I would have come.', '{Had I known}, I would have come.'), ('If I were rich, I would build a school.', '{Were I rich}, I would build a school.'), ('If you should need help, call me.', '{Should you need} help, call me.')]),
  'Examiners love this one. When a sentence starts with "Had", "Were" or "Should" and it is <b>not</b> a question, say "if" in your mind. Then it becomes easy.',
  [('w', 'If had I known, I would have come.'), ('w', 'I had known, I would have come.')],
  '___ they arrived earlier, they would have met him. (Had/If)', '{Had} they arrived earlier, they would have met him. With "if", it would be "If they <b>had</b> arrived".'),
 ('"But for" and "without"', 'These two can take the place of the whole "if" half. After them, use a <b>noun</b>, not a full sentence.',
  [('e', '[But for] your help, I would have failed. {You helped me. If you had not helped, I would have failed.}'), ('e', '[Without] water, we would die. {If there were no water, we would die.}')],
  '"If it had not been for your help" means the same as "but for your help".',
  'But for the rain, we would have won. Did they win?', '{No}. The rain stopped them from winning.')]),
('Mood: facts, orders and wishes', [
 ('The three moods', 'In grammar, <b>mood</b> does not mean "happy" or "sad". It tells you what the sentence is doing.',
  table(['Mood', 'What it does', 'Example'], [('<b>Indicative</b>', 'gives a fact or asks a question', 'She reads every day.'), ('<b>Imperative</b>', 'gives an order or makes a request', 'Read your book.'), ('<b>Subjunctive</b>', 'shows a wish, a demand or something that is not real', 'I wish I were taller.')]),
  'The first two are easy. The subjunctive is the one that appears in exams, because its verb looks strange. The next four ideas will explain it.',
  '"Close the gate." Which mood is this?', '{Imperative}. It is an order.'),
 ('I wish and if only', 'When you wish, you want something that is not true. So the verb takes one step back into the past.',
  table(['You are wishing about', 'Use', 'Example'], [('now', 'the past', 'I wish I {had} a phone. (I don\'t have one.)'), ('the past', '"had" and the third form', 'I wish I {had listened}. (I didn\'t listen.)'), ('the future, or somebody\'s bad habit', '"would"', 'I wish he {would stop} shouting.')]),
  '"If only" is a stronger way to say "I wish": "<b>If only</b> I had listened!"',
  [('w', 'I wish I have a phone.'), ('w', 'I wish I am tall.'), ('r', 'I wish I {were} tall.')],
  'I wish I ___ how to swim. (know/knew)', 'I wish I {knew} how to swim. I don\'t know how, and I am talking about now.'),
 ('As if, it is high time, would rather', 'After these expressions, we also use the past, even when we are talking about now.',
  [('r', 'He behaves [as if] he {owned} the school. (He doesn\'t own it.)'), ('r', '[It is high time] you {went} home. (You should go now.)'), ('r', '[I would rather] you {stayed} here. (I want you to stay.)'), ('w', 'It is high time you go home.')],
  'Take care with "would rather". When there is only <b>one</b> person, use the simple verb: "I would rather <b>stay</b>." When there are <b>two</b> people, use the past: "I would rather <b>you stayed</b>."',
  'It is time we ___ the meeting. (start/started)', 'It is time we {started} the meeting.'),
 ('Suggest, demand, insist: "that he go"', 'After these words, the verb does not take S, even with he or she. It stays simple, as you find it in the dictionary.',
  [('e', '<b>suggest, recommend, demand, insist, request, propose, advise, it is important that, it is necessary that, it is essential that</b>'), ('r', 'The doctor suggested that he {take} a rest.'), ('w', 'The doctor suggested that he takes a rest.'), ('r', 'It is important that she {be} present.'), ('w', 'It is important that she is present.')],
  'Here is a trick. Put "should" in your mind: "that he (should) take a rest". You would never say "should takes". So remove "should", and "take" stays as it is. You can also write "should" in the sentence. That is correct too.',
  'For "not", put it before the verb: "They demanded that he <b>not</b> resign."',
  'The principal insisted that every student ___ a uniform. (wear/wears)', 'The principal insisted that every student {wear} a uniform. Think of "should wear".'),
 ('Fixed wishes', 'Some old expressions use the same simple verb. Don\'t try to change them. Learn them as they are.',
  [('e', '[Long live] the king!'), ('e', 'God [bless] you.'), ('e', '[Come] what may, I will finish this work. {It means "whatever happens".}'), ('e', '[Be that as it may], we must go. {It means "even if that is true".}'), ('e', '[Far be it from] me to insult you. {It means "I would never want to".}')],
  'This is why we say "God <b>bless</b> you" and not "God <b>blesses</b> you". It is a wish, not a report.',
  'Long ___ Nigeria! (live/lives)', 'Long {live} Nigeria! It is a wish.')])]
BODY = (
 sec('What is an "if" sentence?', 'Your mother says, "If you wash the plates, I will give you meat." There are two halves here. The first half is the <b>condition</b>: you wash the plates. The second half is the <b>result</b>: you get meat. No washing, no meat.',
  'So an "if" sentence says that one thing depends on another. The hard part is choosing the correct verb for each half. But once you know <b>four patterns</b>, you can answer almost every question.',
  table(['The door', 'After "if"', 'The other half'], [('<b>Always open</b><br>always true', '{present}<br>heat', '{present}<br>melts'), ('<b>May open</b><br>it may happen', '{present}<br>see', '{will + verb}<br>will tell'), ('<b>Closed</b><br>not true now', '{past}<br>had', '{would + verb}<br>would buy'), ('<b>Locked long ago</b><br>too late', '{had + third form}<br>had read', '{would have + third form}<br>would have passed')]),
  'Do you remember the third form? It is the one you use after "have": go, went, <b>gone</b>; eat, ate, <b>eaten</b>.',
  turn('"If you touch the fire, it will burn you." Which half is the condition?', '{If you touch the fire}. The result is "it will burn you".'))
 + sec('Three steps for every question', steps([('Look at the half that has no gap.', 'Its verb tells you which pattern you have.'), ('Name the door.', 'Always open, may open, closed, or locked long ago?'), ('Fill the gap with the partner.', 'Present goes with "will". Past goes with "would". "Had done" goes with "would have done".')]),
  ex([('e', '<b>Try it:</b> If Tola ___ the truth, they would have forgiven her. (tells/told/had told)<br><b>1.</b> The other half has "would have forgiven".<br><b>2.</b> That is the locked door. It is too late.<br><b>3.</b> Its partner is "had" and the third form.<br>The answer is {had told}.')]))
 + sec('Nineteen ideas that will help you', "Don't rush. Read one idea, answer the question under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('One story in four ways', 'Watch the same sentence walk through the four doors. Look at how the verbs change.', table(['The sentence', 'What is true?'], [('If Ada [reads], she [passes].', 'It always happens. Ada is that kind of student.'), ('If Ada [reads], she [will pass].', 'The exam is coming. She may read or she may not.'), ('If Ada [read], she [would pass].', 'Ada doesn\'t read, so I don\'t expect her to pass.'), ('If Ada [had read], she [would have passed].', 'The exam is over. She didn\'t read, and she failed.')]),
  'In the third line, "read" is in the past, so it sounds like "red". Now take another verb, like "call" or "run", and do the same thing by yourself.')
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one aloud.', table(['Wrong', 'Correct'], [('~If I will see him, I will tell him.~', 'If I {see} him, I will tell him.'), ('~If I would have seen him, I would have told him.~', 'If I {had seen} him, I would have told him.'), ('~If I was you, I will go.~', 'If I {were} you, I {would} go.'), ('~Unless you don\'t eat, you will die.~', 'Unless you {eat}, you will die.'), ('~I wish I can sing.~', 'I wish I {could} sing.'), ('~It is high time we leave.~', 'It is high time we {left}.'), ('~He suggested that she goes home.~', 'He suggested that she {go} home.'), ('~If had I known, I would have waited.~', '{Had I known}, I would have waited.')]))
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('If the rain stops, we ___ the match.<br>A.&nbsp;would play &nbsp; B.&nbsp;will play<br>C.&nbsp;would have played &nbsp; D.&nbsp;played', ['The other half has "stops". It is in the present.', 'The rain may stop or it may not. The door may open.', 'Present goes with "will".', 'The answer is B, {will play}.']),
  ('If I ___ the president, I would build more schools.<br>A.&nbsp;am &nbsp; B.&nbsp;will be<br>C.&nbsp;were &nbsp; D.&nbsp;had been', ['The other half has "would build".', 'I am not the president. The door is closed, and I am imagining.', 'After "if" I need the past, and for something unreal we use "were".', 'The answer is C, {were}.']),
  ('The thief would have escaped if the dog ___.<br>A.&nbsp;did not bark &nbsp; B.&nbsp;does not bark<br>C.&nbsp;would not bark &nbsp; D.&nbsp;had not barked', ['"If" is in the middle here. The first half has "would have escaped".', 'That is the locked door. Its partner is "had" and the third form.', 'True story: the dog barked, and the thief didn\'t escape.', 'The answer is D, {had not barked}.']),
  ('___ the driver seen the hole, he would have stopped.<br>A.&nbsp;If &nbsp; B.&nbsp;Had &nbsp; C.&nbsp;Did &nbsp; D.&nbsp;Should', ['If I choose "If", it becomes "If the driver seen". That is wrong, because "seen" needs "had".', 'So "if" has been removed, and "had" has jumped to the front.', 'The answer is B: {Had} the driver seen the hole.']),
  ('The committee recommended that the man ___ immediately.<br>A.&nbsp;is released &nbsp; B.&nbsp;be released<br>C.&nbsp;was released &nbsp; D.&nbsp;will be released', ['"Recommended that" is one of the special expressions.', 'I put "should" in my mind: "that the man should be released".', 'Now I remove "should". What is left? "Be released".', 'The answer is B, {be released}.']),
  ('I would rather you ___ me the truth now.<br>A.&nbsp;tell &nbsp; B.&nbsp;will tell<br>C.&nbsp;told &nbsp; D.&nbsp;telling', ['There are two people here: "I" and "you".', 'With two people, "would rather" takes the past, even for now.', 'The answer is C, {told}.']),
  ('You will not understand the topic ___ you listen.<br>A.&nbsp;if &nbsp; B.&nbsp;unless &nbsp; C.&nbsp;in case &nbsp; D.&nbsp;provided', ['I try "if": "You will not understand if you listen." That makes no sense.', 'The meaning I want is "if you do not listen".', '"Unless" means "if not".', 'The answer is B, {unless}.']),
  ('If you had taken your drugs last week, you ___ better now.<br>A.&nbsp;would be &nbsp; B.&nbsp;would have been<br>C.&nbsp;will be &nbsp; D.&nbsp;are', ['The "if" half is about last week: "had taken".', 'But the second half has the word "now".', 'So the times are different. Use "would", not "would have".', 'The answer is A, {would be}.'])]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('My uncle always says, "If you (save*/will save) a little every day, you (will have*/would have) a lot one day." I didn\'t listen. If I (had listened*/would have listened), I (would have bought*/will buy) a laptop last year. Now I wish I (had*/have) one. My friend said, "If I (were*/am) you, I would start today." He is right. It is high time I (started*/start). I cannot succeed (unless*/if) I change.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['If you see', 'Choose'], [('If + present (a fact)', 'present'), ('If + present (the future)', 'will + verb'), ('If + past', 'would + verb'), ('If + had + third form', 'would have + third form'), ('"now" in the second half', 'would + verb'), ('I, he, she, it (not true)', 'were'), ('unless', 'if not. Don\'t add "not".'), ('Had I, Were I, Should you', 'Say "if" in your mind.'), ('but for, without', 'a noun after it'), ('I wish (now)', 'the past'), ('I wish (the past)', 'had + third form'), ('high time, as if', 'the past'), ('suggest that he', 'the simple verb: go, be, take')], 'sum')))
_q = asker(41)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('If it ___ tomorrow, the match will be cancelled.', 'rains', 'will rain/rained/would rain', 'The other half has "will". After "if", use the present, even for tomorrow.'),
 q('If I had enough money, I ___ a new phone.', 'would buy', 'will buy/would have bought/bought', '"Had" is in the past, so its partner is "would". I have no money now.'),
 q('If they had left early, they ___ the train.', 'would have caught', 'would catch/will catch/had caught', '"Had left" goes with "would have" and the third form.'),
 q('If you ___ water to 100 degrees Celsius at sea level, it boils.', 'heat', 'will heat/would heat/had heated', 'This is a fact. It happens every time, so both halves are in the present.'),
 q('If I ___ you, I would accept the job.', 'were', 'am/will be/had been', 'I am not you. For something unreal, use "were".'),
 q('She would have passed if she ___ harder.', 'had worked', 'worked/would work/would have worked', '"Would have passed" goes with "had" and the third form.'),
 q('___ I known that you were sick, I would have visited you.', 'Had', 'If/Have/Should', '"If" has been removed, and "had" has jumped to the front.'),
 q('You will miss the bus ___ you hurry.', 'unless', 'if/in case/provided', 'The meaning is "if you don\'t hurry".'),
 q('I wish I ___ a car now.', 'had', 'have/will have/would have had', 'The wish is about now, so use the past. I don\'t have a car.'),
 q('I wish I ___ to your advice last year.', 'had listened', 'listened/have listened/would listen', 'The wish is about the past, so use "had" and the third form.'),
 q('It is high time the children ___ to bed.', 'went', 'go/will go/have gone', 'After "it is high time", use the past.'),
 q('The teacher suggested that Emeka ___ the book again.', 'read', 'reads/is reading/has read', 'Think of "should read". Remove "should", and "read" stays as it is.'),
 q('It is necessary that she ___ present at the interview.', 'be', 'is/was/being', 'After "it is necessary that", use the simple verb. Think of "should be".'),
 q('He talks as if he ___ everything.', 'knew', 'know/has known/will know', 'He doesn\'t know everything. After "as if", use the past for something untrue.'),
 q('But for your help, I ___ the exam.', 'would have failed', 'will fail/had failed/would have passed', 'You helped me, so I didn\'t fail. "But for" means "if it had not been for".'),
 q('Take an umbrella ___ it rains.', 'in case', 'unless/otherwise/as if', 'It is not raining yet, but it may happen. That is "in case".'),
 q('If you see Ngozi, ___ her to call me.', 'tell', 'will tell/would tell/told', 'The second half is an order, so use the simple verb.'),
 q('If he had studied Law, he ___ a lawyer today.', 'would be', 'would have been/will be/is', 'The condition is in the past, but "today" shows that the result is now.'),
 q('___ you need any help, please call this number.', 'Should', 'Had/Were/Unless', 'It means "If you should need any help". "Should" has jumped to the front.'),
 q('You can borrow my book ___ you return it on Monday.', 'provided that', 'unless/in case/otherwise', '"Provided that" means "only if".'),
 q('If Bola had not shouted, the baby ___ up.', 'would not have woken', 'will not wake/would not wake/had not woken', '"Had not shouted" goes with "would not have" and the third form.'),
 q('I would rather you ___ here tonight.', 'stayed', 'stay/will stay/staying', 'There are two people, "I" and "you". So use the past after "would rather".'),
 q('I would rather ___ at home than go out.', 'stay', 'stayed/to stay/staying', 'There is only one person, so use the simple verb after "would rather".'),
 q('The students demanded that the library ___ open at night.', 'remain', 'remains/remained/will remain', 'After "demanded that", use the simple verb. Think of "should remain".'),
 q('If only I ___ my umbrella this morning!', 'had brought', 'have brought/bring/would bring', '"If only" is like "I wish". It is about this morning, so use "had" and the third form.'),
 q('Were I rich, I ___ the poor.', 'would help', 'will help/would have helped/helped', '"Were I rich" means "If I were rich". Its partner is "would".'),
 q('If she doesn\'t come soon, we ___ without her.', 'will leave', 'would leave/would have left/left', '"Doesn\'t come" is in the present, so use "will".'),
 q('Read your questions carefully. ___, you may choose the wrong answer.', 'Otherwise', 'Unless/In case/Provided', '"Otherwise" means "if you don\'t".'),
 q('"If I had seen her, I would have greeted her." What is true?', 'I did not see her.', 'I saw her and greeted her./I saw her but did not greet her./I will see her soon.', '"Had seen ... would have" tells us that it did not happen.'),
 q('"If Uche were here, he would help us." What is true?', 'Uche is not here.', 'Uche is here and helping./Uche was here yesterday./Uche will come later.', '"Were ... would" shows that it is not true now.'),
 q('Which sentence is correct?', 'If he comes, I will tell him.', 'If he will come, I will tell him./If he come, I will tell him./If he comes, I would have told him.', 'After "if", use the present. "He" takes the verb with S: comes.'),
 q('Which sentence is correct?', 'Had we known, we would have helped.', 'If had we known, we would have helped./Had we known, we will help./We had known, we would have helped.', 'When "had" jumps to the front, "if" must go.'),
 q('"Sit down and be quiet." This sentence is in the', 'imperative mood', 'indicative mood/subjunctive mood/conditional mood', 'It gives an order, so it is imperative.'),
 q('"I wish I were a pilot." The verb "were" is in the', 'subjunctive mood', 'imperative mood/indicative mood/future tense', 'It shows a wish about something that is not real.'),
 q('Long ___ the king!', 'live', 'lives/lived/living', 'This is a fixed wish. The verb stays simple.'),
 q('If the police had come early, they ___ the thief.', 'might have caught', 'may catch/might catch/can catch', '"Had come" goes with "might have" and the third form.'),
 q('Unless the government ___ the road, there will be more accidents.', 'repairs', 'doesn\'t repair/will repair/would repair', '"Unless" already means "if not", so don\'t add "not". And don\'t use "will" after it.'),
 q('What would you do if you ___ a snake in your room?', 'saw', 'see/will see/had seen', 'The question has "would you do", so the "if" half takes the past.'),
 q('If I had eaten breakfast, I ___ hungry now.', 'would not be', 'would not have been/will not be/am not', 'The word "now" shows that the result is in the present.'),
 q('Come what ___, I will finish this work.', 'may', 'can/will/does', 'It is a fixed expression. It means "whatever happens".'),
]
