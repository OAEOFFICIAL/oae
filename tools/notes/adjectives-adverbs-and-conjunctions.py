"""Word classes: adjectives, adverbs, conjunctions. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Adjectives, adverbs and joining words', 'parts-of-speech-the-big-picture adjectives adverbs conjunctions interjections'
TITLE = 'Word classes, adjectives, adverbs and conjunctions: notes and 40 questions'
DESC = 'Word classes, adjectives, adverbs, conjunctions and interjections explained in very simple English for JAMB and WAEC students, with examples, exercises and 40 questions.'
LEAD = 'Every word in a sentence has a job. On this page, you will learn how to find that job, then study the words that <b>describe</b> and the words that <b>join</b>.'
NEXT = '<a href="/quizzes/study-notes/english/verbs-and-voice/">Next: Verbs and voice</a>'
HERO = '''<div class="play ord"><p>Tap the words in the correct order.</p><div class="line2" id="ol" aria-live="polite"></div><div class="opts" id="oo"></div><p class="say" id="os" aria-live="polite"></p></div>
<style>.top h1{font-size:clamp(2.1rem,9.6vw,4.4rem)}.ord .line2{min-height:120px;background:var(--soft);border-radius:10px;padding:16px;margin:14px 0;display:flex;flex-wrap:wrap;gap:8px;align-content:center;justify-content:center;font:800 clamp(1.35rem,6.4vw,2rem)/1.2 Archivo,sans-serif;letter-spacing:-.02em}.line2 span{background:var(--gold);border-radius:6px;padding:4px 10px;animation:pop .35s cubic-bezier(.3,1.5,.5,1)}@keyframes pop{from{transform:translateY(30px) scale(.7);opacity:0}}.ord .opts{display:flex;flex-wrap:wrap;gap:8px;min-height:50px}.ord .opts button{min-height:48px;padding:0 15px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700}.ord .opts button:disabled{opacity:.25}.ord .say{min-height:5em;margin-top:14px}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);
const G=[[['two','big','old','wooden','boxes'],['old','boxes','two','wooden','big'],['How many?','What size?','How old?','What is it made of?','The noun comes last.']],[['a','beautiful','small','red','bag'],['red','small','bag','a','beautiful'],['Start with the article.','What do you think of it?','What size?','What colour?','The noun comes last.']],[['She','is','always','early'],['always','She','early','is'],['Who?','The verb "is" comes next.','"Always" comes after "is".','How is she?']]];
let i=0,n=0;
const show=()=>{n=0;$('ol').textContent='';$('oo').textContent='';$('os').textContent=G[i][2][0];G[i][1].forEach(t=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>{if(t!==G[i][0][n]){$('os').textContent='Not yet. '+G[i][2][n];return}
b.disabled=true;const s=document.createElement('span');s.textContent=t;$('ol').append(s);n++;if(n<G[i][0].length)$('os').textContent=G[i][2][n];else{$('os').textContent='Correct! '+G[i][0].join(' ')+'.';setTimeout(()=>{i=(i+1)%G.length;show()},3200)}};$('oo').append(b)})};show();
}</script>'''
IDEAS = [('Word classes', [
 ('The jobs that words do', 'A school has a principal, teachers, a cook and a guard. Each one has a job. Words are like that too. The job of a word is called its <b>word class</b> or <b>part of speech</b>.',
  table(['Word class', 'Its job', 'Examples'], [('<b>noun</b>', 'names something', 'Lagos, book, love'), ('<b>pronoun</b>', 'takes the place of a noun', 'he, it, them'), ('<b>verb</b>', 'shows an action or a state', 'run, is, think'), ('<b>adjective</b>', 'describes a noun', 'tall, red, honest'), ('<b>adverb</b>', 'tells us more about a verb, an adjective or another adverb', 'quickly, very, here'), ('<b>preposition</b>', 'shows how things are connected', 'in, on, under'), ('<b>conjunction</b>', 'joins', 'and, but, because'), ('<b>interjection</b>', 'shows a sudden feeling', 'wow, oh, alas')]),
  'Modern books add one more: the <b>determiner</b>. It stands before a noun: a, the, this, my, some. Older books put these words under adjectives.',
  'What is the word class of "under" in "The cat is under the table"?', '{Preposition}. It connects the cat and the table.'),
 ('One word can have many jobs', 'A man can be a father at home and a teacher at school. It is the same man, but he has a different job. So never decide from the word alone. Look at what it is doing <b>in the sentence</b>.',
  table(['Sentence', 'The job of "fast"'], [('He has a {fast} car.', '<b>adjective</b>: it describes the car'), ('He runs {fast}.', '<b>adverb</b>: it tells us how he runs'), ('They {fast} every Friday.', '<b>verb</b>: it is the action'), ('The {fast} ended at six.', '<b>noun</b>: it names something')]),
  'A quick test: if "the" can stand before it and nothing comes after it, it is a noun. If you can add -ed or -ing, it is probably a verb.',
  'What is "water" in "Please water the flowers"?', 'A {verb}. It is the action that you must do.')]),
('Adjectives', [
 ('What an adjective does', 'An <b>adjective</b> describes a noun. It answers questions like "What kind?", "Which one?" and "How many?" It can stand in two places.',
  [('e', '<b>Before the noun:</b> a {clever} girl'), ('e', '<b>After "is" and its friends:</b> The girl is {clever}.')],
  'In English, an adjective never takes S. Say "the <b>big</b> boys", not "the bigs boys".',
  'Find the adjectives: "The old man bought a red car."', '{Old} and {red}.'),
 ('Taste, smell, look, feel, sound', 'After these verbs, we describe the <b>thing</b>, not the action. So use an adjective, not an -ly word.',
  [('r', 'The soup tastes {good}.'), ('w', 'The soup tastes well.'), ('r', 'The rose smells {sweet}.'), ('w', 'The rose smells sweetly.'), ('r', 'She looks {happy}.'), ('w', 'She looks happily.')],
  'To test it, change the verb to "is". "The soup <b>is</b> good." If it makes sense, use the adjective.',
  'But be careful. "She looked <b>happily</b> at the baby" is correct, because here "looked" is a real action. She used her eyes.',
  'The music sounds ___. (beautiful/beautifully)', 'The music sounds {beautiful}. Test it: "The music is beautiful."'),
 ('The order of adjectives', 'When two or more adjectives come together, they follow an order. Your ear knows some of it already. "A big red bus" sounds good. "A red big bus" sounds strange.',
  table(['Order', 'Question', 'Example'], [('1', 'How many?', 'two'), ('2', 'What do you think of it?', 'beautiful'), ('3', 'What size?', 'small'), ('4', 'How old?', 'old'), ('5', 'What shape?', 'round'), ('6', 'What colour?', 'brown'), ('7', 'From where?', 'Nigerian'), ('8', 'Made of what?', 'wooden'), ('9', 'The noun', 'tables')]),
  'Nobody uses all of them at once. Two or three are enough. Just remember: <b>your opinion comes before the facts</b>, and <b>the material comes very close to the noun</b>.',
  'Arrange these: a (leather, black, lovely) bag', 'A {lovely black leather} bag. First opinion, then colour, then material.'),
 ('Boring or bored?', 'These two cause a lot of laughter. The <b>-ing</b> word describes the thing that <b>gives</b> the feeling. The <b>-ed</b> word describes the person who <b>has</b> the feeling.',
  [('e', 'The film is [boring]. I am [bored].'), ('e', 'The news is [surprising]. We are [surprised].'), ('e', 'The journey was [tiring]. She is [tired].')],
  'So if you say "I am boring", you are telling people that you make them sleep!',
  'The result was ___. My parents were ___. (disappointing/disappointed)', 'The result was {disappointing}. My parents were {disappointed}.'),
 ('Joined adjectives', 'We can join words with hyphens to make one adjective. Inside it, the noun does not take S.',
  [('r', 'a {ten-year-old} boy'), ('w', 'a ten-years-old boy'), ('r', 'a {five-star} hotel'), ('r', 'a {three-hour} exam'), ('r', 'The exam lasted three {hours}. (Here it is not a joined adjective.)')],
  '', 'They went on a ___ journey. (two-day/two-days)', 'A {two-day} journey.'),
 ('Words that only come after the verb', 'A few adjectives cannot stand before a noun. Most of them begin with <b>a-</b>: asleep, awake, alive, afraid, alone.',
  [('r', 'The baby is {asleep}.'), ('w', 'the asleep baby'), ('r', 'the {sleeping} baby'), ('r', 'The fish is {alive}. It is a {living} fish.')],
  '', 'Correct this: an afraid child', '{A frightened} child.')]),
('Adverbs', [
 ('What an adverb does', 'An <b>adverb</b> tells us more about a verb, an adjective, another adverb or a full sentence.',
  table(['It tells us', 'Examples', 'In a sentence'], [('<b>how</b>', 'slowly, well, hard', 'She sings {well}.'), ('<b>when</b>', 'now, yesterday, soon', 'He left {yesterday}.'), ('<b>where</b>', 'here, outside, upstairs', 'Wait {outside}.'), ('<b>how often</b>', 'always, often, never', 'They {often} visit us.'), ('<b>how much</b>', 'very, too, quite, almost', 'It is {very} hot.')]),
  'We make many adverbs by adding -ly to an adjective: slow, slow<b>ly</b>; careful, careful<b>ly</b>; happy, happ<b>ily</b>.',
  'Find the adverb: "The old woman walked slowly to the gate."', '{Slowly}. It tells us how she walked.'),
 ('Adjective or adverb?', 'Ask, "What is it describing?" If it describes a <b>noun</b>, use the adjective. If it describes an <b>action</b>, use the adverb.',
  [('r', 'He is a {careful} driver. (It describes the driver.)'), ('r', 'He drives {carefully}. (It describes the driving.)'), ('w', 'He drives careful.'), ('r', 'She did the work {well}.'), ('w', 'She did the work good.')],
  '<b>Good</b> is an adjective. <b>Well</b> is its adverb. But when you talk about health, "well" is an adjective: "I am not <b>well</b>."',
  'She speaks English very ___. (good/well)', 'She speaks English very {well}. It tells us how she speaks.'),
 ('Words that end in -ly but are not adverbs', 'Don\'t let -ly deceive you. These words describe nouns, so they are <b>adjectives</b>: friendly, lovely, lonely, ugly, silly, cowardly, elderly.',
  [('r', 'She is a {friendly} teacher.'), ('w', 'She greeted me friendly.'), ('r', 'She greeted me {in a friendly way}.')],
  'And some adverbs don\'t have -ly: <b>fast, hard, late, early, straight, high</b>. Say "He runs fast", not "He runs fastly".',
  'What is the word class of "lonely" in "a lonely old man"?', '{Adjective}. It describes the man.'),
 ('Pairs with different meanings', 'In these pairs, adding -ly changes the meaning completely.',
  table(['Without -ly', 'With -ly'], [('He works {hard}. (with great effort)', 'He {hardly} works. (almost not at all)'), ('She came {late}. (not on time)', 'I haven\'t seen her {lately}. (recently)'), ('Come {near}. (close)', 'He {nearly} fell. (almost)'), ('The plane flew {high}. (far up)', 'He is {highly} respected. (very much)'), ('The gate is {wide} open. (fully)', 'It is {widely} known. (by many people)')]),
  '"He works hard" is praise. "He hardly works" can make him lose his job!',
  'I could ___ hear you because of the noise. (hard/hardly)', 'I could {hardly} hear you. It means "almost not".'),
 ('Where to put "always", "often" and "never"', 'These words have a special place. Put them <b>before</b> an ordinary verb, but <b>after</b> "is" and its family. If there is a helping verb, put them after the first one.',
  [('r', 'She {always} prays.'), ('r', 'She is {always} early.'), ('r', 'She has {never} travelled by air.'), ('w', 'She prays always.'), ('w', 'She always is early.')],
  'When you have three adverbs at the end, follow this order: <b>how, where, when</b>. "He played <b>well at the stadium yesterday</b>."',
  'Put "often" in the right place: He is late.', 'He is {often} late.'),
 ('Very, too and enough', 'These three are not the same.',
  [('e', 'The tea is [very] hot. {It is hot, but I can drink it.}'), ('e', 'The tea is [too] hot. {It is so hot that I can\'t drink it.}'), ('e', 'The tea is hot [enough]. {It is as hot as I want.}')],
  '"Enough" comes <b>after</b> an adjective but <b>before</b> a noun: "old <b>enough</b>", "<b>enough</b> money".',
  [('w', 'Thank you! I am too happy.'), ('r', 'Thank you! I am {very} happy.')],
  'He is not ___ to vote. (enough old/old enough)', 'He is not {old enough} to vote.')]),
('Joining words', [
 ('Equal partners: and, but, or, so', 'A <b>conjunction</b> joins. This first group joins two <b>equal</b> things: two words, or two full sentences.',
  table(['Word', 'What it shows', 'Example'], [('{and}', 'adding', 'He sings and dances.'), ('{but, yet}', 'a contrast', 'She is rich, but she is sad.'), ('{or}', 'a choice', 'Tea or coffee?'), ('{so}', 'a result', 'It rained, so we stayed.'), ('{nor}', 'adding a second "no"', 'He didn\'t call, nor did he write.'), ('{for}', 'a reason (formal)', 'He rested, for he was tired.')]),
  'The two sides should have the same form: "She likes singing and <b>dancing</b>", not "She likes singing and <b>to dance</b>".',
  'He was tired, ___ he didn\'t stop. (so/but)', 'He was tired, {but} he didn\'t stop. It is a surprise.'),
 ('Unequal partners: because, although, when', 'This second group joins a <b>weaker</b> part to a strong part. The weaker part can\'t stand alone.',
  table(['What it shows', 'Words'], [('a reason', '{because, since, as}'), ('time', '{when, while, before, after, until, as soon as}'), ('a condition', '{if, unless, provided that}'), ('a contrast', '{although, though, even though, whereas}'), ('a purpose', '{so that, in order that}'), ('a result', '{so ... that, such ... that}')]),
  '"<b>So ... that</b>" and "<b>such ... that</b>" are not the same. After "so", put an adjective: "<b>so</b> hot that". After "such", put a noun: "<b>such</b> a hot day that".',
  'It was ___ a good film that I watched it twice. (so/such)', '{Such} a good film. A noun comes after it.'),
 ('Although and but: choose one', 'Both words show a contrast. One is enough. If you use the two together, it is like wearing two caps.',
  [('w', 'Although he is poor, but he is happy.'), ('r', '{Although} he is poor, he is happy.'), ('r', 'He is poor, {but} he is happy.'), ('w', 'Because it rained, so we stayed.'), ('r', '{Because} it rained, we stayed.')],
  '"Despite" and "in spite of" also show a contrast, but a noun or an -ing word comes after them: "<b>Despite the rain</b>, we played." Don\'t say "despite of".',
  'Correct this: Although she was sick, but she came.', '{Although} she was sick, she came. Remove "but".'),
 ('Words that work in pairs', 'Some joining words come in twos, like husband and wife. If you see the first, expect the second.',
  table(['Pair', 'Example'], [('{both ... and}', 'Both Ada and Obi came.'), ('{either ... or}', 'Either you or he must go.'), ('{neither ... nor}', 'Neither Ada nor Obi came.'), ('{not only ... but also}', 'He is not only rich but also kind.'), ('{no sooner ... than}', 'No sooner had I sat down than it rained.'), ('{hardly ... when}', 'Hardly had I sat down when it rained.'), ('{whether ... or}', 'I don\'t know whether to go or to stay.')]),
  'What follows the first word must match what follows the second. "He is not only <b>rich</b> but also <b>kind</b>" has two adjectives. "He is not only rich but also has kindness" doesn\'t match.',
  'Neither the driver ___ the passengers were hurt. (or/nor)', 'Neither the driver {nor} the passengers.'),
 ('Interjections', 'An <b>interjection</b> is a small word that jumps out when you feel something suddenly. It is not connected to the grammar of the sentence.',
  table(['Feeling', 'Words'], [('joy', 'Hurray! Yes!'), ('surprise', 'Wow! Oh!'), ('pain', 'Ouch!'), ('sadness', 'Alas!'), ('praise', 'Bravo! Well done!'), ('calling attention', 'Hey! Hush!')]),
  'A strong feeling takes an exclamation mark: "Ouch! That hurts." A weak one takes a comma: "Well, I am not sure." Use them in stories, but not in formal letters.',
  'Find the interjection: "Alas, the king is dead."', '{Alas}. It shows sadness.')])]
BODY = (
 sec('What is this topic about?', 'Look at this sentence: <b>The boy ran.</b> It is correct, but it is dry. Now look: <b>The small, hungry boy ran quickly because a dog was chasing him.</b>', 'What changed? "Small" and "hungry" describe the <b>boy</b>. They are <b>adjectives</b>. "Quickly" describes <b>how he ran</b>. It is an <b>adverb</b>. And "because" joins the two parts. It is a <b>conjunction</b>.',
  'JAMB puts "word classes and their functions" in its syllabus. So you must be able to look at a word and say its job.', turn('Which word describes the action: "The angry teacher shouted loudly"?', '{Loudly}. "Angry" describes the teacher.'))
 + sec('Four steps to find the job of a word', steps([('Read the whole sentence.', 'Never judge a word when it is alone.'), ('Ask, "What is it touching?"', 'Is it describing a noun? Is it telling us about the action? Is it joining two parts?'), ('Replace it with a word you know.', 'If you can put "good" there, it is an adjective. If you can put "well", it is an adverb.'), ('Don\'t trust the ending.', '"Friendly" is an adjective. "Fast" can be an adverb.')]))
 + sec(f'{count(IDEAS)} ideas that will help you', "Don't try to finish everything today. Read one idea, answer the question under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('One word, many jobs', 'Cover the last column and name the word class of the green word.', table(['Sentence', 'Word class'], [('She has a {round} face.', 'adjective'), ('The bus went {round} the corner.', 'preposition'), ('We won the first {round}.', 'noun'), ('Come {here}.', 'adverb'), ('I {like} yam.', 'verb'), ('He sings {like} a bird.', 'preposition'), ('She is {well} now.', 'adjective'), ('She cooks {well}.', 'adverb'), ('The {well} is deep.', 'noun'), ('Wait {until} I come.', 'conjunction'), ('He is my {past} teacher.', 'adjective'), ('I need a {break}.', 'noun'), ('Don\'t {break} it.', 'verb'), ('I have seen him {before}.', 'adverb'), ('Wash it {before} you eat.', 'conjunction')]))
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one aloud.', table(['Wrong', 'Correct'], [('~He did very good.~', 'He did very {well}.'), ('~The food smells nicely.~', 'The food smells {nice}.'), ('~She is too beautiful. I like her!~', 'She is {very} beautiful.'), ('~He runs fastly.~', 'He runs {fast}.'), ('~I am boring in this class.~', 'I am {bored} in this class.'), ('~Although he tried, but he failed.~', '{Although} he tried, he failed.'), ('~despite of the rain~', '{despite} the rain'), ('~The reason is because he is sick.~', 'The reason is {that} he is sick.'), ('~He is enough tall.~', 'He is tall {enough}.'), ('~a two-years-old child~', 'a {two-year-old} child')]))
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('The medicine tastes ___.<br>A.&nbsp;bitterly &nbsp; B.&nbsp;bitter<br>C.&nbsp;bitterness &nbsp; D.&nbsp;more bitterly', ['"Tastes" is one of the special verbs.', 'I change it to "is": "The medicine is bitter."', 'The answer is B, {bitter}.']),
  ('She bought a ___ dress.<br>A.&nbsp;blue beautiful silk &nbsp; B.&nbsp;silk blue beautiful<br>C.&nbsp;beautiful blue silk &nbsp; D.&nbsp;beautiful silk blue', ['Opinion comes first: beautiful.', 'Then colour: blue. Then material, close to the noun: silk.', 'The answer is C, a {beautiful blue silk} dress.']),
  ('In "The teacher spoke <b>kindly</b>", the word in bold is an<br>A.&nbsp;adjective &nbsp; B.&nbsp;adverb<br>C.&nbsp;noun &nbsp; D.&nbsp;interjection', ['What is it describing? It tells us <b>how</b> he spoke.', '"Spoke" is a verb. A word that describes a verb is an adverb.', 'The answer is B, {adverb}.']),
  ('He had ___ entered the room when the light went off.<br>A.&nbsp;hard &nbsp; B.&nbsp;hardly<br>C.&nbsp;no sooner &nbsp; D.&nbsp;nearly', ['I see "when" in the second part.', '"No sooner" needs "than", so C is out. "Hardly" goes with "when".', 'The answer is B, {hardly}.']),
  ('The lecture was so ___ that many students slept.<br>A.&nbsp;bored &nbsp; B.&nbsp;boring<br>C.&nbsp;boredom &nbsp; D.&nbsp;bore', ['The lecture <b>gives</b> the feeling. The students have it.', 'The thing that gives the feeling takes -ing.', 'The answer is B, {boring}.']),
  ('___ the heavy rain, the crowd did not leave.<br>A.&nbsp;Although &nbsp; B.&nbsp;Because<br>C.&nbsp;Despite &nbsp; D.&nbsp;Despite of', ['"The heavy rain" is only a noun group. There is no verb in it.', '"Although" and "because" need a subject and a verb. "Despite of" is not correct English.', 'The answer is C, {despite}.']),
  ('It was ___ hot that nobody could sleep.<br>A.&nbsp;such &nbsp; B.&nbsp;too &nbsp; C.&nbsp;very &nbsp; D.&nbsp;so', ['I see "that" in the second part. So I need "so" or "such".', '"Hot" is an adjective, and there is no noun after it. So use "so".', 'The answer is D, {so}.']),
  ('In "Our <b>past</b> leaders worked hard", the word in bold is<br>A.&nbsp;a noun &nbsp; B.&nbsp;an adverb<br>C.&nbsp;an adjective &nbsp; D.&nbsp;a preposition', ['What is it touching? It describes "leaders".', '"Leaders" is a noun. A word that describes a noun is an adjective.', 'The answer is C, an {adjective}.'])]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('My aunt owns a (small old*/old small) restaurant. Her soup always smells (delicious*/deliciously), and she cooks (well*/good). She works (hard*/hardly) from morning till night. Last week, a (ten-year-old*/ten-years-old) boy came in. He was (so*/such) hungry that he was shaking. (Although*/But) he had no money, she gave him a plate of rice. He ate it (quickly*/quick) and smiled. He was not only thankful (but also*/and) polite. I was very (surprised*/surprising) when he returned to wash the plates.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Point', 'Remember'], [('describes a noun', 'adjective'), ('describes an action', 'adverb'), ('joins', 'conjunction'), ('taste, smell, look, feel, sound', 'use the adjective'), ('order of adjectives', 'opinion, size, age, colour, material'), ('-ing, -ed', 'gives the feeling, has the feeling'), ('good, well', 'adjective, adverb'), ('hard, hardly', 'with effort, almost not'), ('friendly, lonely, lovely', 'adjectives'), ('although, but', 'Choose one.'), ('despite', 'no "of"'), ('neither', 'nor'), ('so hot that, such a hot day that', 'adjective, noun')], 'sum')))
_q = asker(95)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
B = lambda s, w: f'"{s}" What is the word class of "{w}"?'
QUIZ = [
 q(B('She wore a yellow dress.', 'yellow'), 'adjective', 'adverb/noun/verb', 'It describes the dress. The dress is a noun.'),
 q(B('They arrived safely.', 'safely'), 'adverb', 'adjective/noun/conjunction', 'It tells us how they arrived.'),
 q(B('He is a lonely man.', 'lonely'), 'adjective', 'adverb/verb/noun', 'It ends in -ly, but it describes the man.'),
 q(B('Hurray! We won!', 'Hurray'), 'interjection', 'adverb/verb/adjective', 'It shows sudden joy.'),
 q(B('I will wait until you finish.', 'until'), 'conjunction', 'adverb/adjective/noun', 'It joins "I will wait" and "you finish".'),
 q(B('The long walk tired us.', 'walk'), 'noun', 'verb/adverb/adjective', '"The long" stands before it, so it names something.'),
 q(B('We walk to school.', 'walk'), 'verb', 'noun/adverb/adjective', 'Here it is the action.'),
 q(B('This is a hard question.', 'hard'), 'adjective', 'adverb/noun/verb', 'It describes the question.'),
 q(B('She worked hard all day.', 'hard'), 'adverb', 'adjective/noun/verb', 'It tells us how she worked.'),
 q('The soup smells ___.', 'nice', 'nicely/niceness/more nicely', 'Change "smells" to "is": The soup is nice.'),
 q('He answered the question ___.', 'correctly', 'correct/correction/corrected', 'It tells us how he answered, so use the adverb.'),
 q('She plays the piano very ___.', 'well', 'good/better/goodly', '"Well" is the adverb of "good".'),
 q('They live in a ___ house.', 'beautiful big old', 'old big beautiful/big old beautiful/old beautiful big', 'Opinion, size, age.'),
 q('He bought ___ chairs.', 'four small wooden', 'wooden four small/small four wooden/four wooden small', 'Number first, then size, then material.'),
 q('The match was very ___.', 'exciting', 'excited/excitedly/excitement', 'The match gives the feeling, so use -ing.'),
 q('I was ___ by the strange noise.', 'frightened', 'frightening/frighten/fright', 'I have the feeling, so use -ed.'),
 q('It is a ___ examination.', 'three-hour', 'three-hours/three hours/three-hour\'s', 'Inside a joined adjective, the noun takes no S.'),
 q('He ran so ___ that nobody could catch him.', 'fast', 'fastly/faster/quick', '"Fast" is already an adverb. "Fastly" does not exist.'),
 q('I have ___ any money left. I can\'t even buy bread.', 'hardly', 'hard/nearly/highly', '"Hardly any" means almost none.'),
 q('I haven\'t seen your brother ___.', 'lately', 'late/latter/later', '"Lately" means recently.'),
 q('Which sentence is correct?', 'She is always punctual.', 'She always is punctual./Always she punctual is./She is punctual always.', '"Always" comes after "is".'),
 q('Which sentence is correct?', 'He often visits his grandmother.', 'He visits often his grandmother./Often he visits his grandmother often./He visits his often grandmother.', '"Often" comes before an ordinary verb.'),
 q('She is not ___ to drive.', 'old enough', 'enough old/very old enough/too old enough', '"Enough" comes after an adjective.'),
 q('The box was ___ heavy for me to lift, so I left it.', 'too', 'very/enough/so', '"Too ... to" means that I could not lift it.'),
 q('___ he is young, he is very wise.', 'Although', 'But/Because/Despite', 'It is a contrast. "Despite" can\'t stand before "he is".'),
 q('___ his illness, he finished the race.', 'Despite', 'Although/Despite of/Because', '"His illness" is only a noun, so use "despite", without "of".'),
 q('Neither the boy ___ his sister was at home.', 'nor', 'or/and/but', '"Neither" goes with "nor".'),
 q('She is not only brilliant ___ hardworking.', 'but also', 'and also/also/but too', '"Not only" goes with "but also".'),
 q('No sooner had we left ___ the rain began.', 'than', 'when/then/that', '"No sooner" goes with "than".'),
 q('Hardly had he spoken ___ they clapped.', 'when', 'than/then/that', '"Hardly" goes with "when".'),
 q('It was ___ a difficult question that nobody answered it.', 'such', 'so/very/too', 'A noun group comes after it: "a difficult question".'),
 q('He read hard ___ he could pass.', 'so that', 'because of/despite/such that', 'It shows his purpose.'),
 q('Which sentence is correct?', 'Because he was late, he ran.', 'Because he was late, so he ran./Because he was late, but he ran./He was late because so he ran.', 'One joining word is enough.'),
 q('The old man greeted us ___.', 'in a friendly way', 'friendly/friendlily/friendliness', '"Friendly" is an adjective, so it can\'t describe the greeting by itself.'),
 q('She likes singing, dancing and ___.', 'reading', 'to read/read/reads', 'The things you join must have the same form.'),
 q('The chief is ___ respected in the town.', 'highly', 'high/height/higher', '"Highly" means very much.'),
 q('Which of these is NOT an adverb?', 'ugly', 'quickly/soon/never', '"Ugly" describes a noun, so it is an adjective.'),
 q('The nurse spoke to the ___ child.', 'sleeping', 'asleep/sleep/sleepily', '"Asleep" can\'t stand before a noun.'),
 q('Both the teacher ___ the students were happy.', 'and', 'or/with/as well as', '"Both" goes with "and".'),
 q('He hurt his leg, ___ he can\'t play today.', 'so', 'because/although/unless', 'The second part is the result.'),
]
