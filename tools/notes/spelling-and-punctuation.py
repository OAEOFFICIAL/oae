"""Spelling and punctuation. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, ex, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Spelling and punctuation', 'punctuation-marks spelling-rules homophones-and-confused-words'
TITLE = 'Spelling and punctuation: simple notes, a listening test and 40 questions'
DESC = 'Spelling and punctuation explained in very simple English for JAMB and WAEC students. Learn every mark and the main spelling rules, listen and spell 48 words, then answer 40 questions.'
LEAD = 'Two topics on one page. <b>Punctuation</b> means the small marks that help people to read your writing. <b>Spelling</b> means choosing the correct letters.'
NEXT = '<a href="/quizzes/study-notes/english/concord/">Next: Concord</a>'
HERO = '''<div class="play marks"><p>One small mark can change everything. Tap the button.</p><p class="sent" id="ms" aria-live="polite"></p><p class="what" id="mw"></p><div class="opts"><button type="button" id="mt"></button><button type="button" id="mn" class="nx">Next one</button></div></div>
<style>.top h1{font-size:clamp(2.3rem,11vw,5rem)}.marks .sent{font:800 clamp(1.7rem,8.4vw,2.7rem)/1.3 Archivo,sans-serif;letter-spacing:-.02em;margin:18px 0 10px!important;min-height:2.6em}.mk{display:inline-block;color:#a3211a;font-size:1.35em;line-height:.6}.mk.drop{animation:dr .55s cubic-bezier(.3,1.5,.5,1)}@keyframes dr{from{transform:translateY(-70px) rotate(-30deg);opacity:0}}.marks .what{font-weight:400!important;min-height:5em}.marks .opts{display:flex;flex-wrap:wrap;gap:10px}.marks .opts button{min-height:50px;padding:0 18px;border:2px solid var(--g);border-radius:8px;background:var(--g);color:#fff;font-weight:700}.marks .opts .nx{background:#fff;color:var(--deep)}.say3 .hear{margin:0}.say3 h4{font-weight:400}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),c=x=>'<span class="mk drop">'+x+'</span>';
const G=[["Let's eat Grandma!","Let's eat"+c(',')+" Grandma!",'Oh no! Somebody wants to eat Grandma.','Now we are calling Grandma to come and eat with us.','Add a comma','Remove the comma'],
['No more rice is coming.','No'+c(',')+' more rice is coming.','The rice has finished. Nobody will get any more.','Good news! Somebody thought it had finished, but there is more.','Add a comma','Remove the comma'],
['the boy'+c("'")+'s shoes','the boys'+c("'")+' shoes','One boy owns the shoes.','Two or more boys own the shoes.','Move the apostrophe','Move it back'],
['Ngozi is here.','Ngozi is here'+c('?'),'You are telling me that she has come.','You are surprised, and you are asking me.','Change the full stop','Change it back']];
let i=0,on=0;
const show=()=>{const g=G[i];$('ms').innerHTML=g[on];$('mw').textContent=g[2+on];$('mt').textContent=g[4+on]};
$('mt').onclick=()=>{on=1-on;show()};$('mn').onclick=()=>{i=(i+1)%G.length;on=0;show()};show();
}</script>'''
PUNC = [('Ending a sentence', [
 ('The full stop', 'A <b>full stop</b> (.) ends a statement. It tells the reader, "Stop here. This thought is complete." After it, the next word starts with a capital letter.',
  [('r', 'I am tired. I want to sleep.'), ('w', 'I am tired I want to sleep.'), ('w', 'I am tired, I want to sleep.')],
  'Look at the third line. Two complete thoughts cannot be joined with only a comma. Books call this mistake a <b>comma splice</b>. You can repair it in three ways: use a full stop, add a joining word (I am tired, <b>so</b> I want to sleep), or use a semicolon.',
  'Put the full stop: The bell rang the students went home', 'The bell rang{.} {T}he students went home{.}'),
 ('The question mark', 'A <b>question mark</b> (?) ends a direct question. If you are only <b>reporting</b> a question, use a full stop.',
  [('r', 'Where is my pen?'), ('r', 'She asked where her pen was.'), ('w', 'She asked where her pen was?'), ('r', 'I wonder where he is.')],
  'To test it, ask yourself, "Am I waiting for an answer from the person I am speaking to?" If yes, use a question mark.',
  'Which mark ends this? "He wants to know if you are ready"', 'A {full stop}. It is a report, not a direct question.'),
 ('The exclamation mark', 'An <b>exclamation mark</b> (!) shows a strong feeling: surprise, anger, joy or danger.',
  [('r', 'What a big snake!'), ('r', 'Stop!'), ('r', 'We won!')],
  'Use only one, and don\'t use it in every line. If everything is shouting, nothing is important. In a formal letter, you will hardly need it.',
  'Which one needs an exclamation mark: "Help, I am falling" or "The shop opens at eight"?', '"Help, I am falling{!}" It shows strong feeling.')]),
('The comma', [
 ('Commas in a list', 'Use a <b>comma</b> (,) to separate the things in a list. Before the last one, use "and".',
  [('r', 'I bought yams, rice, beans and garri.'), ('w', 'I bought yams rice beans and garri.'), ('w', 'I bought yams, and rice, and beans, and garri.')],
  'In British English, we usually don\'t put a comma before the last "and". American writers often do. Both are found in good books. Just choose one way and keep to it.',
  'Put the commas: She is tall dark brave and kind.', 'She is tall{,} dark{,} brave and kind.'),
 ('A comma after the beginning part', 'When a sentence begins with words like "when", "if", "although" or "after", put a comma at the end of that first part. The comma tells the reader, "The main part starts here."',
  [('r', 'When the rain stopped, we went out.'), ('r', 'If you are hungry, eat.'), ('r', 'However, nobody agreed.'), ('r', 'We went out when the rain stopped. (The main part comes first, so we don\'t need a comma.)')],
  '', 'Put the comma: Although he was sick he came to school.', 'Although he was sick{,} he came to school.'),
 ('Commas around extra information', 'Sometimes we add a little extra information in the middle. Put a comma before it and another one after it. They work like two hands that hold it.',
  [('r', 'My father, a retired soldier, wakes up early.'), ('r', 'Mr Bello, who lives next door, is a tailor.'), ('w', 'My father, a retired soldier wakes up early.')],
  'How can you test it? Lift the extra part out. "My father wakes up early." If the sentence is still complete, the commas are in the right place.',
  'Put the commas: Lagos the largest city in Nigeria is always busy.', 'Lagos{,} the largest city in Nigeria{,} is always busy.'),
 ('A comma when you call somebody', 'When you speak <b>to</b> a person and say the name, use a comma to separate the name.',
  [('r', 'Ada, come here.'), ('r', 'Come here, Ada.'), ('r', 'I know, sir, that I was wrong.')],
  'This is the comma that saved Grandma at the top of this page!',
  'Put the comma: Thank you Mummy.', 'Thank you{,} Mummy.'),
 ('Where a comma must not go', 'Don\'t put a comma between the subject and its verb, even when the subject is long.',
  [('w', 'The boys in my class, are noisy.'), ('r', 'The boys in my class are noisy.'), ('w', 'What he said, surprised us.'), ('r', 'What he said surprised us.')],
  'Some people put a comma everywhere they breathe. Don\'t follow your breath. Follow the sentence.',
  'Is this correct? "The woman who sells oranges, is my aunt."', '{No}. Remove the comma: The woman who sells oranges is my aunt.')]),
('The stronger stops', [
 ('The semicolon', 'A <b>semicolon</b> (;) is stronger than a comma but weaker than a full stop. Use it to join two complete sentences that are close in meaning.',
  [('r', 'Ada loves rice; her brother hates it.'), ('r', 'It was raining; however, we played.'), ('w', 'It was raining, however, we played.')],
  'Here is the test. Cover the semicolon. Can the left side stand alone? Can the right side stand alone? If both answers are yes, the semicolon is correct.',
  'You can also use it in a list when the items already have commas: "We visited Ikeja, Lagos<b>;</b> Bodija, Ibadan<b>;</b> and Wuse, Abuja."',
  'Comma or semicolon? "He read all night ___ he was ready."', 'A {semicolon}: He read all night; he was ready. Both sides can stand alone.'),
 ('The colon', 'A <b>colon</b> (:) says, "Look, here it comes." It introduces a list, a reason or an explanation. The part before it should be a complete sentence.',
  [('r', 'Bring three things: a pen, a ruler and an eraser.'), ('r', 'He failed for one reason: he did not read.'), ('w', 'Bring: a pen, a ruler and an eraser.')],
  'In the wrong one, "Bring" is not complete. Bring what? So no colon is needed: "Bring a pen, a ruler and an eraser."',
  'Put the mark: There are two seasons here rainy and dry.', 'There are two seasons here{:} rainy and dry.'),
 ('Quotation marks', '<b>Quotation marks</b> (" ") hold somebody\'s exact words. Look carefully at the order of the marks.',
  [('r', 'She said, "I am ready."'), ('r', '"I am ready," she said.'), ('r', '"Are you ready?" she asked.'), ('w', 'She said, "that she was ready."')],
  'The last one is wrong because those are not her exact words. It is a report, so it needs no quotation marks.',
  'Punctuate this: Musa said come in', 'Musa said{, "C}ome in{."}'),
 ('The hyphen, the dash and brackets', 'They look like cousins, but each one has its own work.',
  table(['Mark', 'Work', 'Example'], [('<b>hyphen</b> (-)', 'joins words', 'twenty-one, a well-known singer, a five-year-old boy'), ('<b>dash</b> (–)', 'shows a sudden break', 'He opened the box – and it was empty.'), ('<b>brackets</b> ( )', 'hold extra information', 'JAMB (founded in 1978) conducts the UTME.')]),
  'Look at "a five-<b>year</b>-old boy". When it stands before a noun, "year" has no S. But "The boy is five years old" has S and no hyphens.',
  'Which is correct: "a ten-year-old girl" or "a ten-years-old girl"?', '{A ten-year-old girl}.')]),
('The apostrophe', [
 ('When letters are missing', 'An <b>apostrophe</b> (\') can stand in the place of letters that we removed.',
  table(['Full form', 'Short form'], [('do not', '{don\'t}'), ('I am', '{I\'m}'), ('they are', '{they\'re}'), ('it is, it has', '{it\'s}'), ('you are', '{you\'re}'), ('who is, who has', '{who\'s}'), ('will not', '{won\'t}')]),
  'Put it where the letter is missing. In "don\'t", the O of "not" is missing, so it stands between N and T. It is not "do\'nt". In formal writing, use the full forms.',
  'Write the short form of "does not".', '{Doesn\'t}. The O is missing.'),
 ('When somebody owns something', 'To show the owner, first write the owner\'s name. Then follow this table.',
  table(['The owner', 'Add', 'Example'], [('one person', '\'s', 'the {boy\'s} bag'), ('many, ending in S', 'only \'', 'the {boys\'} bags'), ('many, not ending in S', '\'s', 'the {children\'s} books, the {women\'s} meeting'), ('a name ending in S', '\'s or \'', '{James\'s} house or {James\'} house')]),
  'Here is the trick. Ask, "Who owns it?" Write the full answer, then put the apostrophe <b>immediately after it</b>. Who owns the bags? The <b>boys</b>. So: the boys\' bags.',
  'When two people own one thing together, only the last name takes it: "Ada and <b>Obi\'s</b> house". When each person has a separate one, both names take it: "<b>Ada\'s</b> and <b>Obi\'s</b> houses".',
  'Many teachers use one office. Is it the teacher\'s office or the teachers\' office?', 'The {teachers\'} office. Who owns it? The teachers.'),
 ('Its and it\'s', 'This is one of the most common mistakes in the world. Even newspapers make it.',
  [('e', '<b>It\'s</b> means "it is" or "it has": {It\'s} raining.'), ('e', '<b>Its</b> means "belonging to it": The dog ate {its} food.')],
  'To choose, say "it is" in the sentence. "The dog ate <b>it is</b> food"? No! So it must be "its". The same test works for your and you\'re, and for whose and who\'s.',
  'Words that already show the owner never take an apostrophe: <b>his, hers, its, ours, yours, theirs</b>.',
  '___ a pity that the school lost ___ library. (Its/It\'s)', '{It\'s} a pity that the school lost {its} library.'),
 ('Never use it to make "many"', 'An apostrophe does not turn one into many. Look at the signboards on your street. You will see this mistake often.',
  [('w', 'Tomatoe\'s and orange\'s are sold here.'), ('r', '{Tomatoes} and {oranges} are sold here.'), ('w', 'The Okafor\'s are here.'), ('r', 'The {Okafors} are here.')],
  '', 'Correct this: We repair phone\'s and laptop\'s.', 'We repair {phones} and {laptops}.')]),
('Capital letters', [
 ('When to use a capital letter', 'Use a capital letter for the special name of a person, a place or a thing. Don\'t use it only because a word looks important.',
  table(['Use it for', 'Example'], [('the first word of a sentence', '{T}he bus has gone.'), ('the word "I", everywhere', 'Bola and {I} left.'), ('names of people and places', '{C}hioma, {K}ano, the {R}iver {N}iger'), ('days, months and festivals', '{F}riday, {J}une, {C}hristmas'), ('languages, countries and religions', '{Y}oruba, {N}igerian, {I}slam'), ('a title with a name', '{D}r Musa, {P}resident Mandela'), ('the main words in a book title', '{T}hings {F}all {A}part')]),
  'No capital is needed for these: school subjects that are not languages (biology), a title without a name (my uncle is a doctor), and seasons (the rainy season).',
  'Correct this: on monday, i met dr eze in enugu.', '{O}n {M}onday, {I} met {D}r {E}ze in {E}nugu.')])]
SPEL = [('Rules that help you', [
 ('I before E, except after C', 'When the sound is "ee", write <b>ie</b>. But after the letter C, write <b>ei</b>.',
  [('e', '<b>ie:</b> bel{ie}ve, f{ie}ld, p{ie}ce, ach{ie}ve, rel{ie}f, th{ie}f'), ('e', '<b>ei after C:</b> rec{ei}ve, c{ei}ling, dec{ei}ve, rec{ei}pt'), ('e', '<b>These refuse to obey:</b> s{ei}ze, w{ei}rd, prot{ei}n, caff{ei}ne')],
  'The rule is only for the sound "ee". In "n<b>ei</b>ghbour" and "w<b>ei</b>ght", the sound is different, so the rule doesn\'t work there.',
  'Which is correct: recieve or receive?', '{Receive}. It comes after C.'),
 ('The silent E', 'Many words end in an E that nobody says, like "hope" and "write". If you add an ending that starts with a <b>vowel</b>, drop the E. If the ending starts with a <b>consonant</b>, keep it.',
  table(['Ending', 'What to do', 'Example'], [('-ing, -ed, -able', 'drop the E', 'write, {writing}<br>hope, {hoped}<br>love, {lovable}'), ('-ful, -less, -ment, -ly', 'keep the E', 'hope, {hopeful}<br>care, {careless}<br>safe, {safely}')]),
  'After a soft C or G, keep the E before -able and -ous: notic<b>e</b>able, chang<b>e</b>able, courag<b>e</b>ous. And learn these three that lose their E: <b>truly, argument, ninth</b>.',
  'Spell it: argue + ment', '{Argument}. This one loses its E.'),
 ('Double the last letter', 'If a short word ends in <b>one vowel and one consonant</b>, double the last letter before -ing, -ed and -er.',
  [('e', 'stop: sto{pp}ing, sto{pp}ed'), ('e', 'run: ru{nn}ing, ru{nn}er'), ('e', 'plan: pla{nn}ing, pla{nn}ed')],
  'For a longer word, listen to the strong part. If the <b>last</b> part is strong, double the letter: be<b>GIN</b>, begi{nn}ing; oc<b>CUR</b>, occu{rr}ed; re<b>FER</b>, refe{rr}ed. If the first part is strong, don\'t double: <b>OF</b>fer, offered; <b>VI</b>sit, visited.',
  'British English doubles L in any case: travel, trave{ll}ed, trave{ll}er.',
  'Which is correct: happened or happenned?', '{Happened}. The strong part is at the beginning: HAPpen.'),
 ('Y changes to I', 'If a word ends in a <b>consonant and Y</b>, change the Y to I before you add an ending.',
  [('e', 'carry: carr{ied}, carr{ies}'), ('e', 'happy: happ{ier}, happ{iness}'), ('e', 'beauty: beaut{iful}')],
  'But keep the Y before -ing, because we don\'t like two I\'s together: carr<b>ying</b>, stud<b>ying</b>. And keep it if there is a vowel before it: pla<b>yed</b>, enjo<b>yed</b>.',
  'Spell it: lonely + ness', '{Loneliness}. L comes before the Y, so Y changes to I.'),
 ('Making one into many', 'For most words, just add S. But look at the ending first.',
  table(['Ending', 'Add', 'Example'], [('-s, -x, -ch, -sh', '-es', 'bus{es}, box{es}, church{es}, dish{es}'), ('consonant + y', '-ies', 'baby, bab{ies}'), ('vowel + y', '-s', 'boy{s}, key{s}, monkey{s}'), ('-f, -fe (many of them)', '-ves', 'knife, kni{ves}; leaf, lea{ves}'), ('-o (some of them)', '-es', 'tomato{es}, potato{es}, hero{es}'), ('-o (others)', '-s', 'photo{s}, radio{s}, piano{s}')]),
  'Some words refuse to follow: child, <b>children</b>; tooth, <b>teeth</b>; sheep, <b>sheep</b>; roof, <b>roofs</b>; chief, <b>chiefs</b>.',
  'What is the plural of "thief"? And "chief"?', '{Thieves} and {chiefs}. You have to learn words that end in F.'),
 ('Adding a part to the front', 'When you add a part to the front of a word, don\'t remove any letter and don\'t add any letter. Just join them.',
  [('e', 'dis + appear = {disappear} (one S)'), ('e', 'dis + satisfied = {dissatisfied} (two S\'s)'), ('e', 'mis + spell = {misspell} (two S\'s)'), ('e', 'un + necessary = {unnecessary} (two N\'s)'), ('e', 'il + legal = {illegal} (two L\'s)')],
  'This one idea solves many words that people fear. If you see two letters together, you now know where each one came from.',
  'How many S\'s are there in "disappoint"?', 'After "di", there is only {one} S: dis + appoint.'),
 ('-ceed, -sede and -cede', 'They all sound like "seed". Here is how to remember them.',
  [('e', 'Only <b>three</b> words end in -ceed: {exceed, proceed, succeed}'), ('e', 'Only <b>one</b> word ends in -sede: {supersede}'), ('e', 'The others end in -cede: {precede, concede, recede}')],
  'But be careful with "procedure". It has only one E after the C: proc<b>e</b>dure.',
  'Which is correct: succede or succeed?', '{Succeed}. It is one of the three.'),
 ('Silent letters', 'Some letters are written, but nobody says them. Look for them in these groups.',
  table(['Letters', 'Silent letter', 'Words'], [('kn-', 'K', '{k}nee, {k}nife, {k}now'), ('wr-', 'W', '{w}rite, {w}rong, {w}rist'), ('-mb', 'B', 'com{b}, thum{b}, clim{b}'), ('-bt', 'B', 'de{b}t, dou{b}t, su{b}tle'), ('ps-, pn-', 'P', '{p}salm, {p}sychology, {p}neumonia'), ('-mn', 'N', 'autum{n}, colum{n}, solem{n}')]),
  'When you learn one of these, say the silent letter in your mind: "k-nife", "Wed-nes-day". It sounds funny, but it helps you to spell.',
  'Which letter is silent in "receipt"?', 'The {P}.'),
 ('C or S: practice and practise', 'In British English, the <b>noun</b> has C and the <b>verb</b> has S.',
  table(['Noun (a thing)', 'Verb (an action)'], [('football {practice}', 'to {practise} football'), ('a driving {licence}', 'to {license} a driver'), ('good {advice}', 'to {advise} a friend')]),
  '"Advice" and "advise" sound different, so use them to remember the others. You give advi<b>ce</b>. You advi<b>se</b> somebody.',
  'You must ___ every day. (practice/practise)', 'You must {practise} every day. It is an action, so use S.'),
 ('British and American spelling', 'Nigerian exams use British spelling. But most films, phones and websites use American spelling, so you may learn the wrong one without knowing it.',
  table(['British', 'American'], [('col{our}, hon{our}, lab{our}', 'color, honor, labor'), ('cent{re}, theat{re}, met{re}', 'center, theater, meter'), ('trave{ll}ed, jewe{ll}ery', 'traveled, jewelry'), ('defen{ce}, offen{ce}', 'defense, offense'), ('progra{mme} (on TV), ch{eque}', 'program, check'), ('organi{se}, reali{se}', 'organize, realize')]),
  'Both "organise" and "organize" are accepted in Britain, but "organise" is more common. For a computer, British English also uses "program".',
  'Write the British spelling of "center" and "favorite".', '{Centre} and {favourite}.')])]
LISTEN = [
('Double letters', [('accommodation', 'The school has ___ for 200 students.'), ('address', 'Write your name and ___.'), ('beginning', 'Start from the ___.'), ('committee', 'The ___ has five members.'), ('embarrass', 'Don\'t ___ me in front of my friends.'), ('immediately', 'Come back ___.'), ('necessary', 'Sleep is ___ for good health.'), ('occasion', 'A wedding is a happy ___.'), ('occurred', 'The accident ___ at night.'), ('possess', 'Do you ___ a passport?'), ('recommend', 'I ___ this book.'), ('tomorrow', 'I will see you ___.')]),
('Don\'t add extra letters', [('across', 'We walked ___ the road.'), ('disappear', 'Don\'t ___ when there is work to do.'), ('disappoint', 'I will not ___ you.'), ('fulfil', 'You must ___ your promise.'), ('until', 'Wait ___ I come.'), ('welcome', 'You are ___ to our home.')]),
('Words we say differently', [('February', 'The second month is ___.'), ('government', 'The ___ built a new road.'), ('environment', 'Keep your ___ clean.'), ('library', 'We read in the ___.'), ('pronunciation', 'Her ___ is very clear.'), ('surprise', 'The party was a ___.'), ('vegetable', 'Spinach is a ___.'), ('Wednesday', 'The day after Tuesday is ___.')]),
('The middle vowel', [('definitely', 'I will ___ come.'), ('description', 'Give a ___ of the thief.'), ('grammar', 'Good ___ helps your writing.'), ('separate', 'Keep the red ones ___.'), ('relevant', 'Your answer is not ___ to the question.'), ('privilege', 'It is a ___ to meet you.'), ('calendar', 'Mark the date on the ___.'), ('existence', 'I did not know of its ___.')]),
('The strange ones', [('believe', 'I ___ you.'), ('conscience', 'A thief with a ___ returned the money.'), ('foreign', 'She speaks a ___ language.'), ('guarantee', 'The phone has a one-year ___.'), ('height', 'What is your ___?'), ('maintenance', 'The bus needs regular ___.'), ('neighbour', 'Our ___ sells bread.'), ('parliament', 'The bill was passed by ___.'), ('queue', 'Join the ___.'), ('receipt', 'Ask for a ___ when you pay.'), ('rhythm', 'Dance to the ___ of the drum.'), ('schedule', 'I have a busy ___.'), ('secretary', 'The ___ typed the letter.'), ('vacuum', 'There is no air in a ___.')])]
COUNT = sum(len(l) for _, l in LISTEN); assert COUNT == 48, COUNT
def listen(l): return '<button type="button" class="cover" aria-pressed="true">Show the answers</button><div class="bank hid say3">' + ''.join(f'<article><h4><button type="button" class="hear" data-t="{w}" aria-label="Hear the word">Listen</button></h4><p>{s}</p><div class="mean"><i>Spelling</i><span><b class="s">{w}</b></span></div></article>' for w, s in l) + '</div>'
TRICKS = [('necessary', 'One <b>c</b>ollar and two <b>s</b>leeves: one C, two S\'s.'), ('accommodation', 'It has room for two C\'s and two M\'s.'), ('separate', 'There is <b>a rat</b> in sep<b>arat</b>e.'), ('believe', 'Never be<b>lie</b>ve a <b>lie</b>.'), ('friend', 'A fri<b>end</b> stays to the <b>end</b>.'), ('piece', 'A <b>pie</b>ce of <b>pie</b>.'), ('hear', 'You h<b>ear</b> with your <b>ear</b>.'), ('stationery', 'Writing paper, with <b>e</b> for <b>e</b>nvelope. Station<b>a</b>ry means not moving, like a p<b>a</b>rked c<b>a</b>r.'), ('principal', 'The head of a school can be your <b>pal</b>. A princip<b>le</b> is a ru<b>le</b>.'), ('definitely', 'It has the word <b>finite</b> inside it: de-<b>finite</b>-ly.'), ('environment', 'There is <b>iron</b> in the env<b>iron</b>ment.'), ('rhythm', '<b>R</b>hythm <b>H</b>elps <b>Y</b>our <b>T</b>wo <b>H</b>ips <b>M</b>ove.')]
CONF = [
('They sound the same', [('their, there, they\'re', 'belonging to them; in that place; they are', '{They\'re} looking for {their} bags over {there}.'), ('your, you\'re', 'belonging to you; you are', '{You\'re} late for {your} class.'), ('to, too, two', 'towards; also or more than enough; 2', '{Two} boys went {to} the farm, {too}.'), ('principal, principle', 'head or main; rule', 'The {principal} is a man of {principle}.'), ('stationary, stationery', 'not moving; paper and pens', 'The {stationery} fell in the {stationary} bus.'), ('weather, whether', 'rain and sun; if', 'I don\'t know {whether} the {weather} will change.'), ('brake, break', 'stops a car; damage or rest', 'The {brake} failed during our {break}.'), ('complement, compliment', 'complete something; praise', 'She paid me a {compliment}. That scarf {complements} your dress.'), ('hole, whole', 'an opening; complete', 'A rat ate the {whole} cake and ran into a {hole}.'), ('passed, past', 'the verb "pass"; an earlier time, or beyond', 'He {passed} the exam. In the {past}, he failed.')]),
('They sound nearly the same', [('accept, except', 'receive; but not', 'I {accept} all the gifts {except} this one.'), ('advice, advise', 'noun; verb', 'I {advise} you to take her {advice}.'), ('affect, effect', 'verb: to change something; noun: the result', 'The rain {affected} us. The {effect} was bad.'), ('lose, loose', 'fail to keep; not tight', 'If the rope is {loose}, you may {lose} the goat.'), ('quiet, quite', 'without noise; fairly', 'The room was {quite} {quiet}.'), ('personal, personnel', 'private; the workers', 'Don\'t ask the {personnel} {personal} questions.'), ('moral, morale', 'about right and wrong; confidence', 'The win raised our {morale}. It was not a {moral} question.'), ('eminent, imminent', 'famous; about to happen', 'An {eminent} doctor warned that danger was {imminent}.'), ('precede, proceed', 'come before; go on', 'A prayer {preceded} the meeting. Then we {proceeded}.'), ('elicit, illicit', 'draw out; not legal', 'The police tried to {elicit} the truth about the {illicit} drugs.'), ('breath, breathe', 'noun; verb', 'Take a deep {breath}, then {breathe} out.')]),
('People mix up the meaning', [('borrow, lend', 'take for a time; give for a time', 'May I {borrow} your pen? Please {lend} me your pen.'), ('rise, raise', 'go up; lift something up', 'Prices {rise}. Traders {raise} prices.'), ('childish, childlike', 'silly; innocent, in a good way', 'Crying over sweets is {childish}. Her {childlike} trust touched us.'), ('economic, economical', 'about the economy; not wasteful', 'In this {economic} problem, be {economical}.'), ('historic, historical', 'very important; about the past', 'It was a {historic} victory. I love {historical} films.'), ('industrious, industrial', 'hardworking; about factories', 'The {industrious} woman works in an {industrial} area.'), ('sensible, sensitive', 'wise; easily hurt', 'Be {sensible}. He is {sensitive} about his height.'), ('emigrate, immigrate', 'leave your country; enter another one', 'He {emigrated} from Ghana. He {immigrated} to Canada.'), ('wander, wonder', 'walk about; ask yourself', 'I {wonder} why the goats {wander} at night.')])]
BODY = (
 sec('Part 1: Punctuation', 'When you talk, your voice helps people to understand. You stop. You go up when you ask a question. You shout when you are excited. But paper has no voice. So we use small marks to do the same work.',
  'Read this line: <b>when the cook finished eating the goats ran away</b>. Did the cook eat the goats? Now look again:', ex([('e', 'When the cook finished eating{,} the goats ran away.')]), 'The goats are safe! That is the work of punctuation. It shows the reader where to stop and what belongs together.',
  turn('What is punctuation? Say it in your own words.', 'It is the {marks} we use in writing, so that the reader can understand us well.'))
 + sec('All the marks in one place', 'Learn the names first. An exam may ask for the name and not show you the mark.', table(['Mark', 'Name', 'Its work'], [('<b>.</b>', 'full stop', 'ends a statement'), ('<b>,</b>', 'comma', 'separates small parts'), ('<b>?</b>', 'question mark', 'ends a question'), ('<b>!</b>', 'exclamation mark', 'shows strong feeling'), ('<b>;</b>', 'semicolon', 'joins two close sentences'), ('<b>:</b>', 'colon', 'introduces something'), ('<b>\'</b>', 'apostrophe', 'shows an owner or missing letters'), ('<b>" "</b>', 'quotation marks', 'hold exact words'), ('<b>-</b>', 'hyphen', 'joins words'), ('<b>–</b>', 'dash', 'shows a sudden break'), ('<b>( )</b>', 'brackets', 'hold extra information')]))
 + sec('Seventeen rules for punctuation', "Don't rush. Read one rule, answer the question under it, then go to the next.", rules(PUNC), id='marks')
 + sec('How to check your own writing', 'After you write an essay, use your last five minutes to do this. Read it four times, and look for only one thing each time.', steps([('Full stops and capitals.', 'Does every sentence end? Does the next one start with a capital letter?'), ('Commas.', 'Look at every sentence that begins with "when", "if" or "although".'), ('Apostrophes.', 'Look at every word that ends in S. Does it own something?'), ('Spelling.', 'Read from the last word to the first. You will see each word alone, so mistakes cannot hide.')]))
 + sec('Part 2: Spelling', 'English spelling can look unfair. "Tough" ends in F, but there is no F in it. "Queue" has five letters, and four of them do nothing! That is because English took words from many languages over hundreds of years.',
  'The good news is that most words follow rules. Learn the rules first. Then learn the strange ones little by little, with your ears, your eyes and your hand.', turn('Why should you write a word with your hand, and not only look at it?', 'Your hand {remembers} too. In an exam, you have to write or choose the word, not only look at it.'))
 + sec('Ten rules for spelling', 'Read one rule, answer the question under it, then go to the next.', rules(SPEL, 17), id='spell')
 + sec('Tricks for difficult words', 'A funny picture stays in your head longer than a rule. Use these, then make your own.', table(['Word', 'The trick'], [(f'<b>{a}</b>', b) for a, b in TRICKS]))
 + sec(f'Listen and spell: {COUNT} words', 'This is the best way to learn. Take a pen and a paper.', steps([('Tap Listen.', 'You will hear the word. The sentence under it shows how we use it.'), ('Write it on your paper.', 'Don\'t look at the answer yet.'), ('Tap the grey box.', 'The correct spelling will appear. Did you get it?'), ('Write the ones you missed three times.', 'Test yourself on them again tomorrow.')]), '<p class="voice">Your browser cannot speak these words. Ask a friend to read them to you.</p>', ''.join(f'<h3 class="grp">{t}</h3>{listen(l)}' for t, l in LISTEN), id='listen')
 + sec('Words that confuse people', 'In these groups, the spelling is correct, but people choose the wrong word. A phone cannot always catch this mistake for you, so you must know it yourself.', ''.join(f'<h3 class="grp">{t}</h3>' + table(['Words', 'Meanings', 'In a sentence'], [(f'<b>{a}</b>', b, c) for a, b, c in l]) for t, l in CONF), turn('The ___ of the strike was bad, and it ___ every student. (affected/effect)', 'The {effect} of the strike was bad, and it {affected} every student. First the noun, then the verb.'), id='confused')
 + sec('Repair these sentences', 'Each sentence has more than one mistake. Find them before you tap.', turn('the childrens books are on the table', '{T}he {children\'s} books are on the table{.}', 'Sentence 1'), turn('Although it was raining the boy\'s played football?', 'Although it was raining{,} the {boys} played football{.}', 'Sentence 2'), turn('I recieved you\'re letter on wednesday.', 'I {received} {your} letter on {W}ednesday.', 'Sentence 3'), turn('Where is he going, she asked?', '{"}Where is he going{?"} she asked{.}', 'Sentence 4'), turn('My uncle a famous docter lives in jos.', 'My uncle{,} a famous {doctor,} lives in {J}os.', 'Sentence 5'), turn('Its to late to except the offer.', '{It\'s} {too} late to {accept} the offer.', 'Sentence 6'))
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('Choose the correct one.<br>A.&nbsp;The girls\' bag was stolen. She cried.<br>B.&nbsp;The girl\'s bag was stolen. She cried.<br>C.&nbsp;The girls bag was stolen. She cried.<br>D.&nbsp;The girls\'s bag was stolen. She cried.', ['The next sentence says "she". So there is only one girl.', 'Who owns the bag? The girl. I put the apostrophe immediately after "girl".', 'The answer is B, the {girl\'s} bag.']),
  ('Which word is spelt correctly?<br>A.&nbsp;accomodation &nbsp; B.&nbsp;acommodation<br>C.&nbsp;accommodation &nbsp; D.&nbsp;accommodasion', ['I remember the trick: room for two C\'s and two M\'s.', 'A has one M. B has one C. D ends in -sion.', 'The answer is C.']),
  ('Choose the correct one.<br>A.&nbsp;He asked, where I lived?<br>B.&nbsp;He asked where I lived.<br>C.&nbsp;He asked where I lived?<br>D.&nbsp;He asked "where I lived."', ['These are not his exact words. It is a report.', 'A report takes no question mark and no quotation marks.', 'The answer is B.']),
  ('The accident ___ on Friday.<br>A.&nbsp;occured &nbsp; B.&nbsp;ocurred<br>C.&nbsp;occurred &nbsp; D.&nbsp;occurrd', ['The word is "occur". It already has two C\'s. B is out.', 'It ends in one vowel and one consonant, and the last part is strong: ocCUR.', 'So I double the R before -ed.', 'The answer is C, {occurred}.']),
  ('Choose the correct one.<br>A.&nbsp;She was tired, she slept.<br>B.&nbsp;She was tired; she slept.<br>C.&nbsp;She was tired: and slept.<br>D.&nbsp;She was; tired she slept.', ['"She was tired" can stand alone. "She slept" can stand alone too.', 'A comma is too weak to join them. A semicolon can do it.', 'The answer is B.']),
  ('The manager gave me some useful ___.<br>A.&nbsp;advise &nbsp; B.&nbsp;advises<br>C.&nbsp;advices &nbsp; D.&nbsp;advice', ['After "some useful", I need a noun. The noun has C.', 'Can I count advice? No. So it never takes S.', 'The answer is D, {advice}.']),
  ('Which one uses capital letters correctly?<br>A.&nbsp;I study biology and French.<br>B.&nbsp;I study Biology and french.<br>C.&nbsp;I study biology and french.<br>D.&nbsp;i study biology and French.', ['"I" is always a capital letter. D is out.', 'French is a language, so it needs a capital letter. B and C are out.', 'Biology is a school subject but not a language, so a small letter is fine.', 'The answer is A.']),
  ('The dog hurt ___ leg.<br>A.&nbsp;it\'s &nbsp; B.&nbsp;its &nbsp; C.&nbsp;its\' &nbsp; D.&nbsp;it is', ['I test it: "The dog hurt it is leg." That makes no sense.', 'So it must be the word that shows the owner, and that word has no apostrophe.', 'C does not exist in English.', 'The answer is B, {its}.'])]))
 + sec('Choose the right words in this story', 'Tap the correct one.', story('Last (Wednesday*/Wensday), my (neighbour\'s*/neighbours) goat entered our kitchen. It ate the (whole*/hole) pot of beans. My mother could not (believe*/beleive) it. "(It\'s*/Its) not possible!" she shouted. My brother said that the goat had broken (its*/it\'s) rope because it was (loose*/lose). The owner came and apologised. My mother (accepted*/excepted) his apology, and he bought us another bag of beans.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Point', 'Remember'], [('Two complete sentences', 'full stop, semicolon or a joining word. Not only a comma.'), ('When, if, although at the front', 'comma after the first part'), ('Extra information', 'a comma on each side'), ('One owner', 'the boy\'s bag'), ('Many owners', 'the boys\' bags, the children\'s bags'), ('it\'s', 'it is, it has'), ('its', 'belonging to it'), ('ie or ei', 'I before E, except after C'), ('Silent E', 'drop it before a vowel'), ('stop, begin, occur', 'double the last letter'), ('happy, carry', 'Y changes to I'), ('dis-, mis-, un-', 'Just join. Don\'t add or remove.'), ('practice, practise', 'noun with C, verb with S'), ('Nigerian exams', 'British spelling')], 'sum')))
_q = asker(64)
def q(s, right, others, why): return _q(s, right, others, why)
C, S_ = 'Which sentence is punctuated correctly?', 'Which word is spelt correctly?'
QUIZ = [
 q(C, 'When he arrived, we were eating.', ['When he arrived we, were eating.', 'When, he arrived we were eating.', 'When he arrived; we were eating.'], 'The first part begins with "when", so put a comma at the end of that part.'),
 q(C, 'She asked me where I lived.', ['She asked me where I lived?', 'She asked me, "where I lived."', 'She asked me: where I lived?'], 'This is a reported question, so it ends with a full stop.'),
 q(C, '"Are you coming?" he asked.', ['"Are you coming," he asked?', '"Are you coming"? he asked.', 'Are you coming? "he asked."'], 'The question mark belongs to the words he spoke, so it stays inside the quotation marks.'),
 q(C, 'My aunt, a nurse, lives in Kaduna.', ['My aunt, a nurse lives in Kaduna.', 'My aunt a nurse, lives in Kaduna.', 'My aunt a nurse lives, in Kaduna.'], '"A nurse" is extra information, so it needs a comma on each side.'),
 q(C, 'I bought pens, books, rulers and a bag.', ['I bought, pens books rulers and a bag.', 'I bought pens books, rulers, and, a bag.', 'I bought: pens, books, rulers and a bag.'], 'Separate the things in a list with commas. "I bought" is not complete, so it can\'t have a colon.'),
 q(C, 'The boys in our street are noisy.', ['The boys in our street, are noisy.', 'The boys, in our street are noisy.', 'The boy\'s in our street are noisy.'], 'Don\'t put a comma between the subject and the verb. And an apostrophe does not make "many".'),
 q(C, 'It was late; we went home.', ['It was late, we went home.', 'It was late we went home.', 'It was; late we went home.'], 'Both sides can stand alone. A semicolon can join them, but a comma alone can\'t.'),
 q(C, 'Bring two things: a pen and a ruler.', ['Bring two things; a pen and a ruler.', 'Bring: two things a pen and a ruler.', 'Bring two: things a pen and a ruler.'], 'A colon introduces a list. The part before it is complete.'),
 q('Many teachers share one room. It is the ___ room.', 'teachers\'', ['teacher\'s', 'teachers', 'teachers\'s'], 'Who owns it? The teachers. Put the apostrophe immediately after "teachers".'),
 q('The ___ toys are on the floor.', 'children\'s', ['childrens\'', 'childrens', 'childrens\'s'], '"Children" is already many, and it doesn\'t end in S. So add \'s.'),
 q('The cat is licking ___ paw.', 'its', ['it\'s', 'its\'', 'it'], 'Test it with "it is". "Licking it is paw" makes no sense, so use "its".'),
 q('___ been a long day.', 'It\'s', ['Its', 'Its\'', 'It'], 'It means "It has been a long day". Letters are missing, so use the apostrophe.'),
 q('Which one is the short form of "they are"?', 'they\'re', ['their', 'there', 'theyr\'e'], 'The A of "are" is missing, so the apostrophe stands in its place.'),
 q('Which mark introduces a list after a complete sentence?', 'colon', ['semicolon', 'apostrophe', 'hyphen'], 'The colon says, "Here it comes."'),
 q('Which mark shows that letters are missing?', 'apostrophe', ['comma', 'colon', 'dash'], 'As in "don\'t" and "I\'m".'),
 q('He is a ___ boy.', 'ten-year-old', ['ten-years-old', 'ten years old', 'ten year\'s old'], 'Before a noun, use hyphens and no S.'),
 q('Which one is correct?', 'We met Dr Obi on Friday.', ['We met dr Obi on friday.', 'We met Dr obi on Friday.', 'we met Dr Obi on friday.'], 'Use capitals for the first word, a title with a name, a person\'s name and a day.'),
 q('This is ___ house. They bought it together.', 'Ada and Obi\'s', ['Ada\'s and Obi', 'Ada\'s and Obis\'', 'Ada and Obis'], 'They own one thing together, so only the last name takes the apostrophe.'),
 q(S_, 'receive', ['recieve', 'receeve', 'receve'], 'After C, write EI.'),
 q(S_, 'necessary', ['neccessary', 'necesary', 'neccesary'], 'One collar and two sleeves: one C, two S\'s.'),
 q(S_, 'separate', ['seperate', 'separete', 'seperete'], 'Remember: there is a rat in separate.'),
 q(S_, 'embarrass', ['embarass', 'embarras', 'embbarass'], 'It has two R\'s and two S\'s.'),
 q(S_, 'pronunciation', ['pronounciation', 'pronunsiation', 'pronounsation'], 'The verb is "pronounce", but the noun has "nun", not "noun".'),
 q(S_, 'beginning', ['begining', 'beggining', 'beginnning'], 'The last part is strong: beGIN. So double the N.'),
 q(S_, 'argument', ['arguement', 'argumment', 'arguemint'], '"Argue" loses its E here.'),
 q(S_, 'definitely', ['definately', 'definitly', 'defenitely'], 'It has the word "finite" inside it.'),
 q(S_, 'disappear', ['dissapear', 'disapear', 'dissappear'], 'dis + appear. Just join them.'),
 q(S_, 'government', ['goverment', 'governmment', 'govenment'], 'It comes from "govern", so don\'t forget the N.'),
 q(S_, 'maintenance', ['maintainance', 'maintenence', 'maintanance'], 'The verb is "maintain", but the noun changes to "mainten-ance".'),
 q('What is the plural of "knife"?', 'knives', ['knifes', 'knive', 'knife\'s'], 'FE changes to VES.'),
 q('What is the plural of "monkey"?', 'monkeys', ['monkies', 'monkeies', 'monkey\'s'], 'There is a vowel before the Y, so just add S.'),
 q('Choose the British spelling.', 'centre', ['center', 'centar', 'sentre'], 'British English ends this word in -RE. "Center" is American.'),
 q('You should ___ your speech before the party.', 'practise', ['practice', 'practis', 'practize'], 'It is a verb here, so use S in British English.'),
 q('Everybody came ___ Tola.', 'except', ['accept', 'expect', 'excerpt'], '"Except" means "but not". "Accept" means receive.'),
 q('The strike will ___ our exams.', 'affect', ['effect', 'affects', 'effects'], 'We need a verb after "will". "Affect" is the verb.'),
 q('The ___ of our school is strict.', 'principal', ['principle', 'principals', 'principel'], 'The head of a school can be your pal.'),
 q('Tie the goat well, or you will ___ it.', 'lose', ['loose', 'loss', 'lost'], '"Lose" means fail to keep. "Loose" means not tight.'),
 q('We buy paper and pens from the ___ shop.', 'stationery', ['stationary', 'stationry', 'stationairy'], 'E for envelope. "Stationary" means not moving.'),
 q('She travelled ___ from Enugu to Sokoto.', 'comfortably', ['comfortabely', 'comfotably', 'comfortablely'], 'Comfortable loses its E and adds Y: comfortably.'),
 q('He ___ his driving test yesterday.', 'passed', ['past', 'pass', 'pasted'], '"Passed" is the verb. "Past" is about time, or means "beyond".'),
]
