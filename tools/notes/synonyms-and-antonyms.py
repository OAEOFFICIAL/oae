"""Synonyms and antonyms. Edit the words here, then run: python3 tools/build_notes.py"""
import random
from __main__ import ex, m, p, rules, sec, solve, story, table, turn
NAME, OLD = 'Synonyms and antonyms', 'synonyms-and-antonyms'
TITLE = 'Synonyms and antonyms: simple notes, a word bank and 30 questions'
DESC = 'Synonyms and antonyms explained in very simple English for JAMB and WAEC students. Learn how to find the answer, study a big word bank, then answer 30 questions.'
LEAD = '<b>Synonyms</b> are words with the same or nearly the same meaning. <b>Antonyms</b> are words with opposite meanings.'
HERO = '''<div class="play game"><p>Is the second word the same or the opposite?</p><div class="line" aria-live="polite"><span id="g1">happy</span><span id="g2">glad</span></div><div class="pick"><button type="button" id="gs">Same</button><button type="button" id="ga">Opposite</button></div><p class="say" id="say" aria-live="polite">Tap one.</p></div>
<style>.game .line{justify-content:center;gap:0 .7em;min-height:2.6em;align-items:center}.game #g2{background:var(--gold);border-radius:8px;padding:0 .25em;display:inline-block}.game .say{min-height:3.2em;margin-top:12px}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const G=[['happy','glad',1],['happy','sad',0],['big','huge',1],['strong','weak',0],['begin','start',1],['brave','cowardly',0],['quick','rapid',1],['rich','poor',0],['angry','furious',1],['ancient','modern',0],['stubborn','obstinate',1],['hide','reveal',0]];
let i=0,busy=false,right=0;
const show=()=>{$('g1').textContent=G[i][0];$('g2').textContent=G[i][1];if(!still)$('g2').animate([{transform:'translateY(-40px)',opacity:0},{transform:'none',opacity:1}],{duration:350,easing:'cubic-bezier(.2,.8,.3,1)'})};
const pick=s=>{if(busy)return;busy=true;const g=G[i],ok=(s===g[2]),b=g[2]?$('gs'):$('ga'),w=$('g2'),r=w.getBoundingClientRect(),t=b.getBoundingClientRect();if(ok)right++;
 b.setAttribute('aria-pressed','true');$('say').textContent=(ok?'Yes. ':'Not quite. ')+'"'+g[1]+'" '+(g[2]?'means nearly the same as':'is the opposite of')+' "'+g[0]+'".';
 if(!still)w.animate([{transform:'none',opacity:1},{transform:`translate(${t.left+t.width/2-r.left-r.width/2}px,${t.top-r.top}px) scale(.4)`,opacity:0}],{duration:600,easing:'ease-in',fill:'forwards'});
 setTimeout(()=>{w.getAnimations().forEach(a=>a.cancel());b.setAttribute('aria-pressed','false');i++;if(i===G.length){$('say').textContent='You got '+right+' out of '+G.length+'. Starting again.';i=0;right=0}show();busy=false},still?1500:1900)};
$('gs').onclick=()=>pick(1);$('ga').onclick=()=>pick(0);
document.querySelectorAll('.cover').forEach(b=>{b.onclick=()=>{const k=b.nextElementSibling,h=k.classList.toggle('hid');b.setAttribute('aria-pressed',h);b.textContent=h?'Show the answers':'Hide the answers and test me';k.querySelectorAll('.open').forEach(x=>x.classList.remove('open'))}});
document.addEventListener('click',e=>{const x=e.target.closest('.hid .mean b');if(x)x.classList.add('open')});
}</script>'''
def bank(l): return '<button type="button" class="cover" aria-pressed="false">Hide the answers and test me</button><div class="bank">' + ''.join(f'<article><h4>{w}</h4><p>{s}</p><div class="mean"><i>Same</i><span><b class="s">{a}</b></span><i>Opposite</i><span><b class="op">{b}</b></span></div></article>' for w, s, a, b in l) + '</div>'
IDEAS = [('Finding the meaning', [
 ('The sentence decides the meaning', 'Many words have more than one meaning. So never answer from the word alone. Read the whole sentence first. Look at the word "light":',
  [('e', 'This bag is [light]. Here it means "not heavy". The opposite is ~heavy~.'), ('e', 'She wore a [light] blue dress. Here it means "pale". The opposite is ~dark~.')],
  'The same thing happens with "fresh" and "hard":', [('e', '[Fresh] bread: the opposite is ~stale~.'), ('e', '[Fresh] water: the opposite is ~salt~ water.'), ('e', 'A [hard] question: the opposite is ~easy~.'), ('e', 'A [hard] chair: the opposite is ~soft~.')],
  'What is the opposite of "old" in "an old man"? And in "an old car"?', 'An old man: ~young~. An old car: ~new~. The word is the same, but the sentence changes the answer.'),
 ('Look for clues inside the sentence', 'Sometimes you don\'t know the word, but the sentence helps you. Small joining words can tell you which way to go.',
  [('e', '<b>These show an opposite:</b> but, although, unlike, however, instead of'), ('e', '<b>These can show a similar idea:</b> and, or, that is, in other words, because')],
  'Try this one: "Ada is very talkative, <b>but</b> her brother is [taciturn]." You may not know "taciturn". But "but" shows that the brother is different from Ada. So "taciturn" means {quiet}, someone who says little.', 
  'Unlike his lazy brother, Musa is diligent. What does "diligent" mean?', '"Unlike" shows that Musa is different from his lazy brother. So "diligent" means {hardworking}.'),
 ('Break the word into parts', 'Long words are often made of small parts. If you know the parts, you can guess the meaning.',
  table(['Part', 'Meaning', 'Example'], [('bene-', 'good', 'benefit, benevolent'), ('mal-', 'bad', 'malnutrition, malevolent'), ('pre-', 'before', 'preview, predict'), ('post-', 'after', 'postpone, postgraduate'), ('over-', 'too much', 'overload, overcrowded'), ('under-', 'too little', 'underfed, underpaid'), ('auto-', 'self', 'autobiography'), ('omni-', 'all', 'omnipotent (having all power)'), ('mis-', 'wrongly', 'misuse, misunderstand')]),
  'Look at "benevolent" and "malevolent". One starts with "good" and the other starts with "bad". So they are opposites. A {benevolent} person wants to help you. A ~malevolent~ person wants to harm you.',
  'The children were malnourished. Were they well fed or badly fed?', 'They were badly fed. "Mal-" means bad.'),
 ('Ask if the word is good or bad', 'Even when you don\'t know a word, you may feel whether it is saying something good or something bad. Use that feeling to remove some options.',
  [('e', '"The thief was [condemned] by everybody." This is about a thief, so the word is probably a bad one. Remove options like "praised" and "helped". It means {strongly criticised}.')],
  'The word may also carry a feeling that its synonym does not have. {Slim}, {thin} and {skinny} all describe a person who is not fat. But "slim" sounds nice, and "skinny" can sound like an insult.', 
  'Which one sounds like praise: "a cheap phone" or "an affordable phone"?', '"Affordable" sounds better. "Cheap" can also mean that the quality is poor.'),
]),
('Choosing the right option', [
 ('Nearly the same is not exactly the same', 'Very few words mean exactly the same thing. Some are stronger than others.',
  [('e', 'Weak to strong: {annoyed}, {angry}, {furious}'), ('e', 'Weak to strong: {warm}, {hot}, {boiling}'), ('e', 'Weak to strong: {tired}, {exhausted}')],
  'So the exam asks for the word that is <b>nearest</b> in meaning. If two options look correct, choose the one with the same strength.', 
  'Which is nearest to "furious": a little upset, or very angry?', '{Very angry}. "Furious" is a strong word, so its synonym must be strong too.'),
 ('The answer must do the same job', 'If the word is a noun, the answer should be a noun. If it is a verb in the past, the answer should be a verb in the past.',
  [('e', 'The sentence is: They [abandoned] the car.'), ('r', 'They {left} the car. ("Abandoned" is in the past, and so is "left".)'), ('w', 'They leave the car.'), ('e', 'The sentence is: His [honesty] surprised us.'), ('r', 'His {truthfulness} surprised us. (Both words are nouns.)'), ('w', 'His truthful surprised us.')],
  'So put your answer in the sentence and read it again. If it sounds wrong, choose another one.', 
  'She purchased a bag. Choose: (buy/bought) a bag.', 'She {bought} a bag. "Purchased" is in the past, so the answer must be in the past too.'),
 ('The biggest trap: the answer to the other question', 'When the question asks for the <b>opposite</b>, one of the options is often a word with the <b>same</b> meaning. When it asks for the <b>nearest</b>, one of the options is often the opposite. Many students know the word but still choose the wrong option.',
  [('e', 'Opposite in meaning: The old man is [generous].<br>A.&nbsp;kind &nbsp; B.&nbsp;rich &nbsp; C.&nbsp;stingy &nbsp; D.&nbsp;tall')],
  'A student in a hurry sees "kind" and picks it, because "generous" and "kind" are close. But the question says <b>opposite</b>. The answer is C, ~stingy~. Underline "nearest" or "opposite" before you look at the options.', 
  'Opposite in meaning: The road is narrow. (thin/wide)', '~Wide~. "Thin" is close to "narrow", so it is the trap.'),
 ('Sometimes it is a group of words', 'The question may give you a phrase, not one word. Find what the whole phrase means. Don\'t look at the words one by one.',
  table(['Phrase', 'Meaning'], [('turn down', '{reject, refuse}'), ('call off', '{cancel}'), ('put off', '{postpone}'), ('give in', '{surrender}'), ('look down on', '{despise}, think someone is not important'), ('put up with', '{tolerate}'), ('in black and white', '{in writing}'), ('once in a blue moon', '{very rarely}'), ('at a loss', '{confused}, not sure what to do'), ('on purpose', '{deliberately}')]),
  'The opposite can also be a phrase. The opposite of "on purpose" is ~by accident~.', 
  'The match was called off. What happened to the match?', 'It was {cancelled}.'),
]),
('How opposites work', [
 ('Three kinds of opposites', 'Not all opposites work in the same way.',
  [('e', '<b>With a middle.</b> Hot and cold are opposites, but there is "warm" between them. Something that is not hot is not always cold. Others: rich and poor, big and small.'), ('e', '<b>With no middle.</b> A person is either alive or dead. Others: true and false, present and absent.'), ('e', '<b>Two sides of one thing.</b> If I buy from you, you sell to me. Others: teacher and student, lend and borrow.')],
  'This helps you in an exam. If the word is "hot", don\'t choose "warm" as the opposite. Go all the way to the other end and choose ~cold~.', 
  'Which is the better opposite of "enormous": small or tiny?', '~Tiny~. "Enormous" means very big, so its opposite should mean very small.'),
 ('Small parts that make an opposite', 'We can often make an opposite by adding a small part to the front of a word.',
  table(['Part', 'Examples'], [('un-', 'unhappy, unkind, unable, unreliable'), ('in-', 'incorrect, inactive, invisible'), ('im-', 'impossible, impatient, immature'), ('il-', 'illegal, illiterate, illogical'), ('ir-', 'irregular, irresponsible, irrelevant'), ('dis-', 'dishonest, disobedient, disagree'), ('non-', 'non-violent, non-stop')]),
  'You can see a pattern. <b>Im-</b> often comes before m and p. <b>Il-</b> often comes before l. <b>Ir-</b> often comes before r. But it does not work every time. We say <b>un</b>pleasant, <b>un</b>lucky and <b>un</b>reliable. When you meet a new word, learn its opposite with it.', 
  'What is the opposite of "legal"? And "responsible"?', '~Illegal~ and ~irresponsible~.'),
 ('-ful and -less', 'The ending <b>-ful</b> often means "having it", and <b>-less</b> often means "without it".',
  [('e', '{careful} and ~careless~'), ('e', '{useful} and ~useless~'), ('e', '{hopeful} and ~hopeless~'), ('e', '{harmful} and ~harmless~')],
  'But be careful with "helpful". Its opposite is ~unhelpful~, not "helpless". A <b>helpless</b> person cannot help himself or herself.', 
  'A snake with no poison is (harmful/harmless).', 'It is {harmless}. "-less" means without, so it is without harm.'),
 ('Words that can deceive you', 'Some words look like opposites, but they are not. Examiners like words like these, so learn them well.',
  table(['Word', 'What it really means'], [('<b>invaluable</b>', 'very valuable, not "without value"'), ('<b>priceless</b>', 'so valuable that you cannot put a price on it'), ('<b>inflammable</b>', 'easy to set on fire, the same as "flammable"'), ('<b>infamous</b>', 'known for something bad, not "unknown"'), ('<b>disinterested</b>', 'fair, because you have nothing to gain'), ('<b>uninterested</b>', 'not interested'), ('<b>indifferent</b>', 'not caring, not "the same"')]),
  'So the opposite of "invaluable" is ~worthless~. And the opposite of "inflammable" is ~non-flammable~, which means it does not burn easily.', 
  'Her advice was invaluable. Was it very useful or useless?', 'It was {very useful}.'),
])]
PAIRS = [('increase', 'decrease'), ('include', 'exclude'), ('import', 'export'), ('internal', 'external'), ('maximum', 'minimum'), ('majority', 'minority'), ('major', 'minor'), ('optimist (expects good things)', 'pessimist (expects bad things)'), ('ascend (go up)', 'descend (go down)'), ('inhale (breathe in)', 'exhale (breathe out)'), ('superior (better, higher)', 'inferior (worse, lower)'), ('victory', 'defeat'), ('attack', 'defend'), ('admit', 'deny'), ('guilty', 'innocent'), ('complex', 'simple')]
BANK = [
('People and character', [
 ('generous', 'She is generous. She shares everything she has.', 'kind, giving', 'stingy, mean'), ('humble', 'He is rich, but he is humble.', 'modest', 'proud, arrogant'), ('arrogant', 'He is arrogant. He thinks he is better than everyone.', 'proud, haughty', 'humble, modest'), ('diligent', 'A diligent student reads every day.', 'hardworking, industrious', 'lazy, idle'),
 ('candid', 'Be candid with me. Tell me the truth.', 'frank, honest', 'dishonest, evasive'), ('obstinate', 'He is obstinate. He never changes his mind.', 'stubborn', 'flexible, yielding'), ('timid', 'The timid girl was afraid to speak.', 'shy, fearful', 'bold, confident'), ('courageous', 'The courageous boy entered the burning house.', 'brave, fearless', 'cowardly'),
 ('garrulous', 'My garrulous neighbour talks all day.', 'talkative, chatty', 'quiet, taciturn'), ('hostile', 'The crowd was hostile. They threw stones.', 'unfriendly, aggressive', 'friendly, welcoming'), ('benevolent', 'A benevolent man paid fees for ten children.', 'kind, generous', 'cruel, malevolent'), ('meticulous', 'She is meticulous. She checks every small detail.', 'very careful, thorough', 'careless'),
 ('prudent', 'It is prudent to save some money.', 'wise, sensible', 'foolish, reckless'), ('gullible', 'He is gullible. He believes every story.', 'easily deceived, naive', 'suspicious, sceptical')]),
('Feelings', [
 ('elated', 'She was elated when she gained admission.', 'overjoyed, very happy', 'very sad, miserable'), ('furious', 'My father was furious when I broke the screen.', 'very angry, enraged', 'calm, pleased'), ('anxious', 'He was anxious about his result.', 'worried, nervous', 'calm, relaxed'), ('apathetic', 'The voters were apathetic. Nobody cared.', 'uninterested, indifferent', 'eager, enthusiastic'),
 ('tranquil', 'The village is tranquil at night.', 'calm, peaceful', 'noisy, disturbed'), ('jovial', 'Our jovial uncle makes everybody laugh.', 'cheerful, merry', 'gloomy, sad'), ('reluctant', 'She was reluctant to lend him money.', 'unwilling, hesitant', 'willing, eager'), ('weary', 'We were weary after the long walk.', 'tired, exhausted', 'fresh, energetic')]),
('Speaking and truth', [
 ('concise', 'Her speech was concise. It took two minutes.', 'brief, short', 'long, wordy'), ('verbose', 'His letter was verbose. He used too many words.', 'wordy, long-winded', 'concise, brief'), ('vague', 'His answer was vague. Nobody understood him.', 'unclear', 'clear, precise'), ('explicit', 'The instructions were explicit.', 'clear, direct', 'vague, unclear'),
 ('ambiguous', 'The sentence is ambiguous. It can mean two things.', 'unclear, having more than one meaning', 'clear'), ('genuine', 'Is this a genuine certificate?', 'real, authentic', 'fake, false'), ('condemn', 'The governor condemned the attack.', 'criticise, denounce', 'praise, approve'), ('reveal', 'She revealed the secret.', 'disclose, make known', 'hide, conceal'), ('conceal', 'He concealed the phone under his bed.', 'hide', 'reveal, show')]),
('Size, amount and time', [
 ('abundant', 'Mangoes are abundant in April.', 'plentiful', 'scarce'), ('scarce', 'Fuel was scarce, so the queues were long.', 'rare, in short supply', 'plentiful, abundant'), ('enormous', 'They built an enormous church.', 'huge, gigantic', 'tiny'), ('meagre', 'He feeds five children on a meagre salary.', 'very small, scanty', 'large, generous'),
 ('adequate', 'We have adequate food for everyone.', 'enough, sufficient', 'inadequate, not enough'), ('permanent', 'She wants a permanent job.', 'lasting', 'temporary'), ('ephemeral', 'Fame can be ephemeral. People soon forget.', 'short-lived, brief', 'lasting, permanent'), ('rapid', 'There was a rapid rise in prices.', 'fast, quick', 'slow'),
 ('gradual', 'The change was gradual. It took years.', 'slow, step by step', 'sudden'), ('ancient', 'They found an ancient pot in the ground.', 'very old', 'modern'), ('obsolete', 'That kind of phone is obsolete.', 'out of date, no longer used', 'modern, current'), ('initial', 'My initial plan was to study Law.', 'first', 'final, last')]),
('Actions', [
 ('commence', 'The exam will commence at nine.', 'begin, start', 'end, finish'), ('prohibit', 'The school prohibits phones.', 'forbid, ban', 'allow, permit'), ('expand', 'They want to expand the shop.', 'enlarge, make bigger', 'reduce, shrink'), ('assemble', 'The students assembled in the hall.', 'gather, come together', 'scatter, disperse'),
 ('demolish', 'The government demolished the old market.', 'destroy, pull down', 'build, construct'), ('retain', 'The champion retained his title.', 'keep', 'lose, give up'), ('reject', 'They rejected his offer.', 'refuse, turn down', 'accept'), ('hinder', 'The rain hindered our journey.', 'obstruct, slow down', 'help, assist'),
 ('deteriorate', 'His health began to deteriorate.', 'get worse, worsen', 'improve'), ('acquit', 'The judge acquitted the woman.', 'clear, find not guilty', 'convict, find guilty'), ('detain', 'The police detained him for two days.', 'hold, keep in custody', 'release, free'), ('abandon', 'They abandoned the broken car.', 'leave, desert', 'keep, stay with')]),
('Things and places', [
 ('hazardous', 'Burning plastic is hazardous to your health.', 'dangerous, risky', 'safe'), ('fragile', 'Glass is fragile. Carry it gently.', 'delicate, easily broken', 'strong, sturdy'), ('fertile', 'Yams grow well in fertile soil.', 'rich, productive', 'barren'), ('arid', 'Nothing grows in that arid land.', 'very dry', 'wet, well watered'),
 ('spacious', 'The new classroom is spacious.', 'roomy, large', 'cramped, narrow'), ('opaque', 'The window is opaque. You cannot see through it.', 'not see-through', 'transparent, clear'), ('vacant', 'This seat is vacant. You can sit here.', 'empty, free', 'occupied, taken')]),
('Describing quality', [
 ('crucial', 'Sleep is crucial before an exam.', 'very important, vital', 'unimportant, minor'), ('impeccable', 'Her English is impeccable.', 'perfect, faultless', 'faulty, imperfect'), ('mediocre', 'The film was mediocre. I soon forgot it.', 'average, ordinary', 'excellent, outstanding'), ('novice', 'He is a novice. He started driving yesterday.', 'beginner, learner', 'expert'),
 ('flexible', 'We need a flexible timetable.', 'adaptable, easy to change', 'rigid, fixed'), ('compulsory', 'Use of English is compulsory in JAMB.', 'required, obligatory', 'optional, voluntary'), ('futile', 'It was futile to chase the bus.', 'useless, in vain', 'useful, successful'), ('lethal', 'The bite of that snake is lethal.', 'deadly, fatal', 'harmless'),
 ('superficial', 'The cut is superficial. It is not deep.', 'shallow, on the surface', 'deep, thorough'), ('trivial', 'Don\'t fight over a trivial matter.', 'unimportant, small', 'serious, important')]),
]
MORE = {
'People and character': [
 ("loyal", "She is a loyal friend. She never leaves you.", "faithful, devoted", "disloyal, unfaithful"), ("greedy", "The greedy man ate all the meat.", "selfish, grasping", "generous, unselfish"), ("courteous", "The courteous driver greeted everyone.", "polite, respectful", "rude, impolite"), ("amiable", "Our amiable teacher always smiles.", "friendly, pleasant", "unfriendly, unpleasant"), ("notorious", "He is notorious for telling lies.", "infamous, known for something bad", "respected, well thought of")],
'Feelings': [
 ("optimistic", "She is optimistic. She believes she will pass.", "hopeful, positive", "pessimistic, negative"), ("indignant", "He was indignant when they called him a thief.", "angry, offended", "pleased")],
'Speaking and truth': [
 ("eloquent", "The eloquent lawyer spoke, and everybody listened.", "fluent, well spoken", "inarticulate, unable to speak well"), ("refute", "She refuted the story with clear evidence.", "disprove, prove wrong", "prove, confirm"), ("exaggerate", "He exaggerates. One fish becomes ten.", "overstate, make bigger than it is", "understate, play down")],
'Size, amount and time': [
 ("infinite", "You cannot count the stars. They seem infinite.", "endless, unlimited", "limited"), ("punctual", "Be punctual. The exam starts at nine.", "on time, prompt", "late"), ("frequent", "There are frequent power cuts here.", "regular, common", "rare, infrequent")],
'Actions': [
 ("encourage", "Her words encouraged me to try again.", "support, inspire", "discourage"), ("accelerate", "The driver accelerated to pass the lorry.", "speed up, go faster", "slow down"), ("purchase", "They purchased a plot of land.", "buy", "sell"), ("unite", "The new road united the two villages.", "join, bring together", "divide, separate"), ("pardon", "The king pardoned the prisoner.", "forgive, excuse", "punish, condemn"), ("conserve", "Switch off the light to conserve power.", "save, protect", "waste")],
'Things and places': [
 ("contaminated", "The contaminated water made them sick.", "polluted, dirty", "pure, clean"), ("remote", "He teaches in a remote village.", "far away, distant", "nearby, close"), ("ornate", "The palace has an ornate door.", "richly decorated", "plain, simple")],
'Describing quality': [
 ("inevitable", "If you drive like that, an accident is inevitable.", "unavoidable, certain to happen", "avoidable"), ("identical", "The twins wore identical shirts.", "exactly the same", "different"), ("peculiar", "There is a peculiar smell in this room.", "strange, odd", "normal, ordinary"), ("robust", "He is a robust old man. He still farms.", "strong, healthy", "weak, frail"), ("affluent", "They live in an affluent part of Lagos.", "rich, wealthy", "poor"), ("severe", "She had a severe headache.", "very bad, serious", "mild, slight")],
}
for g, l in BANK: l += MORE[g]
COUNT = sum(len(l) for _, l in BANK)
BODY = (
 sec('What do they mean?', 'Think of two children in one family. If they look almost the same, they are like <b>synonyms</b>. Now think of day and night. They are completely different. They are like <b>antonyms</b>.',
  table(['Word', 'Synonym', 'Antonym'], [('big', '{large}', '~small~'), ('begin', '{start}', '~end~'), ('happy', '{glad}', '~sad~'), ('rich', '{wealthy}', '~poor~')]),
  'Do you mix up the two names? Use the first letter to remember them:', ex([('e', '<b>S</b>ynonym: <b>S</b>ame'), ('e', '<b>A</b>ntonym: <b>A</b>gainst')]),
  'On this page, words with the same meaning are {green}. Words with the opposite meaning are ~red~.', turn('Is "small" a synonym or an antonym of "tiny"?', 'A {synonym}. Both words talk about something that is not big.'))
 + sec('What JAMB asks', 'For the 2027 UTME, 5 of the 60 questions in Use of English are on synonyms, and another 5 are on antonyms. That is 10 questions from one topic.', 'The question gives you a sentence. One word in it stands out. You may see it in CAPITAL LETTERS, in <i>italics</i> or underlined. Then you choose from four options.',
  ex([('e', '<b>Nearest in meaning:</b> The soup is DELICIOUS.<br>A.&nbsp;cold &nbsp; B.&nbsp;tasty &nbsp; C.&nbsp;bitter &nbsp; D.&nbsp;expensive<br>The answer is B, {tasty}.'), ('e', '<b>Opposite in meaning:</b> The soup is DELICIOUS.<br>A.&nbsp;tasty &nbsp; B.&nbsp;hot &nbsp; C.&nbsp;tasteless &nbsp; D.&nbsp;ready<br>The answer is C, ~tasteless~.')]), 'It is the same word and the same sentence, but the answers are different. So always check which one they want.')
 + sec('Five steps for every question', '<ol class="steps">' + ''.join(f'<li><div><b class="q">{a}</b>{b}</div></li>' for a, b in [
   ('Check what they want.', 'Nearest or opposite? Underline it.'), ('Read the whole sentence.', 'Don\'t look at the options yet.'), ('Say your own word.', 'Think of a simple word that can replace it.'), ('Find the option closest to your word.', 'For an antonym, turn your word around first, then look.'), ('Put it back in the sentence.', 'Read it again. If it does not fit, try another option.')]) + '</ol>',
  'Step 3 is the secret. If you look at the options first, they can confuse you. If you already have your own word, they can\'t.')
 + sec('Twelve ideas that will help you', "Don't rush. Read one idea, answer the question under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('Pairs to learn together', 'These opposites often come in exams. Learn each pair as one thing.', table(['Word', 'Opposite'], [(f'{{{a}}}', f'~{b}~') for a, b in PAIRS]))
 + sec(f'Your word bank: {COUNT} words', 'Don\'t try to learn all of them in one day. Take five words a day. Read the sentence, say it aloud, then make your own sentence with the word.', 'When you are ready, tap <b>Hide the answers and test me</b>. Tap a covered word to see it.', ''.join(f'<h3 class="grp">{t}</h3>{bank(l)}' for t, l in BANK), id='bank')
 + sec('Let us solve six together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('Nearest in meaning: The manager PROHIBITED smoking in the office.<br>A.&nbsp;allowed &nbsp; B.&nbsp;hated &nbsp; C.&nbsp;banned &nbsp; D.&nbsp;encouraged', ['They want the <b>nearest</b>.', 'My own word is "stopped".', '"Allowed" and "encouraged" are the opposite idea, so remove them. "Hated" is a feeling. It does not stop anybody.', 'The answer is C: The manager {banned} smoking in the office.']),
  ('Opposite in meaning: The soil in this area is BARREN.<br>A.&nbsp;dry &nbsp; B.&nbsp;fertile &nbsp; C.&nbsp;empty &nbsp; D.&nbsp;hard', ['They want the <b>opposite</b>.', '"Barren" soil is soil where nothing grows. So I need soil where things grow well.', '"Dry" and "empty" are close to "barren". They are traps.', 'The answer is B: The soil in this area is ~fertile~.']),
  ('Nearest in meaning: Although she was FATIGUED, she finished the race.<br>A.&nbsp;tired &nbsp; B.&nbsp;fast &nbsp; C.&nbsp;ready &nbsp; D.&nbsp;late', ['They want the <b>nearest</b>.', 'I may not know "fatigued", but "although" is a clue. It shows that finishing was a surprise.', 'What could make it hard to finish a race? Being tired.', 'The answer is A: Although she was {tired}, she finished the race.']),
  ('Opposite in meaning: The new law was met with APPROVAL.<br>A.&nbsp;agreement &nbsp; B.&nbsp;silence &nbsp; C.&nbsp;interest &nbsp; D.&nbsp;rejection', ['They want the <b>opposite</b>.', '"Approval" means people accepted the law. The opposite means people refused it.', '"Agreement" has nearly the same meaning, so it is the trap.', 'The answer is D: The new law was met with ~rejection~. "Approval" is a noun, and "rejection" is a noun too.']),
  ('Nearest in meaning: They had to PUT OFF the wedding.<br>A.&nbsp;cancel &nbsp; B.&nbsp;postpone &nbsp; C.&nbsp;attend &nbsp; D.&nbsp;plan', ['They want the <b>nearest</b>, and it is a phrase.', '"Put off" means to move something to a later time. The wedding will still happen.', '"Cancel" means it will not happen at all, so it is not the answer.', 'The answer is B: They had to {postpone} the wedding.']),
  ('Opposite in meaning: The medicine gave him TEMPORARY relief.<br>A.&nbsp;short &nbsp; B.&nbsp;quick &nbsp; C.&nbsp;permanent &nbsp; D.&nbsp;little', ['They want the <b>opposite</b>.', '"Temporary" means for a short time. So I need a word that means "for a long time" or "for ever".', '"Short" is close to "temporary", so it is the trap.', 'The answer is C: The medicine gave him ~permanent~ relief.'])]))
 + sec('Choose the right words in this story', 'The word before each choice will help you. Tap the word with the <b>same</b> meaning.', story('My aunt is diligent. She is very (hardworking*/lazy). Her shop is spacious, so it is always (roomy*/narrow). Customers like her because she is candid. They know she is (honest*/rude). Last year, thieves came and demolished her door. They (destroyed*/repaired) it. She was furious, and I had never seen her so (angry*/happy). But she did not abandon the shop. She refused to (leave*/open) it. Today, goods are abundant there. They are (plentiful*/few).'))
 + sec('How to grow your words', 'You cannot learn every word in one week. But a little every day becomes a lot.', ex([('e', 'Keep a small notebook. Write the new word, its synonym, its antonym and one sentence of your own.'), ('e', 'Learn five words a day. In 60 days, that is 300 words.'), ('e', 'Read something every day: a story, a newspaper or the JAMB novel. Guess a new word first, then check it in a dictionary.'), ('e', 'Use the new word when you talk or chat with a friend. A word you use is hard to forget.'), ('e', 'Go back to old words every weekend. Cover the answers and test yourself.')])))
def q(kind, s, right, others, why):
    o = [right, *others]; random.Random(s).shuffle(o); return (f'{kind} in meaning: {s}', o, o.index(right), why)
N_, O_ = 'Nearest', 'Opposite'
QUIZ = [
 q(N_, 'The speaker was CONCISE.', 'brief', ['loud', 'angry', 'late'], '"Concise" means {brief}. He used few words.'),
 q(O_, 'The land in this village is FERTILE.', 'barren', ['rich', 'wide', 'green'], 'Crops grow well on fertile land. Nothing grows on ~barren~ land. "Rich" is the trap.'),
 q(N_, 'His brother is OBSTINATE.', 'stubborn', ['gentle', 'funny', 'flexible'], 'An obstinate person does not change his mind. He is {stubborn}. "Flexible" is the opposite.'),
 q(O_, 'Clean water is SCARCE here.', 'plentiful', ['rare', 'dirty', 'cold'], '"Scarce" means there is very little of it. ~Plentiful~ means there is a lot. "Rare" is the trap.'),
 q(N_, 'The bite of that snake is LETHAL.', 'deadly', ['painful', 'harmless', 'quick'], '"Lethal" means it can kill, so it is {deadly}. "Painful" is not strong enough.'),
 q(O_, 'This is only a TEMPORARY bridge.', 'permanent', ['weak', 'short-lived', 'new'], '"Temporary" means for a short time. ~Permanent~ means it will last.'),
 q(N_, 'She was RELUCTANT to leave.', 'unwilling', ['ready', 'eager', 'allowed'], '"Reluctant" means she did not want to. She was {unwilling}.'),
 q(O_, 'The villagers were HOSTILE to the visitors.', 'friendly', ['cruel', 'strange', 'rude'], '"Hostile" means unfriendly. The opposite is ~friendly~.'),
 q(N_, 'The old building was DEMOLISHED.', 'pulled down', ['painted', 'sold', 'repaired'], '"Demolished" means destroyed, or {pulled down}.'),
 q(O_, 'Attendance is COMPULSORY.', 'optional', ['required', 'important', 'daily'], '"Compulsory" means you must do it. ~Optional~ means you can choose. "Required" is the trap.'),
 q(N_, 'He gave a CANDID opinion.', 'frank', ['secret', 'foolish', 'late'], '"Candid" means honest and open. {Frank} means the same.'),
 q(O_, 'The chief is a BENEVOLENT man.', 'cruel', ['generous', 'rich', 'old'], '"Bene-" means good. A benevolent man is kind, so the opposite is ~cruel~.'),
 q(N_, 'They live on a MEAGRE income.', 'very small', ['large', 'steady', 'monthly'], '"Meagre" means {very small}, not enough. "Large" is the opposite.'),
 q(O_, 'His health DETERIORATED.', 'improved', ['worsened', 'ended', 'mattered'], '"Deteriorated" means got worse. The opposite is ~improved~. "Worsened" is the trap.'),
 q(N_, 'The instruction was AMBIGUOUS.', 'unclear', ['simple', 'long', 'rude'], 'An ambiguous instruction can mean two different things, so it is {unclear}.'),
 q(O_, 'The glass is OPAQUE.', 'transparent', ['dark', 'thick', 'broken'], 'You cannot see through opaque glass. You can see through ~transparent~ glass.'),
 q(N_, 'Your help was INVALUABLE.', 'very useful', ['worthless', 'late', 'small'], 'Be careful. "Invaluable" means {very useful}. It does not mean "without value".'),
 q(O_, 'The new driver is a NOVICE.', 'expert', ['learner', 'stranger', 'thief'], 'A novice is a beginner. An ~expert~ knows the work very well.'),
 q(N_, 'This gas is INFLAMMABLE.', 'easily set on fire', ['unable to burn', 'very cold', 'bad to smell'], 'Be careful. "Inflammable" means it is {easily set on fire}, the same as "flammable".'),
 q(O_, 'The champion was ARROGANT.', 'humble', ['proud', 'strong', 'rude'], '"Arrogant" means too proud. The opposite is ~humble~.'),
 q(N_, 'She was ELATED when she saw her result.', 'very happy', ['worried', 'surprised', 'tired'], '"Elated" means {very happy}.'),
 q(O_, 'The police will DETAIN the driver.', 'release', ['arrest', 'punish', 'question'], '"Detain" means to hold someone. The opposite is to ~release~ the person.'),
 q(N_, 'His attempt to escape was FUTILE.', 'useless', ['brave', 'quick', 'secret'], '"Futile" means it did not work. It was {useless}.'),
 q(O_, 'Prices rose GRADUALLY.', 'suddenly', ['slowly', 'yearly', 'greatly'], '"Gradually" means slowly, step by step. The opposite is ~suddenly~.'),
 q(N_, 'They TURNED DOWN the offer.', 'rejected', ['reduced', 'liked', 'accepted'], '"Turn down" is a phrase. It means {reject}. "Reduced" explains the word "down", not the whole phrase.'),
 q(O_, 'The witness gave a VAGUE account.', 'precise', ['long', 'unclear', 'false'], '"Vague" means not clear. ~Precise~ means clear and exact.'),
 q(N_, 'He is an INFAMOUS robber.', 'known for bad things', ['unknown', 'clever', 'young'], 'Be careful. "Infamous" does not mean unknown. It means {known for bad things}.'),
 q(O_, 'She REVEALED the plan.', 'concealed', ['explained', 'liked', 'announced'], '"Revealed" means made known. ~Concealed~ means hid.'),
 q(N_, 'Her work is always METICULOUS.', 'very careful', ['quick', 'expensive', 'careless'], 'A meticulous worker checks every detail. Her work is {very careful}.'),
 q(O_, 'The accused man was ACQUITTED.', 'convicted', ['freed', 'questioned', 'beaten'], '"Acquitted" means the court said he was not guilty. ~Convicted~ means the court said he was guilty.'),
]
assert len(QUIZ) == 30
