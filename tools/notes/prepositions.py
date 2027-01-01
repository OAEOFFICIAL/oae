"""Prepositions and phrasal verbs. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, bank, ex, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Prepositions', 'prepositions phrasal-verbs'
TITLE = 'Prepositions and phrasal verbs: simple notes and 30 questions'
DESC = 'Prepositions and phrasal verbs explained in very simple English for JAMB and WAEC students. Learn in, on, at, for, since and many more, study a phrasal verb bank, then answer 30 questions.'
LEAD = 'Prepositions are small words like <b>in, on, at, for</b> and <b>to</b>. They show how one thing is connected to another.'
NEXT = '<a href="/quizzes/study-notes/english/question-tags-and-reported-speech/">Next: Question tags and reported speech</a>'
HERO = '''<div class="play where"><p>Tap a word and watch the ball.</p><div class="stage" aria-hidden="true"><div class="box bk"></div><div class="ball" id="ball"></div><div class="box fr" id="fr"></div><div class="box two" id="two"></div></div><p class="cap" id="cap" aria-live="polite">The ball is <b>on</b> the box.</p><div class="opts" id="po"></div></div>
<style>.top h1{font-size:clamp(2.6rem,13vw,5.6rem)}.stage{position:relative;overflow:hidden;height:210px;max-width:330px;margin:16px auto 0;border-bottom:4px solid var(--ink)}.box{position:absolute;left:50%;bottom:0;width:96px;height:80px;margin-left:-48px;transition:transform .5s cubic-bezier(.3,.7,.3,1)}.bk{background:#d8a24a;border-radius:4px}.fr{background:#eebd68;border-radius:4px;border:3px solid #a8741f;transition:opacity .3s,transform .5s cubic-bezier(.3,.7,.3,1)}.two{background:#eebd68;border:3px solid #a8741f;border-radius:4px;opacity:0;transform:translateX(200px);transition:opacity .3s,transform .5s cubic-bezier(.3,.7,.3,1)}.ball{position:absolute;left:50%;bottom:0;width:48px;height:48px;margin-left:-24px;border-radius:50%;background:var(--g);box-shadow:inset -7px -7px 0 var(--deep);transform:translate(0,-80px);transition:transform .6s cubic-bezier(.3,.7,.3,1.2)}.where .cap{font:800 1.45rem/1.3 Archivo,sans-serif;letter-spacing:-.02em;margin:16px 0;min-height:2.6em}.where .cap b{background:var(--gold);border-radius:5px;padding:0 .2em}.where .opts{display:flex;flex-wrap:wrap;gap:8px}.where .opts button{min-height:46px;padding:0 15px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700}.where .opts [aria-pressed=true]{background:var(--g);color:#fff}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),B=document.querySelector('.bk'),L=['.bk','.fr'].map(x=>document.querySelector(x));
const P={on:[0,-80,0,0,'The ball is <b>on</b> the box. It touches the top.'],in:[0,-16,0,0,'The ball is <b>in</b> the box. It is inside.'],over:[0,-148,0,0,'The ball is <b>over</b> the box. It does not touch it.'],under:[0,0,0,-64,'The ball is <b>under</b> the box. The box is above it.'],beside:[82,0,0,0,'The ball is <b>beside</b> the box. They are next to each other.'],between:[0,0,-88,0,'The ball is <b>between</b> the two boxes.']};
const go=k=>{const[x,y,bx,by,t]=P[k],two=bx!==0;$('ball').style.transform=`translate(${x}px,${y}px)`;L.forEach(b=>{b.style.transform=`translate(${bx}px,${by}px)`});$('fr').style.opacity=k==='in'?.72:1;$('ball').style.zIndex=k==='in'?0:2;$('two').style.transform=two?'translateX(88px)':'';$('two').style.opacity=two?1:0;$('cap').innerHTML=t;[...$('po').children].forEach(b=>b.setAttribute('aria-pressed',b.textContent===k))};
Object.keys(P).forEach(k=>{const b=document.createElement('button');b.type='button';b.textContent=k;b.onclick=()=>go(k);$('po').append(b)});go('on');
}</script>'''
IDEAS = [('Talking about time', [
 ('At, on and in for time', 'Think of three boxes: small, medium and big. <b>At</b> is for a small point of time. <b>On</b> is for a day. <b>In</b> is for a long time, like a month or a year.',
  table(['Word', 'Use it for', 'Examples'], [('{at}', 'a clock time or a point', 'at six o\'clock, at noon, at night'), ('{on}', 'a day or a date', 'on Monday, on 5 May, on my birthday'), ('{in}', 'months, years, seasons and parts of the day', 'in June, in 2027, in the morning')]),
  'Two things to remember. We say "<b>in</b> the morning", but "<b>at</b> night". And when you name the day, use "on": "<b>on</b> Monday morning".',
  'The exam starts ___ Friday morning. (in/on)', 'The exam starts {on} Friday morning. We have named the day.'),
 ('For and since', '<b>For</b> tells you how long. <b>Since</b> tells you when it started.',
  [('r', 'I have lived here {for} ten years. (How long? Ten years.)'), ('r', 'I have lived here {since} 2017. (When did it start? In 2017.)'), ('w', 'I have lived here since ten years.')],
  'Ask yourself: is it a length of time or a starting point?',
  'She has been sick ___ Tuesday. (for/since)', 'She has been sick {since} Tuesday. Tuesday is when it started.'),
 ('By and until', '<b>By</b> means "not later than". <b>Until</b> means "it continues up to that time".',
  [('r', 'Submit the form {by} Friday. (You can submit it on Wednesday or Thursday too, but not after Friday.)'), ('r', 'Wait here {until} Friday. (Keep waiting. You can go on Friday.)'), ('w', 'Submit the form until Friday.')],
  '', 'I will be at home ___ 4 o\'clock. Then I will go out. (by/until)', 'I will be at home {until} 4 o\'clock. Staying at home continues up to that time.'),
 ('During and while', 'They both mean "at the same time as". But after <b>during</b> we put a noun. After <b>while</b> we put a subject and a verb.',
  [('r', 'He slept {during} the lesson.'), ('r', 'He slept {while} the teacher was talking.'), ('w', 'He slept during the teacher was talking.')],
  '', 'The light went off ___ we were eating. (during/while)', 'The light went off {while} we were eating. "We were eating" has a subject and a verb.')]),
('Talking about place', [
 ('At, on and in for place', 'Again, go from small to big. <b>At</b> is a point. <b>On</b> is a surface. <b>In</b> is inside something.',
  table(['Word', 'Use it for', 'Examples'], [('{at}', 'a point', 'at the gate, at the bus stop, at home'), ('{on}', 'a surface or a line', 'on the table, on the wall, on the road'), ('{in}', 'inside a space or a large area', 'in the room, in the box, in Lagos, in Nigeria')]),
  'For vehicles, we say "<b>in</b> a car" and "<b>in</b> a taxi". But we say "<b>on</b> a bus", "<b>on</b> a plane", "<b>on</b> a bicycle" and "<b>on</b> foot". When we only name the kind of transport, we use "by": "<b>by</b> bus", "<b>by</b> car".',
  'He goes to school ___ foot. (by/on)', 'He goes to school {on} foot.'),
 ('Between and among', 'Use <b>between</b> for two. Use <b>among</b> for a group of three or more.',
  [('r', 'I sat {between} Ada and Obi.'), ('r', 'She shared the sweets {among} the children.'), ('r', 'He is popular {among} the students.')],
  'We can also use "between" for more than two when we name each one: "an agreement <b>between</b> Ghana, Togo and Benin".',
  'Share this money ___ you and your sister. (between/among)', 'Share it {between} you and your sister. There are two people.'),
 ('Beside and besides', 'One small S changes the meaning. <b>Beside</b> means next to. <b>Besides</b> means in addition to.',
  [('r', 'Come and sit {beside} me.'), ('r', '{Besides} English, she speaks French. (She speaks both.)'), ('w', 'Come and sit besides me.')],
  '', '___ rice, we also ate beans. (Beside/Besides)', '{Besides} rice, we also ate beans. It means "in addition to rice".'),
 ('Words that show movement', 'Some prepositions show that something is moving from one place to another.',
  [('e', '<b>to:</b> She went {to} the market.'), ('e', '<b>into:</b> He jumped {into} the river. (He was outside. Now he is inside.)'), ('e', '<b>across:</b> We walked {across} the road. (From one side to the other.)'), ('e', '<b>through:</b> The bus passed {through} the tunnel. (In one end, out of the other.)')],
  'So "He ran <b>in</b> the room" means he was inside and running. "He ran <b>into</b> the room" means he was outside and entered.',
  'The thief climbed ___ the window and entered the house. (through/across)', 'He climbed {through} the window. He went in on one side and came out on the other.')]),
('The ones that catch people', [
 ('When you don\'t need one', 'Some verbs don\'t need a preposition, but many people add one. This is one of the most common mistakes in our English.',
  table(['Say this', 'Not this'], [('{discuss} the matter', '~discuss about~ the matter'), ('{enter} the room', '~enter into~ the room'), ('{request} help', '~request for~ help'), ('{stress} the point', '~stress on~ the point'), ('{answer} me', '~answer to~ me'), ('{marry} him', '~marry with~ him'), ('{resemble} her father', '~resemble to~ her father'), ('{order} food', '~order for~ food')]),
  'Be careful with nouns. We say "They <b>requested</b> help", but "They made a <b>request for</b> help". We say "We <b>discussed</b> it", but "We had a <b>discussion about</b> it".',
  'We discussed ___ the plan yesterday. (about/no word)', '{No word}. We discussed the plan yesterday.'),
 ('"To", not "than"', 'After these words, use <b>to</b>. Many people put "than" here because the sentence compares two things.',
  [('e', '<b>senior, junior, superior, inferior, prior, prefer, preferable</b>'), ('r', 'He is senior {to} me.'), ('w', 'He is senior than me.'), ('r', 'I prefer tea {to} coffee.'), ('w', 'I prefer tea than coffee.')],
  '', 'This cloth is superior ___ that one. (to/than)', 'This cloth is superior {to} that one.'),
 ('After a preposition, use -ing', 'When a verb comes after a preposition, it takes <b>-ing</b>.',
  [('r', 'She is good at {singing}.'), ('r', 'He left without {eating}.'), ('r', 'Thank you for {coming}.')],
  'Now look at this special one. In "look forward <b>to</b>", the word "to" is a preposition. So the next verb takes -ing.',
  [('r', 'I look forward to {seeing} you.'), ('w', 'I look forward to see you.')],
  'He was accused of ___ the money. (steal/stealing)', 'He was accused of {stealing} the money. "Of" is a preposition.'),
 ('One word, different partners', 'Some words change their partner when the meaning changes.',
  table(['Word', 'Examples'], [('<b>agree</b>', 'agree {with} a person, agree {to} a plan, agree {on} a price'), ('<b>apologise</b>', 'apologise {to} a person, apologise {for} a mistake'), ('<b>angry</b>', 'angry {with} a person, angry {about} a thing'), ('<b>die</b>', 'die {of} an illness, die {for} your country'), ('<b>consist</b>', 'consist {of} five parts'), ('<b>charge, accuse</b>', 'charge him {with} murder, accuse him {of} murder'), ('<b>arrive</b>', 'arrive {in} a city or country, arrive {at} a building')]),
  '"Arrive" never goes with "to". We say "arrive <b>at</b> school", not "arrive to school".',
  'You must apologise ___ your mother ___ shouting. (to ... for / for ... to)', 'Apologise {to} your mother {for} shouting. First the person, then the mistake.')]),
('Phrasal verbs', [
 ('A verb with a new meaning', 'Put a small word after a verb, and sometimes you get a new meaning. This is a <b>phrasal verb</b>. Look at "give":',
  [('e', 'He [gave] me a book. {He handed it to me.}'), ('e', 'He [gave up]. {He stopped trying.}'), ('e', 'He [gave in]. {He surrendered.}'), ('e', 'He [gave away] his old shoes. {He gave them to people for free.}')],
  'The small word changes everything. "Look up <b>to</b> him" means respect him. "Look down <b>on</b> him" means the opposite.',
  'Nobody came to the party, so they called it off. What happened to the party?', 'It was {cancelled}. "Call off" means cancel.'),
 ('Can you separate them?', 'With many phrasal verbs, the noun can come after both words or between them.',
  [('r', 'Put off {the meeting}.'), ('r', 'Put {the meeting} off.'), ('r', 'Put {it} off.'), ('w', 'Put off it.')],
  'Did you see that? With words like "it", "him" and "them", you <b>must</b> put them in the middle. But some phrasal verbs never separate: "look after <b>the baby</b>", not "look the baby after".',
  'The TV is too loud. Turn ___. (it down/down it)', 'Turn {it down}.')])]
VP = [('about', 'complain, dream, worry, boast (also "of")'), ('at', 'laugh, look, aim'), ('for', 'apply, ask, blame, pay, search, wait, beg'), ('from', 'differ, escape, prevent, recover, suffer, abstain, refrain'), ('in', 'believe, succeed, participate, specialise'), ('of', 'accuse, approve, consist, remind'), ('on', 'concentrate, congratulate, depend, insist, rely, spend (money)'), ('to', 'belong, listen, object, refer, reply, respond'), ('with', 'agree, comply, cope, deal, sympathise')]
AP = [('at', 'good, bad, clever, surprised'), ('for', 'famous, responsible, ready, sorry, grateful (for a thing)'), ('from', 'absent, different, free, safe'), ('in', 'interested, fluent, rich'), ('of', 'afraid, ashamed, aware, capable, fond, full, guilty, innocent, proud, tired'), ('on', 'keen, dependent, based'), ('to', 'accustomed, addicted, allergic, harmful, indebted, loyal, married, opposed, similar, grateful (to a person)'), ('with', 'bored, familiar, pleased, popular, satisfied')]
PV = [
('Break, bring, call', [('break down', 'The bus broke down on the way.', 'stop working'), ('break into', 'Thieves broke into the shop.', 'enter by force'), ('break out', 'A fire broke out at midnight.', 'start suddenly'), ('break up', 'They broke up after two years.', 'end a relationship'), ('bring up', 'Her aunt brought her up.', 'raise a child'), ('bring about', 'The new road brought about many changes.', 'cause'), ('call off', 'They called off the strike.', 'cancel'), ('call on', 'We called on our uncle yesterday.', 'visit'), ('call for', 'This matter calls for patience.', 'need, demand')]),
('Carry, come, get', [('carry on', 'Carry on. Don\'t stop.', 'continue'), ('carry out', 'The soldiers carried out the order.', 'do, perform'), ('come across', 'I came across an old photo.', 'find by chance'), ('come up with', 'She came up with a good idea.', 'think of'), ('come round', 'He fainted, but he soon came round.', 'become conscious again'), ('get over', 'It took him a month to get over the illness.', 'recover from'), ('get along', 'The two sisters get along well.', 'be friendly'), ('get away with', 'He cheated and got away with it.', 'escape punishment for')]),
('Give, go, look', [('give up', 'Don\'t give up. Try again.', 'stop trying'), ('give in', 'The king refused to give in.', 'surrender'), ('give away', 'His face gave him away.', 'reveal'), ('go off', 'The alarm went off at five.', 'ring or explode'), ('go through', 'She went through a hard time.', 'experience'), ('go over', 'Go over your answers before you submit.', 'check'), ('look after', 'Look after your little brother.', 'take care of'), ('look into', 'The police are looking into the case.', 'investigate'), ('look up to', 'I look up to my teacher.', 'respect'), ('look down on', 'Don\'t look down on poor people.', 'think somebody is not important'), ('look forward to', 'I look forward to the holiday.', 'wait for with pleasure')]),
('Make, put, run', [('make up', 'He made up that story.', 'invent'), ('make out', 'I can\'t make out his handwriting.', 'see or understand with difficulty'), ('make up for', 'You must make up for the lost time.', 'replace, repay'), ('put off', 'Don\'t put off your reading till tomorrow.', 'postpone'), ('put out', 'They put out the fire.', 'stop a fire or a light'), ('put up with', 'I can\'t put up with this noise.', 'tolerate'), ('run out of', 'We have run out of salt.', 'have none left'), ('run into', 'I ran into my old friend at the market.', 'meet by chance'), ('run over', 'The lorry ran over a goat.', 'hit with a vehicle')]),
('Set, take, turn', [('set out', 'We set out at dawn.', 'begin a journey'), ('set up', 'She set up a small shop.', 'start, establish'), ('take after', 'Ada takes after her mother.', 'look or behave like a parent'), ('take off', 'The plane took off at noon.', 'leave the ground'), ('take over', 'His son took over the business.', 'gain control of'), ('take in', 'Don\'t be taken in by his smile.', 'deceive'), ('turn down', 'He turned down the job.', 'refuse'), ('turn up', 'Only ten people turned up.', 'come, arrive'), ('turn out', 'The story turned out to be false.', 'prove to be'), ('wear off', 'The pain will soon wear off.', 'disappear slowly')])]
COUNT = sum(len(l) for _, l in PV)
BODY = (
 sec('What is a preposition?', 'Put your pen on the table. Now put it <b>under</b> the table. Now put it <b>in</b> your bag. The pen and the table did not change. Only the small word changed, and the whole picture changed with it.',
  'That small word is a <b>preposition</b>. It shows how two things are connected. It can show:', ex([('e', '<b>place:</b> The key is {on} the table.'), ('e', '<b>time:</b> We close {at} four.'), ('e', '<b>movement:</b> She walked {to} the bank.'), ('e', '<b>reason or tool:</b> He cut it {with} a knife.')]),
  'A noun or a pronoun comes after it: "on <b>the table</b>", "with <b>me</b>". So we say "between you and <b>me</b>", never "between you and I".',
  turn('Which word is the preposition? "The goat slept behind the house."', '{Behind}. It shows where the goat slept.'))
 + sec('Where you will meet it', 'JAMB tests this in the grammar questions and in the cloze passage. WAEC and NECO also test it. The question looks like this:',
  ex([('e', 'The boy was accused ___ breaking the window.<br>A.&nbsp;for &nbsp; B.&nbsp;of &nbsp; C.&nbsp;with &nbsp; D.&nbsp;on')]), 'The answer is {of}, because "accuse" always goes with "of". Here you must know the partner. You cannot guess it from the meaning. So the lists on this page are important.')
 + sec('Four steps for every question', steps([('Look at the word before the gap.', 'Is it a word that has a fixed partner, like "depend" or "afraid"?'), ('If not, ask what it is about.', 'Is it time, place or movement?'), ('Check if you need a word at all.', 'Think of "discuss" and "enter".'), ('Look after the gap.', 'If a verb comes there, it should have -ing.')]))
 + sec('Fourteen ideas that will help you', "Don't rush. Read one idea, answer the question under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('Partners to learn by heart', 'Nobody can work these out. You learn them like the names of your friends. Take one row a day and make your own sentences.', '<h3 class="grp">Verbs</h3>' + table(['Partner', 'Verbs'], [(f'{{{a}}}', b) for a, b in VP]), '<h3 class="grp">Describing words</h3>' + table(['Partner', 'Words'], [(f'{{{a}}}', b) for a, b in AP]), turn('He is not interested ___ football, but he is fond ___ music.', 'Interested {in} football, fond {of} music.'), id='partners')
 + sec(f'Your phrasal verb bank: {COUNT} verbs', 'Take five a day. Read the sentence, guess the meaning, then check it.', 'When you are ready, tap <b>Hide the answers and test me</b>. Tap a covered meaning to see it.', ''.join(f'<h3 class="grp">{t}</h3>{bank(l)}' for t, l in PV), id='bank')
 + sec('Let us solve five together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('The old woman has been blind ___ birth.<br>A.&nbsp;for &nbsp; B.&nbsp;from &nbsp; C.&nbsp;since &nbsp; D.&nbsp;by', ['"Has been" tells me that it started in the past and is still true.', '"Birth" is the starting point, not a length of time.', 'So I need "since", not "for".', 'The answer is C: She has been blind {since} birth.']),
  ('I look forward to ___ from you.<br>A.&nbsp;hear &nbsp; B.&nbsp;heard &nbsp; C.&nbsp;hearing &nbsp; D.&nbsp;be hearing', ['I see "look forward to". Here "to" is a preposition.', 'After a preposition, the verb takes -ing.', 'The answer is C: I look forward to {hearing} from you.']),
  ('The manager turned down my request. He ___ it.<br>A.&nbsp;reduced &nbsp; B.&nbsp;refused &nbsp; C.&nbsp;accepted &nbsp; D.&nbsp;delayed', ['"Turn down" can mean "make the sound lower", as in "turn down the radio".', 'But nobody lowers the sound of a request. With a request or an offer, it means refuse.', 'The answer is B: He {refused} it.']),
  ('My brother is three years senior ___ me.<br>A.&nbsp;than &nbsp; B.&nbsp;from &nbsp; C.&nbsp;to &nbsp; D.&nbsp;over', ['"Senior" is one of the words that go with "to".', '"Than" is the trap, because the sentence compares two people.', 'The answer is C: He is senior {to} me.']),
  ('The plane arrived ___ Abuja ___ noon.<br>A.&nbsp;at, in &nbsp; B.&nbsp;to, at &nbsp; C.&nbsp;in, on &nbsp; D.&nbsp;in, at', ['"Arrive" never goes with "to", so remove B.', 'Abuja is a city, so we use "in". Noon is a point of time, so we use "at".', 'The answer is D: It arrived {in} Abuja {at} noon.'])]))
 + sec('Choose the right words in this story', 'Tap the word that fits.', story('I was born (in*/on) 2009. My school is far, so I go there (by*/with) bus. Last Monday, the bus broke (down*/out), and we waited (for*/since) two hours. I arrived (at*/to) school very late. The teacher was angry (with*/on) me, so I apologised (for*/of) coming late. He said he was tired of (hearing*/hear) excuses. But my friend Ada explained what had happened, and he forgave me.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Point', 'Remember'], [('Time', 'at six, on Monday, in June'), ('Place', 'at the gate, on the wall, in the room'), ('for, since', 'for ten years, since 2017'), ('by, until', 'not later than, up to that time'), ('between, among', 'two, three or more'), ('beside, besides', 'next to, in addition to'), ('No preposition', 'discuss, enter, request, stress, marry'), ('"to", not "than"', 'senior, junior, superior, inferior, prefer'), ('After a preposition', 'use -ing'), ('look forward to', 'also takes -ing'), ('Phrasal verbs', 'The small word changes the meaning.'), ('it, him, them', 'Put them in the middle: turn it off.')], 'sum')))
_q = asker(33)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('The meeting will be held ___ Thursday evening.', 'on', 'in/at/to', 'We say "in the evening". But when you name the day, use "on".'),
 q('They have been waiting ___ three hours.', 'for', 'since/from/by', '"Three hours" is a length of time, so use "for".'),
 q('She has worked here ___ January.', 'since', 'for/in/by', 'January is when it started, so use "since".'),
 q('All forms must be submitted ___ Friday at the latest.', 'by', 'until/since/for', '"By" means not later than. "At the latest" is your clue.'),
 q('The committee ___ the matter for hours.', 'discussed', 'discussed about/discussed on/discussed over', '"Discuss" takes no preposition.'),
 q('He shared the money equally ___ his five children.', 'among', 'between/beside/across', 'There are five children, so use "among".'),
 q('Come and sit ___ me.', 'beside', 'besides/among/between', '"Beside" means next to. "Besides" means in addition to.'),
 q('Tunde prefers reading ___ watching films.', 'to', 'than/over than/from', 'We say "prefer one thing to another".'),
 q('I am looking forward to ___ you again.', 'seeing', 'see/saw/have seen', 'In "look forward to", the word "to" is a preposition, so the verb takes -ing.'),
 q('The woman was accused ___ stealing a phone.', 'of', 'for/with/on', 'We say "accuse of". But we say "charge with".'),
 q('The suspect was charged ___ murder.', 'with', 'of/for/on', 'We say "charge with". But we say "accuse of".'),
 q('They congratulated her ___ her success.', 'on', 'to/with/at', 'We say "congratulate somebody on something".'),
 q('She is married ___ a soldier.', 'to', 'with/by/from', 'We say "married to", never "married with".'),
 q('This is a secret between you and ___.', 'me', 'I/myself/mine', '"Between" is a preposition. After it, we use "me", not "I".'),
 q('The soldier walked home ___ foot.', 'on', 'by/with/in', 'We say "by bus" and "by car", but "on foot".'),
 q('Our team arrived ___ the stadium before noon.', 'at', 'to/into/on', 'A stadium is a building, so use "at". "Arrive" never goes with "to".'),
 q('He was prevented ___ entering the hall.', 'from', 'to/of/against', 'We say "prevent somebody from doing something".'),
 q('The students ___ the hall quietly.', 'entered', 'entered into/entered to/entered inside', '"Enter" takes no preposition when you go into a place.'),
 q('My phone is inferior ___ yours.', 'to', 'than/from/with', 'Superior, inferior, senior and junior all go with "to".'),
 q('The light went off ___ we were writing the exam.', 'while', 'during/for/since', '"We were writing" has a subject and a verb, so use "while".'),
 q('I cannot put up ___ his rude behaviour.', 'with', 'to/on/for', '"Put up with" means tolerate.'),
 q('The match was <b>called off</b> because of the rain. It was', 'cancelled', 'postponed/announced/shortened', '"Call off" means cancel. "Put off" means postpone.'),
 q('We have <b>run out of</b> fuel. This means that we', 'have no fuel left', 'are running to buy fuel/have spilled the fuel/have too much fuel', '"Run out of" something means to have none left.'),
 q('Ngozi <b>takes after</b> her grandmother. This means that she', 'resembles her grandmother', 'looks after her grandmother/follows her grandmother about/comes after her grandmother', '"Take after" means to look or behave like an older relative. "Look after" means take care of.'),
 q('The police are <b>looking into</b> the matter. They are', 'investigating it', 'ignoring it/looking for it/hiding it', '"Look into" means investigate.'),
 q('The TV is too loud. Please ___.', 'turn it down', 'turn down it/down turn it/turn it in', 'With "it", "him" and "them", the word goes in the middle.'),
 q('He apologised ___ the principal ___ his lateness.', 'to, for', 'for, to/to, on/with, for', 'Apologise <b>to</b> a person <b>for</b> a mistake.'),
 q('The villagers requested ___ a new clinic.', 'no word is needed', 'for/about/on', 'The verb "request" takes no preposition. But we say "a request for a new clinic".'),
 q('The results depend ___ how hard you work.', 'on', 'in/from/of', 'We say "depend on".'),
 q('She insisted ___ paying for the meal.', 'on', 'in/to/for', 'We say "insist on". After it, the verb takes -ing.'),
]
