"""Common mistakes and Nigerian English. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, game, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Common mistakes', 'common-errors-and-nigerian-english'
TITLE = 'Common English mistakes in Nigeria: simple notes and 40 questions'
DESC = 'The English mistakes that many Nigerians make, explained in very simple English for JAMB and WAEC students. Learn what to say in an exam and why, then answer 40 questions.'
LEAD = 'We say some things every day, and everybody around us understands. But in an exam, they are <b>marked wrong</b>. Let us find them and repair them.'
NEXT = '<a href="/quizzes/study-notes/english/prepositions/">Next: Prepositions</a>'
HERO, SCRIPT = game('Which one is correct in an exam?', [
 ('You want darkness in the room.', ['Off the light.', 'Switch off the light.'], 1, '"Off" is not a verb. You need an action word: <b>switch off</b>.', 'good'),
 ('You are telling people your name.', ['My name is Ada Obi.', 'My names are Ada Obi.'], 0, 'It is one name with two parts. So say <b>my name is</b>.', 'good'),
 ('You have told him many times.', ['I have told him severally.', 'I have told him several times.'], 1, '"Severally" means separately. It doesn\'t mean many times.', 'shake'),
 ('You are leaving, but you will return.', ['I\'m coming.', 'I\'ll be right back.'], 1, 'If you are coming, why are you walking away?', 'good'),
 ('You want him to answer your message.', ['Please reply to me.', 'Please reply me.'], 0, '"Reply" needs <b>to</b> before the person.', 'good')])
HERO += '<style>.top h1{font-size:clamp(2.6rem,13vw,5.4rem)}.pk .opts button{width:100%;text-align:left}</style>'
def T(l, h=('We often say', 'In an exam, write')): return table(list(h), [(f'~{a}~', b) for a, b in l])
IDEAS = [('Words we use in our own way', [
 ('Nigerian English is not "bad" English', 'Every country that speaks English has its own flavour. Americans say "sidewalk", and the British say "pavement". Nigerians say "go-slow", and it is a beautiful word. With your friends, use it freely.',
  'But JAMB, WAEC and NECO test <b>Standard British English</b>. So you need two sets of clothes: one for home, and one for the exam. On this page, we are only choosing the clothes for the exam.',
  'Is it wrong to say "go-slow" to your friend?', '{No}. But in an exam, write "traffic jam".'),
 ('Things we say at home', 'The people around you understand these. An examiner will mark them wrong.',
  T([('I\'m coming. (when you are leaving)', '{I\'ll be right back.}'), ('There is go-slow on the road.', 'There is {a traffic jam}.'), ('I will flash you.', 'I will {give you a missed call}.'), ('I want to barb my hair.', 'I want to {have a haircut}.'), ('next tomorrow', '{the day after tomorrow}'), ('She is my senior sister.', 'She is my {elder} sister.'), ('He has travelled. (he is not at home)', 'He is {away}.'), ('I hear a smell.', 'I can {smell something}.'), ('Dash me the pen.', '{Give me the pen for free.}'), ('He is not on seat.', 'He is {not in his office}.'), ('I want to ease myself.', 'I want to {use the toilet}.'), ('The bus dropped me here.', 'I {got off} the bus here.')]),
  '', 'Your friend asks where your boss is. Write it correctly: "He is not on seat."', 'He is {not in his office}.'),
 ('Words with another meaning', 'These are real English words, but they don\'t mean what many of us think.',
  table(['Word', 'What we think', 'What it means'], [('<b>severally</b>', 'many times', '{separately, one by one}'), ('<b>globetrotter</b>', 'a person who likes parties', '{a person who travels round the world}'), ('<b>tight friend</b>', 'a close friend', 'Say {close friend}.'), ('<b>hot drink</b>', 'strong alcohol', '{tea, coffee or cocoa}'), ('<b>machine</b>', 'a motorcycle', '{any engine or device}'), ('<b>escort</b>', 'to walk a visitor to the gate', 'Say {see him off}.')]),
  '', 'Correct this: "I escorted my visitor to the gate."', 'I {saw my visitor off} at the gate.')]),
('Small words in the wrong place', [
 ('Verbs that we make from small words', '"Off" and "on" are not verbs. You can\'t "off" a thing. You need a verb before them.',
  T([('Off the TV.', '{Switch off} the TV.'), ('On the gen.', '{Switch on} the generator.'), ('Please on your torch.', 'Please {turn on} your torch.'), ('Close the tap.', '{Turn off} the tap.')]),
  '', 'Correct this: "I forgot to off my phone."', 'I forgot to {switch off} my phone.'),
 ('A small word is missing', 'These verbs need a helper, but we leave it out.',
  T([('Reply me.', 'Reply {to} me.'), ('Explain me the topic.', 'Explain the topic {to} me.'), ('Listen me.', 'Listen {to} me.'), ('I am waiting you.', 'I am waiting {for} you.'), ('He apologised me.', 'He apologised {to} me.')]),
  '', 'Correct this: "Listen me carefully."', 'Listen {to} me carefully.'),
 ('A small word is too many', 'And here, we add one that is not needed.',
  T([('Let us discuss about it.', 'Let us {discuss} it.'), ('He requested for water.', 'He {requested} water.'), ('I can\'t cope up with him.', 'I can\'t {cope with} him.'), ('She married to a soldier.', 'She {married} a soldier.'), ('He entered into the car.', 'He {got into} the car.'), ('despite of the rain', '{despite} the rain'), ('The boy resembles with his father.', 'The boy {resembles} his father.'), ('I will contact with you.', 'I will {contact} you.')]),
  '', 'Correct this: "The teacher stressed on the point."', 'The teacher {stressed} the point.'),
 ('The wrong small word', 'The helper is there, but it is the wrong one.',
  T([('He is good in English.', 'He is good {at} English.'), ('I am in the bus.', 'I am {on} the bus.'), ('in the other hand', '{on} the other hand'), ('at the long run', '{in} the long run'), ('I congratulate you for your success.', 'I congratulate you {on} your success.'), ('He is married with two children.', 'He is married {and has} two children.'), ('He died by malaria.', 'He died {of} malaria.')]),
  'The sixth one is funny. "Married <b>with</b> two children" sounds as if the children are his wives!',
  'Correct this: "He is good in football."', 'He is good {at} football.')]),
('Mistakes in grammar', [
 ('Adding S where it must not be', 'These words never take S.',
  T([('advices, informations', '{advice, information}'), ('furnitures, equipments', '{furniture, equipment}'), ('My luggages are heavy.', 'My {luggage is} heavy.'), ('Hundred people came.', '{A hundred} people came.'), ('two hundreds people', 'two {hundred} people'), ('I have much works to do.', 'I have a lot of {work} to do.'), ('The staffs are here.', 'The {staff are} here.')]),
  '"Staff" means all the workers together. One person is "a <b>member of staff</b>".',
  'Correct this: "He is a staff of the bank."', 'He is a {member of staff} at the bank.'),
 ('The verb is wrong', 'Be careful with these. They come out in almost every exam.',
  T([('He don\'t know.', 'He {doesn\'t} know.'), ('Did you saw him?', 'Did you {see} him?'), ('I didn\'t went.', 'I didn\'t {go}.'), ('I am having two brothers.', 'I {have} two brothers.'), ('I have seen him yesterday.', 'I {saw} him yesterday.'), ('If I will see him, I will tell him.', 'If I {see} him, I will tell him.'), ('The accident was happened at night.', 'The accident {happened} at night.'), ('I use to go to church every Sunday.', 'I {go} to church every Sunday.')]),
  'Look at the last one. "I <b>used to</b> go" means that you have stopped. If you still go, just say "I go" or "I usually go".',
  'Correct this: "I use to wake up at five every day."', 'I {wake up} at five every day. You can also say "I usually wake up".'),
 ('Me, myself and I', 'Pronouns also deceive us.',
  T([('Me and Tobi went there.', '{Tobi and I} went there.'), ('between you and I', 'between you and {me}'), ('Myself and my wife thank you.', '{My wife and I} thank you.'), ('This my shoe is new.', '{This shoe of mine} is new.'), ('My father he is a farmer.', '{My father is} a farmer.'), ('They beat theirselves.', 'They beat {themselves}.')]),
  '', 'Correct this: "That your friend is funny."', '{That friend of yours} is funny.'),
 ('More better and most tallest', 'Don\'t compare twice.',
  T([('This is more better.', 'This is {better}.'), ('the most tallest boy', '{the tallest} boy'), ('He is elder than me.', 'He is {older} than me.'), ('I prefer rice than beans.', 'I prefer rice {to} beans.'), ('She is too beautiful! (as praise)', 'She is {very} beautiful!')]),
  '', 'Correct this: "My own is more bigger than yours."', '{Mine is bigger} than yours.'),
 ('The tag at the end', 'We put "isn\'t it" and "abi" at the end of everything. In an exam, the tag must match.',
  T([('You are coming, isn\'t it?', 'You are coming, {aren\'t you}?'), ('He called you, isn\'t it?', 'He called you, {didn\'t he}?'), ('They have gone, abi?', 'They have gone, {haven\'t they}?')]),
  '', 'Correct this: "She can swim, isn\'t it?"', 'She can swim, {can\'t she}?')]),
('Saying it twice', [
 ('Repeating the same meaning', 'In "return back", the word "return" already means "come back". So "back" is an extra passenger. This mistake is called <b>tautology</b>.',
  T([('return back', '{return}'), ('repeat again', '{repeat}'), ('reverse back', '{reverse}'), ('free gift', '{gift}'), ('new innovation', '{innovation}'), ('final conclusion', '{conclusion}'), ('8 a.m. in the morning', '{8 a.m.}'), ('round in shape', '{round}'), ('unmarried bachelor', '{bachelor}'), ('descend down', '{descend}'), ('join together', '{join}'), ('The reason is because he was ill.', 'The reason is {that} he was ill.')]),
  'To catch it, remove one word. If nothing is lost, that word was not needed.',
  'Correct this: "Please return back my book."', 'Please {return} my book.'),
 ('Translating from our languages', 'Sometimes we think in Yoruba, Igbo, Hausa or Pidgin, and carry the words into English.',
  T([('How is your side?', '{How are you?} or {How are things with you?}'), ('Well done! (to a person who is working)', 'Greet him: {Hello}, or {Good work!}'), ('Sorry! (when you didn\'t do it)', '{Are you all right?}'), ('You have tried. (as praise)', '{You did well.}'), ('I am with your book.', '{I have} your book.'), ('My body is hot.', '{I have a fever.}'), ('She has long leg.', '{She knows important people.}')]),
  'Our way is warm. "Sorry" shows that we care. But a visitor from Britain may ask, "Why are you sorry? You didn\'t push me!"',
  'Write it for an exam: "I am with your pen."', '{I have your pen.}')])]
BODY = (
 sec('Why do good students make these mistakes?', 'Not because they are lazy. It is because their <b>ears</b> have heard the wrong one many times. Your teacher, your neighbour and even the radio may say "reply me". After hearing it a thousand times, it begins to sound right.',
  'So in this topic, your ear will deceive you. You must learn with your eyes. Read the correct one aloud, again and again, until your ear changes its mind.', turn('"All what he said is true." Does it sound right to you?', 'It is {wrong}. Say "All {that} he said is true."'))
 + sec('How to study this page', steps([('Cover the right side with your hand.', 'Look only at the wrong sentence.'), ('Repair it aloud.', 'Say the correct one.'), ('Check.', 'If you missed it, write the correct one in your notebook.'), ('Use it today.', 'Say it to somebody before you sleep. A mistake that you correct with your mouth will not return.')]))
 + sec(f'{count(IDEAS)} groups of mistakes', "Take two groups a day. Don't try to finish everything at once.", rules(IDEAS), id='ideas')
 + sec('Mistakes in saying words', 'These are not about grammar. They are about sound. Tap the word to hear it.', table(['Word', 'Take care'], [('%debt%', 'The B is silent.'), ('%women%', 'The first part sounds like "wi".'), ('%Wednesday%', 'Say "WENZ-day".'), ('%vegetable%', 'Say "VEJ-tuh-bl".'), ('%comfortable%', 'The strong part is COM.'), ('%salmon%', 'The L is silent.'), ('%plumber%', 'The B is silent.'), ('%pronunciation%', 'It has "nun" in it, not "noun".'), ('%genre%', 'It begins like the middle sound of "measure".'), ('%bury%', 'It rhymes with "berry".')]), '<p class="voice">Your browser cannot speak these words. Try Chrome, or ask a teacher to read them to you.</p>')
 + sec('Repair these sentences', 'Each one has more than one mistake. Find them before you tap.', turn('My names are Musa Bello, and I am a staff of this bank.', 'My {name is} Musa Bello, and I am a {member of staff} of this bank.', 'Sentence 1'), turn('Please off the light and return back quickly.', 'Please {switch off} the light and {return} quickly.', 'Sentence 2'), turn('I have told you severally that I don\'t like this your friend.', 'I have told you {several times} that I don\'t like {this friend of yours}.', 'Sentence 3'), turn('He don\'t use to reply me.', 'He {doesn\'t usually reply to} me.', 'Sentence 4'), turn('We discussed about the informations you gave us.', 'We {discussed} the {information} you gave us.', 'Sentence 5'), turn('Me and my senior brother entered into the car.', '{My elder brother and I} {got into} the car.', 'Sentence 6'))
 + sec('Let us solve five together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('The principal ___ on the need for discipline.<br>A.&nbsp;stressed &nbsp; B.&nbsp;laid emphasis<br>C.&nbsp;emphasised &nbsp; D.&nbsp;discussed', ['There is "on" after the gap. Which one needs "on"?', '"Stress", "emphasise" and "discuss" don\'t take a small word.', '"Emphasis" is a noun, and we say "lay emphasis <b>on</b>".', 'The answer is B, {laid emphasis}.']),
  ('Which sentence is correct?<br>A.&nbsp;I am having a car.<br>B.&nbsp;I have a car.<br>C.&nbsp;I am have a car.<br>D.&nbsp;I having a car.', ['"Have" means "own" here. It is a state, not an action.', 'A state doesn\'t take -ing.', 'The answer is B.']),
  ('He has warned us ___.<br>A.&nbsp;severally &nbsp; B.&nbsp;several times<br>C.&nbsp;several time &nbsp; D.&nbsp;for severally', ['The meaning is "many times".', '"Severally" means separately. It is the trap.', 'The answer is B, {several times}.']),
  ('Which one has no tautology?<br>A.&nbsp;He reversed back.<br>B.&nbsp;It was a free gift.<br>C.&nbsp;She repeated the question.<br>D.&nbsp;They descended down.', ['"Reverse" already has "back". "Gift" already has "free". "Descend" already has "down".', 'C has nothing extra.', 'The answer is C.']),
  ('My uncle is ___, so you can\'t see him today.<br>A.&nbsp;not on seat &nbsp; B.&nbsp;not in his office<br>C.&nbsp;not on his sit &nbsp; D.&nbsp;out of seat', ['We say "not on seat" in our offices, but it is not Standard English.', 'The answer is B, {not in his office}.'])]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('My name (is*/are) Tola Ojo. Last week, I called my friend (several times*/severally), but he did not (reply to*/reply) me. So my brother and (I*/me) went to his house. He said, "My phone was (off*/offed)." We (discussed*/discussed about) the school trip. He is good (at*/in) planning things. He gave me some useful (information*/informations). At six, his mother (saw us off*/escorted us) at the gate. I promised to (return*/return back) the next day.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Don\'t write', 'Write'], [('~off the light~', 'switch off the light'), ('~my names are~', 'my name is'), ('~severally~', 'several times'), ('~reply me~', 'reply to me'), ('~discuss about~', 'discuss'), ('~cope up with~', 'cope with'), ('~a staff~', 'a member of staff'), ('~this my book~', 'this book of mine'), ('~return back~', 'return'), ('~good in~', 'good at'), ('~I use to go~', 'I usually go'), ('~all what he said~', 'all that he said'), ('~senior brother~', 'elder brother')], 'sum')))
_q = asker(177)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
C = 'Which sentence is correct in Standard English?'
QUIZ = [
 q(C, 'Please switch off the fan.', 'Please off the fan./Please offing the fan./Please put the fan off it.', '"Off" is not a verb. Use "switch off".'),
 q(C, 'My name is Halima Yusuf.', 'My names are Halima Yusuf./My names is Halima Yusuf./My name are Halima Yusuf.', 'It is one name with two parts.'),
 q(C, 'I have warned you several times.', 'I have warned you severally./I have warned you several time./I have severally times warned you.', '"Severally" means separately.'),
 q(C, 'We discussed the matter.', 'We discussed about the matter./We discussed on the matter./We discussed over about the matter.', '"Discuss" takes no small word after it.'),
 q(C, 'Please reply to my letter.', 'Please reply my letter./Please reply for my letter./Please reply on my letter.', 'We "reply to" a letter or a person.'),
 q(C, 'He has returned.', 'He has returned back./He has return back./He has returned back again.', '"Return" already means "come back".'),
 q(C, 'She is a member of staff.', 'She is a staff./She is a staffs./She is one staff here.', '"Staff" means all the workers.'),
 q(C, 'This car of mine is old.', 'This my car is old./My this car is old./This mine car is old.', '"This" and "my" can\'t stand together.'),
 q(C, 'I can smell something burning.', 'I am hearing a smell of burning./I hear something smelling burning./I am listening to a burning smell.', 'You hear a sound. You smell a smell.'),
 q(C, 'He doesn\'t eat meat.', 'He don\'t eat meat./He doesn\'t eats meat./He not eat meat.', 'After "doesn\'t", the verb has no S.'),
 q(C, 'Did you see the film?', 'Did you saw the film?/Did you seen the film?/Do you saw the film?', 'After "did", use the simple verb.'),
 q(C, 'I saw him yesterday.', 'I have seen him yesterday./I had see him yesterday./I seen him yesterday.', '"Yesterday" needs the past: saw.'),
 q(C, 'The reason is that he was ill.', 'The reason is because he was ill./The reason is because of he was ill./The reason because he was ill.', '"Reason" and "because" have the same meaning, so don\'t use both.'),
 q(C, 'All that he said was true.', 'All what he said was true./All which what he said was true./All whats he said was true.', 'After "all", use "that".'),
 q('The day that comes after tomorrow is', 'the day after tomorrow', 'next tomorrow/tomorrow next/upper tomorrow', '"Next tomorrow" is not Standard English.'),
 q('I want to ___ on Saturday.', 'have a haircut', 'barb my hair/barber my hair/barb a haircut', '"Barb" does not mean to cut hair.'),
 q('We were late because of a ___.', 'traffic jam', 'go-slow/hold-up of go-slow/slow-go', '"Go-slow" is our own word for it.'),
 q('He is my ___ brother.', 'elder', 'senior/bigger senior/more elder', 'In a family, say "elder" or "older".'),
 q('I can\'t cope ___ this noise.', 'with', 'up with/up/at', 'There is no "up" in "cope with".'),
 q('She is very good ___ Mathematics.', 'at', 'in/on/for', 'We say "good at".'),
 q('The woman is married ___ three children.', 'and has', 'with/of/to', '"Married with" sounds as if the children are her husbands.'),
 q('Everybody came ___ the heavy rain.', 'despite', 'despite of/inspite/in spite', 'Say "despite" or "in spite of".'),
 q('The teacher gave us some useful ___.', 'information', 'informations/an information/informations them', '"Information" never takes S.'),
 q('He bought new ___ for the house.', 'furniture', 'furnitures/a furnitures/furnitures them', '"Furniture" never takes S.'),
 q('You told her, ___?', 'didn\'t you', 'isn\'t it/abi/not so', '"Told" is in the past, so borrow "did".'),
 q('They are coming, ___?', 'aren\'t they', 'isn\'t it/are they/is it', 'The tag must match "they are".'),
 q('Which expression repeats itself?', 'new innovation', 'big house/old man/cold water', 'An innovation is already something new.'),
 q('Which expression does NOT repeat itself?', 'red car', 'free gift/reverse back/repeat again', 'A car can have any colour, so "red" adds something.'),
 q('"Meet me at 7 p.m. in the evening." Which words should go?', 'in the evening', 'Meet me/at 7/me at', '"P.m." already shows that it is after noon.'),
 q('I ___ to the gym every Monday. I still go there.', 'go', 'use to go/used to go/am used to go', '"Used to go" means that you have stopped.'),
 q('My visitor was leaving, so I ___.', 'saw him off', 'escorted him away out/see him off/dropped him on leg', 'We "see somebody off" when they are leaving.'),
 q('"Tunde and ___ will cook."', 'I', 'me/myself/mine', 'Remove Tunde: "I will cook."'),
 q('The gift was for my sister and ___.', 'me', 'I/myself/mine', 'After "for", use "me".'),
 q('The correct way to say "I am with your key" is', 'I have your key.', 'I am having your key./I am holding with your key./Your key is with my body.', '"Have" shows that it is in your hand or bag.'),
 q('He requested ___ a glass of water.', 'no word is needed', 'for/of/about', 'The verb "request" takes no small word.'),
 q('I ___ two sisters.', 'have', 'am having/am have/having', 'It is a state, so don\'t use -ing.'),
 q('___ people attended the wedding.', 'Two hundred', 'Two hundreds/Two hundreds of/Two-hundreds', 'After a number, "hundred" has no S.'),
 q('In which sentence is "severally" used correctly?', 'They were questioned severally, one after another.', 'I called you severally last night./He has travelled severally this year./I have severally told you to stop.', 'Here it means separately, each one alone.'),
 q('She ___ her mother.', 'resembles', 'resembles with/is resembling to/resembles to', '"Resemble" takes no small word.'),
 q('Which one is correct?', 'Turn off the tap.', 'Close the tap water./Off the tap./Lock the water off.', 'We "turn" a tap off and on.'),
]
