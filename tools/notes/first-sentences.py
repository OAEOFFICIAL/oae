"""First sentences for beginners. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, rules, sec, steps, story, table, turn
NAME, OLD = 'Your first sentences', 'a-an-and-plurals your-first-sentences be-have-and-do asking-questions capital-letters'
STYLE = ' for beginners'
TITLE = 'Your first English sentences: simple notes and 40 questions'
DESC = 'Learn to make English sentences from the beginning: a and an, one and many, be, have and do, questions and capital letters, in very simple English, with 40 easy questions.'
LEAD = 'You can read words. Now let us put them together and <b>say something</b>. By the end of this page, you will make your own sentences and ask questions.'
NEXT = '<a href="/quizzes/study-notes/english/nouns-pronouns-and-articles/">Next: Nouns, pronouns and articles</a>'
HERO = '''<div class="play mk2"><p>Choose one from each line and make a sentence.</p><div class="row" id="ra"></div><div class="row" id="rb"></div><div class="row" id="rc"></div><p class="out" id="ot" aria-live="polite"></p><p class="say" id="os"></p></div>
<style>.top h1{font-size:clamp(2.6rem,13vw,5.4rem)}.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.row button{min-height:46px;padding:0 15px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700}.row [aria-pressed=true]{background:var(--g);color:#fff}.mk2 .out{font:800 clamp(1.5rem,7vw,2.3rem)/1.25 Archivo,sans-serif;letter-spacing:-.02em;background:var(--soft);border-radius:10px;padding:18px 16px;margin:18px 0 0!important;min-height:3.6em}.mk2 .out b{color:var(--g)}.mk2 .say{min-height:3.4em;margin-top:12px}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),S=['Ada','The boys','I'],V=[['eat','eats'],['like','likes'],['buy','buys']],O=['rice','mangoes','bread'],p=[0,0,0];
const show=()=>{const one=p[0]===0;$('ot').innerHTML=S[p[0]]+' <b>'+V[p[1]][one?1:0]+'</b> '+O[p[2]]+'.';$('os').textContent=one?'Ada is one person, so the verb takes S.':p[0]===1?'The boys are many, so the verb has no S.':'"I" never takes S.'};
[['ra',S],['rb',V.map(x=>x[0])],['rc',O]].forEach(([r,l],k)=>l.forEach((t,i)=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-pressed',i===0);b.onclick=()=>{p[k]=i;[...$(r).children].forEach((x,j)=>x.setAttribute('aria-pressed',j===i));show()};$(r).append(b)}));show();
}</script>'''
IDEAS = [('One and many', [
 ('A and an', 'When you talk about <b>one</b> thing, put "a" or "an" before it. Use <b>an</b> when the next word begins with a vowel sound: a, e, i, o, u. Use <b>a</b> with the others.',
  table(['a', 'an'], [('{a} book', '{an} egg'), ('{a} goat', '{an} orange'), ('{a} school', '{an} umbrella')]),
  'Listen to the sound, not the letter. In "hour", the H is silent, so we say "<b>an</b> hour". "University" begins like "you", so we say "<b>a</b> university".',
  '___ apple and ___ banana', '{An} apple and {a} banana.'),
 ('From one to many', 'For most words, just add <b>S</b>.',
  table(['One', 'Many', 'What we did'], [('a book', 'two {books}', 'add S'), ('a bus', 'two {buses}', 'add ES after s, sh, ch, x'), ('a baby', 'two {babies}', 'Y changes to IES'), ('a boy', 'two {boys}', 'vowel + Y: add only S'), ('a knife', 'two {knives}', 'FE changes to VES')]),
  'Some words don\'t like S. They change in their own way: man, <b>men</b>; woman, <b>women</b>; child, <b>children</b>; foot, <b>feet</b>; tooth, <b>teeth</b>.',
  'One child, three ___.', 'Three {children}. Not "childs", and not "childrens".'),
 ('This, that, these, those', 'Use <b>this</b> for one thing near you. Use <b>these</b> for many things near you. Use <b>that</b> and <b>those</b> for things that are far.',
  [('e', '{This} is my pen. (near, one)'), ('e', '{These} are my pens. (near, many)'), ('e', '{That} is my house. (far, one)'), ('e', '{Those} are my goats. (far, many)')],
  '', 'You are holding two mangoes. Say: "___ are my mangoes."', '{These} are my mangoes.')]),
('Making a sentence', [
 ('The two parts of a sentence', 'A sentence needs two parts. First, <b>who or what</b>? Second, <b>what about it</b>?',
  table(['Who or what?', 'What about it?'], [('Ada', 'sings.'), ('The boy', 'kicked the ball.'), ('My mother', 'is a teacher.')]),
  'A sentence is like a car. The first part is the driver. The verb is the engine. Without one of them, the car will not move.',
  [('w', 'The tall man in the blue shirt.'), ('r', 'The tall man in the blue shirt {laughed}.')],
  'Is this a sentence? "My big brother."', '{No}. What about him? Add something: My big brother {is asleep}.'),
 ('Put the words in order', 'In English, the order is very important. Say the person first, then the action, then the thing.',
  [('r', '{Musa eats rice.}'), ('w', 'Rice eats Musa. (Now the rice is eating Musa!)'), ('w', 'Eats Musa rice.')],
  '', 'Put these in order: (football, play, we)', '{We play football.}'),
 ('Start big, end with a stop', 'Every sentence starts with a <b>capital letter</b>. It ends with a <b>full stop</b> (.), a <b>question mark</b> (?) or an <b>exclamation mark</b> (!).',
  [('w', 'the dog is sleeping'), ('r', '{T}he dog is sleeping{.}')],
  '', 'Correct this: my name is obi', '{M}y name is {O}bi{.}'),
 ('When to use a capital letter', 'Use a big letter for these:',
  table(['Use it for', 'Example'], [('the first word', '{T}he bus is here.'), ('the word "I", everywhere', 'Ada and {I} are friends.'), ('names of people and places', '{T}unde, {L}agos, {N}igeria'), ('days and months', '{M}onday, {J}une'), ('languages', '{E}nglish, {H}ausa')]),
  'Never write "i" alone with a small letter when you mean yourself. It is always "<b>I</b>".',
  'Correct this: on friday, i will go to kano.', '{O}n {F}riday, {I} will go to {K}ano.')]),
('Be, have and do', [
 ('Am, is, are', 'These three are the same verb: <b>be</b>. You choose one by looking at the person.',
  table(['Person', 'Now', 'Yesterday'], [('I', '{am}', '{was}'), ('you, we, they', '{are}', '{were}'), ('he, she, it', '{is}', '{was}')]),
  [('r', 'I {am} hungry.'), ('r', 'She {is} my sister.'), ('r', 'They {are} in the house.'), ('w', 'I is hungry.')],
  'We ___ ready. (is/are)', 'We {are} ready.'),
 ('Have and has', 'Use it to show what belongs to somebody.',
  table(['Person', 'Now', 'Yesterday'], [('I, you, we, they', '{have}', '{had}'), ('he, she, it', '{has}', '{had}')]),
  [('r', 'I {have} a bag.'), ('r', 'He {has} a bag.'), ('w', 'He have a bag.')],
  'My father ___ a car. (have/has)', 'My father {has} a car. My father is "he".'),
 ('The S on the verb', 'With <b>he, she, it</b> or one name, the verb takes <b>S</b> when we talk about every day.',
  table(['No S', 'With S'], [('I sing.', 'She sing{s}.'), ('You sing.', 'Ada sing{s}.'), ('They sing.', 'The bird sing{s}.')]),
  '', 'My sister ___ rice every day. (cook/cooks)', 'My sister {cooks} rice. She is one person.'),
 ('How to say no', 'With <b>am, is, are</b>, just add "not".',
  [('e', 'She is ready. She is {not} ready.')],
  'With other verbs, bring <b>don\'t</b>, <b>doesn\'t</b> or <b>didn\'t</b>. Then the main verb becomes simple again.',
  [('e', 'I like yam. I {don\'t like} yam.'), ('e', 'He likes yam. He {doesn\'t like} yam.'), ('e', 'She went. She {didn\'t go}.'), ('w', 'He doesn\'t likes yam.'), ('w', 'She didn\'t went.')],
  'Think of it like this. "Doesn\'t" has already taken the S. So "like" doesn\'t need it again.',
  'Say no: "She eats meat."', 'She {doesn\'t eat} meat.')]),
('Asking questions', [
 ('Questions with yes or no', 'With <b>am, is, are, can</b> and <b>will</b>, move that word to the front.',
  [('e', 'She is ready. {Is she} ready?'), ('e', 'They can swim. {Can they} swim?')],
  'If there is none of them, bring <b>do, does</b> or <b>did</b>.',
  [('e', 'You like rice. {Do you} like rice?'), ('e', 'He plays football. {Does he} play football?'), ('e', 'They came. {Did they} come?')],
  'Make a question: "He lives here."', '{Does he live} here? The S has moved to "does".'),
 ('Questions with who, what, where', 'These words ask for news, not for yes or no.',
  table(['Word', 'It asks about', 'Example'], [('{who}', 'a person', 'Who is that?'), ('{what}', 'a thing', 'What is this?'), ('{where}', 'a place', 'Where do you live?'), ('{when}', 'a time', 'When is the party?'), ('{why}', 'a reason', 'Why are you sad?'), ('{how}', 'the way', 'How did you do it?'), ('{whose}', 'the owner', 'Whose bag is this?')]),
  [('w', 'Where you are going?'), ('r', 'Where {are you} going?'), ('w', 'Why you are crying?'), ('r', 'Why {are you} crying?')],
  'Correct this: "What you want?"', 'What {do you want}?'),
 ('How to answer', 'Give a short answer first. Use the same helping word that is in the question.',
  table(['Question', 'Yes', 'No'], [('Are you ready?', 'Yes, I am.', 'No, I\'m not.'), ('Do you like rice?', 'Yes, I do.', 'No, I don\'t.'), ('Can he swim?', 'Yes, he can.', 'No, he can\'t.'), ('Did they come?', 'Yes, they did.', 'No, they didn\'t.')]),
  '', '"Does she have a phone?" She has one. What is the short answer?', '{Yes, she does.}')])]
BODY = (
 sec('You can do this', 'A baby says "water". Later, the child says "want water". Then one day, the child says "I want some water". You will grow in the same way, but faster.',
  'Start with small sentences. They are not childish. Even big writers use them. "I came. I saw. I won." Three small sentences, and the whole world remembers them!', turn('Say one thing about yourself. Start with "I am".', 'Examples: "{I am a student.}" "{I am from Jos.}"'))
 + sec('Three steps to make a sentence', steps([('Who?', 'Start with a person or a thing: My mother'), ('Does what?', 'Add a verb: My mother sells'), ('What, or where?', 'Finish it: My mother sells bread.')]))
 + sec(f'{count(IDEAS)} small lessons', "Take one or two a day. Read, answer, then write three sentences of your own.", rules(IDEAS), id='ideas')
 + sec('Sentences you can use today', 'Read them aloud. Tap to hear them.', '<p class="voice">Your browser cannot speak these words. Try Chrome, or ask a friend to read them to you.</p>', '<p>' + ' '.join(f'<button type="button" class="hear" data-t="{x}">{x}</button>' for x in ['Good morning.', 'How are you?', 'I am fine, thank you.', 'What is your name?', 'My name is Ada.', 'Where do you live?', 'I live in Ibadan.', 'How much is this?', 'It is too expensive.', 'Please help me.', 'I don\'t understand.', 'Please say it again.', 'I am learning English.', 'See you tomorrow.']) + '</p>')
 + sec('Write about yourself', 'Copy this, and put your own words in the gaps.', '<div class="paper"><p>My name is ________. I am ________ years old. I live in ________ with my ________. I have ________ brothers and ________ sisters. My favourite food is ________. I don\'t like ________. In the morning, I ________. I want to be a ________.</p></div>', 'Read it to somebody. You have just written your first composition!')
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one aloud.', table(['Wrong', 'Correct'], [('~She have a phone.~', 'She {has} a phone.'), ('~He don\'t know.~', 'He {doesn\'t} know.'), ('~They is here.~', 'They {are} here.'), ('~I am have a dog.~', 'I {have} a dog.'), ('~Where you are going?~', 'Where {are you} going?'), ('~Did you ate?~', 'Did you {eat}?'), ('~two childs~', 'two {children}'), ('~a egg~', '{an} egg')]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('My name (is*/are) Bayo. I (have*/has) one sister. Her name is Simi, and she (likes*/like) to sing. We (live*/lives) in a small house. Our mother has (an*/a) old car. Every morning, the car (doesn\'t*/don\'t) start. We push it, and the (children*/childs) in the street laugh. "Why (are you*/you are) laughing?" my sister asks them.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again tomorrow.', table(['Person', 'Be', 'Have', 'Do', 'Other verbs'], [('I', 'am', 'have', 'do', 'eat'), ('you, we, they', 'are', 'have', 'do', 'eat'), ('he, she, it', 'is', 'has', 'does', 'eats')], 'sum'), 'If you remember only one table on this page, remember this one.'))
_q = asker(210)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('She ate ___ orange.', 'an', 'a/two/many', '"Orange" begins with a vowel sound.'),
 q('He is ___ tall boy.', 'a', 'an/two/am', '"Tall" begins with T, a consonant sound.'),
 q('I waited for ___ hour.', 'an', 'a/two/some', 'The H is silent.'),
 q('One box, two ___.', 'boxes', 'boxs/boxies/box', 'After X, add ES.'),
 q('One baby, three ___.', 'babies', 'babys/babyes/babis', 'Y changes to IES.'),
 q('One boy, four ___.', 'boys', 'boies/boyes/boy', 'There is a vowel before the Y, so just add S.'),
 q('One man, five ___.', 'men', 'mans/mens/manes', '"Man" changes inside.'),
 q('One tooth, many ___.', 'teeth', 'tooths/teeths/toothes', '"Tooth" changes inside.'),
 q('One knife, two ___.', 'knives', 'knifes/knifs/knive', 'FE changes to VES.'),
 q('___ are my shoes. (I am holding them.)', 'These', 'This/That/Those', 'They are many, and they are near.'),
 q('___ is my house over there.', 'That', 'These/Those/This', 'It is one, and it is far.'),
 q('Which one is a full sentence?', 'The dog barked.', 'The big dog./Under the bed./My old black dog.', 'It tells us who, and what happened.'),
 q('Put these in order: (tea, drinks, Ada)', 'Ada drinks tea.', 'Tea drinks Ada./Drinks Ada tea./Ada tea drinks.', 'Person, action, thing.'),
 q('Which one is written correctly?', 'My name is Sani.', 'my name is Sani./My name is sani./My name is Sani', 'It begins with a capital letter, the name has a capital letter, and it ends with a full stop.'),
 q('Which one is written correctly?', 'Ada and I went home.', 'Ada and i went home./ada and I went home./Ada And I went home', '"I" is always big.'),
 q('Which one needs a capital letter?', 'nigeria', 'table/water/house', 'It is the name of a country.'),
 q('I ___ a student.', 'am', 'is/are/be', 'I am.'),
 q('They ___ in the garden.', 'are', 'is/am/was', 'They are.'),
 q('My sister ___ tall.', 'is', 'are/am/be', 'My sister is "she". She is.'),
 q('We ___ at school yesterday.', 'were', 'was/are/is', 'Yesterday: we were.'),
 q('He ___ two dogs.', 'has', 'have/is/are', 'He has.'),
 q('I ___ a new book.', 'have', 'has/am/is', 'I have.'),
 q('My mother ___ bread.', 'sells', 'sell/selling/are sell', 'My mother is one person, so the verb takes S.'),
 q('The boys ___ football every day.', 'play', 'plays/playing/is play', 'They are many, so there is no S.'),
 q('She is ___ ready.', 'not', 'no/don\'t/doesn\'t', 'With "is", just add "not".'),
 q('I ___ like beans.', 'don\'t', 'doesn\'t/am not/isn\'t', 'With "I", use "don\'t".'),
 q('He ___ like beans.', 'doesn\'t', 'don\'t/isn\'t/aren\'t', 'With "he", use "doesn\'t".'),
 q('She didn\'t ___ to school.', 'go', 'went/goes/gone', 'After "didn\'t", the verb is simple.'),
 q('___ you ready?', 'Are', 'Is/Do/Does', 'You are. Are you?'),
 q('___ he play football?', 'Does', 'Do/Is/Are', 'With "he", use "does".'),
 q('___ they come yesterday?', 'Did', 'Do/Does/Are', '"Yesterday" needs "did".'),
 q('___ is your name?', 'What', 'Who/Where/When', 'You are asking for a name, not a person or a place.'),
 q('___ do you live? I live in Kano.', 'Where', 'When/Who/Why', 'The answer is a place.'),
 q('___ is that man? He is my uncle.', 'Who', 'What/Where/When', 'The answer is a person.'),
 q('___ are you late? Because the bus broke down.', 'Why', 'Who/Where/What', 'The answer begins with "because".'),
 q('Which question is correct?', 'Where are you going?', 'Where you are going?/Where you going?/Where going are you?', '"Are" comes before "you".'),
 q('Which question is correct?', 'Does she like tea?', 'Does she likes tea?/Do she like tea?/She likes tea does?', '"Does" has already taken the S.'),
 q('"Can you swim?" You can. What is the short answer?', 'Yes, I can.', 'Yes, I do./Yes, I am./Yes, can.', 'Use the same helping word: can.'),
 q('"Do you like rice?" You don\'t. What is the short answer?', 'No, I don\'t.', 'No, I am not./No, I can\'t./No, I doesn\'t.', 'Use the same helping word: do.'),
 q('Which sentence is correct?', 'My father is a driver.', 'My father are a driver./My father a driver is./My father is driver a.', 'My father is "he". He is.'),
]
