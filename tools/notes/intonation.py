"""Intonation. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Intonation', 'intonation'
STYLE = ' for you'
TITLE = 'Intonation: falling and rising voice, simple notes and 24 questions'
DESC = 'Intonation explained in very simple English for WAEC and NECO students. Watch the voice rise and fall, learn which tune each sentence takes, then answer 24 questions.'
LEAD = '<b>Intonation</b> is how your voice goes up and down when you speak. It is the music of a sentence.'
NEXT = '<a href="/quizzes/study-notes/english/rhymes-and-emphatic-stress/">Next: Rhymes and emphatic stress</a>'
HERO = '''<div class="play tune"><p>Tap a tune and watch the voice move.</p><svg viewBox="0 0 320 130" role="img" aria-label="The line of the voice"><path id="tp" fill="none" stroke="#008000" stroke-width="7" stroke-linecap="round"/><circle id="td" r="11" fill="#ffc62b" stroke="#121712" stroke-width="3"/></svg><p class="cap" id="tc" aria-live="polite"></p><p class="say" id="tx"></p><div class="opts" id="to"></div></div>
<style>.tune svg{width:100%;height:auto;background:var(--soft);border-radius:10px;margin-top:14px}.tune .cap{font:800 1.5rem/1.25 Archivo,sans-serif;letter-spacing:-.02em;margin:14px 0 6px}.tune .say{min-height:3.4em}.tune .opts{display:flex;flex-wrap:wrap;gap:8px}.tune .opts button{min-height:48px;padding:0 15px;border:2px solid var(--g);border-radius:8px;background:#fff;font-weight:700}.tune .opts [aria-pressed=true]{background:var(--g);color:#fff}.up{color:var(--g);font-weight:700}.dn{color:#a3211a;font-weight:700}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const G=[['Falling','M25 45 C90 25 170 35 205 45 S265 100 295 105','Sit down.','It is an order. The voice comes down at the end.'],['Rising','M25 95 C90 105 170 100 205 90 S265 35 295 25','Are you ready?','It is a yes or no question. The voice goes up at the end.'],['Fall and rise','M25 40 C80 30 130 35 165 60 S215 115 245 95 S285 50 295 40','Well, he is clever ...','The speaker is hiding something. Maybe: but he is not honest.']];
let run=0;
const go=k=>{const p=$('tp'),d=$('td'),id=++run;p.setAttribute('d',G[k][1]);$('tc').textContent=G[k][2];$('tx').textContent=G[k][3];[...$('to').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===k));const L=p.getTotalLength(),put=t=>{const q=p.getPointAtLength(L*t);d.setAttribute('cx',q.x);d.setAttribute('cy',q.y);p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-t)};if(still)return put(1);const s=performance.now(),f=n=>{if(id!==run)return;const t=Math.min((n-s)/1300,1);put(t);if(t<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
G.forEach((g,k)=>{const b=document.createElement('button');b.type='button';b.textContent=g[0];b.onclick=()=>go(k);$('to').append(b)});go(0);
}</script>'''
D, U = '<span class="dn">↘</span>', '<span class="up">↗</span>'
IDEAS = [('The falling tune', [
 ('When you say something complete', 'The voice comes <b>down</b> at the end. It tells the listener, "I have finished." Use it for statements and orders.',
  [('e', f'I am going home. {D}'), ('e', f'My name is Ada. {D}'), ('e', f'Sit down. {D}'), ('e', f'Close the door. {D}')],
  '', '"We live in Enugu." Which tune?', '{Falling}. It is a statement.'),
 ('Questions that begin with WH', 'Many people think that every question goes up. That is not true! Questions with <b>who, what, where, when, why, which</b> and <b>how</b> normally come <b>down</b>.',
  [('e', f'Where are you going? {D}'), ('e', f'What is your name? {D}'), ('e', f'How did you do it? {D}')],
  'This is the trap that examiners use most. So remember it: WH comes down.',
  '"Why are you crying?" Which tune?', '{Falling}. It begins with a WH word.'),
 ('Exclamations', 'When you show surprise or joy, the voice also comes down.',
  [('e', f'What a beautiful day! {D}'), ('e', f'How tall he is! {D}')],
  '', '"What a big house!" Is it a question?', '{No}. It is an exclamation. The voice falls.')]),
('The rising tune', [
 ('Questions with yes or no', 'If the answer can be "yes" or "no", the voice goes <b>up</b>. Your voice is asking for something, so it is not finished.',
  [('e', f'Are you ready? {U}'), ('e', f'Can you swim? {U}'), ('e', f'Did she call? {U}')],
  'To test it, try to answer with "yes". "Are you ready?" <b>Yes.</b> It works. "Where are you going?" <b>Yes?</b> It doesn\'t work!',
  '"Is he your brother?" Which tune?', '{Rising}. The answer can be yes or no.'),
 ('Polite requests', 'When you ask nicely, the voice goes up. If it comes down, it may sound like an order.',
  [('e', f'Could you help me, please? {U}'), ('e', f'May I come in? {U}')],
  '', 'Say "Could you open the window?" with a falling voice. How does it sound?', 'It can sound {like an order}, as if you are angry.'),
 ('Lists that are not finished', 'When you count things, the voice goes up on each one. It says, "Wait, there is more." On the last one, it comes down.',
  [('e', f'I bought rice, {U} beans, {U} yam {U} and oil. {D}')],
  'The same thing happens when a sentence has two parts: "When I got home, ' + U + ' everybody was asleep. ' + D + '"',
  'In "red, green, blue and white", on which word does the voice fall?', '{White}. It is the last one.'),
 ('A statement that is a question', 'Sometimes we don\'t change the words. We only change the voice, and the statement becomes a question.',
  [('e', f'You are leaving. {D} {{I am telling you.}}'), ('e', f'You are leaving? {U} {{I am surprised, and I am asking you.}}')],
  'This is the real power of intonation. The words are the same, but the meaning is different.',
  '"She passed?" with a rising voice. What does the speaker feel?', '{Surprise}. The speaker wants you to confirm it.')]),
('Tags and hidden meanings', [
 ('Question tags can do both', 'The words are the same, but the voice shows what you want.',
  [('e', f'It is hot, isn\'t it? {D} {{I am sure. I only want you to agree.}}'), ('e', f'You locked the door, didn\'t you? {U} {{I am not sure. I really want to know.}}')],
  '', 'You are standing in the sun, and you say, "It\'s hot, isn\'t it?" Which tune?', '{Falling}. You already know that it is hot.'),
 ('The voice that falls and rises', 'Here the voice comes down and goes up again on the same word. It means, "There is something I am not saying."',
  [('e', 'He is ... clever. {But I don\'t trust him.}'), ('e', 'I like the ... colour. {But I don\'t like the dress.}')],
  'It can also show doubt, or a soft warning: "Be careful ..."',
  'Your friend tastes your soup and says, "It\'s ... different," with a fall and a rise. Does she like it?', 'Maybe {not}! She is hiding something.')])]
BODY = (
 sec('What is intonation?', 'Say your friend\'s name to call him from far away. Now say it when you are angry with him. Now say it when you are surprised to see him. It is the same name, but your voice made three different songs.',
  'That song is <b>intonation</b>. We show it with small arrows:', ex([('e', f'{D} The voice comes down. We call it the <b>falling tune</b>.'), ('e', f'{U} The voice goes up. We call it the <b>rising tune</b>.')]),
  'WAEC and NECO test it in Oral English. In JAMB\'s list for the 2027 UTME, the oral part is vowels, consonants, rhymes, word stress and emphatic stress. So if you are writing only JAMB, learn those first.', turn('What do we use to show a falling voice?', 'An arrow that points {down}.'))
 + sec('Three questions to ask', steps([('Is it a question?', 'If not, the voice normally falls.'), ('Does it begin with a WH word?', 'If yes, it falls.'), ('Can I answer "yes" or "no"?', 'If yes, it rises.')]))
 + sec(f'{count(IDEAS)} ideas that will help you', "Read one idea, say the examples aloud, then answer the question under it.", rules(IDEAS), id='ideas')
 + sec('Practise with your own voice', 'You can\'t learn this with your eyes alone. Stand up. Say each line aloud, and move your hand up or down with your voice.', table(['Say it', 'Tune'], [('Good morning, sir.', D + ' falling'), ('Have you eaten?', U + ' rising'), ('Who broke the plate?', D + ' falling'), ('Will you come?', U + ' rising'), ('Stop that noise!', D + ' falling'), ('What a goal!', D + ' falling'), ('Would you like some tea?', U + ' rising'), ('When does the bus leave?', D + ' falling'), ('She is your sister? (surprised)', U + ' rising'), ('We won the match.', D + ' falling')]), 'Record yourself on your phone, and listen. You will hear it better than when you are speaking.')
 + sec('Let us solve four together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('Which one takes a rising tune?<br>A.&nbsp;Where is my shoe?<br>B.&nbsp;Is this your shoe?<br>C.&nbsp;This is my shoe.<br>D.&nbsp;Bring my shoe.', ['C is a statement and D is an order. Both fall.', 'A begins with "where", so it falls.', 'I can answer B with "yes". So it rises.', 'The answer is B.']),
  ('"What time is it?" The tune is<br>A.&nbsp;rising &nbsp; B.&nbsp;falling<br>C.&nbsp;fall and rise &nbsp; D.&nbsp;level', ['It is a question, so "rising" is calling me. But I must be careful.', 'It begins with "what". WH comes down.', 'The answer is B, {falling}.']),
  ('"We need pens, pencils, rulers and erasers." On which word does the voice fall?<br>A.&nbsp;pens &nbsp; B.&nbsp;pencils &nbsp; C.&nbsp;rulers &nbsp; D.&nbsp;erasers', ['It is a list. The voice rises on each thing until the last one.', 'The last one is "erasers".', 'The answer is D.']),
  ('"You\'re from Kano, aren\'t you?" The speaker is not sure. The tag has<br>A.&nbsp;a falling tune &nbsp; B.&nbsp;a rising tune<br>C.&nbsp;no tune &nbsp; D.&nbsp;a level tune', ['If he is sure, the tag falls. If he really wants to know, it rises.', 'He is not sure.', 'The answer is B, {a rising tune}.'])]))
 + sec('Choose the right tune', 'Tap the correct tune.', story('"I am tired." (falling*/rising). "Are you tired?" (rising*/falling). "Why are you tired?" (falling*/rising). "Go to bed." (falling*/rising). "May I sit here?" (rising*/falling). "What a lovely song!" (falling*/rising). "You sold the car?" said in surprise: (rising*/falling). "It is cold, isn\'t it?" when you are sure: (falling*/rising).'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Sentence', 'Tune'], [('statement', D), ('order', D), ('WH question', D), ('exclamation', D), ('yes or no question', U), ('polite request', U), ('a list', U + ' ' + U + ' ' + D), ('a statement used as a question', U), ('a tag, and you are sure', D), ('a tag, and you are not sure', U), ('something hidden', D + U)], 'sum')))
_q = asker(188)
def I(s, right, why, note=''): return _q(f'"{s}"{note} The tune is', right, [x for x in ('falling', 'rising', 'level from beginning to end', 'rising on every word') if x != right][:3], why)
QUIZ = [
 I('The train has left.', 'falling', 'It is a statement.'),
 I('Did you lock the gate?', 'rising', 'The answer can be yes or no.'),
 I('Who is at the door?', 'falling', 'It begins with a WH word.'),
 I('Wash your hands.', 'falling', 'It is an order.'),
 I('Could you lend me your pen?', 'rising', 'It is a polite request.'),
 I('How old are you?', 'falling', '"How" belongs to the WH family.'),
 I('What a surprise!', 'falling', 'It is an exclamation, not a question.'),
 I('Has the doctor come?', 'rising', 'The answer can be yes or no.'),
 I('You are getting married?', 'rising', 'It is a statement used as a question.', ' (The speaker is surprised.)'),
 I('He is a thief, isn\'t he?', 'falling', 'The speaker only wants you to agree.', ' (The speaker is sure.)'),
 I('You fed the dog, didn\'t you?', 'rising', 'The speaker really wants to know.', ' (The speaker is not sure.)'),
 I('When will you return?', 'falling', 'It begins with a WH word.'),
 _q('Intonation is', 'the rise and fall of the voice', ['the loudness of one word', 'the number of syllables', 'the spelling of a word'], 'It is the music of a sentence.'),
 _q('Which one takes a falling tune?', 'Which bag is yours?', ['Is this your bag?', 'Do you have a bag?', 'Can I see your bag?'], 'It is a WH question. The others can be answered with yes or no.'),
 _q('Which one takes a rising tune?', 'Will she sing?', ['What will she sing?', 'She will sing.', 'Sing for us.'], 'It is a yes or no question.'),
 _q('"I bought shoes, socks, belts and a tie." On which word does the voice fall?', 'tie', ['shoes', 'socks', 'belts'], 'In a list, the voice falls on the last thing.'),
 _q('Most WH questions have', 'a falling tune', ['a rising tune', 'no tune', 'the same tune as yes or no questions'], 'This is the trap. Not every question rises.'),
 _q('The sign ↗ shows that the voice', 'rises', ['falls', 'stops', 'becomes louder'], 'The arrow points up.'),
 _q('"Are you coming or not?" and "Why are you coming?" The second one', 'falls, because it begins with a WH word', ['rises, because it is a question', 'rises, because it has "you" in it', 'falls, because it is an order'], 'WH questions come down.'),
 _q('Your friend says, "The food was ... interesting," and the voice falls and rises. She probably means that', 'there is something she is not saying', ['the food was perfect', 'she cooked the food', 'she is asking for more'], 'The fall and rise shows doubt or a hidden meaning.'),
 _q('Which two have the same tune?', '"Sit down." and "I am here."', ['"Sit down." and "Are you here?"', '"Is he in?" and "He is in."', '"Can I go?" and "Where can I go?"'], 'An order and a statement both fall.'),
 _q('If you say "Can you move, please?" with a falling voice, it may sound', 'like an order', ['more polite', 'like a song', 'like a list'], 'A polite request normally rises.'),
 _q('In "When the rain stopped, we left," the voice on "stopped"', 'rises, because the sentence is not finished', ['falls, because it is the end', 'disappears', 'rises, because it is a question'], 'A rise tells the listener that there is more.'),
 _q('Which one is a yes or no question?', 'Have you seen my book?', ['Where is my book?', 'Whose book is this?', 'This is my book.'], 'You can answer it with "yes" or "no".'),
]
