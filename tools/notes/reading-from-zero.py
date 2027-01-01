"""Letters, sounds and numbers for beginners. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import W, asker, count, ex, rules, sec, steps, story, table, turn
NAME, OLD = 'Reading from zero', 'the-alphabet-vowels-and-consonants sounding-out-words-phonics numbers-days-and-months'
STYLE = ' for beginners'
TITLE = 'Learn to read English from zero: letters, sounds, numbers and 30 questions'
DESC = 'Learn the alphabet, letter sounds, phonics, numbers, days and months in very simple English. Tap the words to hear them, then answer 30 easy questions. For beginners of any age.'
LEAD = 'This page is for a person who is <b>starting from the beginning</b>. Go slowly. Tap the words and listen. Nobody is too old to learn.'
NEXT = '<a href="/quizzes/study-notes/english/first-sentences/">Next: Your first sentences</a>'
V = '<p class="voice">Your browser cannot speak these words. Try Chrome, or ask a friend to read them to you.</p>'
HERO = '''<div class="play mg"><p>Tap the letter E and see its magic.</p><div class="mw"><span id="m1">cap</span><button type="button" id="me" aria-label="Add the letter E">e</button></div><p class="say" id="ms" aria-live="polite"></p><div class="opts"><button type="button" class="hear" id="mh" data-t="cap">Listen</button><button type="button" id="mn">Next word</button></div></div>
<style>.top h1{font-size:clamp(2.7rem,13.6vw,5.6rem)}.mw{display:flex;align-items:center;justify-content:center;gap:6px;min-height:130px;background:var(--soft);border-radius:10px;margin:14px 0;font:800 clamp(3.4rem,18vw,5.4rem)/1 Archivo,sans-serif;letter-spacing:-.02em}.mw button{font:inherit;letter-spacing:inherit;border:0;background:var(--gold);border-radius:10px;padding:4px 14px 12px;transition:transform .5s cubic-bezier(.3,1.5,.5,1),background .3s}.mw button:not(.in){transform:translateX(26px) rotate(9deg)}.mw button.in{background:none;color:var(--g);padding:4px 0 12px}.mg .say{min-height:4.9em}.mg .opts{display:flex;flex-wrap:wrap;gap:10px;align-items:center}.mg .opts button{min-height:50px;margin:0;border-radius:8px;border:2px solid var(--g);padding:0 18px;font-weight:700;background:#fff}.big .hear{font-size:1.15rem}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);
const G=[['cap','A cap is for your head. The A has a short sound.','A cape is a cloth for your back. The A is long now. It says its own name.'],['kit','A kit is a set of things. The I has a short sound.','A kite flies in the sky. The I is long now.'],['hop','To hop is to jump on one leg. The O has a short sound.','To hope is to want something good. The O is long now.'],['cub','A cub is a baby lion. The U has a short sound.','A cube is a box with equal sides. The U is long now.'],['pin','A pin is small and sharp. The I has a short sound.','A pine is a tall tree. The I is long now.']];
let i=0,on=0;
const show=()=>{const g=G[i],w=g[0]+(on?'e':'');$('m1').textContent=g[0];$('me').className=on?'in':'';$('ms').textContent=g[1+on];$('mh').dataset.t=w;$('mh').setAttribute('aria-label','Hear '+w)};
$('me').onclick=()=>{on=1-on;show();if(window.oaeSay)window.oaeSay(G[i][0]+(on?'e':''),$('mh'))};$('mn').onclick=()=>{i=(i+1)%G.length;on=0;show()};show();
}</script>'''
ABC = [('A a', 'apple'), ('B b', 'ball'), ('C c', 'cat'), ('D d', 'dog'), ('E e', 'egg'), ('F f', 'fish'), ('G g', 'goat'), ('H h', 'hat'), ('I i', 'ink'), ('J j', 'jug'), ('K k', 'key'), ('L l', 'lamp'), ('M m', 'man'), ('N n', 'nose'), ('O o', 'orange'), ('P p', 'pen'), ('Q q', 'queen'), ('R r', 'rat'), ('S s', 'sun'), ('T t', 'tap'), ('U u', 'umbrella'), ('V v', 'van'), ('W w', 'water'), ('X x', 'box'), ('Y y', 'yam'), ('Z z', 'zebra')]
NUM = [('1', 'one', 'first'), ('2', 'two', 'second'), ('3', 'three', 'third'), ('4', 'four', 'fourth'), ('5', 'five', 'fifth'), ('6', 'six', 'sixth'), ('7', 'seven', 'seventh'), ('8', 'eight', 'eighth'), ('9', 'nine', 'ninth'), ('10', 'ten', 'tenth'), ('11', 'eleven', 'eleventh'), ('12', 'twelve', 'twelfth'), ('13', 'thirteen', 'thirteenth'), ('20', 'twenty', 'twentieth'), ('21', 'twenty-one', 'twenty-first'), ('40', 'forty', 'fortieth'), ('100', 'one hundred', 'hundredth'), ('1,000', 'one thousand', 'thousandth')]
IDEAS = [('Letters', [
 ('The 26 letters', 'English has <b>26 letters</b>. Each letter has two forms: a big one and a small one. We call the big one a <b>capital letter</b>.',
  'Say the letter. Then tap the word and listen.', table(['Letter', 'Word'], [(f'<b>{a}</b>', f'%{b}%') for a, b in ABC]),
  'The letter X is special. Very few words begin with it, so we put it at the end: box.',
  'How many letters are there in English?', '{26}.'),
 ('Vowels and consonants', 'Five letters are called <b>vowels</b>: <b>a, e, i, o, u</b>. The other 21 letters are called <b>consonants</b>.',
  'Why are vowels important? Almost every word needs one. Take the vowel out of "cat". You have "ct". Can you say it? No!',
  'The letter <b>Y</b> does two jobs. In "yam", it is a consonant. In "sky" and "happy", it sounds like a vowel.',
  'Find the vowels in "orange".', '{o}, {a} and {e}.'),
 ('A letter is not a sound', 'This surprises many people. One letter can make different sounds. Tap these four words, and listen to the letter A.',
  '<p class="chips">' + '%cat% %cake% %car% %call%' + '</p>',
  'It is the same letter, but you hear four different sounds. So English has 26 letters, but about 44 sounds. Think of a piano. It has a small number of keys, but it can play many songs.',
  'Is the A in "cat" the same as the A in "cake"?', '{No}. The first is short. The second is long.')]),
('How to read a new word', [
 ('Say it, join it, read it', 'When you see a new word, don\'t guess. Do this:',
  '<ol class="steps">' + ''.join(f'<li><div><b class="q">{a}</b>{b}</div></li>' for a, b in [('Say each sound.', 'c ... a ... t'), ('Join them slowly.', 'caaat'), ('Say it fast.', 'cat!')]) + '</ol>',
  'Now read these by yourself. Then tap them to check.', '%bat% %hen% %pig% %dog% %cup% %man% %bed% %sit% %top% %bus%',
  'What word is this? p ... e ... n', '{Pen}.'),
 ('Short vowels', 'In small words of three letters, the vowel is normally <b>short</b>. Tap and listen.',
  table(['Vowel', 'Words'], [('<b>a</b>', '%bag% %fan% %map%'), ('<b>e</b>', '%leg% %net% %red%'), ('<b>i</b>', '%bin% %lip% %six%'), ('<b>o</b>', '%box% %hot% %pot%'), ('<b>u</b>', '%cup% %mud% %sun%')]),
  '', 'Which word has the same vowel sound as "cup": mud or hot?', '{Mud}.'),
 ('The magic E', 'Put an E at the end of a small word, and something happens. The E keeps quiet, but it wakes up the vowel before it. The vowel becomes <b>long</b>. It says its own name.',
  table(['Without E', 'With E'], [('%cap%', '%cape%'), ('%tap%', '%tape%'), ('%bit%', '%bite%'), ('%kit%', '%kite%'), ('%not%', '%note%'), ('%hop%', '%hope%'), ('%cut%', '%cute%')]),
  'But a few words refuse to obey: %have% %give% %love% %come%. Learn them by heart.',
  'What does "pin" become when you add E?', '{Pine}.'),
 ('Two letters, one sound', 'Sometimes two letters hold hands and make one sound. Don\'t say them separately.',
  table(['Letters', 'Words'], [('<b>sh</b>', '%ship% %shop% %fish%'), ('<b>ch</b>', '%chair% %church% %chin%'), ('<b>th</b>', '%three% %thin% %bath%'), ('<b>th</b>', '%this% %that% %mother%'), ('<b>ph</b>', '%phone% %photo%'), ('<b>ck</b>', '%duck% %back%'), ('<b>ng</b>', '%sing% %ring%')]),
  'For "th", put your tongue between your teeth and blow. Don\'t say "tree" when you mean "three". Tap them and hear the difference: %tree% %three%.',
  'How many sounds are in "ship"?', '{Three}: sh, i, p. It has four letters but three sounds.'),
 ('Two vowels together', 'When two vowels stand together, they often make one long sound.',
  table(['Letters', 'Words'], [('<b>ee</b>', '%feet% %tree% %green%'), ('<b>ea</b>', '%tea% %eat% %read%'), ('<b>ai</b>', '%rain% %train%'), ('<b>ay</b>', '%day% %play%'), ('<b>oa</b>', '%boat% %goat%'), ('<b>oo</b>', '%food% %moon%'), ('<b>ou</b>', '%house% %out%'), ('<b>oy, oi</b>', '%boy% %oil%')]),
  'English is not always fair. "Book" and "good" have "oo", but the sound is short: %book% %good%.',
  'Which one has the same sound as "rain": day or dry?', '{Day}.'),
 ('Words to know by sight', 'You will see these words on every page. Don\'t break them into sounds. Learn to know them at once, like the face of your friend.',
  '<p class="chips">' + W('the was are you they said have what who where one two my your she he we come here there') + '</p>',
  'Write each one on a small paper. Show them to yourself every morning. In two weeks, you will read them without thinking.',
  'Tap "said" and listen. Does it sound like "paid"?', '{No}. It sounds like "sed".')]),
('Numbers, days and months', [
 ('Counting, and saying the position', 'There are two kinds of numbers. One kind tells us <b>how many</b>. The other kind tells us the <b>position</b>, like in a race.',
  table(['', 'How many', 'Position'], [(f'<b>{a}</b>', f'%{b}%', f'%{c}%') for a, b, c in NUM]),
  'Five spellings to watch: <b>fifth</b>, <b>eighth</b>, <b>ninth</b>, <b>twelfth</b> and <b>forty</b>. There is no U in "forty".',
  'Write 9th in words.', '{Ninth}. The E has gone.'),
 ('The days of the week', 'There are seven days. They always begin with a capital letter.',
  '<p class="chips">' + W('Sunday Monday Tuesday Wednesday Thursday Friday Saturday') + '</p>',
  '"Wednesday" is the hard one. We don\'t say the first D. We say "WENZ-day".',
  'Which day comes after Thursday?', '{Friday}.'),
 ('The months of the year', 'There are twelve months. They also begin with a capital letter.',
  '<p class="chips">' + W('January February March April May June July August September October November December') + '</p>',
  'Use <b>on</b> for a day: on Monday. Use <b>in</b> for a month or a year: in May, in 2027. Use <b>at</b> for a clock time: at seven o\'clock.',
  'Which month comes before March?', '{February}.')])]
BODY = (
 sec('Welcome', 'Maybe you are learning to read for the first time. Maybe you are helping a child or a parent. This page is for you. There is no hurry, and nobody is watching.',
  'Every professor and every doctor began with A, B, C. You will begin there too.', ex([('e', 'When you see a word with a small speaker, like this one: %hello%, tap it. Your phone will say it.')]), V,
  'Say it after the phone. Say it aloud, not in your mind.')
 + sec('How to use this page', steps([('Learn one small part each day.', 'Ten minutes is enough.'), ('Tap and repeat.', 'Say every word three times.'), ('Write it.', 'Your hand will help your eyes to remember.'), ('Come back tomorrow.', 'Read yesterday\'s part again before you start a new one.')]))
 + sec(f'{count(IDEAS)} small lessons', 'Start from number 1. Don\'t jump.', rules(IDEAS), id='ideas')
 + sec('Read your first story', 'Read it slowly, one word at a time. Tap a line to hear it.', '<p>' + ' '.join(f'<button type="button" class="hear" data-t="{x}">{x}</button>' for x in ['Ben has a red hat.', 'The hat is on his bed.', 'A cat sits on the hat.', 'Ben is not happy.', 'He picks up the cat.', 'The hat is flat!']) + '</p>', turn('Where was the hat?', 'It was {on his bed}.'), turn('Why was the hat flat?', 'The {cat sat on it}.'), 'You have just read a full story. Well done!')
 + sec('Choose the right word', 'Tap the correct one.', story('The five vowels are a, e, i, o and (u*/y). The word "ship" has (three*/four) sounds. "Hop" with a magic E becomes (hope*/hopp). The day after Monday is (Tuesday*/Thursday). The month after April is (May*/June). The word for 40 is (forty*/fourty). The word for 5th is (fifth*/fiveth). The word for 12 is (twelve*/twenty).'))
 + sec('The whole note in one table', 'Take a screenshot and read it again tomorrow.', table(['Point', 'Remember'], [('Letters', '26'), ('Vowels', 'a, e, i, o, u'), ('A new word', 'Say it, join it, read it.'), ('Magic E', 'cap, cape'), ('sh, ch, th, ph', 'two letters, one sound'), ('ee, ai, oa', 'two vowels, one long sound'), ('Days', '7, with a capital letter'), ('Months', '12, with a capital letter'), ('1st, 2nd, 3rd', 'first, second, third')], 'sum')))
_q = asker(199)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('How many letters are in the English alphabet?', '26', '5/21/44', 'There are 26 letters, from A to Z.'),
 q('Which one is a vowel?', 'e', 'b/t/m', 'The vowels are a, e, i, o, u.'),
 q('Which one is a consonant?', 'd', 'a/o/i', 'It is not a, e, i, o or u.'),
 q('Which letter comes after G?', 'H', 'F/J/I', 'E, F, G, H.'),
 q('Which letter comes before P?', 'O', 'Q/N/R', 'N, O, P.'),
 q('What is the small form of R?', 'r', 'n/p/t', 'R r.'),
 q('Which word begins with a vowel?', 'egg', 'book/table/fish', '"Egg" begins with E.'),
 q('What word is this? b ... a ... g', 'bag', 'big/bug/beg', 'Join the sounds: bag.'),
 q('What word is this? s ... u ... n', 'sun', 'son/sin/san', 'The letters are S, U, N.'),
 q('Add a magic E to "tap". What do you have?', 'tape', 'tapp/type/tope', 'The E wakes up the A.'),
 q('Which word has a long vowel?', 'kite', 'kit/sit/big', 'The magic E makes the I long.'),
 q('Which word begins with the same sound as "phone"?', 'fish', 'pen/hat/pot', '"Ph" sounds like F.'),
 q('Which two letters begin the word for something that you sit on?', 'ch', 'sh/th/ph', 'Chair.'),
 q('How many sounds are in "fish"?', 'three', 'four/two/five', 'f, i, sh.'),
 q('Which word has the same vowel sound as "feet"?', 'tea', 'bed/fit/cat', '"Ee" and "ea" can make the same long sound.'),
 q('Which word has the same vowel sound as "goat"?', 'boat', 'got/hot/book', 'Both have "oa".'),
 q('The number 8 in words is', 'eight', 'eigth/eit/ate', 'E-I-G-H-T.'),
 q('The number 40 in words is', 'forty', 'fourty/fourteen/forthy', 'There is no U in "forty".'),
 q('"3rd" in words is', 'third', 'three/thirteen/threeth', 'First, second, third.'),
 q('"9th" in words is', 'ninth', 'nineth/nine/ninteenth', 'The E goes away.'),
 q('"12th" in words is', 'twelfth', 'twelveth/twelf/twentieth', 'The V becomes F.'),
 q('How many days are in a week?', 'seven', 'five/ten/twelve', 'From Sunday to Saturday.'),
 q('Which day comes before Sunday?', 'Saturday', 'Monday/Friday/Tuesday', 'Friday, Saturday, Sunday.'),
 q('Which day is spelt correctly?', 'Wednesday', 'Wensday/Wednsday/Wenesday', 'We don\'t say the first D, but we write it.'),
 q('How many months are in a year?', 'twelve', 'ten/seven/twenty', 'From January to December.'),
 q('Which month is the last?', 'December', 'January/November/October', 'It is month number twelve.'),
 q('Which month comes after July?', 'August', 'June/September/May', 'June, July, August.'),
 q('Which one is written correctly?', 'Monday', 'monday/mOnday/MonDay', 'Only the first letter is a capital.'),
 q('"We rest ___ Sunday." Which word fits?', 'on', 'in/at/of', 'Use "on" for a day.'),
 q('"My birthday is ___ June." Which word fits?', 'in', 'on/at/to', 'Use "in" for a month.'),
]
