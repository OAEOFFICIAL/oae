"""Degrees of comparison. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, ex, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Comparison', 'degrees-of-comparison'
TITLE = 'Degrees of comparison: simple notes and 40 questions'
DESC = 'Degrees of comparison explained in very simple English for JAMB and WAEC students. Learn tall, taller and tallest, every special rule and every trap, then answer 40 questions.'
LEAD = 'To compare is to say how two or more things are <b>the same</b> or <b>different</b>. This is how we say tall, taller and tallest.'
NEXT = '<a href="/quizzes/study-notes/english/spelling-and-punctuation/">Next: Spelling and punctuation</a>'
HERO = '''<div class="play bars"><p>Tap one and watch.</p><div class="yard" aria-hidden="true"><div class="kid" id="b0"><i></i><span>Ada</span></div><div class="kid" id="b1"><i></i><span>Bisi</span></div><div class="kid" id="b2"><i></i><span>Chidi</span></div></div><p class="cap" id="cb" aria-live="polite"></p><div class="opts" id="ob"></div></div>
<style>.top h1{font-size:clamp(2.6rem,12.4vw,5.6rem)}.yard{height:230px;display:flex;align-items:flex-end;justify-content:center;gap:22px;border-bottom:4px solid var(--ink);margin-top:14px}.kid{width:64px;display:grid;justify-items:center;position:relative;transition:opacity .4s;padding-bottom:0}.kid:before{content:"";width:34px;height:34px;border-radius:50%;background:#8a5a33;margin-bottom:4px}.kid i{display:block;width:58px;height:60px;border-radius:14px 14px 0 0;background:#cfdccf;transition:height .7s cubic-bezier(.3,1.4,.5,1),background .3s}.kid span{position:absolute;bottom:8px;font-weight:700;font-size:15px}.kid.hi i{background:var(--gold)}.kid.out{opacity:.16}.bars .cap{font:800 1.45rem/1.25 Archivo,sans-serif;letter-spacing:-.02em;margin:16px 0;min-height:3.8em}.bars .cap b{color:var(--g)}.bars .opts{display:flex;flex-wrap:wrap;gap:8px}.bars .opts button{min-height:48px;padding:0 15px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700}.bars .opts [aria-pressed=true]{background:var(--g);color:#fff}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);
const G=[['tall',[120,0,0],[0],'Ada is <b>tall</b>. We are talking about one person.'],['as tall as',[120,120,0],[0,1],'Ada is <b>as tall as</b> Bisi. They are equal.'],['taller',[120,150,0],[1],'Bisi is <b>taller</b> than Ada. We are comparing two people.'],['the tallest',[120,150,182],[2],'Chidi is <b>the tallest</b> of the three.']];
const go=k=>{const g=G[k];g[1].forEach((h,i)=>{const b=$('b'+i);b.className='kid'+(h?'':' out')+(g[2].includes(i)?' hi':'');b.querySelector('i').style.height=(h||60)+'px'});$('cb').innerHTML=g[3];[...$('ob').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===k))};
G.forEach((g,k)=>{const b=document.createElement('button');b.type='button';b.textContent=g[0];b.onclick=()=>go(k);$('ob').append(b)});go(0);
}</script>'''
IDEAS = [('Making the words', [
 ('The three degrees', 'A describing word can have three forms. Books call them <b>degrees</b>.',
  table(['Degree', 'How many things?', 'Example'], [('<b>Positive</b>', 'one', 'Ada is {tall}.'), ('<b>Comparative</b>', 'two', 'Bisi is {taller} than Ada.'), ('<b>Superlative</b>', 'three or more', 'Chidi is {the tallest} of them all.')]),
  'So before you choose, always count. How many people or things are in the comparison?',
  '"This is the oldest house in the village." Which degree is "oldest"?', '{Superlative}. It is compared with all the houses in the village.'),
 ('Short words: add -er and -est', 'If the word has one beat, like "tall", "old" or "fast", add <b>-er</b> for two and <b>-est</b> for three or more.',
  table(['One', 'Two', 'Three or more'], [('small', 'smaller', 'the smallest'), ('old', 'older', 'the oldest'), ('fast', 'faster', 'the fastest'), ('cheap', 'cheaper', 'the cheapest')]),
  'A few short words don\'t follow this rule. We say "<b>more</b> tired", "<b>more</b> bored" and "<b>more</b> real".',
  'My bag is ___ than yours. (light)', 'My bag is {lighter} than yours.'),
 ('Watch the spelling', 'When you add -er and -est, the spelling sometimes changes. There are three cases.',
  table(['The word ends in', 'What to do', 'Example'], [('e', 'add only -r or -st', 'large, {larger}, {largest}'), ('one vowel + one consonant', 'double the last letter', 'big, {bigger}, {biggest}<br>hot, {hotter}, {hottest}'), ('a consonant + y', 'change y to i', 'happy, {happier}, {happiest}<br>easy, {easier}, {easiest}')]),
  'We don\'t double when there are two vowels before the last letter: cheap, cheaper. And we don\'t double w, x or y: slow, slower.',
  'Spell the word: Today is ___ than yesterday. (hot)', '{Hotter}. One vowel and one consonant, so double the T.'),
 ('Long words: use more and most', 'If the word is long, don\'t add anything to it. Put <b>more</b> or <b>most</b> before it.',
  table(['One', 'Two', 'Three or more'], [('beautiful', 'more beautiful', 'the most beautiful'), ('difficult', 'more difficult', 'the most difficult'), ('expensive', 'more expensive', 'the most expensive'), ('intelligent', 'more intelligent', 'the most intelligent')]),
  [('w', 'This dress is beautifuller than that one.'), ('r', 'This dress is {more beautiful} than that one.')],
  'This question is ___ than the last one. (difficult)', 'This question is {more difficult} than the last one.'),
 ('Words with two beats', 'These are in the middle, so they give people trouble. Look at the ending.',
  table(['Ending', 'Use', 'Example'], [('-y', '-ier, -iest', 'heavy, {heavier}, {heaviest}'), ('-ow, -le, -er', 'usually -er, -est', 'narrow, {narrower}<br>simple, {simpler}<br>clever, {cleverer}'), ('-ful, -less, -ous, -ing, -ed', 'more, most', '{more} useful, {more} careless, {more} famous, {more} boring')]),
  'If you are not sure about a word with two beats, "more" is often the safer choice. But words that end in -y need -ier: "happier", not "more happy".',
  'Which is correct: "famouser" or "more famous"?', '{More famous}. Words that end in -ous take "more".'),
 ('Words that change completely', 'These words don\'t obey any rule. You must learn them by heart. They come out in exams all the time.',
  table(['One', 'Two', 'Three or more'], [('good, well', '{better}', '{the best}'), ('bad, badly, ill', '{worse}', '{the worst}'), ('much, many', '{more}', '{the most}'), ('little (amount)', '{less}', '{the least}'), ('far', '{farther, further}', '{the farthest, the furthest}'), ('old (in a family)', '{elder, older}', '{the eldest, the oldest}')]),
  [('w', 'My result is badder than yours.'), ('r', 'My result is {worse} than yours.')],
  'Her cough was bad yesterday, but it is ___ today. (worse/worst)', 'It is {worse} today. We are comparing two days.'),
 ('Less and least', '"More" goes up. "Less" goes down. Use <b>less</b> for two and <b>least</b> for three or more.',
  [('r', 'This phone is {less expensive} than that one. (It costs a smaller amount.)'), ('r', 'This is {the least expensive} phone in the shop.')],
  'With short words, we don\'t usually say "less tall". We say "{shorter}" or "{not as tall as}".',
  'Maths was the ___ difficult paper. Everybody passed it. (less/least)', 'It was the {least} difficult paper. "The" and the many papers show that we need the superlative.'),
 ('Comparing how people do things', 'These words describe a <b>verb</b>. They tell us how somebody does something.',
  table(['One', 'Two', 'Three or more'], [('fast', 'faster', 'the fastest'), ('hard', 'harder', 'the hardest'), ('early', 'earlier', 'the earliest'), ('carefully', 'more carefully', 'the most carefully'), ('quickly', 'more quickly', 'the most quickly')]),
  'Words that end in -ly take "more" and "most". But "early" is different. It becomes "earlier".',
  [('r', 'She writes {more neatly} than her brother.'), ('w', 'She writes more neater than her brother.'), ('w', 'She writes neatlier than her brother.')],
  'Please speak ___. I can\'t hear you. (loudlier/more loudly)', 'Please speak {more loudly}. You can also say "louder" in everyday English.')]),
('Using them in a sentence', [
 ('Two things: use "than"', 'When you compare two things, the word <b>than</b> comes after the comparative.',
  [('r', 'Kano is {hotter than} Jos.'), ('w', 'Kano is hotter that Jos.'), ('w', 'Kano is hotter then Jos.')],
  'Look at the wrong ones. "Then" is about time, and "that" points at something. Only "<b>than</b>" compares.',
  'A lorry is bigger ___ a car. (then/than)', 'A lorry is bigger {than} a car.'),
 ('Three or more: use "the"', 'Before a superlative, we use <b>the</b>. After it, use "in" for a place or a group, and "of" for a number, a time or "all".',
  [('r', 'She is {the best} singer {in} the choir.'), ('r', 'He is {the youngest of} the four brothers.'), ('r', 'It was {the happiest day of} my life.'), ('w', 'She is best singer in the choir.')],
  'If you use "my", "his" or "Ada\'s", you don\'t need "the": "He is <b>my best</b> friend."',
  'This is the longest river ___ the country. (in/of)', 'It is the longest river {in} the country. A country is a place.'),
 ('When there are only two: "the taller of the two"', 'We learned that "the" goes with -est. But there is one special case. When the sentence talks about <b>two</b> people or things and says "of the two", use "the" with <b>-er</b>.',
  [('r', 'Taiwo is {the taller of the two} boys.'), ('w', 'Taiwo is the tallest of the two boys.'), ('r', 'Of the twins, Kehinde is {the quieter}.')],
  'Look for hidden twos: "the twins", "both", "my parents", "the pair". They all mean two.',
  'Of my two sisters, Ngozi is the ___. (older/oldest)', 'Ngozi is the {older}. There are only two sisters.'),
 ('When two things are equal', 'Use <b>as ... as</b>. Between them, put the simple form of the word. Don\'t add -er or "more".',
  [('r', 'Ada is {as tall as} Bisi.'), ('w', 'Ada is as taller as Bisi.'), ('w', 'Ada is as tall like Bisi.'), ('r', 'The soup is {as hot as} fire.')],
  'To say they are not equal, use "<b>not as ... as</b>" or "<b>not so ... as</b>". You can also say how many times: "This room is <b>twice as big as</b> that one."',
  'My phone is not as ___ as yours. (good/better)', 'My phone is not as {good} as yours.'),
 ('The more you read, the more you know', 'This pattern shows that two things change together. Both halves begin with <b>the</b> and a comparative.',
  [('r', '{The harder} you work, {the better} your result will be.'), ('r', '{The more} you eat, {the fatter} you become.'), ('w', 'The more you work, the best your result will be.'), ('w', 'More you read, more you know.')],
  'If you see "the" and a comparative in the first half, look for the same thing in the second half.',
  'The older he gets, the ___ he becomes. (wise/wiser)', 'The older he gets, the {wiser} he becomes.'),
 ('When something keeps changing', 'To show that something is growing all the time, repeat the comparative and put "and" between them.',
  [('r', 'The days are getting {hotter and hotter}.'), ('r', 'Food is becoming {more and more expensive}.'), ('w', 'Food is becoming more expensive and more expensive.')],
  'For long words, repeat only "more".',
  'The music became ___. (loud)', 'The music became {louder and louder}.'),
 ('Making a comparison stronger', 'Sometimes the difference is big, and sometimes it is small. These words can stand before a comparative.',
  [('e', '<b>Big difference:</b> much, far, a lot, even. {This one is much better.}'), ('e', '<b>Small difference:</b> a little, a bit, slightly. {She is a little taller.}'), ('w', 'This one is very better.'), ('w', 'He is too taller than me.')],
  '"Very" and "too" stand before the simple form: "very good", "too tall". They don\'t stand before -er words. For the superlative, use "by far": "She is <b>by far</b> the best student."',
  'Yesterday\'s test was ___ easier than today\'s. (very/much)', 'It was {much} easier.')]),
('The traps', [
 ('Don\'t compare twice', 'Use <b>-er</b> or <b>more</b>. Never use the two together. Use <b>-est</b> or <b>most</b>. Never use the two together.',
  [('w', 'This road is more better.'), ('r', 'This road is {better}.'), ('w', 'He is the most tallest boy.'), ('r', 'He is {the tallest} boy.'), ('w', 'She is more cleverer than me.')],
  'You hear "more better" every day, so your ear may accept it. Don\'t trust your ear here. It is always wrong.',
  'Correct this: My brother is more stronger than me.', 'My brother is {stronger} than me.'),
 ('Don\'t compare a thing with itself', 'Read this: "Lagos is bigger than any city in Nigeria." But Lagos is also a city in Nigeria! So the sentence says that Lagos is bigger than itself. Add <b>other</b>.',
  [('r', 'Lagos is bigger than {any other} city in Nigeria.'), ('r', 'Ada is cleverer than {all the other} girls in her class.'), ('w', 'Ada is cleverer than all the girls in her class.')],
  'If the two things are not in the same group, you don\'t need "other": "Lagos is bigger than any city in Togo." Lagos is not in Togo.',
  'Musa runs faster than ___ boy in his school. (any/any other)', 'Faster than {any other} boy in his school. Musa is also a boy in that school.'),
 ('Compare things of the same kind', 'You can compare a bag with a bag, or a price with a price. You can\'t compare a bag with a person.',
  [('w', 'My bag is heavier than Ada. (You are comparing a bag with a girl!)'), ('r', 'My bag is heavier than {Ada\'s}.'), ('w', 'The weather in Jos is colder than Kano.'), ('r', 'The weather in Jos is colder than {that of} Kano.')],
  'Use <b>that of</b> for one thing, and <b>those of</b> for many things: "The roads in Abuja are wider than <b>those of</b> Lagos." You can also say "that in" and "those in".',
  'The price of rice is higher than ___ beans. (that of/those of)', 'Higher than {that of} beans. "Price" is one thing.'),
 ('Some words cannot be compared', 'A glass is full, or it is not full. A man is dead, or he is alive. Nobody can be "deader" than another person. These words are already complete.',
  [('e', '<b>unique, perfect, dead, full, empty, complete, impossible, correct, equal, round, square</b>'), ('w', 'This is the most perfect answer.'), ('r', 'This is {a perfect} answer.'), ('w', 'Her style is very unique.'), ('r', 'Her style is {unique}.')],
  'You will hear people say "more perfect" in films and songs. But in a formal exam, avoid it. You can say "{almost} perfect" or "{nearly} full".',
  'Correct this: This is the most unique design in the world.', 'This design is {unique}. "Unique" already means that there is only one.'),
 ('Fewer and less', 'Use <b>fewer</b> for things you can count. Use <b>less</b> for things you cannot count.',
  [('r', '{Fewer} students came today. (You can count students.)'), ('r', 'We have {less} water today. (You don\'t count water.)'), ('w', 'Less students came today.')],
  'But we say "less than" for money, time and distance, because we think of them as one amount: "<b>less than</b> ten minutes", "<b>less than</b> ₦500".',
  'There are ___ cars on the road on Sundays. (fewer/less)', 'There are {fewer} cars on the road on Sundays.'),
 ('Pairs that look alike', 'Each of these pairs has a small difference. Learn it once, and you can answer the question for ever.',
  table(['Pair', 'The difference'], [('<b>elder, older</b>', '"Elder" is for people in one family: my elder brother. It never goes with "than". We say "He is {older than} me".'), ('<b>farther, further</b>', 'Both are for distance. Only "further" means "more": for {further} information.'), ('<b>later, latter</b>', '"Later" is about time. "{Latter}" means the second of two things you have mentioned.'), ('<b>latest, last</b>', '"Latest" means the newest. "{Last}" means that nothing comes after it.'), ('<b>nearest, next</b>', '"Nearest" is about distance. "{Next}" is about order.')]),
  'If "latter" is the second of two, what is the first? It is the <b>former</b>. "I like tea and coffee, but I prefer the <b>former</b>" means "I prefer tea".',
  'Yams and rice are both good, but I prefer the latter. Which one do I prefer?', '{Rice}. "The latter" is the second one.'),
 ('Words that take "to", not "than"', 'These words already compare, so they don\'t need -er, "more" or "than". They take <b>to</b>.',
  [('e', '<b>senior, junior, superior, inferior, prior, prefer, preferable</b>'), ('r', 'This cloth is {superior to} that one.'), ('w', 'This cloth is more superior than that one.'), ('r', 'I {prefer} yam {to} rice.'), ('w', 'I prefer yam more than rice.')],
  'And "different" goes with <b>from</b>: "My answer is different <b>from</b> yours."',
  'He is two years junior ___ me. (to/than)', 'He is two years junior {to} me.'),
 ('"Than I" or "than me"?', 'Both are used. In formal English, think of the missing verb. "He is taller than <b>I</b>" means "He is taller than I <b>am</b>". In everyday English, people say "taller than me".',
  'But sometimes the choice changes the meaning completely:',
  [('e', 'She likes you more than [I]. {She likes you more than I like you.}'), ('e', 'She likes you more than [me]. {She likes you more than she likes me.}')],
  'To stay safe, finish the sentence: "She is older than <b>I am</b>." Nobody can say it is wrong.',
  'Complete it: My brother eats more than ___. (I do/me do)', 'My brother eats more than {I do}.')])]
WORDS = [('angry', 'angrier', 'angriest'), ('bad', 'worse', 'worst'), ('brave', 'braver', 'bravest'), ('busy', 'busier', 'busiest'), ('careful', 'more careful', 'most careful'), ('clever', 'cleverer', 'cleverest'), ('comfortable', 'more comfortable', 'most comfortable'), ('dangerous', 'more dangerous', 'most dangerous'), ('dry', 'drier', 'driest'), ('early', 'earlier', 'earliest'), ('fat', 'fatter', 'fattest'), ('foolish', 'more foolish', 'most foolish'), ('funny', 'funnier', 'funniest'), ('gentle', 'gentler', 'gentlest'), ('good', 'better', 'best'), ('heavy', 'heavier', 'heaviest'), ('important', 'more important', 'most important'), ('lazy', 'lazier', 'laziest'), ('little', 'less', 'least'), ('many', 'more', 'most'), ('modern', 'more modern', 'most modern'), ('narrow', 'narrower', 'narrowest'), ('pretty', 'prettier', 'prettiest'), ('sad', 'sadder', 'saddest'), ('thin', 'thinner', 'thinnest'), ('useful', 'more useful', 'most useful'), ('wet', 'wetter', 'wettest'), ('wide', 'wider', 'widest')]
SAME = [('as black as coal', 'very black'), ('as brave as a lion', 'very brave'), ('as busy as a bee', 'very busy'), ('as clear as crystal', 'very clear'), ('as cool as a cucumber', 'very calm'), ('as free as a bird', 'completely free'), ('as gentle as a lamb', 'very gentle'), ('as light as a feather', 'very light'), ('as old as the hills', 'very old'), ('as proud as a peacock', 'very proud'), ('as quiet as a mouse', 'very quiet'), ('as stubborn as a mule', 'very stubborn')]
BODY = (
 sec('What is comparison?', 'Put your finger beside your mother\'s finger. Which one is longer? Now look at your father\'s finger too. Which one is the longest of the three? You have just compared things.',
  'We compare every day: "This mango is sweeter." "My phone is better than yours." "She is the fastest girl in our school." So you already know this topic. What you need now is to do it <b>without mistakes</b>.',
  ex([('e', '<b>One thing:</b> This mango is {sweet}.'), ('e', '<b>Two things:</b> This mango is {sweeter} than that one.'), ('e', '<b>Three or more:</b> This mango is {the sweetest} of all.')]),
  turn('You have four brothers. Which word will you use: "Emeka is the (taller/tallest) of them"?', '{Tallest}. There are more than two.'))
 + sec('Four steps for every question', steps([('Count.', 'Is it two, or three and more? Look for hidden twos, like "twins" and "both".'), ('Look at the word.', 'Is it short, long, or one of the strange ones like "good" and "bad"?'), ('Look for a partner.', '"Than" goes with -er. "The" and "of all" go with -est. "As" goes with the simple form.'), ('Check for the double mistake.', 'Never "more better". Never "most tallest".')]))
 + sec('Twenty-three ideas that will help you', "Don't try to finish everything today. Read one idea, answer the question under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('Practise with 28 words', 'Cover the last two columns with your hand. Say the two missing forms aloud, then check.', table(['One', 'Two', 'Three or more'], [(a, f'{{{b}}}', f'the {{{c}}}') for a, b, c in WORDS]))
 + sec('Say one thing in five ways', 'An exam can give you a sentence and ask which option has the same meaning. So learn to turn a sentence around. All these say the same thing:', ex([('e', 'Ada is {the cleverest} girl in the class.'), ('e', 'Ada is {cleverer than any other} girl in the class.'), ('e', 'Ada is {cleverer than all the other} girls in the class.'), ('e', '{No other} girl in the class is {as clever as} Ada.'), ('e', '{No other} girl in the class is {cleverer than} Ada.')]), 'The last one is not exactly the same as the others. Somebody may be equal to Ada. But exams usually treat it as the same meaning.', turn('Say this with "than any other": "Kilimanjaro is the highest mountain in Africa."', 'Kilimanjaro is {higher than any other} mountain in Africa.'))
 + sec('Comparisons people always use', 'These expressions use "as ... as" to paint a picture. They are called <b>similes</b>. You will meet them in comprehension and in stories.', table(['Expression', 'Meaning'], [(f'<b>{a}</b>', b) for a, b in SAME]), 'Don\'t use too many of them in an essay. Everybody knows them, so they are no longer fresh. Try to make your own.')
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one aloud.', table(['Wrong', 'Correct'], [('~She is more prettier than me.~', 'She is {prettier} than me.'), ('~He is the best of the two.~', 'He is {the better} of the two.'), ('~This is more good.~', 'This is {better}.'), ('~He is elder than me.~', 'He is {older} than me.'), ('~My house is bigger than Tunde.~', 'My house is bigger than {Tunde\'s}.'), ('~She is as tall like her mother.~', 'She is {as tall as} her mother.'), ('~I prefer tea than coffee.~', 'I prefer tea {to} coffee.'), ('~It is very cheaper here.~', 'It is {much} cheaper here.'), ('~There were less people.~', 'There were {fewer} people.'), ('~Of all the boys, he is stronger.~', 'Of all the boys, he is {the strongest}.')]))
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('Of the two candidates, Mrs Bello is the ___.<br>A.&nbsp;best &nbsp; B.&nbsp;better<br>C.&nbsp;good &nbsp; D.&nbsp;most good', ['I count: "the two candidates". There are only two.', 'For two, I need the comparative, even though "the" is there.', '"Good" becomes "better". "Best" is the trap.', 'The answer is B, {better}.']),
  ('Her handwriting is ___ than mine.<br>A.&nbsp;more neater &nbsp; B.&nbsp;neatest<br>C.&nbsp;neater &nbsp; D.&nbsp;more neat', ['"Than" tells me to use the comparative. B is out.', 'A has "more" and "-er" together. It compares twice.', '"Neat" is a short word, so it takes -er, not "more".', 'The answer is C, {neater}.']),
  ('The population of Nigeria is larger than ___ Ghana.<br>A.&nbsp;that of &nbsp; B.&nbsp;those of<br>C.&nbsp;of &nbsp; D.&nbsp;the', ['I must compare a population with a population, not with a country.', '"Population" is one thing, so I use "that", not "those".', 'The answer is A, {that of}.']),
  ('The more he talked, the ___ we believed him.<br>A.&nbsp;least &nbsp; B.&nbsp;little<br>C.&nbsp;less &nbsp; D.&nbsp;lesser', ['I see "the more". So the other half needs "the" and a comparative.', '"Little" becomes "less" for two. "Least" is the superlative.', 'The answer is C, {less}.']),
  ('No other student in the class is as ___ as Zainab.<br>A.&nbsp;punctual &nbsp; B.&nbsp;more punctual<br>C.&nbsp;most punctual &nbsp; D.&nbsp;punctually', ['I see "as ___ as". I need the simple form.', '"Is" needs a describing word, not an -ly word. D is out.', 'The answer is A, {punctual}. The sentence means that Zainab is the most punctual.']),
  ('This is by far ___ book I have ever read.<br>A.&nbsp;more interesting &nbsp; B.&nbsp;the more interesting<br>C.&nbsp;the most interesting &nbsp; D.&nbsp;interesting', ['"I have ever read" means that I am comparing it with all the books in my life. That is more than two.', '"Interesting" is a long word, so it takes "most".', 'A superlative needs "the".', 'The answer is C, {the most interesting}.']),
  ('He is senior to me, but I am ___ than he is.<br>A.&nbsp;elder &nbsp; B.&nbsp;older<br>C.&nbsp;oldest &nbsp; D.&nbsp;more old', ['"Than" is there, so I need the comparative. C is out.', '"Elder" never goes with "than".', '"Old" is short, so "more old" is wrong.', 'The answer is B, {older}.']),
  ('We spent ___ money and bought ___ books this year.<br>A.&nbsp;fewer, less &nbsp; B.&nbsp;less, fewer<br>C.&nbsp;less, less &nbsp; D.&nbsp;fewer, fewer', ['Can I count money? We say "much money", not "many moneys". So use "less".', 'Can I count books? Yes. So use "fewer".', 'The answer is B, {less, fewer}.'])]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('I have two brothers, Dele and Sola. Sola is the (taller*/tallest) of the two, but Dele is (stronger*/more stronger). My mother says that I am the (most*/more) stubborn of all her children. Last term, my result was (worse*/worser) than theirs. I read for (fewer*/less) hours than they did. Now I read (harder*/more harder) every night. My uncle says, "The more you practise, the (better*/best) you become." This term, I want to be as (good*/better) as my brothers.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['If you see', 'Choose'], [('than', '-er or more'), ('the ... of all, in the class', '-est or most'), ('of the two, the twins', 'the + -er'), ('as ... as', 'the simple form'), ('the more ..., the ...', '-er in both halves'), ('more and -er together', 'Always wrong.'), ('the same group', 'any other'), ('two different owners', 'that of, those of, Ada\'s'), ('things you can count', 'fewer'), ('things you can\'t count', 'less'), ('before -er', 'much, far, a little. Not "very".'), ('senior, superior, prefer', 'to, not than'), ('unique, perfect, dead', 'Don\'t compare them.')], 'sum')))
_q = asker(52)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('Abuja is ___ than Lokoja.', 'bigger', 'biggest/more bigger/big', '"Than" goes with the comparative. Double the G: bigger.'),
 q('This is the ___ film I have ever seen.', 'worst', 'worse/baddest/most worst', '"I have ever seen" compares it with every film you know. So use the superlative of "bad".'),
 q('Of the twins, Hassan is the ___.', 'quieter', 'quietest/more quieter/quiet', 'Twins are two, so use "the" with -er.'),
 q('Your answer is ___ than mine.', 'more accurate', 'accurater/most accurate/more accurater', '"Accurate" is a long word, so it takes "more".'),
 q('She is as ___ as her elder sister.', 'intelligent', 'more intelligent/most intelligent/intelligently', 'Between "as" and "as", use the simple form.'),
 q('The ___ you start, the earlier you will finish.', 'earlier', 'early/earliest/more early', 'In this pattern, both halves take "the" and a comparative.'),
 q('He is the ___ of the five contestants.', 'youngest', 'younger/more young/most youngest', 'There are five, so use the superlative.'),
 q('Kunle is taller than ___ boy in his class.', 'any other', 'any/all/every', 'Kunle is also a boy in that class. Without "other", he is taller than himself.'),
 q('The weather in Jos is cooler than ___ Maiduguri.', 'that of', 'those of/of/this of', 'Compare weather with weather. "Weather" is one thing, so use "that of".'),
 q('The roads in our town are better than ___ your town.', 'those in', 'that in/this in/in', '"Roads" are many, so use "those".'),
 q('There were ___ accidents this year than last year.', 'fewer', 'less/lesser/few', 'You can count accidents, so use "fewer".'),
 q('We need ___ sugar in this tea.', 'less', 'fewer/least/few', 'You can\'t count sugar, so use "less".'),
 q('My new phone is ___ better than the old one.', 'much', 'very/more/too', '"Very", "more" and "too" can\'t stand before "better". Use "much".'),
 q('Food is becoming ___ expensive every month.', 'more and more', 'more/more expensive and/most and most', 'The word "becoming" and "every month" show that it keeps changing. So repeat "more".'),
 q('Which sentence is correct?', 'This road is better than that one.', 'This road is more better than that one./This road is best than that one./This road is gooder than that one.', '"Better" is already the comparative, so don\'t add "more".'),
 q('Which sentence is correct?', 'He is the cleverest boy in the school.', 'He is the most cleverest boy in the school./He is cleverest boy in the school./He is the more cleverest boy in the school.', 'Use "the" and -est. Don\'t add "most".'),
 q('My father is ten years ___ than my mother.', 'older', 'elder/oldest/more old', '"Elder" never goes with "than".'),
 q('This material is superior ___ that one.', 'to', 'than/from/over', '"Superior" takes "to".'),
 q('I prefer walking ___ taking a bus.', 'to', 'than/more than/from', 'We say "prefer one thing to another".'),
 q('Meat and fish are both good, but the ___ is cheaper here. I mean the fish.', 'latter', 'later/former/latest', '"The latter" is the second of two things. Fish is second.'),
 q('For ___ information, visit our office.', 'further', 'farther/farthest/furthest', 'Only "further" can mean "more".'),
 q('She sings ___ than her teacher.', 'more sweetly', 'sweetlier/most sweetly/more sweeter', 'It tells us how she sings. Words that end in -ly take "more".'),
 q('This is the ___ expensive shirt in the shop. It costs only ₦1,000.', 'least', 'less/most/more', '"Only" shows that the price is low. There are many shirts, so use "least".'),
 q('Today is ___ than yesterday.', 'hotter', 'hoter/more hot/hottest', 'One vowel and one consonant, so double the T.'),
 q('Ngozi is the ___ of my three sisters.', 'prettiest', 'prettier/prettyest/most pretty', 'There are three. Change Y to I and add -est.'),
 q('"No other boy in the class is as tall as Obi." This means that Obi is', 'the tallest boy in the class', 'not tall/as tall as the other boys/taller than only one boy', 'If nobody is as tall as he is, he is on top.'),
 q('My bag is heavier than ___.', 'Ada\'s', 'Ada/that of Ada bag/Ada own', 'Compare a bag with a bag. "Ada\'s" means "Ada\'s bag".'),
 q('This room is twice ___ the other one.', 'as big as', 'bigger as/as bigger as/so big than', 'After "twice", use "as ... as" with the simple form.'),
 q('Her design is ___.', 'unique', 'very unique/more unique/the most unique', '"Unique" means the only one of its kind. You can\'t compare it.'),
 q('The patient feels ___ today than he did last night.', 'better', 'well/best/more well', '"Well" becomes "better" when we compare two times.'),
 q('Which is the ___ of these two routes?', 'shorter', 'shortest/more short/most short', '"These two" means only two, so use "shorter".'),
 q('He drives ___ of all the drivers in the company.', 'the most carefully', 'more carefully/the more carefully/carefullest', '"Of all the drivers" needs the superlative.'),
 q('Bola is not ___ her brother.', 'so tall as', 'so taller than/as taller as/as tall than', 'After "not", you can use "so ... as" or "as ... as", with the simple form.'),
 q('The rich man was ___ than his poor neighbour.', 'less happy', 'least happy/less happier/more happier', 'Don\'t use "less" and -er together. "Less happy" means that he was not as happy.'),
 q('It was the ___ day of my life.', 'happiest', 'happier/most happiest/happyest', 'You are comparing it with all the days of your life. Change Y to I.'),
 q('Our school is ___ from the market than yours.', 'farther', 'farer/more far/farthest', '"Far" changes to "farther" or "further".'),
 q('She is by far ___ player in the team.', 'the best', 'better/the better/best', '"By far" makes a superlative stronger, and the superlative needs "the".'),
 q('The ___ he explained, the more confused we became.', 'more', 'most/much/many', 'Both halves need "the" and a comparative.'),
 q('Ada\'s story is different ___ yours.', 'from', 'than/with/against', 'We say "different from".'),
 q('"Bisi is cleverer than Ada, and Ada is cleverer than Uche." Who is the least clever?', 'Uche', 'Bisi/Ada/Bisi and Ada', 'Bisi is at the top, Ada is in the middle, and Uche is at the bottom.'),
]
