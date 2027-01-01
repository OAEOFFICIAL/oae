"""Question tags and reported speech. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, ex, p, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Question tags and reported speech', 'question-tags direct-and-reported-speech'
TITLE = 'Question tags and reported speech: simple notes and 40 questions'
DESC = 'Question tags and reported speech explained in very simple English for JAMB and WAEC students. Learn each rule with examples, try the exercises, then answer 40 questions.'
LEAD = 'Two topics on one page. A <b>question tag</b> is the small question at the end of a sentence. <b>Reported speech</b> is how you tell people what somebody else said.'
NEXT = '<a href="/quizzes/study-notes/english/conditionals/">Next: If sentences</a>'
HERO = '''<div class="play tagg"><p>Tap the right tag.</p><div class="see" aria-hidden="true"><div class="beam" id="bm"><span id="s1">+</span><span id="s2">?</span></div><div class="foot"></div></div><p class="sent" id="st" aria-live="polite">She is ready, <b id="tg">...</b></p><div class="opts" id="to"></div><p class="say" id="say" aria-live="polite"></p></div>
<style>.top h1{font-size:clamp(2.3rem,10.4vw,4.6rem)}.see{height:120px;position:relative;max-width:300px;margin:10px auto 0}.beam{position:absolute;left:0;right:0;top:58px;height:10px;border-radius:5px;background:var(--ink);transition:transform .6s cubic-bezier(.3,1.5,.5,1);transform:rotate(-9deg)}.beam.ok{transform:none}.beam.bad{transform:rotate(9deg)}.beam span{position:absolute;bottom:10px;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font:800 2.2rem/1 Archivo,sans-serif}.beam #s1{left:6px;background:var(--g);color:#fff}.beam #s2{right:6px;background:var(--gold)}.foot{position:absolute;left:50%;top:68px;margin-left:-26px;border:26px solid transparent;border-top:0;border-bottom:50px solid #cfdccf}.tagg .sent{font:800 clamp(1.4rem,6.6vw,2rem)/1.3 Archivo,sans-serif;letter-spacing:-.02em;margin:10px 0 16px!important;min-height:2.6em}.tagg .sent b{color:var(--g)}.tagg .opts{display:flex;flex-wrap:wrap;gap:10px}.tagg .opts button{min-height:50px;padding:0 16px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700}.tagg .opts button:hover{background:var(--soft)}.tagg .say{min-height:5em;margin-top:14px}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);
const G=[['She is ready,',1,["isn't she?","is she?","isn't it?"],0,'The sentence says yes, so the tag says no. Now they balance.'],["They haven't paid,",0,["haven't they?","have they?","isn't it?"],1,'The sentence says no, so the tag says yes.'],['Musa plays football,',1,["plays he?","does he?","doesn't he?"],2,'"Plays" has no helping verb, so we borrow "does".'],['Nobody came,',0,["didn't they?","did they?","didn't he?"],1,'"Nobody" already says no, so the tag says yes. We use "they".'],["Let's go,",1,["shall we?","will you?","isn't it?"],0,'This one is special. "Let\\'s" takes "shall we?"']];
let i=0,busy=false;
const show=()=>{const g=G[i];$('st').firstChild.data=g[0]+' ';$('tg').textContent='...';$('s1').textContent=g[1]?'+':'\\u2212';$('s2').textContent='?';$('bm').className='beam';$('say').textContent='';$('to').textContent='';g[2].forEach((t,k)=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>{if(busy)return;const ok=k===g[3];$('tg').textContent=t;if(!ok){$('bm').className='beam bad';$('say').textContent='Not that one. '+(g[1]?'The sentence says yes. So what should the tag say?':'The sentence already says no. So what should the tag say?');return}
 busy=true;$('s2').textContent=i===4?'\\u2713':g[1]?'\\u2212':'+';$('bm').className='beam ok';$('say').textContent=g[4];setTimeout(()=>{i=(i+1)%G.length;show();busy=false},4200)};$('to').append(b)})};
show();
}</script>'''
TAGS = [('The main rules', [
 ('Opposite signs', 'If the sentence says <b>yes</b>, the tag says <b>no</b>. If the sentence says <b>no</b>, the tag says <b>yes</b>. Think of two sides of a scale. They must balance.',
  [('r', 'She [is] ready, {isn\'t she}?'), ('r', 'She [isn\'t] ready, {is she}?'), ('w', 'She is ready, is she?')],
  '', 'They are here, ___? (are they/aren\'t they)', 'They are here, {aren\'t they}?'),
 ('Use the same helping verb', 'Find the helping verb in the sentence, and use it again in the tag. Helping verbs are words like is, are, was, has, have, can, will and must.',
  [('r', 'You [can] swim, {can\'t you}?'), ('r', 'He [has] eaten, {hasn\'t he}?'), ('r', 'They [won\'t] come, {will they}?')],
  'One small thing: "will" becomes "won\'t", and "can" becomes "can\'t".',
  'Ada will sing, ___?', 'Ada will sing, {won\'t she}?'),
 ('No helping verb? Borrow one', 'Look at "He plays football." There is no helping verb. So we borrow <b>do</b>, <b>does</b> or <b>did</b>.',
  [('r', 'You [like] rice, {don\'t you}?'), ('r', 'He [plays] football, {doesn\'t he}?'), ('r', 'She [went] home, {didn\'t she}?'), ('w', 'She went home, isn\'t it?')],
  'How do you choose? For the past, use "did". For the present, use "does" with he, she and it, and "do" with the others.',
  'Your father sells cars, ___?', 'Your father sells cars, {doesn\'t he}?'),
 ('The tag ends with a pronoun', 'Don\'t repeat the name in the tag. Change it to he, she, it, we, you or they.',
  [('r', 'Ngozi is tall, isn\'t {she}?'), ('w', 'Ngozi is tall, isn\'t Ngozi?'), ('r', 'This is your bag, isn\'t {it}?'), ('r', 'These are your shoes, aren\'t {they}?'), ('r', 'There is a problem, isn\'t {there}?')],
  'Look at the last one. When the sentence starts with "there", the tag also uses "there".',
  'The goats have eaten the yam, ___?', 'The goats have eaten the yam, {haven\'t they}?')]),
('The special ones', [
 ('Words that already mean no', 'These words have "no" inside them, even if you don\'t see "not":',
  [('e', '<b>never, hardly, scarcely, barely, seldom, rarely, nobody, no one, nothing, few, little</b>')],
  'So the tag must say <b>yes</b>.',
  [('r', 'He [never] smiles, {does he}?'), ('r', 'She [hardly] eats, {does she}?'), ('r', '[Few] people came, {did they}?'), ('w', 'He never smiles, doesn\'t he?')],
  'But "a few" and "a little" are not negative. "<b>A few</b> people came, {didn\'t they}?"',
  'They seldom visit us, ___? (do they/don\'t they)', 'They seldom visit us, {do they}? "Seldom" means not often.'),
 ('Everybody, nobody and nothing', 'For people, like everybody, someone and nobody, use <b>they</b>. For things, like everything and nothing, use <b>it</b>.',
  [('r', 'Everybody knows him, {don\'t they}?'), ('r', 'Nobody called, {did they}?'), ('r', 'Everything is ready, {isn\'t it}?'), ('r', 'Nothing works here, {does it}?')],
  'See how "nobody" and "nothing" take a positive tag, because they already say no.',
  'Somebody has taken my pen, ___?', 'Somebody has taken my pen, {haven\'t they}?'),
 ('"I am" and "Let\'s"', 'Learn these two by heart. They don\'t follow the usual pattern.',
  [('r', 'I [am] late, {aren\'t I}?'), ('w', 'I am late, amn\'t I?'), ('r', 'I [am not] late, {am I}?'), ('r', '[Let\'s] eat, {shall we}?')],
  'But if you are asking somebody to allow another person to do something, use "will you". "Let <b>him</b> go, {will you}?"',
  'Let\'s start the work, ___?', 'Let\'s start the work, {shall we}?'),
 ('When you tell somebody to do something', 'For an order or a request, use <b>will you</b>.',
  [('r', 'Open the door, {will you}?'), ('r', 'Don\'t make noise, {will you}?')],
  'You may also hear "Open the door, won\'t you?" It sounds like a polite invitation. But after "Don\'t", use only "will you".',
  'Don\'t be late, ___?', 'Don\'t be late, {will you}?'),
 ('Be careful with have and had', 'Sometimes "have" is a helping verb. Sometimes it is the main verb.',
  [('r', 'You [have finished], {haven\'t you}? ("Have" is helping "finished".)'), ('r', 'You [have to] go, {don\'t you}? ("Have to" is the main verb, so we borrow "do".)'), ('r', 'You [had] a car, {didn\'t you}?'), ('r', 'You [had better] go, {hadn\'t you}?'), ('r', 'He [would rather] stay, {wouldn\'t he}?'), ('r', 'He [used to] smoke, {didn\'t he}?')],
  'If you can put another verb immediately after "have", as in "have <b>finished</b>", it is a helping verb. If not, borrow do, does or did.',
  'She had a baby last year, ___? (hadn\'t she/didn\'t she)', 'She had a baby last year, {didn\'t she}? Here "had" is the main verb.'),
 ('Short forms that trick you', 'In short forms, \'s and \'d can each mean two different things. Open them up first, then choose the tag.',
  table(['Short form', 'Open it up', 'The tag'], [('He\'s here', 'He <b>is</b> here', '{isn\'t he?}'), ('He\'s gone', 'He <b>has</b> gone', '{hasn\'t he?}'), ('She\'d like tea', 'She <b>would</b> like tea', '{wouldn\'t she?}'), ('She\'d left', 'She <b>had</b> left', '{hadn\'t she?}')]),
  'How do you know? Look at the next word. After "has" and "had", you see the third form of the verb, like "gone" and "left". After "would", you see the simple verb, like "like" and "go".',
  'She\'s eaten, ___? (isn\'t she/hasn\'t she)', 'She\'s eaten, {hasn\'t she}? It means "She has eaten".'),
 ('Must, should, need and "I think"', 'These are less common, but examiners like them.',
  [('r', 'We [must] go, {mustn\'t we}?'), ('r', 'He [should] rest, {shouldn\'t he}?'), ('r', 'You [needn\'t] worry, {need you}?'), ('r', 'They [need to] leave, {don\'t they}? (Here "need to" is a main verb.)')],
  'When a sentence begins with "I think" or "I believe", the tag follows the <b>other</b> part, because that is the real news.',
  [('r', 'I think [he is] sick, {isn\'t he}?'), ('w', 'I think he is sick, don\'t I?'), ('r', 'I don\'t think [he is] sick, {is he}?')],
  'You should apologise, ___?', 'You should apologise, {shouldn\'t you}?'),
 ('How to answer a question tag', 'This one confuses many of us. Don\'t answer the tag. Answer the <b>truth</b>. If it happened, say yes. If it didn\'t, say no.',
  [('e', '<b>Question:</b> You haven\'t eaten, have you?'), ('r', '{No, I haven\'t.} (You have not eaten.)'), ('r', '{Yes, I have.} (You have eaten.)'), ('w', 'Yes, I haven\'t.'), ('w', 'No, I have.')],
  'In many of our languages, we say "yes" to mean "yes, you are right, I haven\'t". In English, you can\'t mix them. "Yes" goes with "I have". "No" goes with "I haven\'t".',
  'You don\'t smoke, do you? (You don\'t smoke.) What is your answer?', '{No, I don\'t}.')])]
REP = [('What changes', [
 ('Direct speech and reported speech', 'There are two ways to tell people what Ada said.',
  [('e', '<b>Direct speech:</b> Ada said, "I am tired." {These are her exact words.}'), ('e', '<b>Reported speech:</b> Ada said that she was tired. {You are telling us in your own words.}')],
  'In reported speech, we remove the quotation marks. We often add "that". And some words change, because you are speaking now, and she spoke before.',
  'Which one is reported speech? (a) He said, "I am hungry." (b) He said that he was hungry.', '(b) is {reported speech}. It has no quotation marks.'),
 ('How to write direct speech', 'When you write somebody\'s exact words, the marks are important. Look at this sentence carefully:',
  [('e', 'Ada said<b>,</b> <b>"</b><b>I</b> am going home<b>."</b>')],
  'There are four things to see: a comma after "said", quotation marks to open and close, a capital letter for the first word she spoke, and the full stop <b>inside</b> the marks.',
  [('e', 'You can also put her words first: "I am going home," Ada said.'), ('e', 'If it is a question, keep the question mark: "Where are you going?" Ada asked.')],
  'Correct this: Musa said "the bus is here".', 'Musa said{,} "{T}he bus is here{.}" It needs a comma, a capital letter, and the full stop inside.'),
 ('The verb takes one step back', 'If the reporting verb is in the past, like "said" or "told", the other verbs move one step back into the past.',
  table(['She said', 'We report'], [('am, is, are', '{was, were}'), ('play, plays', '{played}'), ('is playing', '{was playing}'), ('has played', '{had played}'), ('played', '{had played}'), ('will', '{would}'), ('can', '{could}'), ('may', '{might}'), ('must', '{had to}, or must')]),
  [('e', '"I [live] in Jos," he said. He said that he {lived} in Jos.'), ('e', '"I [will] help you," she told me. She told me that she {would} help me.')],
  'Think of a staircase. Each verb goes down one step. "Had played" is already at the bottom, so it stays there.',
  'You don\'t need to memorise the whole table in one day. Start with these three, because you will meet them most: <b>is</b> becomes <b>was</b>, <b>will</b> becomes <b>would</b>, and <b>has</b> becomes <b>had</b>.',
  '"I have finished," Musa said. Musa said that he ___ finished.', 'Musa said that he {had} finished.'),
 ('The people change', 'Ask, "Who is speaking? Who is listening?" Then change the pronouns to match.',
  [('e', 'Obi said, "[I] love [my] school." Obi said that {he} loved {his} school.'), ('e', 'She told me, "[You] are late." She told me that {I} was late.'), ('e', 'They said, "[We] need help." They said that {they} needed help.')],
  'If you don\'t change them, the meaning becomes wrong. "Obi said that I loved my school" is about you, not Obi!',
  'Bisi said, "I lost my bag." Bisi said that ___ had lost ___ bag.', 'Bisi said that {she} had lost {her} bag.'),
 ('Time and place move away', 'When you report later, "today" is no longer today. So these words change too.',
  table(['She said', 'We report'], [('now', '{then}'), ('today', '{that day}'), ('tonight', '{that night}'), ('yesterday', '{the day before, the previous day}'), ('tomorrow', '{the next day, the following day}'), ('last week', '{the week before, the previous week}'), ('next week', '{the following week}'), ('ago', '{before}'), ('here', '{there}'), ('this, these', '{that, those}')]),
  [('e', '"I will travel [tomorrow]," he said. He said that he would travel {the next day}.')],
  '"I saw him yesterday," she said. She said that she had seen him ___.', 'She said that she had seen him {the day before}.')]),
('Questions, orders and the rest', [
 ('Reporting a question', 'When you report a question, it is no longer a question. So remove the question mark, and use the normal order: subject first, then the verb.',
  [('e', '"Where [do you live]?" he asked me.'), ('r', 'He asked me where {I lived}.'), ('w', 'He asked me where did I live.'), ('w', 'He asked me where I lived?')],
  'If the answer to the question is yes or no, use <b>if</b> or <b>whether</b>.',
  [('e', '"Are you hungry?" she asked. She asked {if} I was hungry.'), ('e', '"[Do you] like yam?" he asked. He asked {whether} I {liked} yam.'), ('e', '"[Did she] call?" he asked. He asked {if} she {had called}.')],
  'Look at the last two. "Do" and "did" disappear. They were only there to make a question.',
  '"What is your name?" he asked her. He asked her what ___. (was her name/her name was)', 'He asked her what {her name was}. The subject comes first.'),
 ('Reporting an order or a request', 'Use <b>to</b> and the verb. If the order has "don\'t", use <b>not to</b>.',
  [('e', '"Sit down," he told us. He told us {to sit} down.'), ('e', '"Don\'t run," she told me. She told me {not to run}.'), ('e', '"Please help me," he said. He {begged} me {to help} him.')],
  'Choose a reporting verb that fits: ordered, told, asked, begged, warned or advised.',
  '"Don\'t touch the wire," he warned us. He warned us ___ the wire.', 'He warned us {not to touch} the wire.'),
 ('Say and tell', 'After <b>tell</b>, name the person who is listening. After <b>say</b>, you don\'t need to. If you name the person after "say", use "to".',
  [('r', 'She {told me} that she was ill.'), ('r', 'She {said} that she was ill.'), ('r', 'She {said to me} that she was ill.'), ('w', 'She said me that she was ill.'), ('w', 'She told that she was ill.')],
  '', 'He ___ us that the road was bad. (said/told)', 'He {told} us that the road was bad. "Us" comes immediately after it.'),
 ('When the verb does not change', 'Sometimes you can leave the verb as it is.',
  [('e', '<b>It is always true.</b> The teacher said that the earth {is} round.'), ('e', '<b>The reporting verb is in the present.</b> She says that she {is} tired.'), ('e', '<b>The verb is already "would", "could", "might" or "should".</b> "I [would] like some tea," he said. He said that he {would} like some tea.')],
  '', 'The teacher told us that water ___ at 100 degrees Celsius at sea level. (boils/had boiled)', 'Water {boils} at 100 degrees Celsius at sea level. It is always true.'),
 ('Suggestions and wishes', 'For "Let\'s", use <b>suggested</b>. For greetings and feelings, use a verb that says what the person did.',
  [('e', '"Let\'s go home," Ada said. Ada {suggested going} home. Or: Ada {suggested that they should go} home.'), ('e', '"Congratulations!" he told me. He {congratulated} me.'), ('e', '"What a big snake!" she said. She {exclaimed that it was} a big snake.')],
  'Be careful. We never say "suggested to go".',
  '"Let\'s play football," he said. He suggested ___ football. (playing/to play)', 'He suggested {playing} football.'),
 ('When there are two sentences', 'Sometimes the person says two or three things. Join them with words like "and", "and added that", "but" or "because".',
  [('e', '"I am tired. I want to sleep," Ada said.'), ('r', 'Ada said that she was tired {and that} she wanted to sleep.'), ('e', '"The gate is locked. Where is the key?" he asked.'), ('r', 'He said that the gate was locked {and asked} where the key was.')],
  'In the second one, the first part is a statement, and the second part is a question. So we need two reporting verbs: "said" and "asked".',
  '"I am hungry. Is there any food?" Obi said. Obi said that he was hungry and ___ there was any food. (said that/asked if)', 'Obi said that he was hungry and {asked if} there was any food.'),
 ('From reported speech back to direct speech', 'An exam can turn the question around. Then you do everything in reverse. Go <b>up</b> the staircase.',
  [('e', '<b>Reported:</b> She said that she would travel the next day.'), ('e', '<b>Direct:</b> She said, "{I will} travel {tomorrow}."')],
  'Was becomes is, would becomes will, and "the next day" becomes "tomorrow". "She" becomes "I" again, because she is speaking for herself.',
  'He said that he was sick. What were his exact words?', 'He said, "{I am sick}."')])]
BODY = (
 sec('Part 1: Question tags', 'You use question tags every day. When you say, "You\'re coming, abi?", the word "abi" is doing the work of a tag. You want the other person to agree with you.',
  'In English, one word is not enough. The tag must match the sentence:', ex([('r', 'You are coming, {aren\'t you}?'), ('r', 'He is coming, {isn\'t he}?'), ('w', 'You are coming, isn\'t it?')]),
  'Many people put "isn\'t it" at the end of every sentence. It is correct only when the sentence has "is" and its subject is a thing or an idea: "It <b>is</b> hot, isn\'t it?"',
  turn('Is this correct? "They are your friends, isn\'t it?"', '{No}. They are your friends, {aren\'t they}?'))
 + sec('Three steps for every tag', steps([('Is the sentence yes or no?', 'The tag will be the opposite. Look for hidden "no" words like "never" and "hardly".'), ('Which helping verb can you see?', 'Use it again. If there is none, borrow do, does or did.'), ('Who is the sentence about?', 'Change the name to a pronoun, and put it last.')]),
  ex([('e', '<b>Try it:</b> Your sister speaks French, ___?<br><b>1.</b> It says yes, so the tag says no.<br><b>2.</b> "Speaks" has no helping verb, so borrow "does": doesn\'t.<br><b>3.</b> Your sister is "she".<br>The tag is {doesn\'t she}?')]))
 + sec('Twelve rules for question tags', 'Read one rule, answer the question under it, then go to the next.', rules(TAGS), id='tags')
 + sec('Twelve tags to practise', 'Cover the second column. Say the tag aloud, then check it. Do this every day for one week, and tags will become easy.', table(['The sentence', 'The tag'], [('It is raining,', '{isn\'t it?}'), ('You weren\'t there,', '{were you?}'), ('Ada and Obi are friends,', '{aren\'t they?}'), ('Your mother cooks well,', '{doesn\'t she?}'), ('The boys broke it,', '{didn\'t they?}'), ('We shouldn\'t go,', '{should we?}'), ('He rarely talks,', '{does he?}'), ('That was your phone,', '{wasn\'t it?}'), ('There were no seats,', '{were there?}'), ('Everybody has left,', '{haven\'t they?}'), ('I am early,', '{aren\'t I?}'), ('Let\'s pray,', '{shall we?}')]))
 + sec('Part 2: Reported speech', 'Your mother sends you to your uncle. She says, "I will come tomorrow." When you get there, do you tell him, "I will come tomorrow"? No! He will think that <b>you</b> are the one coming. You say, "She said that she would come the next day."',
  'That is reported speech. You carry somebody\'s message, and you change a few words so that the meaning stays correct. Four things may change:', ex([('e', '<b>The verb:</b> will becomes {would}'), ('e', '<b>The person:</b> I becomes {she}'), ('e', '<b>The time:</b> tomorrow becomes {the next day}'), ('e', '<b>The place:</b> here becomes {there}')]),
  'If you report it on the same day, you can still say "tomorrow". But in an exam, change it, unless the question tells you something different.')
 + sec('Twelve rules for reported speech', 'Go slowly here. If one rule is hard, read its examples aloud.', rules(REP, 12), id='reported')
 + sec('Watch one sentence change', 'Let us change this sentence one step at a time:', table(['Step', 'The sentence'], [('Direct', 'Emeka said, "I will see you here tomorrow."'), ('Remove the marks', 'Emeka said that ...'), ('Change the person', 'Emeka said that {he} ... see {me} ...'), ('Change the verb', 'Emeka said that he {would} see me ...'), ('Change the place', 'Emeka said that he would see me {there} ...'), ('Change the time', 'Emeka said that he would see me there {the next day}.')]))
 + sec('Better words than "said"', 'A good report does not use "said" every time. These verbs tell us <b>how</b> the person spoke. Look at what comes after each one.', table(['Direct speech', 'Reported speech'], [('"I broke the plate."', 'He {admitted breaking} the plate.'), ('"I didn\'t steal it."', 'He {denied stealing} it.'), ('"I won\'t go."', 'She {refused to go}.'), ('"I will pay you back."', 'He {promised to pay} me back.'), ('"I will carry it for you."', 'She {offered to carry} it for me.'), ('"You should see a doctor."', 'He {advised me to see} a doctor.'), ('"Don\'t forget your pen."', 'She {reminded me to take} my pen.'), ('"Don\'t swim there. It is deep."', 'He {warned us not to swim} there.'), ('"Come to my party."', 'She {invited me to} her party.'), ('"You stole my money!"', 'He {accused me of stealing} his money.'), ('"I am sorry I am late."', 'She {apologised for being} late.'), ('"If you shout, I will punish you."', 'He {threatened to punish} me if I shouted.')]),
  turn('"I will help you," Tunde said. Which is better: "Tunde offered to help me" or "Tunde offered helping me"?', '"Tunde {offered to help} me." After "offer", use "to".'))
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one.', table(['Wrong', 'Correct'], [('~You are coming, isn\'t it?~', 'You are coming, {aren\'t you}?'), ('~He don\'t like it, does he?~', 'He {doesn\'t} like it, does he?'), ('~She never calls, doesn\'t she?~', 'She never calls, {does she}?'), ('~He asked me what is my name.~', 'He asked me what {my name was}.'), ('~He said me to go.~', 'He {told} me to go.'), ('~She asked that if I was coming.~', 'She asked {if} I was coming.'), ('~He suggested me to rest.~', 'He {suggested that I should rest}.'), ('~He told me that don\'t cry.~', 'He told me {not to cry}.')]))
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('The children hardly sleep in the afternoon, ___?<br>A.&nbsp;don\'t they &nbsp; B.&nbsp;do they<br>C.&nbsp;isn\'t it &nbsp; D.&nbsp;did they', ['"Hardly" already means no, so the tag says yes. A is out.', '"Sleep" is in the present and has no helping verb. I borrow "do".', 'The children are "they".', 'The answer is B, {do they}?']),
  ('Let\'s invite the principal, ___?<br>A.&nbsp;will we &nbsp; B.&nbsp;don\'t we<br>C.&nbsp;shall we &nbsp; D.&nbsp;let us', ['"Let\'s" is one of the special ones.', 'It always takes "shall we".', 'The answer is C, {shall we}?']),
  ('Your uncle used to live in Kano, ___?<br>A.&nbsp;usedn\'t he &nbsp; B.&nbsp;wasn\'t he<br>C.&nbsp;doesn\'t he &nbsp; D.&nbsp;didn\'t he', ['"Used to" talks about the past.', 'There is no helping verb, so I borrow "did". The sentence says yes, so the tag says no.', 'The answer is D, {didn\'t he}?']),
  ('"Where are you going?" he asked me. In reported speech:<br>A.&nbsp;He asked me where was I going.<br>B.&nbsp;He asked me where I was going.<br>C.&nbsp;He asked me where are you going.<br>D.&nbsp;He asked me where I am going.', ['It is a report now, so the subject comes before the verb: "I was", not "was I". A is out.', '"Are" goes one step back to "was". C and D are out.', 'The answer is B.']),
  ('"I bought this phone last week," she said. In reported speech:<br>A.&nbsp;She said that she had bought that phone the week before.<br>B.&nbsp;She said that I bought that phone last week.<br>C.&nbsp;She said that she has bought this phone the week before.<br>D.&nbsp;She said that she would buy that phone the next week.', ['"Bought" takes one step back: "had bought".', '"I" becomes "she", "this" becomes "that", and "last week" becomes "the week before".', 'The answer is A.']),
  ('"Don\'t open the door," my father told us. In reported speech:<br>A.&nbsp;My father told us to don\'t open the door.<br>B.&nbsp;My father told us don\'t open the door.<br>C.&nbsp;My father told us not to open the door.<br>D.&nbsp;My father said us not to open the door.', ['It is an order with "don\'t", so I need "not to".', 'D has "not to", but "said us" is wrong.', 'The answer is C.']),
  ('I don\'t think she will come, ___?<br>A.&nbsp;do I &nbsp; B.&nbsp;don\'t I<br>C.&nbsp;will she &nbsp; D.&nbsp;won\'t she', ['The sentence begins with "I don\'t think", so the tag follows the other part: "she will come".', 'The helping verb is "will". The person is "she".', 'The real meaning is "she will not come". It says no, so the tag says yes.', 'The answer is C, {will she}?']),
  ('"Did you lock the gate?" my father asked me. In reported speech:<br>A.&nbsp;My father asked me did I lock the gate.<br>B.&nbsp;My father asked me if I had locked the gate.<br>C.&nbsp;My father asked me that I locked the gate.<br>D.&nbsp;My father asked me if had I locked the gate.', ['The answer to the question is yes or no, so I need "if" or "whether". A and C are out.', 'D has "if", but the order is wrong: "had I".', '"Did lock" takes one step back: "had locked".', 'The answer is B.'])]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('Yesterday, Kunle told me that he (was*/is) hungry. He asked me if I (had*/have) any food. I said that I (would*/will) cook rice. He told me (not to*/to don\'t) worry. Then he asked me where the kitchen (was*/is). "You can cook, (can\'t you*/isn\'t it)?" I said. "I have never cooked before," he replied. "But it isn\'t hard, (is it*/isn\'t it)?" I laughed. "Let\'s do it together, (shall we*/will you)?"'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['If you see', 'Remember'], [('a "yes" sentence', 'a "no" tag'), ('a "no" sentence', 'a "yes" tag'), ('never, hardly, few, nobody', 'These already mean no.'), ('no helping verb', 'Borrow do, does or did.'), ('I am', 'aren\'t I?'), ('Let\'s', 'shall we?'), ('an order', 'will you?'), ('I think he is', 'isn\'t he?'), ('the answer', 'Say the truth: "No, I haven\'t."'), ('said, told', 'The verb goes one step back.'), ('a reported question', 'Subject first. No question mark.'), ('a yes or no question', 'Use "if" or "whether".'), ('an order, reported', 'to go, not to go'), ('something always true', 'The verb can stay the same.')], 'sum')))
_q = asker(8)
def T(s, right, others, why): return _q(s + ', ___?', right, others.split('/'), why)
def R(s, right, others, why): return _q(s, right, others, why)
QUIZ = [
 T('Your brother is a doctor', 'isn\'t he', 'is he/isn\'t it/doesn\'t he', 'The sentence says yes with "is", so the tag is "isn\'t". Your brother is "he".'),
 T('They haven\'t arrived', 'have they', 'haven\'t they/are they/did they', 'The sentence says no, so the tag says yes. The helping verb is "have".'),
 T('Amina sings very well', 'doesn\'t she', 'isn\'t she/sings she/didn\'t she', '"Sings" has no helping verb, so borrow "does".'),
 T('You saw the thief', 'didn\'t you', 'don\'t you/saw you/haven\'t you', '"Saw" is in the past, so borrow "did".'),
 T('He never tells lies', 'does he', 'doesn\'t he/is he/did he', '"Never" already means no, so the tag says yes.'),
 T('Nobody called me', 'did they', 'didn\'t they/did he/do they', '"Nobody" already means no. We use "they" for it, and "called" is in the past.'),
 T('I am your friend', 'aren\'t I', 'am I/isn\'t it/don\'t I', '"I am" takes "aren\'t I?" It is one of the special ones.'),
 T('Let\'s go home now', 'shall we', 'will you/don\'t we/let\'s we', '"Let\'s" always takes "shall we?"'),
 T('Close the window', 'will you', 'do you/shall you/isn\'t it', 'This is a request, so use "will you?"'),
 T('There are many mangoes on the tree', 'aren\'t there', 'aren\'t they/isn\'t it/are there', 'When the sentence begins with "there", the tag also uses "there".'),
 T('Few students passed the test', 'did they', 'didn\'t they/do they/weren\'t they', '"Few" without "a" already means no. So the tag says yes.'),
 T('A few people came early', 'didn\'t they', 'did they/don\'t they/weren\'t they', '"A few" means some, so the sentence says yes. The tag says no.'),
 T('You had better see a doctor', 'hadn\'t you', 'wouldn\'t you/didn\'t you/haven\'t you', 'In "had better", the helping verb is "had".'),
 T('Nothing has changed here', 'has it', 'hasn\'t it/have they/does it', '"Nothing" already means no, and we use "it" for it.'),
 T('We have to leave early', 'don\'t we', 'haven\'t we/do we/aren\'t we', '"Have to" is the main verb here, so borrow "do".'),
 R('"I am tired," said Bello. In reported speech:', 'Bello said that he was tired.', ['Bello said that I was tired.', 'Bello said that he is tired yesterday.', 'Bello told that he was tired.'], '"I" becomes "he" and "am" becomes "was". "Told" needs a person after it.'),
 R('"I will call you tomorrow," Sade told me. In reported speech:', 'Sade told me that she would call me the next day.', ['Sade told me that she will call you the next day.', 'Sade told me that I would call her tomorrow.', 'Sade told me that she would call you tomorrow.'], 'Will becomes would, I becomes she, you becomes me, and tomorrow becomes the next day.'),
 R('"Where do you live?" the man asked her. In reported speech:', 'The man asked her where she lived.', ['The man asked her where did she live.', 'The man asked her where do you live.', 'The man asked her where she lives in?'], 'Put the subject before the verb, and remove the question mark.'),
 R('"Are you ready?" she asked us. In reported speech:', 'She asked us if we were ready.', ['She asked us are we ready.', 'She asked us that we were ready.', 'She asked us if were we ready.'], 'The answer is yes or no, so use "if". Then put the subject before the verb.'),
 R('"Don\'t play here," he told the children. In reported speech:', 'He told the children not to play there.', ['He told the children to don\'t play there.', 'He told the children don\'t play here.', 'He said the children not to play here.'], 'An order with "don\'t" becomes "not to". "Here" becomes "there".'),
 R('"We have won the match," they said. In reported speech:', 'They said that they had won the match.', ['They said that we had won the match.', 'They said that they have win the match.', 'They said that they would win the match.'], '"Have won" goes one step back to "had won", and "we" becomes "they".'),
 R('"I saw the lion yesterday," the boy said. In reported speech:', 'The boy said that he had seen the lion the day before.', ['The boy said that he has seen the lion yesterday.', 'The boy said that he would see the lion the day before.', 'The boy said that I had seen the lion the next day.'], '"Saw" becomes "had seen". "Yesterday" becomes "the day before".'),
 R('She asked me what ___.', 'I was doing', ['was I doing', 'am I doing', 'did I do?'], 'It is a reported question, so the subject "I" comes before "was".'),
 R('The doctor advised him ___ smoking.', 'to stop', ['stop', 'that stop', 'to stopped'], 'For advice, use "to" and the simple verb.'),
 R('My teacher ___ me that the exam would start early.', 'told', ['said', 'said that', 'spoke'], '"Me" comes immediately after the gap, so use "told".'),
 R('The teacher said that the sun ___ in the east.', 'rises', ['rose yesterday', 'had risen', 'would rising'], 'This is always true, so the verb can stay in the present.'),
 R('"Let\'s take a taxi," Uche said. In reported speech:', 'Uche suggested taking a taxi.', ['Uche suggested to take a taxi.', 'Uche told to take a taxi.', 'Uche suggested us take a taxi.'], 'For "Let\'s", use "suggested" and an -ing word. We never say "suggested to take".'),
 R('She told me that she ___ help me if she had time.', 'would', ['will', 'can', 'shall'], '"Told" is in the past, so "will" becomes "would".'),
 R('He said, "I must go now." In reported speech:', 'He said that he had to go then.', ['He said that I had to go now.', 'He said that he must went then.', 'He said that he has to go now.'], '"Must" becomes "had to", "I" becomes "he", and "now" becomes "then".'),
 R('She\'s finished her food, ___?', 'hasn\'t she', ['isn\'t she', 'doesn\'t she', 'has she'], '"She\'s finished" means "She has finished". So the helping verb is "has".'),
 T('We must hurry', 'mustn\'t we', 'must we/don\'t we/isn\'t it', 'The helping verb is "must", and the sentence says yes.'),
 T('I think Bayo is angry', 'isn\'t he', 'don\'t I/is he/doesn\'t he', 'After "I think", the tag follows the other part: "Bayo is angry".'),
 T('He\'d rather stay at home', 'wouldn\'t he', 'hadn\'t he/didn\'t he/would he', '"He\'d rather" means "He would rather".'),
 R('"You haven\'t paid, have you?" You have not paid. What is the correct answer?', 'No, I haven\'t.', ['Yes, I haven\'t.', 'No, I have.', 'Yes, I didn\'t.'], 'Answer the truth. You have not paid, so say "No, I haven\'t."'),
 R('"Did you see my dog?" she asked him. In reported speech:', 'She asked him if he had seen her dog.', ['She asked him did he see her dog.', 'She asked him if he has seen my dog.', 'She asked him that he had seen her dog.'], 'Use "if" for a yes or no question. "Did see" becomes "had seen", and "my" becomes "her".'),
 R('"I didn\'t take the money," Femi said. Femi ___ the money.', 'denied taking', ['denied to take', 'refused taking', 'admitted taking'], '"Deny" means to say that you didn\'t do it. It takes an -ing word.'),
 R('"I will carry your bag," he told me. He ___ my bag.', 'offered to carry', ['offered carrying', 'suggested to carry', 'ordered me to carry'], 'He wanted to help, so he offered. After "offer", use "to".'),
 R('She said that she would come the next day. What were her exact words?', '"I will come tomorrow."', ['"She will come tomorrow."', '"I would come the next day."', '"I came yesterday."'], 'Go back up the staircase: would becomes will, she becomes I, and the next day becomes tomorrow.'),
 R('Which sentence has the correct punctuation?', 'Ngozi said, "The food is ready."', ['Ngozi said "the food is ready".', 'Ngozi said, the food is ready.', 'Ngozi, said "The food is ready."'], 'You need a comma after "said", quotation marks, a capital letter, and the full stop inside the marks.'),
 R('"The shop is closed. When does it open?" he said. He said that the shop was closed and ___.', 'asked when it opened', ['asked when did it open', 'said that when it opens', 'asked that it opened when'], 'The second part is a question, so use "asked". Then put the subject before the verb.'),
]
