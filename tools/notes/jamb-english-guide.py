"""JAMB Use of English: the exam explained. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, rules, sec, steps, story, table, turn
NAME, OLD = 'JAMB English guide', 'jamb-use-of-english-the-exam-at-a-glance'
TITLE = 'JAMB Use of English 2027: the 60 questions, a study plan and a 20-question test'
DESC = 'JAMB Use of English for the 2027 UTME explained in very simple English: what the 60 questions are, which note to read for each one, an eight-week plan and a 20-question mixed test.'
LEAD = 'Every JAMB candidate must write Use of English. It has <b>60 questions</b>. This page shows you where they come from and how to prepare.'
NEXT = '<a href="/quizzes/study-notes/english/comprehension/">Start: Comprehension</a>'
N = '/quizzes/study-notes/english/'
PARTS = [('Comprehension passage', 5), ('Cloze passage', 10), ('The novel', 10), ('Sentence interpretation', 5), ('Antonyms', 5), ('Synonyms', 5), ('Basic grammar', 10), ('Oral English', 10)]
assert sum(n for _, n in PARTS) == 60
HERO = '<div class="play six"><p>60 questions. Tap a part to see its share.</p><div class="dots" id="dt">' + ''.join(f'<i data-p="{k}"></i>' for k, (_, n) in enumerate(PARTS) for _ in range(n)) + '</div><p class="cap" id="dc" aria-live="polite"></p><div class="opts" id="dp">' + ''.join(f'<button type="button" data-n="{n}">{t}</button>' for t, n in PARTS) + '''</div></div>
<style>.top h1{font-size:clamp(2.3rem,12.4vw,5.6rem)}.dots{display:grid;grid-template-columns:repeat(12,1fr);gap:6px;margin:16px 0}.dots i{aspect-ratio:1;border-radius:50%;background:#d6e2d6;transition:background .35s,transform .35s cubic-bezier(.3,1.6,.5,1)}.dots i.on{background:var(--g);transform:scale(1.13)}.six .cap{font:800 1.4rem/1.25 Archivo,sans-serif;letter-spacing:-.02em;min-height:2.5em}.six .opts{display:flex;flex-wrap:wrap;gap:8px}.six .opts button{min-height:46px;padding:0 13px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700}.six .opts [aria-pressed=true]{background:var(--g);color:#fff}td a{font-weight:600}</style>'''
SCRIPT = '''<script>{
const D=[...document.querySelectorAll('#dt i')],B=[...document.querySelectorAll('#dp button')],c=document.getElementById('dc');
const go=k=>{D.forEach(d=>d.classList.toggle('on',+d.dataset.p===k));B.forEach((b,i)=>b.setAttribute('aria-pressed',i===k));c.textContent=B[k].textContent+': '+B[k].dataset.n+' of 60 questions'};
B.forEach((b,k)=>{b.onclick=()=>go(k)});go(0);
}</script>'''
def L(*p): return '<br>'.join(f'<a href="{N}{u}/">{t}</a>' for t, u in p)
IDEAS = [('How to prepare', [
 ('Start with the parts that grow slowly', 'You can learn the rule for question tags in one evening. But you can\'t learn 500 new words in one evening. So begin your <b>words</b> early: synonyms, antonyms and idioms. Take five a day.',
  'Five words a day is 150 words in one month. That is how people who "know English" got there. Little by little.',
  'You have three months. Which should you begin first: new words or question tags?', '{New words}. They need many days.'),
 ('Don\'t run away from Oral English', 'Many students leave it, because it looks strange. But it carries <b>10 questions</b>, the same as the cloze passage and the grammar part. And the same kinds of words come again and again.',
  'Our oral notes have words that speak. Tap and repeat for ten minutes a day.',
  'How many questions come from Oral English?', '{10}: two each from vowels, consonants, rhymes, word stress and emphatic stress.'),
 ('Read the novel, not only a summary', 'The novel for the 2027 UTME is <b>Wounds to Wings</b> by Samuel Adekoya. It carries 10 questions. Questions can ask about a small thing that a summary has left out, like a name or a place.',
  'Read it once like a story, and enjoy it. Then read it again with a pen. For each chapter, write who was there, where they were, what happened and why. Then check yourself with <a href="/quizzes/study-notes/english/wounds-to-wings/">our chapter guide</a>.',
  'Why is a summary not enough?', 'It {leaves out small details} that can become questions.')]),
('In the exam hall', [
 ('Share your time well', 'You don\'t get a separate time for English. You share one period with your three other subjects. So don\'t spend five minutes on one question.',
  [('e', '<b>First:</b> synonyms, antonyms, grammar and oral. They are short.'), ('e', '<b>Next:</b> the novel. If you read it, you will be fast.'), ('e', '<b>Then:</b> the cloze and the comprehension passages. They need a calm mind.')],
  'This is only our suggestion. Try it in practice, and choose the order that suits you.',
  'You don\'t know number 7. What should you do?', '{Jump it} and come back. Don\'t let one question steal the time of ten.'),
 ('Never leave an empty question', 'If you don\'t know the answer, remove the options that are surely wrong. Then choose from the ones that are left. An empty question can never give you a mark.',
  'If you choose from four options without thinking, your chance is one in four. If you remove two bad ones, your chance becomes one in two.',
  'You removed two options. What is your chance now?', '{One in two}.')])]
BODY = (
 sec('The 60 questions', 'This is the structure for the 2027 UTME. JAMB can change it from year to year, so check the syllabus for your own year.',
  table(['Part', 'Questions', 'Read this'], [
   ('<b>Comprehension passage</b>', '5', L(('Comprehension', 'comprehension'))), ('<b>Cloze passage</b>', '10', L(('Cloze passages', 'cloze'), ('Prepositions', 'prepositions'))), ('<b>The novel</b>', '10', L(('Wounds to Wings', 'wounds-to-wings'))),
   ('<b>Sentence interpretation</b>', '5', L(('Sentence interpretation', 'sentence-interpretation'), ('Figures of speech', 'figures-of-speech'))), ('<b>Antonyms</b>', '5', L(('Synonyms and antonyms', 'synonyms-and-antonyms'))), ('<b>Synonyms</b>', '5', L(('Synonyms and antonyms', 'synonyms-and-antonyms'), ('Word building', 'word-building'))),
   ('<b>Basic grammar</b>', '10', L(('Concord', 'concord'), ('Tenses', 'tenses'), ('If sentences', 'conditionals'), ('Question tags', 'question-tags-and-reported-speech'), ('Comparison', 'comparison'), ('Nouns and pronouns', 'nouns-pronouns-and-articles'), ('Verbs', 'verbs-and-voice'), ('Clauses', 'clauses-and-sentences'), ('Spelling', 'spelling-and-punctuation'))),
   ('<b>Oral English</b>', '10', L(('Vowels', 'vowels'), ('Consonants', 'consonants'), ('Word stress', 'word-stress'), ('Rhymes and emphatic stress', 'rhymes-and-emphatic-stress')))]),
  turn('Which three parts carry only 5 questions each, apart from sentence interpretation?', '{Comprehension, antonyms and synonyms}.'))
 + sec('What the numbers tell you', 'Look at the table again and think like a trader. Where is the profit?', ex([('e', '<b>Words</b> (synonyms, antonyms and interpretation): {15 questions}'), ('e', '<b>Reading</b> (comprehension and cloze): {15 questions}'), ('e', '<b>The novel:</b> {10 questions}'), ('e', '<b>Grammar:</b> {10 questions}'), ('e', '<b>Oral:</b> {10 questions}')]), 'No part is small enough to ignore. A student who skips Oral English and the novel has already lost 20 questions before the exam begins.')
 + sec('An eight-week plan', 'You need about one hour a day for English. If you have more weeks, go slower. If you have fewer, take two parts together.', table(['Week', 'Main work', 'Every day'], [('1', 'Concord and Tenses', '5 new words'), ('2', 'Nouns, Verbs, Clauses', '5 new words'), ('3', 'If sentences, Question tags, Comparison', '5 new words'), ('4', 'Prepositions, Spelling, Cloze', '5 idioms'), ('5', 'Vowels and Consonants', '10 minutes of speaking'), ('6', 'Word stress, Rhymes, Emphatic stress', '10 minutes of speaking'), ('7', 'Comprehension, Sentence interpretation', 'one passage'), ('8', 'Full practice, and your weak parts', 'one timed test')]), 'Read the novel from the first week, a few pages every night.')
 + sec(f'{count(IDEAS)} pieces of advice', 'Small things that make a big difference.', rules(IDEAS), id='ideas')
 + sec('Common mistakes of candidates', table(['Mistake', 'Better'], [('~Reading only past answers~', 'Learn {why} the answer is correct.'), ('~Skipping Oral English~', 'Give it {10 minutes a day}.'), ('~Starting the novel in the last week~', 'Start it {today}.'), ('~Choosing the first option that looks good~', 'Read {all four} options.'), ('~Not reading "opposite" in the question~', '{Underline} it in your mind.'), ('~Leaving questions empty~', 'Remove the bad options and {choose}.')]))
 + sec('Choose the right words', 'Tap the words that fit.', story('JAMB Use of English has (60*/40) questions. The cloze passage carries (10*/5) of them. Oral English carries (10*/2). The comprehension passage carries (5*/15). The novel for the 2027 UTME is (Wounds to Wings*/Sweet Sixteen). If a question is hard, (jump it*/sit on it) and come back. Never leave a question (empty*/answered). Start learning new words (early*/late).'))
 + sec('The whole guide in one table', 'Take a screenshot.', table(['Part', 'Questions'], [(t, str(n)) for t, n in PARTS] + [('<b>Total</b>', '<b>60</b>')], 'sum')))
_q = asker(221)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('Opposite in meaning: The teacher gave a BRIEF speech.', 'long', 'short/loud/clear', 'Antonyms. "Brief" means short. "Short" is the trap.'),
 q('Nearest in meaning: The old building was DEMOLISHED.', 'pulled down', 'painted/sold/repaired', 'Synonyms. To demolish is to destroy a building.'),
 q('Opposite in meaning: He is a GENEROUS man.', 'stingy', 'kind/rich/gentle', 'Antonyms. "Kind" is close to "generous", so it is the trap.'),
 q('Nearest in meaning: She was RELUCTANT to speak.', 'unwilling', 'eager/able/proud', 'Synonyms. "Reluctant" means that she didn\'t really want to.'),
 q('"Musa let the cat out of the bag." This means that Musa', 'revealed a secret', 'freed an animal/bought a cat/lost his bag', 'Sentence interpretation. It is an idiom.'),
 q('"If Ada had called, I would have come." This means that', 'Ada did not call, and I did not come', 'Ada called, and I came/Ada will call soon/I came before Ada called', 'Sentence interpretation. Turn both halves around.'),
 q('The list of names ___ on the board.', 'is', 'are/were/have been', 'Concord. The subject is "list". It is one.'),
 q('Neither the boys nor their father ___ at home.', 'was', 'were/are/have been', 'Concord. The nearer subject is "their father".'),
 q('She has ___ the letter.', 'written', 'wrote/write/writing', 'Verbs. After "has", use the third form.'),
 q('You have finished, ___?', 'haven\'t you', 'isn\'t it/have you/don\'t you', 'Question tags. The sentence says yes, so the tag says no.'),
 q('He is the ___ of the two brothers.', 'taller', 'tallest/more taller/tall', 'Comparison. There are only two.'),
 q('We have lived here ___ 2015.', 'since', 'for/from/by', 'Prepositions. 2015 is when it started.'),
 q('He was accused ___ stealing a goat.', 'of', 'for/with/on', 'Prepositions. We say "accuse of".'),
 q('The doctor wrote a ___ for the patient. (cloze)', 'prescription', 'subscription/description/inscription', 'Cloze. The topic is health.'),
 q('The judge released him on ___. (cloze)', 'bail', 'loan/credit/sale', 'Cloze. The topic is law.'),
 q('Which word has the same vowel sound as "seat"?', 'key', 'sit/bread/great', 'Vowels. "Seat" and "key" have the long "ee" sound.'),
 q('Which word begins with the same sound as "chemist"?', 'kite', 'chair/ship/church', 'Consonants. In "chemist", CH sounds like K.'),
 q('Which word rhymes with "though"?', 'go', 'cough/tough/through', 'Rhymes. Forget the spelling and listen.'),
 q('Which one shows the correct stress on "education"?', 'ed-u-CA-tion', 'ED-u-ca-tion/ed-U-ca-tion/ed-u-ca-TION', 'Word stress. For words that end in -tion, the strong part is the one before it.'),
 q('ADA bought the shoes. Which question does this answer?', 'Did Bisi buy the shoes?', 'Did Ada sell the shoes?/Did Ada buy the bag?/Who sold the shoes?', 'Emphatic stress. Only the strong word, Ada, should be different.'),
]
