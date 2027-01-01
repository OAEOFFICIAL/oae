"""Verbs, helping verbs, voice, infinitives and -ing words. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Verbs and voice', 'verbs irregular-verbs modal-verbs active-and-passive-voice infinitives-gerunds-and-participles'
TITLE = 'Verbs, active and passive voice: simple notes and 40 questions'
DESC = 'Verbs, helping verbs, irregular verbs, active and passive voice, and "to do or doing" explained in very simple English for JAMB and WAEC students, with 40 questions.'
LEAD = 'A <b>verb</b> is the engine of a sentence. It shows what somebody does, or what something is. Without a verb, the sentence cannot move.'
NEXT = '<a href="/quizzes/study-notes/english/clauses-and-sentences/">Next: Clauses and sentences</a>'
HERO = '''<div class="play swap"><p>Tap the button and watch the sentence turn around.</p><div class="sw" id="sw" aria-live="polite"><span class="a" id="wa"></span><span class="v2" id="wv"></span><span class="o" id="wo"></span></div><p class="say" id="wt"></p><div class="opts"><button type="button" id="wb">Make it passive</button><button type="button" class="nx" id="wn">Next one</button></div></div>
<style>.top h1{font-size:clamp(2.5rem,12vw,5.4rem)}.sw{position:relative;display:grid;gap:8px;margin:16px 0;font:800 clamp(1.4rem,6.6vw,2.1rem)/1.2 Archivo,sans-serif;letter-spacing:-.02em}.sw span{border-radius:8px;padding:12px 14px;transition:background .3s}.sw .a{background:var(--g);color:#fff}.sw .v2{background:#ffe08a}.sw .o{background:#dfe8df}.swap .say{min-height:4.9em}.swap .opts{display:flex;flex-wrap:wrap;gap:10px}.swap .opts button{min-height:50px;padding:0 18px;border:2px solid var(--g);border-radius:8px;background:var(--g);color:#fff;font-weight:700}.swap .opts .nx{background:#fff;color:var(--deep)}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const G=[['The dog','bit','the boy','The boy','was bitten','by the dog'],['Ada','cooks','the rice','The rice','is cooked','by Ada'],['The police','have caught','the thief','The thief','has been caught','by the police'],['They','will build','a bridge','A bridge','will be built','by them']];
let i=0,p=0;
const show=()=>{const g=G[i],A=$('wa'),O=$('wo'),box=$('sw'),f=new Map([A,O].map(x=>[x,x.getBoundingClientRect().top]));
if(p){box.append(O,$('wv'),A);O.textContent=g[3];$('wv').textContent=g[4];A.textContent=g[5]+'.'}else{box.append(A,$('wv'),O);A.textContent=g[0];$('wv').textContent=g[1];O.textContent=g[2]+'.'}
if(!still)[A,O].forEach(x=>{const d=f.get(x)-x.getBoundingClientRect().top;if(d)x.animate([{transform:`translateY(${d}px)`},{transform:'none'}],{duration:600,easing:'cubic-bezier(.3,.7,.3,1)'})});
$('wt').textContent=p?'Passive: we start with the one that receives the action.':'Active: we start with the one that does the action.';$('wb').textContent=p?'Make it active':'Make it passive'};
$('wb').onclick=()=>{p=1-p;show()};$('wn').onclick=()=>{i=(i+1)%G.length;p=0;show()};show();
}</script>'''
IDEAS = [('Knowing your verbs', [
 ('What is a verb?', 'A <b>verb</b> can show an action, like "jump" and "eat". It can also show a state, like "be", "know" and "have". Every complete sentence needs one.',
  [('e', '<b>Action:</b> The boy [kicked] the ball.'), ('e', '<b>State:</b> She [is] tired. I [know] him.')],
  'To find the verb, change the time of the sentence to "yesterday". The word that changes is the verb. "She <b>cooks</b> rice" becomes "She <b>cooked</b> rice yesterday".',
  'Find the verb: "My uncle sells phones."', '{Sells}. Yesterday, he {sold} phones.'),
 ('The main verb and its helpers', 'Sometimes two or more verbs work together. The last one is the <b>main verb</b>. The ones before it are <b>helping verbs</b>. Books call them auxiliary verbs.',
  [('e', 'She [has been reading]. {"Reading" is the main verb. "Has" and "been" are helping it.}')],
  'The first family of helpers is <b>be, have, do</b>. The second family is <b>can, could, may, might, will, would, shall, should, must</b>. They are called <b>modal verbs</b>.',
  'Find the main verb: "They should have told us."', '{Told}. "Should" and "have" are the helpers.'),
 ('Does it need an object?', 'Some verbs are not complete until you say <b>what</b> or <b>whom</b>. They are called <b>transitive</b>. Others are complete by themselves. They are called <b>intransitive</b>.',
  table(['Kind', 'Test', 'Example'], [('<b>transitive</b>', 'Ask "what?" and get an answer.', 'She bought {a pen}. Bought what? A pen.'), ('<b>intransitive</b>', 'Ask "what?" and get no answer.', 'The baby slept. Slept what? Nothing.')]),
  'Some verbs can do both jobs. "He <b>eats</b> rice" is transitive. "He <b>eats</b> slowly" is intransitive.',
  'Is "laughed" transitive in "The girl laughed loudly"?', '{No}. "Loudly" tells us how, not what.'),
 ('Verbs that don\'t like -ing', 'We use -ing for actions that are going on. But these verbs show a <b>state</b>, not an action. So they normally don\'t take -ing:',
  [('e', '<b>know, understand, believe, want, need, like, love, hate, own, belong, remember, contain, mean</b>'), ('w', 'I am knowing him.'), ('r', 'I {know} him.'), ('w', 'I am having a car.'), ('r', 'I {have} a car.')],
  '"I am having lunch" is correct, because here "have" means "eat", and eating is an action.',
  'Correct this: I am not understanding you.', 'I {don\'t understand} you.'),
 ('The five forms', 'Every verb has up to five forms. The third form is the one that gives people trouble. We use it after <b>have, has, had</b> and in the passive.',
  table(['Base', 'With S', 'Past', 'Third form', 'With -ing'], [('play', 'plays', 'played', 'played', 'playing'), ('write', 'writes', 'wrote', '{written}', 'writing'), ('go', 'goes', 'went', '{gone}', 'going'), ('cut', 'cuts', 'cut', 'cut', 'cutting')]),
  [('w', 'He has went.'), ('r', 'He has {gone}.'), ('w', 'I have drank it.'), ('r', 'I have {drunk} it.')],
  'The letter was ___ by my sister. (wrote/written)', 'The letter was {written} by my sister.')]),
('Helping verbs with meaning', [
 ('What the modal verbs mean', 'These small verbs add a meaning to the main verb.',
  table(['Verb', 'Meaning', 'Example'], [('{can}', 'able to, allowed to', 'I can swim.'), ('{could}', 'was able to; a polite request', 'Could you help me?'), ('{may}', 'permission; possible', 'May I come in?'), ('{might}', 'possible, but less sure', 'He might come.'), ('{must}', 'you have no choice; I am almost sure', 'You must stop.'), ('{should, ought to}', 'advice', 'You should rest.'), ('{will, would}', 'the future; a polite request', 'Would you wait?')]),
  'They never take S, and the next verb stays simple. Don\'t put "to" after them, except in "ought to".',
  [('w', 'She cans swim.'), ('w', 'He must to go.'), ('r', 'He must {go}.')],
  'You ___ see a doctor. It is my advice. (should/might)', 'You {should} see a doctor.'),
 ('Mustn\'t and don\'t have to', 'Many people think that these two are the same. They are very different.',
  [('e', 'You [mustn\'t] touch it. {It is forbidden. Don\'t touch it!}'), ('e', 'You [don\'t have to] touch it. {It is not necessary. But you may touch it if you like.}')],
  'The opposite of "must", when it means "I am sure", is <b>can\'t</b>: "He <b>must</b> be at home. His car is here." "He <b>can\'t</b> be at home. His car is gone."',
  'Tomorrow is a holiday. You ___ wake up early. (mustn\'t/don\'t have to)', 'You {don\'t have to} wake up early. It is not forbidden. It is only not necessary.'),
 ('Should have, must have, could have', 'To talk about the past with these verbs, use <b>have</b> and the third form.',
  table(['Form', 'Meaning'], [('should have gone', 'It was right, but he didn\'t go.'), ('could have gone', 'He was able to, but he didn\'t go.'), ('must have gone', 'I am almost sure that he went.'), ('may have gone', 'It is possible that he went.'), ('needn\'t have gone', 'He went, but it was not necessary.')]),
  'Write "should <b>have</b>", never "should <b>of</b>". It only sounds like "of" when people speak fast.',
  'I ___ called you, but I forgot. (should have/must have)', 'I {should have} called you. It was right, but I didn\'t do it.')]),
('Difficult verbs', [
 ('Verbs that change in groups', 'Don\'t learn these from A to Z. Learn them in families. It is much easier.',
  table(['Family', 'Examples'], [('All three are the same', 'cut, cut, cut; put, put, put; hit, cost, burst, spread, shut, broadcast'), ('The last two are the same', 'bring, {brought, brought}; buy, {bought}; catch, {caught}; teach, {taught}; lead, {led}; pay, {paid}'), ('I, A, U', 'sing, {sang, sung}; drink, {drank, drunk}; swim, {swam, swum}; begin, {began, begun}; ring, {rang, rung}'), ('The third form ends in N', 'break, {broke, broken}; steal, {stole, stolen}; choose, {chose, chosen}; wear, {wore, worn}; tear, {tore, torn}'), ('The first and the third are the same', 'come, {came, come}; run, {ran, run}; become, {became, become}')]),
  'For the "I, A, U" family, remember: <b>I</b> sing today, I s<b>a</b>ng yesterday, I have s<b>u</b>ng many times.',
  'The cloth has ___ after washing. (shrank/shrunk)', 'The cloth has {shrunk}. After "has", use the third form.'),
 ('Lie, lay and lie', 'These three confuse even teachers. Look at them slowly.',
  table(['Meaning', 'Today', 'Yesterday', 'Third form'], [('to rest', 'lie', '{lay}', '{lain}'), ('to put something down', 'lay', '{laid}', '{laid}'), ('to say what is not true', 'lie', '{lied}', '{lied}')]),
  [('r', 'I {lay} on the bed yesterday. (I rested.)'), ('r', 'She {laid} the baby on the bed. (She put the baby down.)'), ('w', 'I laid on the bed yesterday.')],
  'To choose between the first two, ask, "Lay <b>what</b>?" If you can answer, use lay, laid, laid.',
  'The hen has ___ three eggs. (laid/lain)', 'The hen has {laid} three eggs. Laid what? Eggs.'),
 ('Pairs that people mix up', 'In each pair, one needs an object and the other one doesn\'t.',
  table(['No object', 'With an object'], [('{rise}, rose, risen: The sun rises.', '{raise}, raised: Raise your hand.'), ('{fall}, fell, fallen: The tree fell.', '{fell}, felled: They felled the tree.'), ('{sit}, sat: She sat down.', '{seat}, seated: The usher seated us.')]),
  'Also learn: a picture is <b>hung</b> on the wall, but a person is <b>hanged</b>. You <b>borrow</b> from somebody, but you <b>lend</b> to somebody.',
  'The price of fuel has ___ again. (raised/risen)', 'The price has {risen} again. There is no object.')]),
('Active and passive voice', [
 ('What is voice?', 'In the <b>active voice</b>, the subject <b>does</b> the action. In the <b>passive voice</b>, the subject <b>receives</b> it. It is the same story, told from the other side.',
  [('e', '<b>Active:</b> {The dog} bit the boy. (The dog did it.)'), ('e', '<b>Passive:</b> {The boy} was bitten by the dog. (The boy received it.)')],
  'Think of a football match on TV. One camera shows the player who kicks the ball. Another camera follows the ball.',
  '"The window was broken by Tunde." Active or passive?', '{Passive}. The window did nothing. It received the action.'),
 ('How to change active to passive', 'Follow four small steps.',
  '<ol class="steps">' + ''.join(f'<li><div><b class="q">{a}</b>{b}</div></li>' for a, b in [('Move the object to the front.', 'The boy ...'), ('Put "be" in the same tense.', '"Bit" is in the past, so: was'), ('Use the third form of the verb.', 'bitten'), ('Add "by" and the doer, if it is important.', 'by the dog')]) + '</ol>',
  'The passive always has two things: a form of <b>be</b> and the <b>third form</b>. If one of them is missing, it is not passive.',
  'Change to passive: "Ada washed the plates."', 'The plates {were washed} by Ada.'),
 ('The passive in every tense', 'Only the form of "be" changes. The third form stays the same all through.',
  table(['Active', 'Passive'], [('She cooks rice.', 'Rice {is cooked}.'), ('She is cooking rice.', 'Rice {is being cooked}.'), ('She has cooked rice.', 'Rice {has been cooked}.'), ('She cooked rice.', 'Rice {was cooked}.'), ('She was cooking rice.', 'Rice {was being cooked}.'), ('She had cooked rice.', 'Rice {had been cooked}.'), ('She will cook rice.', 'Rice {will be cooked}.'), ('She must cook rice.', 'Rice {must be cooked}.')]),
  'Look for these: if the active has <b>-ing</b>, the passive has <b>being</b>. If the active has <b>have, has or had</b>, the passive has <b>been</b>.',
  'Change to passive: "They are repairing the road."', 'The road {is being repaired}.'),
 ('When to use the passive', 'The active is usually stronger and shorter. But the passive is better in these cases:',
  [('e', '<b>You don\'t know who did it:</b> My phone [was stolen].'), ('e', '<b>It doesn\'t matter who did it:</b> The school [was built] in 1965.'), ('e', '<b>You don\'t want to say who did it:</b> Mistakes [were made].'), ('e', '<b>In science:</b> The water [was heated] for ten minutes.')],
  '', 'Why do we say "The thief was arrested" without "by the police"?', 'Everybody {already knows} that the police arrest thieves.'),
 ('Special cases', 'Three things to watch.',
  [('e', '<b>1. Some verbs have no passive.</b> If there is no object, there is nothing to move to the front: happen, arrive, die, sleep, occur.'), ('w', 'The accident was happened at night.'), ('r', 'The accident {happened} at night.'), ('e', '<b>2. "Make" takes "to" in the passive.</b>'), ('r', 'They made him sweep. He was made {to} sweep.'), ('e', '<b>3. Some verbs have two objects, so you have two choices.</b>'), ('r', 'She gave me a book. {I was given a book.} Or: {A book was given to me.}')],
  'And when you change a question, keep it a question: "Did Ada break it?" becomes "<b>Was it broken</b> by Ada?"',
  'Change to passive: "Who wrote this book?"', '{By whom was this book written?} In everyday English: Who was this book written by?')]),
('To do or doing?', [
 ('Verbs that take -ing', 'After these verbs, the next verb takes <b>-ing</b>. Books call this -ing word a <b>gerund</b>. It is a verb that is working as a noun.',
  [('e', '<b>enjoy, avoid, finish, mind, suggest, deny, admit, practise, miss, postpone, consider, risk, keep</b>'), ('r', 'I enjoy {reading}.'), ('w', 'I enjoy to read.'), ('r', 'Would you mind {opening} the window?')],
  'Prepositions also take -ing: good at <b>singing</b>, tired of <b>waiting</b>. And so do these expressions: <b>look forward to, be used to, object to, can\'t help, it is no use, be worth</b>.',
  'He denied ___ the money. (to take/taking)', 'He denied {taking} the money.'),
 ('Verbs that take "to"', 'After these verbs, use <b>to</b> and the simple verb. Books call it the <b>infinitive</b>.',
  [('e', '<b>want, hope, decide, plan, agree, refuse, promise, learn, manage, afford, expect, fail, offer, pretend</b>'), ('r', 'She refused {to eat}.'), ('w', 'She refused eating.'), ('r', 'We can\'t afford {to buy} it.')],
  'In both lists, many verbs about the <b>future</b> take "to": hope to go, plan to go, promise to go. That can help you to remember.',
  'They decided ___ early. (to leave/leaving)', 'They decided {to leave} early.'),
 ('Verbs that take nothing', 'After these, use the simple verb, without "to": <b>let, make, had better, would rather</b>, and all the modal verbs.',
  [('r', 'Let him {go}.'), ('w', 'Let him to go.'), ('r', 'She made me {laugh}.'), ('r', 'You had better {rest}.'), ('w', 'You had better to rest.')],
  'After <b>see, hear, watch</b> and <b>feel</b>, you have two choices. "I saw her <b>cross</b> the road" means I saw everything, from beginning to end. "I saw her <b>crossing</b> the road" means I saw a part of it.',
  'My mother made me ___ the plates. (to wash/wash)', 'My mother made me {wash} the plates.'),
 ('The same verb, two meanings', 'With these verbs, both forms are correct, but the meaning changes.',
  table(['With "to"', 'With -ing'], [('He stopped {to smoke}. (He paused so that he could smoke.)', 'He stopped {smoking}. (He gave it up.)'), ('Remember {to lock} the door. (Don\'t forget.)', 'I remember {locking} the door. (I have it in my mind.)'), ('I regret {to tell} you that you failed. (I am sorry, but I have bad news.)', 'I regret {telling} him. (I am sorry that I did it.)'), ('Try {to open} it. (Make an effort.)', 'Try {opening} it with a knife. (Test this way.)')]),
  '', 'I forgot ___ the gate, so the goats ran out. (to close/closing)', 'I forgot {to close} the gate. I didn\'t close it.'),
 ('A verb that describes', 'Two forms of the verb can work like adjectives. Books call them <b>participles</b>.',
  [('e', 'a [crying] baby {The baby is doing the action.}'), ('e', 'a [broken] chair {The chair received the action.}'), ('e', '[Having eaten], he slept. {First he ate. Then he slept.}')],
  'How do you separate a participle from a gerund? "A <b>sleeping</b> child" is a child that is sleeping: participle. "A <b>sleeping</b> bag" is a bag <b>for</b> sleeping: gerund.',
  'In "Swimming is good for you", is "swimming" a gerund or a participle?', 'A {gerund}. It is the subject, so it is working as a noun.')])]
IRR = [('bite', 'bit', 'bitten'), ('blow', 'blew', 'blown'), ('draw', 'drew', 'drawn'), ('eat', 'ate', 'eaten'), ('feel', 'felt', 'felt'), ('fly', 'flew', 'flown'), ('forget', 'forgot', 'forgotten'), ('freeze', 'froze', 'frozen'), ('give', 'gave', 'given'), ('grow', 'grew', 'grown'), ('hide', 'hid', 'hidden'), ('keep', 'kept', 'kept'), ('know', 'knew', 'known'), ('leave', 'left', 'left'), ('lose', 'lost', 'lost'), ('ride', 'rode', 'ridden'), ('see', 'saw', 'seen'), ('seek', 'sought', 'sought'), ('shake', 'shook', 'shaken'), ('speak', 'spoke', 'spoken'), ('spend', 'spent', 'spent'), ('swear', 'swore', 'sworn'), ('take', 'took', 'taken'), ('throw', 'threw', 'thrown'), ('wake', 'woke', 'woken'), ('weave', 'wove', 'woven')]
BODY = (
 sec('Why are verbs important?', 'Say this: <b>The boy the ball.</b> What is wrong? You don\'t know what happened. Did he kick it? Did he steal it? Now add one word: <b>The boy kicked the ball.</b> Everything is clear.', 'That one word is the <b>verb</b>. On this page, you will learn how verbs change, how their helpers work, and how to turn a sentence around with the <b>passive voice</b>.',
  'For the time of the verb (past, present and future), read our <a href="/quizzes/study-notes/english/tenses/">Tenses note</a>. For he go<b>es</b> and they go, read our <a href="/quizzes/study-notes/english/concord/">Concord note</a>.',
  turn('Find the verbs: "She opened the door and smiled."', '{Opened} and {smiled}.'))
 + sec('Four questions to ask', steps([('What stands before the gap?', '"Has" needs the third form. "Will" needs the simple verb. "To" can need either one, so be careful.'), ('Does the subject do it or receive it?', 'If it receives it, you need the passive.'), ('Is there an object?', 'This separates rise and raise, lie and lay.'), ('What does this verb like after it?', 'Some like "to". Some like -ing. Some like nothing.')]))
 + sec(f'{count(IDEAS)} ideas that will help you', "Don't try to finish everything today. Read one idea, answer the question under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec(f'{len(IRR)} more verbs to practise', 'Cover the last two columns with your hand. Say the two missing forms aloud, then check.', table(['Today', 'Yesterday', 'I have ...'], [(a, f'{{{b}}}', f'{{{c}}}') for a, b, c in IRR]))
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one aloud.', table(['Wrong', 'Correct'], [('~I have ate.~', 'I have {eaten}.'), ('~He was beat by the boys.~', 'He was {beaten} by the boys.'), ('~She didn\'t went.~', 'She didn\'t {go}.'), ('~I look forward to meet you.~', 'I look forward to {meeting} you.'), ('~You had better to go.~', 'You had better {go}.'), ('~She is been punished.~', 'She {has been} punished.'), ('~The sun has raised.~', 'The sun has {risen}.'), ('~He should of come.~', 'He should {have} come.'), ('~The meeting was hold yesterday.~', 'The meeting was {held} yesterday.'), ('~I suggested to go.~', 'I suggested {going}.')]))
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('The new road ___ by the governor last week.<br>A.&nbsp;opened &nbsp; B.&nbsp;was opened<br>C.&nbsp;has opened &nbsp; D.&nbsp;is opening', ['Can a road open itself? No. "By the governor" shows who did it.', 'So I need the passive. "Last week" is in the past, so I need "was".', 'The answer is B, {was opened}.']),
  ('Change to passive: "The cook is preparing the food."<br>A.&nbsp;The food is prepared by the cook.<br>B.&nbsp;The food was being prepared by the cook.<br>C.&nbsp;The food is being prepared by the cook.<br>D.&nbsp;The food has been prepared by the cook.', ['The active has "is preparing". There is -ing, so the passive needs "being".', '"Is" is in the present, so it stays "is".', 'The answer is C, {is being prepared}.']),
  ('He has ___ his leg twice.<br>A.&nbsp;break &nbsp; B.&nbsp;broke &nbsp; C.&nbsp;broken &nbsp; D.&nbsp;breaking', ['"Has" stands before the gap.', 'After "has", I need the third form: break, broke, broken.', 'The answer is C, {broken}.']),
  ('She avoided ___ to her neighbours.<br>A.&nbsp;to talk &nbsp; B.&nbsp;talk &nbsp; C.&nbsp;talked &nbsp; D.&nbsp;talking', ['"Avoid" is in the list that takes -ing.', 'The answer is D, {talking}.']),
  ('The patient has ___ in bed for three days.<br>A.&nbsp;laid &nbsp; B.&nbsp;lain &nbsp; C.&nbsp;lied &nbsp; D.&nbsp;lay', ['The meaning is "rest". Lay <b>what</b>? Nothing. So it is lie, lay, lain.', '"Has" needs the third form.', 'The answer is B, {lain}.']),
  ('The boy was made ___ the truth.<br>A.&nbsp;tell &nbsp; B.&nbsp;telling &nbsp; C.&nbsp;to tell &nbsp; D.&nbsp;told', ['In the active, we say "They made the boy tell". There is no "to".', 'But this is passive: "was made". In the passive, "to" comes back.', 'The answer is C, {to tell}.']),
  ('You ___ bring food. We have enough for everybody.<br>A.&nbsp;mustn\'t &nbsp; B.&nbsp;needn\'t<br>C.&nbsp;can\'t &nbsp; D.&nbsp;shouldn\'t have', ['There is enough food. So bringing food is not necessary.', '"Mustn\'t" means that it is forbidden. Nobody is forbidding it.', 'The answer is B, {needn\'t}.']),
  ('I am used to ___ up early.<br>A.&nbsp;wake &nbsp; B.&nbsp;woke &nbsp; C.&nbsp;waking &nbsp; D.&nbsp;be waking', ['I see "am used to". It means "familiar with".', 'Here "to" is a preposition, so the next verb takes -ing.', 'The answer is C, {waking}.'])]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('Last night, our shop was (broken*/broke) into. Two phones and some money were (stolen*/stole). My father decided (to call*/calling) the police. "Nothing must be (touched*/touch)," they warned us. I saw something that had (fallen*/fell) near the door. It was a school ID card! The boy was (arrested*/arrest) the same day. At first, he denied (taking*/to take) the phones. Then his mother made him (tell*/to tell) the truth. He should (have*/of) known that a small card can (speak*/spoke).'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['If you see', 'Use'], [('has, have, had', 'the third form'), ('did, didn\'t', 'the simple verb'), ('can, will, must, should', 'the simple verb'), ('the subject receives it', 'be + the third form'), ('is + -ing in the active', 'is being + the third form'), ('has in the active', 'has been + the third form'), ('enjoy, avoid, deny, suggest', '-ing'), ('want, decide, refuse, hope', 'to + verb'), ('let, make, had better', 'the simple verb'), ('was made', 'to + verb'), ('look forward to, used to (familiar)', '-ing'), ('rise, lie', 'no object'), ('raise, lay', 'an object')], 'sum')))
_q = asker(104)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('The thief ___ by the crowd yesterday.', 'was caught', 'caught/is caught/has caught', 'The thief received the action, and "yesterday" is in the past.'),
 q('Our house ___ at the moment, so we are living with my aunt.', 'is being painted', 'is painting/has painted/was painted', 'The painting is going on now, and the house receives it.'),
 q('The letters ___ already.', 'have been posted', 'have posted/are posting/has been posted', 'Letters can\'t post themselves. "Letters" are many, so use "have".'),
 q('Passive of "Somebody will repair the bus":', 'The bus will be repaired.', 'The bus will repair./The bus is repaired./The bus would be repaired.', '"Will repair" becomes "will be repaired".'),
 q('Passive of "They were beating the drum":', 'The drum was being beaten.', 'The drum was beaten./The drum is being beaten./The drum had been beaten.', 'The active has -ing, so the passive has "being".'),
 q('Active of "The song was written by Ada":', 'Ada wrote the song.', 'Ada has written the song./Ada writes the song./Ada was writing the song.', '"Was written" is in the past simple, so the active is "wrote".'),
 q('Which sentence is in the passive voice?', 'The food was eaten by the goats.', 'The goats ate the food./The goats were eating./The goats have eaten the food.', 'It has "be" and the third form, and the food receives the action.'),
 q('Which sentence is correct?', 'The accident happened at noon.', 'The accident was happened at noon./The accident was happen at noon./The accident has been happened at noon.', '"Happen" has no object, so it has no passive.'),
 q('The prisoner was made ___ the floor.', 'to sweep', 'sweep/sweeping/swept', 'In the passive, "made" takes "to".'),
 q('I was ___ a prize for good behaviour.', 'given', 'gave/give/giving', 'After "was", the passive needs the third form.'),
 q('She has ___ the national anthem many times.', 'sung', 'sang/sing/singed', 'Sing, sang, sung. After "has", use the third form.'),
 q('The river has ___ its banks.', 'burst', 'bursted/bursten/bursts', 'All three forms are the same: burst.'),
 q('My shirt is ___.', 'torn', 'tore/teared/tear', 'Tear, tore, torn.'),
 q('The bell has ___.', 'rung', 'rang/ringed/ring', 'Ring, rang, rung.'),
 q('He ___ on the mat and slept an hour ago.', 'lay', 'laid/lied/lain', 'To rest: lie, lay, lain. It is in the past, and there is no object.'),
 q('Please ___ the books on the table.', 'lay', 'lie/lain/lied', 'Lay what? The books. So use "lay".'),
 q('The government has ___ the price of fuel.', 'raised', 'risen/rose/rised', 'Raised what? The price. There is an object.'),
 q('The sun ___ at six this morning.', 'rose', 'raised/rised/risen', 'There is no object, and it is in the past: rise, rose.'),
 q('The murderer was ___ at dawn.', 'hanged', 'hung/hang/hanging', 'A person is hanged. A picture is hung.'),
 q('We enjoyed ___ at the party.', 'dancing', 'to dance/dance/danced', '"Enjoy" takes -ing.'),
 q('He refused ___ for the damage.', 'to pay', 'paying/pay/paid', '"Refuse" takes "to".'),
 q('You had better ___ now.', 'leave', 'to leave/leaving/left', 'After "had better", use the simple verb.'),
 q('Let the children ___ outside.', 'play', 'to play/playing/played', 'After "let", use the simple verb.'),
 q('I look forward to ___ your reply.', 'receiving', 'receive/received/have received', 'Here "to" is a preposition, so use -ing.'),
 q('It is no use ___ over the past.', 'crying', 'to cry/cry/cried', '"It is no use" takes -ing.'),
 q('Would you mind ___ your voice?', 'lowering', 'to lower/lower/lowered', '"Mind" takes -ing.'),
 q('He stopped ___ two years ago, and now he is healthy.', 'smoking', 'to smoke/smoke/smoked', 'He gave it up, so use -ing.'),
 q('Remember ___ the gate before you sleep.', 'to lock', 'locking/lock/locked', 'It means "don\'t forget to do it".'),
 q('You ___ park here. The sign says "No parking".', 'mustn\'t', 'needn\'t/don\'t have to/may', 'It is forbidden.'),
 q('You ___ pay now. You can pay next week.', 'don\'t have to', 'mustn\'t/can\'t/shouldn\'t have', 'It is not necessary now.'),
 q('Her phone is ringing, but she isn\'t answering. She ___ be asleep.', 'must', 'can/should have/would', 'I am almost sure. That is "must".'),
 q('You ___ told me earlier. Now it is too late.', 'should have', 'should/should of/must', 'It was right, but you didn\'t do it. Write "have", not "of".'),
 q('Which sentence is correct?', 'I know the answer.', 'I am knowing the answer./I am know the answer./I knowing the answer.', '"Know" shows a state, so it doesn\'t take -ing.'),
 q('In "She has been cooking", the main verb is', 'cooking', 'has/been/has been', 'The last verb is the main one. The others are helping it.'),
 q('In which sentence is the verb transitive?', 'Musa broke the chair.', 'Musa slept./Musa arrived late./Musa laughed loudly.', 'Broke what? The chair. There is an object.'),
 q('In "a <b>broken</b> bottle", the word in bold is a', 'past participle', 'gerund/modal verb/preposition', 'It is the third form of "break", and it describes the bottle.'),
 q('In "<b>Reading</b> opens your mind", the word in bold is a', 'gerund', 'present participle/modal verb/past participle', 'It is the subject, so it is working as a noun.'),
 q('"Did Ali break the glass?" In the passive:', 'Was the glass broken by Ali?', 'Did the glass broken by Ali?/Is the glass broken by Ali?/Was the glass broke by Ali?', 'Keep it a question. "Did break" becomes "was broken".'),
 q('English ___ in many countries.', 'is spoken', 'speaks/is speaking/spoke', 'English receives the action. People speak it.'),
 q('The meeting was ___ in the town hall.', 'held', 'hold/holded/holding', 'Hold, held, held.'),
]
