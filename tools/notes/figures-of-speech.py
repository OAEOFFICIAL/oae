"""Figures of speech. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, game, passage, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Figures of speech', 'figures-of-speech'
TITLE = 'Figures of speech: simple notes and 40 questions'
DESC = 'Figures of speech explained in very simple English for JAMB, WAEC and Literature students. Learn simile, metaphor, irony and many more with clear examples, then answer 40 questions.'
LEAD = 'A <b>figure of speech</b> is a special way of using words. It paints a picture, and you should not take it word for word.'
NEXT = '<a href="/quizzes/study-notes/english/sentence-interpretation/">Next: Sentence interpretation</a>'
HERO, SCRIPT = game('What is happening in this sentence?', [
 ('He is <b>as brave as</b> a lion.', ['Simile', 'Metaphor', 'Irony'], 0, 'It compares two things with "as". That is a <b>simile</b>.', 'good'),
 ('The bees went <b>buzz</b>.', ['Hyperbole', 'Onomatopoeia', 'Paradox'], 1, '"Buzz" sounds like the real thing. That is <b>onomatopoeia</b>.', 'shake'),
 ('I have told you <b>a million times</b>!', ['Euphemism', 'Simile', 'Hyperbole'], 2, 'Nobody counted to a million. It is made very big. That is <b>hyperbole</b>.', 'grow'),
 ('The wind <b>whispered</b> in the trees.', ['Personification', 'Irony', 'Pun'], 0, 'Only people whisper. The wind is behaving like a person. That is <b>personification</b>.', 'good'),
 ('He is <b>a lion</b> in battle.', ['Simile', 'Metaphor', 'Oxymoron'], 1, 'There is no "like" and no "as". It says he <b>is</b> a lion. That is a <b>metaphor</b>.', 'good')])
HERO += '<style>.top h1{font-size:clamp(2.6rem,13vw,5.4rem)}</style>'
IDEAS = [('Comparing one thing with another', [
 ('Simile', 'A <b>simile</b> says that one thing is <b>like</b> another thing. Look for the words "like" and "as".',
  [('e', 'Her smile is [like] the morning sun.'), ('e', 'He is [as] tall [as] a palm tree.'), ('e', 'The boy ran [like] the wind.')],
  'But not every "like" makes a simile. "I <b>like</b> rice" is not a comparison. And "Ada looks like her mother" is only a fact. In a simile, the two things must be <b>different in kind</b>, like a smile and the sun.',
  'Is this a simile? "His hands were as cold as ice."', '{Yes}. It compares hands with ice, using "as".'),
 ('Metaphor', 'A <b>metaphor</b> does not say "like". It says that one thing <b>is</b> another thing. It is stronger than a simile.',
  [('e', '<b>Simile:</b> He is like a lion in battle.'), ('e', '<b>Metaphor:</b> He is [a lion] in battle.'), ('e', '<b>Metaphor:</b> The classroom was [a market]. {It was very noisy.}')],
  'Sometimes the metaphor hides inside the verb. "She <b>swallowed</b> her pride." Pride is not food, but the writer treats it like food. That is also a metaphor.',
  '"My phone is a dinosaur." What does it mean, and what is it called?', 'The phone is {very old}. It is a {metaphor}.'),
 ('Personification', 'Look at the first part of the word: <b>person</b>. It gives the actions or feelings of a person to something that is not a person.',
  [('e', 'The sun [smiled] on us.'), ('e', 'Hunger [knocked] at our door.'), ('e', 'The old car [coughed] and [refused] to move.')],
  'Ask yourself, "Can this thing really do that?" The sun has no mouth. So it is personification.',
  'Find the personification: "The night was dark, and the trees danced."', '{The trees danced}. Only people dance.'),
 ('Apostrophe', 'This is not the punctuation mark. Here, <b>apostrophe</b> means speaking to somebody who is dead or absent, or to a thing, as if it can hear you.',
  [('e', '[O Death], where is your sting?'), ('e', '[Rain, rain], go away!'), ('e', '[Nigeria], when will your children rest?')],
  'How is it different from personification? In personification, you talk <b>about</b> the thing. In apostrophe, you talk <b>to</b> the thing.',
  '"Sleep, why have you run away from me?" What is it?', '{Apostrophe}. The speaker is talking to sleep.')]),
('Opposites and surprises', [
 ('Irony', 'In <b>irony</b>, the real meaning is the opposite of the words, or the result is the opposite of what we expect.',
  table(['Kind', 'What happens', 'Example'], [('<b>Verbal irony</b>', 'You say the opposite of what you mean.', 'You see a dirty room and say, "How clean!"'), ('<b>Situational irony</b>', 'The result is the opposite of what we expect.', 'The fire station burned down.'), ('<b>Dramatic irony</b>', 'The audience knows something that the character does not know.', 'We can see the thief behind the door, but the owner says, "I am safe now."')]),
  '<b>Sarcasm</b> is verbal irony that wants to hurt somebody: "You came at noon? Thank you for being so early!"',
  'A swimming teacher drowned in a small pool. Which kind of irony is this?', '{Situational irony}. We don\'t expect a swimming teacher to drown.'),
 ('Oxymoron', 'An <b>oxymoron</b> puts two opposite words <b>side by side</b>.',
  [('e', 'a [deafening silence]'), ('e', 'an [open secret]'), ('e', 'a [bitter-sweet] victory'), ('e', '[living dead]')],
  'It is always short. Two words, standing together and fighting each other.',
  'Find the oxymoron: "The wise fool sat quietly."', '{Wise fool}. A fool is not wise, but the two words stand together.'),
 ('Paradox', 'A <b>paradox</b> is a full statement. It looks false or impossible when you first hear it. But when you think about it, you find that it is true.',
  [('e', '[The more you give, the more you have.] {When you help people, you gain friends and joy.}'), ('e', '[To win the war, he had to lose a battle.]'), ('e', '[I must be cruel to be kind.]')],
  'How do you separate it from an oxymoron? An oxymoron is two words. A paradox is a whole idea.',
  '"The child is father of the man." How can this be true?', 'What you are as a child {makes you the adult} that you become. It is a paradox.'),
 ('Antithesis', '<b>Antithesis</b> puts two opposite ideas in one sentence, and the two sides are balanced, like a scale.',
  [('e', 'Man [proposes], God [disposes].'), ('e', 'To [err] is human; to [forgive] is divine.'), ('e', 'Many are [called], but few are [chosen].')],
  'In a paradox, the sentence seems impossible. In antithesis, it is not impossible. It only shows a clear contrast.',
  '"Speech is silver, but silence is gold." Which figure is it?', '{Antithesis}. Speech and silence are balanced on two sides.')]),
('Making it bigger, smaller or softer', [
 ('Hyperbole', '<b>Hyperbole</b> makes something much bigger than it really is. People don\'t say it to deceive you. They want you to feel it.',
  [('e', 'I am so hungry that I could [eat a whole cow].'), ('e', 'She cried [a river of tears].'), ('e', 'I have been waiting here [for a thousand years].')],
  'We say it as "hy-PER-bo-lee". It has four parts, not three.',
  'Is this hyperbole? "My bag weighs a ton."', '{Yes}. A ton is a thousand kilos. The bag is only heavy.'),
 ('Litotes', '<b>Litotes</b> is the quiet one. It says something good or big in a small way. It usually uses a "no" word.',
  [('e', 'He is [not a bad] player. {He is a good player.}'), ('e', 'She is [no fool]. {She is very clever.}'), ('e', 'It was [no small] task. {It was a big task.}')],
  'Hyperbole shouts. Litotes whispers.',
  '"The food was not bad at all." What does the speaker mean?', 'The food was {good}. It is litotes.'),
 ('Euphemism', 'A <b>euphemism</b> is a soft way to say something hard, sad or embarrassing. We use it so that we don\'t hurt people.',
  [('e', 'His father [passed away]. {He died.}'), ('e', 'She is [in the family way]. {She is pregnant.}'), ('e', 'He was [asked to go]. {He was sacked.}'), ('e', 'I want to [ease myself]. {I want to use the toilet.}')],
  '', '"They have laid him to rest." What does it mean?', 'They have {buried} him. It is a euphemism.')]),
('Using one thing for another', [
 ('Metonymy', 'In <b>metonymy</b>, you don\'t use the real name. You use the name of something that is <b>closely linked</b> to it.',
  [('e', 'The [pen] is mightier than the [sword]. {Writing is stronger than fighting.}'), ('e', '[Aso Rock] has not replied. {The presidency has not replied.}'), ('e', 'The [crown] owns this land. {The king or queen owns it.}')],
  'A crown is not a part of the king\'s body. It is only linked to him. That is the key.',
  '"The kettle is boiling." What is really boiling?', 'The {water}. It is metonymy, because the kettle is linked to the water.'),
 ('Synecdoche', 'In <b>synecdoche</b>, you use a <b>part</b> of something to mean the whole thing. Or you use the whole thing to mean a part. We say it as "si-NEK-do-kee".',
  [('e', 'We need more [hands] on the farm. {We need more workers.}'), ('e', 'He has five [mouths] to feed. {He has five people to feed.}'), ('e', '[Nigeria] won the match. {The Nigerian team won it. Here the whole stands for a part.}')],
  'A hand is a real part of a worker. So ask, "Is it a <b>part</b>?" If yes, it is synecdoche. If it is only <b>linked</b>, it is metonymy.',
  '"Fifty head of cattle" means fifty cows. Metonymy or synecdoche?', '{Synecdoche}. The head is a part of the cow.')]),
('Playing with sound', [
 ('Alliteration', '<b>Alliteration</b> repeats the same consonant sound at the <b>beginning</b> of words that are close together.',
  [('e', '[P]eter [p]icked a [p]ound of [p]epper.'), ('e', 'The [b]ig [b]rown [b]ear [b]it the [b]oy.')],
  'Listen to the sound, not the letter. "<b>C</b>ool <b>k</b>ings" is alliteration, because both begin with "k". "<b>C</b>ity <b>c</b>lub" is not, because one begins with "s" and the other begins with "k".',
  'Which sound repeats in "Seven silly sailors sang"?', 'The {s} sound.'),
 ('Assonance', '<b>Assonance</b> repeats the same <b>vowel</b> sound inside words that are close together.',
  [('e', 'The r[ai]n in Sp[ai]n f[a]lls m[ai]nly on the pl[ai]n. {Listen to the sound in rain, Spain, mainly and plain.}'), ('e', 'The l[igh]t on the wh[i]te k[i]te.')],
  'To remember: <b>A</b>ssonance is for <b>A, E, I, O, U</b>, the vowels.',
  'Which one is assonance: "big brown bag" or "deep green sea"?', '{Deep green sea}. The "ee" sound repeats. The first one is alliteration.'),
 ('Onomatopoeia', 'In <b>onomatopoeia</b>, the word sounds like the thing it names. Say it slowly: "on-o-mat-o-PEE-a".',
  [('e', 'The bees [buzzed]. The snake [hissed]. The door [banged].'), ('e', 'Others: [splash, crash, tick-tock, whisper, sizzle, clap]')],
  '', 'Find it: "The oil sizzled in the pan."', '{Sizzled}. It sounds like oil in a hot pan.'),
 ('Pun', 'A <b>pun</b> is a joke that uses a word with two meanings, or two words that sound the same.',
  [('e', 'Seven days without water makes one [weak]. {It sounds like "week".}'), ('e', 'The banker lost [interest] in his job. {Interest is money from a bank. It also means wanting to know about something.}')],
  '', '"The teacher of Geography knows his place." Which word has two meanings?', '{Place}. It means a location, and also his position.'),
 ('Repetition and refrain', '<b>Repetition</b> means using a word or a group of words again and again, to make it strong. When a full line comes back in a poem or a song, it is called a <b>refrain</b>.',
  [('e', '[Never, never, never] give up.'), ('e', 'We will fight [for our land], we will fight [for our children], we will fight [for our future].')],
  'When the repeated words come at the <b>beginning</b> of each part, as in the second example, some books call it <b>anaphora</b>.',
  'Why does a speaker say "Education, education, education"?', 'To make the word {strong}, so that people will remember it.')]),
('Others you will meet', [
 ('Rhetorical question', 'This is a question that needs <b>no answer</b>. The speaker already knows the answer. He only wants you to think.',
  [('e', 'Who does not want to succeed?'), ('e', 'Can a leopard change its spots?')],
  'You will find many of them in speeches and debates.',
  'Your mother says, "Do I look like your mate?" Does she want an answer?', '{No}! And please don\'t give one.'),
 ('Climax and anticlimax', 'In a <b>climax</b>, the ideas climb up like a staircase. The last one is the most important. In an <b>anticlimax</b>, the ideas are climbing, and then they suddenly fall to something small or funny.',
  [('e', '<b>Climax:</b> He won the class, the school, the state and [the whole nation].'), ('e', '<b>Anticlimax:</b> In the fire, he lost his house, his car and [his toothbrush].')],
  'Another name for anticlimax is <b>bathos</b>.',
  '"She came, she spoke, she changed the world." Climax or anticlimax?', '{Climax}. Each one is bigger than the one before it.'),
 ('Allusion', 'An <b>allusion</b> is a short mention of a person, a place or a story that many people know. The writer doesn\'t explain it. He expects you to know it.',
  [('e', 'He has the patience of [Job]. {Job is a man in the Bible who suffered but waited.}'), ('e', 'Their love was like [Romeo and Juliet\'s].'), ('e', 'He was the [Judas] in our group. {He betrayed us.}')],
  'Don\'t mix it up with "illusion", which means something that deceives your eyes.',
  '"She has the wisdom of Solomon." What does it mean?', 'She is {very wise}. Solomon is known for his wisdom.'),
 ('Symbolism', 'A <b>symbol</b> is a real thing that stands for an idea.',
  [('e', 'A [dove] stands for peace.'), ('e', 'The [green] on the Nigerian flag stands for agriculture, and the [white] stands for peace.'), ('e', 'A [broken chain] can stand for freedom.')],
  'In a story, ask why the writer keeps talking about one thing, like a river or an old tree. It may be a symbol.',
  'What do we use a red heart to stand for?', '{Love}.')])]
TWINS = [('Simile, metaphor', 'Is there "like" or "as"? Yes: simile. No: metaphor.'), ('Personification, apostrophe', 'Talking about it: personification. Talking to it: apostrophe.'), ('Oxymoron, paradox', 'Two words side by side: oxymoron. A full idea: paradox.'), ('Paradox, antithesis', 'It looks impossible: paradox. It only shows a contrast: antithesis.'), ('Metonymy, synecdoche', 'Linked to it: metonymy. A part of it: synecdoche.'), ('Alliteration, assonance', 'First consonant sound: alliteration. Vowel sound: assonance.'), ('Hyperbole, litotes', 'Much bigger: hyperbole. Smaller, with a "no" word: litotes.'), ('Irony, sarcasm', 'The opposite of what you mean: irony. Irony that wants to hurt: sarcasm.')]
BODY = (
 sec('What is a figure of speech?', 'Your friend says, "Chemistry is killing me." Will you call an ambulance? No. You know that Chemistry is only hard for him. He used a <b>figure of speech</b>.',
  'We have two ways of speaking:', ex([('e', '<b>Literal:</b> The words mean exactly what they say. "The sun is hot."'), ('e', '<b>Figurative:</b> The words paint a picture. "The sun is a ball of anger."')]),
  'Writers use figures of speech because plain words can be boring. "He ran fast" is fine. But "He ran like a goat that saw a lion" makes you <b>see</b> him.',
  turn('Is this literal or figurative? "My teacher has a heart of stone."', '{Figurative}. Nobody has a stone inside his chest. It means that the teacher shows no pity.'))
 + sec('Where you will meet them', 'In JAMB, they can appear in comprehension, sentence interpretation and the grammar questions. In WAEC and NECO, the comprehension passage often asks you to <b>name</b> one. And if you offer Literature, you can\'t do without them.',
  'To get the marks, you must do two things: <b>name</b> it correctly, and say what it <b>means</b>.')
 + sec('Four steps to name any figure', steps([('Ask, "Is this really possible?"', 'If it is not, it is figurative.'), ('Look for a comparison.', 'With "like" or "as", it is a simile. Without them, it is a metaphor or personification.'), ('Look for opposites or sizes.', 'Is it fighting itself? Is it too big or too small?'), ('Listen.', 'Say it aloud. Does a sound repeat? Does a word sound like its meaning?')]))
 + sec(f'{count(IDEAS)} figures to know', "Don't learn all of them in one day. Take four a day. Read one, answer the question under it, then make your own example.", rules(IDEAS), id='figures')
 + sec('The ones that confuse people', 'These pairs look alike. Learn the one small question that separates them.', table(['The pair', 'How to separate them'], [(f'<b>{a}</b>', b) for a, b in TWINS]))
 + sec('Find them in a story', 'Read this story slowly. There are seven figures of speech in it. Try to find them before you look at the answers.', passage('The Last Bus', [
   'The evening was as black as charcoal, and the wind whispered secrets to the trees. Uncle Dele had been waiting for a thousand years, or so it felt. His stomach was a drum, beating for food.',
   '"O bus," he cried, "why have you forgotten me?" At last, the old bus arrived, coughing and sneezing. Bang! The door flew open. "What a beautiful new bus!" Uncle Dele said, looking at the broken seats.']),
   turn('as black as charcoal', '{Simile}. It uses "as ... as".', 'Number 1'), turn('the wind whispered secrets', '{Personification}. The wind is behaving like a person.', 'Number 2'), turn('waiting for a thousand years', '{Hyperbole}. It is much longer than the real time.', 'Number 3'), turn('His stomach was a drum', '{Metaphor}. It says the stomach is a drum.', 'Number 4'), turn('O bus, why have you forgotten me?', '{Apostrophe}. He is talking to the bus.', 'Number 5'), turn('Bang!', '{Onomatopoeia}. The word sounds like the noise.', 'Number 6'), turn('"What a beautiful new bus!"', '{Irony}. The bus is old and broken, so he means the opposite.', 'Number 7'),
   'Did you see "coughing and sneezing"? That is also personification. If you found it, well done!')
 + sec('How to answer in a theory exam', 'The question may say, "What figure of speech is used in the expression <i>a sea of heads</i>, and what does it mean?" Write a full answer:', ex([('r', 'The figure of speech is {metaphor}. It means that {the crowd was very large}.'), ('w', 'It is a figure of speech.'), ('w', 'metaphore')]), 'Spell the name correctly. These are the hard ones: <b>simile</b> (not "similie"), <b>metaphor</b>, <b>hyperbole</b>, <b>onomatopoeia</b>, <b>synecdoche</b> and <b>euphemism</b>.')
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('"The leaves danced in the breeze."<br>A.&nbsp;simile &nbsp; B.&nbsp;personification<br>C.&nbsp;hyperbole &nbsp; D.&nbsp;irony', ['Can leaves really dance? No. So it is figurative.', 'There is no "like" or "as", so A is out.', 'Dancing is something that people do.', 'The answer is B, {personification}.']),
  ('"Parting is such sweet sorrow."<br>A.&nbsp;oxymoron &nbsp; B.&nbsp;metonymy<br>C.&nbsp;simile &nbsp; D.&nbsp;pun', ['I see "sweet sorrow". Sorrow is not sweet.', 'Two opposite words stand side by side.', 'The answer is A, {oxymoron}.']),
  ('"The White House has rejected the plan."<br>A.&nbsp;personification &nbsp; B.&nbsp;synecdoche<br>C.&nbsp;metonymy &nbsp; D.&nbsp;hyperbole', ['A house can\'t reject a plan. The writer means the American president and his team.', 'Is the house a part of the president? No. It is only linked to him.', 'So it is not synecdoche.', 'The answer is C, {metonymy}.']),
  ('"She is not unaware of the danger."<br>A.&nbsp;litotes &nbsp; B.&nbsp;paradox<br>C.&nbsp;climax &nbsp; D.&nbsp;pun', ['I see two "no" words: "not" and "un-".', 'The real meaning is that she knows about it very well. It is said in a quiet way.', 'The answer is A, {litotes}.']),
  ('"His words were a knife in my heart."<br>A.&nbsp;simile &nbsp; B.&nbsp;euphemism<br>C.&nbsp;metaphor &nbsp; D.&nbsp;apostrophe', ['It compares words with a knife.', 'There is no "like" or "as". It says they <b>were</b> a knife.', 'The answer is C, {metaphor}. It means that his words hurt me badly.']),
  ('"Grandpa has gone to meet his ancestors."<br>A.&nbsp;irony &nbsp; B.&nbsp;euphemism<br>C.&nbsp;allusion &nbsp; D.&nbsp;litotes', ['He did not travel. It means that he has died.', 'The speaker used soft words for something sad.', 'The answer is B, {euphemism}.']),
  ('"All the sails on the sea turned towards the harbour."<br>A.&nbsp;metonymy &nbsp; B.&nbsp;synecdoche<br>C.&nbsp;personification &nbsp; D.&nbsp;oxymoron', ['"Sails" means ships here.', 'A sail is a real part of a ship.', 'A part stands for the whole.', 'The answer is B, {synecdoche}.']),
  ('"Ask not what your country can do for you; ask what you can do for your country."<br>A.&nbsp;antithesis &nbsp; B.&nbsp;onomatopoeia<br>C.&nbsp;simile &nbsp; D.&nbsp;euphemism', ['The sentence has two balanced sides.', 'The second side turns the first side around.', 'The answer is A, {antithesis}.'])]))
 + sec('Choose the right name', 'Tap the correct figure of speech.', story('"Busy as a bee" is a (simile*/metaphor). "Life is a journey" is a (metaphor*/simile). "The stars winked at me" is (personification*/irony). "I died of laughter" is (hyperbole*/litotes). "An open secret" is an (oxymoron*/allusion). "The snake hissed" is (onomatopoeia*/a pun). "He is no fool" is (litotes*/hyperbole). "She passed away" is a (euphemism*/paradox). "Big brown bears" is (alliteration*/assonance). "More hands are needed" is (synecdoche*/simile).'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Figure', 'Remember'], [('Simile', 'like, as'), ('Metaphor', 'It is the thing.'), ('Personification', 'behaves like a person'), ('Apostrophe', 'speaks to it'), ('Irony', 'the opposite'), ('Oxymoron', 'two fighting words'), ('Paradox', 'looks false, but is true'), ('Antithesis', 'two balanced opposites'), ('Hyperbole', 'too big'), ('Litotes', 'too small, with "no"'), ('Euphemism', 'soft words'), ('Metonymy', 'linked to it'), ('Synecdoche', 'a part of it'), ('Alliteration', 'the first sound repeats'), ('Assonance', 'the vowel sound repeats'), ('Onomatopoeia', 'sounds like its meaning'), ('Allusion', 'mentions a known story')], 'sum')))
_q = asker(83)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
W = 'Which figure of speech is this? '
QUIZ = [
 q(W + '"The baby\'s skin is as soft as cotton."', 'simile', 'metaphor/irony/paradox', 'It compares two things with "as ... as".'),
 q(W + '"Time is money."', 'metaphor', 'simile/pun/apostrophe', 'It says one thing is another thing, without "like" or "as".'),
 q(W + '"The flood swallowed the village."', 'personification', 'simile/euphemism/allusion', 'Swallowing is done by a living thing. The flood behaves like one.'),
 q(W + '"O Sleep, come and carry me away!"', 'apostrophe', 'personification/simile/climax', 'The speaker is talking directly to sleep.'),
 q(W + '"I have a mountain of homework tonight, about ten tons of it!"', 'hyperbole', 'litotes/irony/oxymoron', 'The amount is made far bigger than it really is.'),
 q(W + '"She is not the worst singer in the choir." (She sings well.)', 'litotes', 'hyperbole/simile/allusion', 'It praises her in a quiet way, with a "no" word.'),
 q(W + '"The old man has breathed his last."', 'euphemism', 'hyperbole/pun/irony', 'It is a soft way to say that he died.'),
 q(W + '"There was a loud silence in the hall."', 'oxymoron', 'simile/allusion/climax', '"Loud" and "silence" are opposites, side by side.'),
 q(W + '"You have to spend money to make money."', 'paradox', 'simile/onomatopoeia/euphemism', 'It looks impossible at first, but it is true.'),
 q(W + '"United we stand, divided we fall."', 'antithesis', 'simile/pun/euphemism', 'Two opposite ideas are balanced: united and divided, stand and fall.'),
 q(W + '"The drum went boom, boom, boom."', 'onomatopoeia', 'irony/paradox/metonymy', '"Boom" sounds like a drum.'),
 q(W + '"Silly Sally swiftly shooed seven sheep."', 'alliteration', 'assonance/allusion/irony', 'Close words begin with similar consonant sounds.'),
 q(W + '"Go slow over the road."', 'assonance', 'alliteration/pun/metonymy', 'The vowel sound in go, slow, over and road repeats.'),
 q(W + '"The pen is mightier than the sword."', 'metonymy', 'simile/synecdoche/pun', 'The pen is linked to writing, and the sword is linked to war.'),
 q(W + '"He has six mouths to feed."', 'synecdoche', 'metonymy/hyperbole/irony', 'The mouth is a part of a person, and it stands for the whole person.'),
 q(W + '"What a punctual boy!" said the teacher, when Tayo came two hours late.', 'irony', 'hyperbole/simile/apostrophe', 'The teacher means the opposite of what he says.'),
 q(W + '"He lost his job, his home, his family and his left sock."', 'anticlimax', 'climax/paradox/simile', 'The ideas climb, then fall suddenly to something small.'),
 q(W + '"He won the street, the town, the state and the nation."', 'climax', 'anticlimax/irony/pun', 'Each idea is bigger than the one before it.'),
 q(W + '"Who can count the stars in the sky?"', 'rhetorical question', 'apostrophe/litotes/euphemism', 'The speaker does not expect an answer.'),
 q(W + '"He is as strong as Samson."', 'simile and allusion', 'metaphor and pun/irony and litotes/climax and oxymoron', '"As ... as" makes it a simile. Samson is a known person from the Bible, so it is also an allusion.'),
 q('Which of these is a simile?', 'She sings like a bird.', 'She is a bird in the choir./The bird laughed at me./She likes birds.', 'It compares her with a bird, using "like". In "She likes birds", there is no comparison.'),
 q('Which of these is a metaphor?', 'My brother is a walking dictionary.', 'My brother is like a dictionary./My brother bought a dictionary./My brother is as good as a dictionary.', 'It says that he is a dictionary. He knows many words.'),
 q('Which of these is a personification?', 'The flowers nodded their heads.', 'The flowers were very red./The flowers were like stars./The girl nodded her head.', 'Flowers are behaving like people.'),
 q('What is the difference between a simile and a metaphor?', 'A simile uses "like" or "as".', 'A simile is always longer./A metaphor uses "like" or "as"./A metaphor is only used in poems.', 'Both compare. Only the simile uses "like" or "as".'),
 q('"We need fresh blood in this company." The expression means that the company needs', 'new workers', 'a blood bank/a clinic/more red paint', '"Blood" stands for people here.'),
 q('"The examination was a walk in the park." It means that the examination was', 'very easy', 'written outside/very long/done while walking', 'It is a metaphor. A walk in the park is easy and pleasant.'),
 q('"Her heart sank." It means that she', 'became sad or lost hope', 'had a heart disease/fell into the water/became very happy', 'It is figurative. Nothing happened to her real heart.'),
 q('In "The kettle is boiling", the word "kettle" stands for', 'the water', 'the fire/the cook/the kitchen', 'The water boils, not the kettle. This is metonymy.'),
 q('Which one is an oxymoron?', 'cruel kindness', 'cold water/brave soldier/tall tree', 'Cruelty and kindness are opposites.'),
 q('Which word is an example of onomatopoeia?', 'splash', 'water/river/swim', '"Splash" sounds like something falling into water.'),
 q('"Farewell, my old school! You made me who I am." The speaker is', 'talking to the school', 'describing the building only/asking for an answer/making a joke', 'He speaks to the school as if it can hear. This is an apostrophe.'),
 q('"The audience knows that the king\'s friend is the killer, but the king trusts him." This is', 'dramatic irony', 'verbal irony/hyperbole/a pun', 'The audience knows something that the character doesn\'t know.'),
 q('"A police station was robbed last night." This is an example of', 'situational irony', 'verbal irony/litotes/personification', 'We expect a police station to be the safest place.'),
 q('In poetry, a line that returns again and again is called a', 'refrain', 'pun/paradox/litotes', 'A repeated line in a poem or a song is a refrain.'),
 q('"The dove landed between the two armies." The dove is most likely a symbol of', 'peace', 'war/hunger/wealth', 'A white dove is a common symbol of peace.'),
 q('Which word is spelt correctly?', 'hyperbole', 'hyperbolee/hiperbole/hyperbowl', 'We say "hy-PER-bo-lee", but we write "hyperbole".'),
 q('"He has a Midas touch. Everything he starts makes money." This is', 'an allusion', 'a pun/onomatopoeia/litotes', 'It mentions Midas, the king in an old story who turned things to gold.'),
 q('"The soldiers fought like lions" is a simile because it', 'compares the soldiers with lions, using "like"', 'says that the soldiers are lions/repeats the same sound/means the opposite of what it says', '"Like" is the sign of a simile.'),
 q('"I used to be a baker, but I could not make enough dough." This is', 'a pun', 'a simile/a euphemism/an apostrophe', '"Dough" is what bakers use. It is also an informal word for money.'),
 q('"All hands on deck!" The word "hands" means', 'workers or sailors', 'fingers/gloves/watches', 'A part stands for the whole person. This is synecdoche.'),
]
