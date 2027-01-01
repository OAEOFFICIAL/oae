"""Essay writing. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, game, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Essay writing', 'the-paragraph how-to-write-any-essay types-of-essays'
STYLE = ' for you'
TITLE = 'How to write an essay: simple steps, full examples and 30 questions'
DESC = 'Essay writing explained in very simple English for WAEC and NECO students. Learn how to plan, start, build and end an essay, study full examples of every type, then answer 30 questions.'
LEAD = 'An essay is a piece of writing about <b>one topic</b>. It has a beginning, a middle and an end. If you can plan, you can write.'
NEXT = '<a href="/quizzes/study-notes/english/letters-and-speeches/">Next: Letters, articles and speeches</a>'
HERO, SCRIPT = game('Which opening is stronger? The topic is exam malpractice.', [
 ('The topic: <b>Exam malpractice</b>', ['In this essay, I will talk about exam malpractice.', 'A boy who buys his result may one day treat a patient.'], 1, 'The second one makes you think. The first one only repeats the question.', 'good'),
 ('The topic: <b>My village</b>', ['You hear my village before you see it.', 'My village is a village in Ogun State.'], 0, 'Now the reader wants to know: what sound is it?', 'good'),
 ('The topic: <b>The day I was afraid</b>', ['One day, I was afraid.', 'The torch went off, and something touched my leg.'], 1, 'It starts in the middle of the action. Nobody will stop reading.', 'shake'),
 ('The topic: <b>Why we should plant trees</b>', ['Trees are good.', 'Stand under the noon sun in our school, and you will understand why we need trees.'], 1, 'It makes the reader feel the problem first.', 'good')])
HERO += '<style>.pk .opts button{text-align:left;width:100%}</style>'
IDEAS = [('Before you write', [
 ('Choose the question wisely', 'You will see about five questions, and you need only one. Don\'t choose the one that sounds big. Choose the one that gives you <b>four good points</b> in one minute.',
  [('e', 'If you have never been to a political rally, don\'t describe one.'), ('e', 'If you know how your mother makes akara, "How to prepare my favourite food" is a gift.')],
  '', 'Two questions look easy. For the first, you have two points. For the second, you have five. Which one will you choose?', 'The {second}. More points will carry you to the end.'),
 ('Underline the key words', 'Many students write a beautiful essay on the wrong topic. So underline the important words in the question. Ask three things: <b>What do they want? Who will read it? What form is it?</b>',
  [('e', '"Write <b>an article</b> for your <b>school magazine</b> on <b>two causes</b> and <b>two effects</b> of <b>lateness</b>."')],
  'Here you need an article, not a letter. And you need causes <b>and</b> effects. If you write only causes, you will lose half of the content marks.',
  '"Write a story that ends with: I learned my lesson." What must you do at the end?', 'Your {last sentence must be} exactly "I learned my lesson".'),
 ('Plan for five minutes', 'A plan is like a map. Without it, you will start in Lagos and find yourself in a place that you don\'t know. On a rough page, write four or five points. Remove the weak one. Then arrange the rest.',
  '<div class="paper"><p><b>Topic:</b> Why students come late to school</p><p>1. They live far away.<br>2. They sleep late because of phones.<br>3. They do house work in the morning.<br>4. Some schools don\'t punish it.</p><p><b>End:</b> What parents and schools can do</p></div>',
  'You don\'t need full sentences in your plan. A few words are enough. Nobody will mark it.',
  'Why should you plan before you write?', 'So that you {don\'t get stuck, repeat yourself or forget} a good point.')]),
('The parts of an essay', [
 ('The introduction', 'This is the door of your house. It should make people want to come in. Keep it short: three or four sentences. Here are four good ways to start.',
  table(['Way', 'Example (topic: noise in our town)'], [('a picture', 'At midnight, the speaker at the corner shop is still shouting.'), ('a question', 'When did you last hear silence in our town?'), ('a surprising fact', 'The baby next door has learned to sleep through a generator.'), ('a short story', 'Last week, my grandmother moved to the village. She said she could no longer hear herself pray.')]),
  'Don\'t start with "In this essay, I am going to talk about". And don\'t start with "According to the dictionary". Everybody does it.',
  'Write one opening sentence for the topic "A rainy day".', 'There are many good answers. Example: "{The sky turned black before the teacher finished the sentence.}"'),
 ('The body paragraph', 'A <b>paragraph</b> is a group of sentences about <b>one idea</b>. Each point in your plan becomes one paragraph. It has three parts:',
  table(['Part', 'Its work', 'Example'], [('<b>Topic sentence</b>', 'says the idea', 'Many students come late because they sleep late.'), ('<b>Support</b>', 'explains, gives a reason or an example', 'They press their phones until midnight. My friend Kola watches videos until one in the morning, and by seven, his mother is still shouting his name.'), ('<b>Closing sentence</b>', 'finishes it', 'A tired head cannot hear the school bell.')]),
  'One lonely sentence is not a paragraph. And if your paragraph on lateness begins to talk about football, remove the football. Every sentence must serve the one idea.',
  'What is the work of the topic sentence?', 'It tells the reader {the one idea} of the paragraph.'),
 ('The conclusion', 'This is where you close the door gently. Don\'t add a new point here. You can do one of these: say your main idea again in new words, give advice, or return to the picture that you started with.',
  [('w', 'I have to stop here because my time is up.'), ('w', 'In conclusion, I have talked about three points.'), ('r', 'If we turn off one phone at ten o\'clock, we may not need to run behind a bus at seven.')],
  '', 'Can you add a fresh point in the conclusion?', '{No}. Fresh points belong in the body.'),
 ('Join your ideas', 'Linking words are like small bridges. They carry the reader from one idea to the next.',
  table(['To do this', 'Use'], [('add', 'also, besides, in addition, moreover'), ('show a contrast', 'but, however, on the other hand'), ('give a reason', 'because, since'), ('show a result', 'so, therefore, as a result'), ('give an example', 'for example, for instance'), ('show order', 'first, next, then, finally')]),
  'Don\'t begin every sentence with one. Too many bridges, and there is no road.',
  'Join these: It was raining. We continued to play. (however/therefore)', 'It was raining. {However}, we continued to play.')]),
('The types of essays', [
 ('Narrative: tell a story', 'A <b>narrative</b> essay tells us what happened. Use the past tense. You need people, a place, a <b>problem</b> and an ending.',
  '<div class="paper"><p>The bus coughed twice and died in the middle of the bridge. It was already dark. Behind us, horns shouted. In front of us, there was only water.</p><p>"Nobody should come down," the driver said. But his own voice was shaking.</p></div>',
  'Did you see it? There is no "One day, I was travelling". The problem comes at once. Use a little talking between people. It makes the story alive.',
  'What is the most important thing in a story: a long introduction or a problem?', 'A {problem}. Without it, nothing happens.'),
 ('Descriptive: paint a picture', 'A <b>descriptive</b> essay helps the reader to see something. Use your five senses: what you see, hear, smell, taste and touch.',
  '<div class="paper"><p>My grandmother\'s kitchen is small and black with smoke. Firewood whistles softly under the pot. The smell of roasted pepper enters your nose before you reach the door, and it doesn\'t ask for permission.</p></div>',
  'Use exact words. "The food was nice" tells us nothing. "The stew was so hot that my ears heard it" tells us a lot.',
  'Make this stronger: "The market was noisy."', 'Example: "{Sellers shouted prices, goats cried, and a loudspeaker sang louder than all of them.}"'),
 ('Expository: explain something', 'An <b>expository</b> essay explains. It can tell us how to do something, or the causes and effects of something. Be clear. Don\'t argue.',
  '<div class="paper"><p>To make garri, you begin with fresh cassava. First, peel the roots and wash them well. Next, grate them into a soft pulp. Then put the pulp in a sack, and leave it under a heavy weight for some days, so that the water can run out.</p></div>',
  'For a process, follow the correct order. If step four comes before step two, the reader will spoil the food.',
  '"The effects of flooding in my town." What type is it?', '{Expository}. It explains effects.'),
 ('Argumentative: take a side', 'In an <b>argumentative</b> essay, you choose one side and try to convince the reader. Give three strong reasons. Then mention one point from the other side, and answer it.',
  '<div class="paper"><p>Some people say that school uniforms cost too much. That is a fair point. But a child without a uniform needs many clothes, and poor children will be laughed at. One uniform is cheaper than five dresses, and it is kinder too.</p></div>',
  'Don\'t praise both sides equally. At the end, the reader must know where you stand.',
  'Why should you mention the other side?', 'So that you can {answer it}. It makes your own side stronger.'),
 ('Debate: argue aloud', 'A <b>debate</b> is an argumentative essay that you speak. So it needs a greeting at the beginning and a strong last line.',
  '<div class="paper"><p>Good day, Mr Chairman, panel of judges, accurate timekeeper, co-debaters, ladies and gentlemen. I am Ngozi Eze, and I am here to oppose the motion that "Phones should be banned in schools".</p><p>...</p><p>With these few points, I hope I have convinced you that phones should be controlled, not banned. Thank you.</p></div>',
  'If you <b>support</b> the motion, you "propose" it. If you are <b>against</b> it, you "oppose" it. Talk to people directly: "Ladies and gentlemen, ask yourselves this question."',
  'You are against the motion. Will you propose it or oppose it?', '{Oppose} it.')]),
('Getting more marks', [
 ('Where the marks come from', 'In WAEC, the essay carries 50 marks. They look at four things.',
  table(['Area', 'What it means', 'Marks'], [('<b>Content</b>', 'good ideas, and you answered the question', '10'), ('<b>Organisation</b>', 'the correct form, good paragraphs, good order', '10'), ('<b>Expression</b>', 'clear sentences and the right words', '20'), ('<b>Mechanical accuracy</b>', 'grammar, spelling and punctuation', '10')]),
  'Look at Expression. It has the highest marks. So clear, correct sentences will help you more than big English. Your essay should have at least <b>450 words</b>. That is about one and a half to two pages for most people.',
  'Which area carries the highest marks?', '{Expression}. It carries 20.'),
 ('Simple words win', 'Some students think that big words bring big marks. They don\'t. If you use a word wrongly, you lose marks twice.',
  [('w', 'The gigantic pandemonium of my progenitor was unquantifiable.'), ('r', 'My father was very angry.')],
  'Mix your sentences too. Use some long ones and some short ones. Short ones hit hard.',
  'Is it better to use a big word that you are not sure of, or a simple one that you know?', 'The {simple one} that you know.'),
 ('Check before you submit', 'Keep the last five minutes for checking. Look for these:',
  [('e', '<b>Tense:</b> Did you start in the past and jump into the present?'), ('e', '<b>S on verbs:</b> he goes, they go'), ('e', '<b>Full stops:</b> Does any sentence run for five lines?'), ('e', '<b>Common spellings:</b> their, there; its, it\'s; of, off'), ('e', '<b>The ending:</b> Did you finish it?')],
  'One more thing. Don\'t write much more than they ask for. More words bring more mistakes.',
  'You have two minutes left, and your essay has no conclusion. What will you do?', '{Write two good sentences} to end it. An essay without an end loses marks.')])]
BODY = (
 sec('Is essay writing hard?', 'When your friend asks, "What happened at school today?", you don\'t say, "I can\'t explain." You start talking. You say what happened first, then the next thing, and you end it. That is already an essay! You only need to put it on paper in a good order.',
  'Every essay has three parts:', ex([('e', '<b>Introduction:</b> You call the reader.'), ('e', '<b>Body:</b> You give your points, one paragraph for each.'), ('e', '<b>Conclusion:</b> You send the reader home with something to remember.')]),
  turn('Which part should be the longest?', 'The {body}. It holds all your points.'))
 + sec('Your 50-minute plan', 'In WAEC, you have about 50 minutes for the essay. Use them like this:', table(['Time', 'What to do'], [('5 minutes', 'Choose the question and underline the key words.'), ('5 minutes', 'Plan: four or five points, in order.'), ('35 minutes', 'Write.'), ('5 minutes', 'Check.')]))
 + sec(f'{count(IDEAS)} lessons that will help you', "Don't rush. Read one lesson, do the exercise under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('One full essay, explained', 'Topic: <b>A day I will never forget</b>. Read it first. Then look at the green labels.', '''<div class="paper"><p><small>Opening</small>"Who is Halima Musa?" The voice came from the gate, and I knew at once that something was wrong. Nobody shouts a person's full name when the news is good.</p>
<p><small>Problem</small>It was our neighbour, Mr Okon. He was out of breath, and one of his slippers was missing. "Your brother," he said. "The well." He did not finish the sentence. My mother's spoon fell into the soup, and we ran.</p>
<p><small>Action</small>A crowd had gathered behind the mosque. People were shouting advice, but nobody was doing anything. I pushed through and looked down. Far below, in the dark, I could see Sani's yellow shirt. He was holding a rope, and the rope was old.</p>
<p><small>Action</small>"Don't look up," I told him. "Tell me about the match." It was a foolish thing to say, but he loved football. So, from the bottom of a well, my little brother began to tell me how his team had won by three goals, while two men tied a new rope and climbed down.</p>
<p><small>Result</small>When they brought him out, he was shaking, and his knees were bleeding. My mother held him and slapped him, both at the same time. Everybody laughed, and then everybody cried.</p>
<p><small>Ending</small>They covered that well the next morning. But sometimes, when Sani talks too much about football, I don't tell him to keep quiet. I remember the day when his voice was the only part of him that I could reach.</p></div>''',
  'This one has only about 230 words, because we want you to see the shape. In the exam, write at least 450. You can add more about the crowd, the men and how you felt.', turn('How does the ending connect with the middle?', 'In the middle, he talked about {football} in the well. At the end, she remembers it.'))
 + sec('Weak to strong', 'Look at how a small change can make a sentence better.', table(['Weak', 'Strong'], [('I was very afraid.', 'My hands refused to hold the key.'), ('He was a bad man.', 'He counted the change twice, and gave her half.'), ('It was a very hot day.', 'Even the goats had stopped walking.'), ('She was very happy.', 'She danced out of the room with one shoe.'), ('There are many reasons for this problem.', 'Three things are killing our library.')]), turn('Make this strong: "The teacher was angry."', 'Example: "{The teacher put down his chalk, and the whole class stopped breathing.}"'))
 + sec('Ten topics to practise', 'Choose one every week. Give yourself 50 minutes, then ask a teacher or a friend to read it.', ex([('e', '<b>Narrative:</b> A story that ends with "I should have listened"'), ('e', '<b>Narrative:</b> The journey that taught me something'), ('e', '<b>Descriptive:</b> A market in the evening'), ('e', '<b>Descriptive:</b> A person I respect'), ('e', '<b>Expository:</b> How to prepare for an examination'), ('e', '<b>Expository:</b> The causes and effects of bad roads'), ('e', '<b>Argumentative:</b> City life is better than village life'), ('e', '<b>Argumentative:</b> Should students do part-time work?'), ('e', '<b>Debate:</b> Teachers are more important than doctors'), ('e', '<b>Debate:</b> Social media does more harm than good')]))
 + sec('Let us repair four weak pieces', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('Introduction: "In this essay, I am going to write about my best friend. My best friend is called Tobi."', ['It repeats the question and wakes nobody.', 'I ask, "What is special about Tobi?" He laughs before he finishes his own jokes.', 'Better: "Tobi has never finished a joke in his life. He always laughs first."']),
  ('Paragraph: "Smoking is bad. My uncle has a car. Smoking can harm your lungs."', ['What is the one idea? Smoking harms you.', '"My uncle has a car" does not belong to it. I remove it.', 'I add support: "My uncle smoked for twenty years, and now he cannot climb the stairs without resting."']),
  ('Sentence: "I was walking and I saw a dog and it was big and it ran to me and I shouted and people came."', ['There are too many "ands". It has no full stop, so the reader can\'t rest.', 'I cut it into short sentences.', 'Better: "I was walking home when I saw it. The dog was big, and it was running towards me. I shouted. People came."']),
  ('Conclusion: "In conclusion, another cause is bad parents. Thank you."', ['"Another cause" is a new point. It should be in the body.', '"Thank you" belongs to a speech, not to an essay.', 'I close with advice: "If each home and each school does its own part, the gate will be empty by eight o\'clock."'])]))
 + sec('Choose the right words', 'Tap the words that fit.', story('A group of sentences about one idea is a (paragraph*/conclusion). Its first job is to say the idea in the (topic*/last) sentence. A story is a (narrative*/expository) essay. An essay that explains how to do something is (expository*/argumentative). When you choose one side, it is (argumentative*/descriptive). In a debate, if you are against the motion, you (oppose*/propose) it. Don\'t put a new point in the (conclusion*/body). And always leave time to (check*/decorate) your work.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Point', 'Remember'], [('Choose', 'the question with four good points'), ('Underline', 'what, who, which form'), ('Plan', 'five minutes'), ('Introduction', 'picture, question, fact or story'), ('Body', 'one idea, one paragraph'), ('Conclusion', 'no new point'), ('Narrative', 'the past tense and a problem'), ('Descriptive', 'the five senses'), ('Expository', 'clear order, no argument'), ('Argumentative', 'one side, and answer the other'), ('Length', 'at least 450 words'), ('Marks', 'Content 10, Organisation 10, Expression 20, Accuracy 10')], 'sum')))
_q = asker(131)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('What should you do first in the exam hall?', 'Read all the essay questions.', 'Start writing at once./Count your pages./Write the conclusion.', 'You can\'t choose the best question if you have not read all of them.'),
 q('Which question should you choose?', 'the one with many good points in your head', 'the one with the biggest words/the first one on the paper/the shortest one', 'Good points will carry you to the end.'),
 q('"Write an article on two causes of bush burning." How many causes must you give?', 'two', 'one/five/none', 'Do exactly what the question says.'),
 q('A paragraph should have', 'one main idea', 'only one sentence/at least four ideas/no full stop', 'If you have a new idea, start a new paragraph.'),
 q('The sentence that tells us the idea of a paragraph is the', 'topic sentence', 'closing sentence/rhetorical question/title', 'It names the idea. The others support it.'),
 q('Which is the strongest opening for an essay on hunger?', 'Three days is a long time when you are counting plates.', 'In this essay, I will write about hunger./Hunger is when you are hungry./The dictionary says hunger is a feeling.', 'It gives us a picture and makes us want to read on.'),
 q('Which sentence should be removed? "(1) Our library is small. (2) It has only forty books. (3) My sister likes rice. (4) Ten students share one table."', 'sentence 3', 'sentence 1/sentence 2/sentence 4', 'The paragraph is about the library, not about rice.'),
 q('What should NOT be in a conclusion?', 'a new point', 'advice/your main idea in new words/a link to the introduction', 'New points belong in the body.'),
 q('"How to prepare jollof rice" is', 'an expository essay', 'a narrative essay/an argumentative essay/a debate', 'It explains a process.'),
 q('"The night thieves came to our street" is best written as', 'a narrative essay', 'an expository essay/a formal letter/a report with no story', 'It tells us what happened.'),
 q('"My favourite teacher" is mostly', 'descriptive', 'argumentative/a debate/a process', 'You will help the reader to see the teacher.'),
 q('"Boarding schools are better than day schools. Do you agree?" This needs', 'an argumentative essay', 'a narrative essay/a descriptive essay/an informal letter', 'You must take a side.'),
 q('Most narrative essays use the', 'past tense', 'future tense/present continuous/passive only', 'The story has already happened.'),
 q('In a descriptive essay, you should use', 'the five senses', 'only numbers/only questions/only big words', 'Help the reader to see, hear, smell, taste and touch.'),
 q('In a debate, the person who supports the motion will', 'propose it', 'oppose it/judge it/ignore it', 'To propose is to support.'),
 q('Which one belongs at the beginning of a debate?', 'Good day, Mr Chairman, panel of judges ...', 'Dear Sir,/Once upon a time .../Yours faithfully,', 'A debate is spoken, so you greet the people who are listening.'),
 q('Why do we mention the other side in an argument?', 'to answer it', 'to join it/to fill the page/to confuse the reader', 'When you answer the other side, your own side becomes stronger.'),
 q('Which area carries the highest marks in the WAEC essay?', 'Expression', 'Content/Organisation/Mechanical accuracy', 'Expression carries 20. The others carry 10 each.'),
 q('Mechanical accuracy is about', 'grammar, spelling and punctuation', 'handwriting only/the number of pages/the title', 'It means writing without mistakes.'),
 q('What is the minimum length of the WAEC essay?', '450 words', '150 words/250 words/1,000 words', 'Write at least 450 words.'),
 q('Which linking word shows a result?', 'therefore', 'however/for example/besides', 'It tells us what happened because of something.'),
 q('Which linking word shows a contrast?', 'however', 'moreover/therefore/for instance', 'It turns the idea around.'),
 q('"The road was bad. ___, we arrived on time."', 'However', 'Therefore/For example/Moreover', 'Arriving on time is a surprise, so you need a contrast.'),
 q('Which sentence is better in an essay?', 'The rain beat the roof like a drum.', 'The rain was very, very rainy./It was raining and raining./The rain was nice and good.', 'It lets the reader hear the rain.'),
 q('Your story must end with "That was how I lost my phone." Where should you write this sentence?', 'at the very end', 'in the title/in the first line/anywhere in the middle', 'The question says it must end the story.'),
 q('What is wrong with "In conclusion, I have to stop because my pen is finishing"?', 'It does not end the idea of the essay.', 'It is too long./It is in the past tense./It has a topic sentence.', 'A conclusion should leave the reader with your main idea.'),
 q('You are not sure how to spell "pandemonium". What should you do?', 'use a simple word like "noise"', 'guess the spelling/leave a gap/draw a picture', 'A simple correct word is better than a big wrong one.'),
 q('When is the best time to check your work?', 'in the last five minutes', 'after submission/before planning/during the introduction', 'You can still correct mistakes at that time.'),
 q('In a process essay, the steps should be', 'in the correct order', 'in any order/from the last to the first/mixed with jokes', 'The reader wants to follow you.'),
 q('Which one is a good closing for an essay on planting trees?', 'The shade you enjoy tomorrow is the seed you plant today.', 'That is all./Another reason is money./I don\'t know what to say again.', 'It repeats the main idea in a fresh way.'),
]
