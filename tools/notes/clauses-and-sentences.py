"""Phrases, clauses and sentences. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, game, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Clauses and sentences', 'parts-of-a-sentence phrases clauses relative-clauses types-of-sentences inversion-and-emphasis parallel-structure-and-modifiers'
TITLE = 'Phrases, clauses and sentences: simple notes and 40 questions'
DESC = 'Phrases, clauses, sentence patterns and sentence types explained in very simple English for JAMB and WAEC students. Learn to name them and say their function, then answer 40 questions.'
LEAD = 'Words join to make a <b>phrase</b>. A phrase and a verb can make a <b>clause</b>. One or more clauses make a <b>sentence</b>. Here you will learn how the parts fit.'
NEXT = '<a href="/quizzes/study-notes/english/nouns-pronouns-and-articles/">Next: Nouns, pronouns and articles</a>'
HERO, SCRIPT = game('Can these words stand alone as a sentence?', [
 ('The baby cried.', ['It can stand', 'It will fall'], 0, 'It has a subject and a verb, and the thought is complete.', 'good'),
 ('because the baby cried', ['It can stand', 'It will fall'], 1, 'Because the baby cried, <b>what happened?</b> You are still waiting. It needs another part.', 'fall'),
 ('in the big market', ['It can stand', 'It will fall'], 1, 'There is no verb. It is only a phrase.', 'fall'),
 ('We laughed.', ['It can stand', 'It will fall'], 0, 'It has only two words, but it is a complete sentence.', 'good'),
 ('the man who sells bread', ['It can stand', 'It will fall'], 1, 'What about the man? You are waiting for the main verb.', 'fall')])
HERO += '<style>.top h1{font-size:clamp(2.5rem,12vw,5.2rem)}</style>'
IDEAS = [('The parts of a sentence', [
 ('Subject and predicate', 'Every sentence has two big parts. The <b>subject</b> is who or what we are talking about. The <b>predicate</b> is everything we say about it.',
  table(['Subject', 'Predicate'], [('The dog', 'barked.'), ('My uncle from Jos', 'sells potatoes.'), ('You (hidden)', 'Sit down!')]),
  'In an order like "Sit down!", you can\'t see the subject. But we know that it is "you".',
  'Find the subject: "The old man at the gate is my grandfather."', '{The old man at the gate}. All of it is the subject.'),
 ('Object and complement', 'After the verb, we often have an object or a complement.',
  table(['Part', 'What it does', 'Example'], [('<b>direct object</b>', 'receives the action', 'She kicked {the ball}.'), ('<b>indirect object</b>', 'receives the direct object', 'She gave {me} a book.'), ('<b>subject complement</b>', 'tells us what the subject is', 'Ade is {a pilot}.'), ('<b>object complement</b>', 'tells us what the object is or becomes', 'They made him {king}.')]),
  'To separate them, ask, "Are they the same person?" Ade = a pilot. They are the same, so "a pilot" is a complement. In "Ade saw a pilot", they are two people, so "a pilot" is an object.',
  'In "We elected Bola captain", what is "captain"?', 'The {object complement}. Bola = captain.'),
 ('The adverbial', 'The <b>adverbial</b> (or adjunct) tells us where, when, how or why. It can be one word or many words. You can usually remove it, and the sentence is still correct.',
  [('e', 'He left [yesterday]. {when}'), ('e', 'She sings [beautifully]. {how}'), ('e', 'They met [under the bridge]. {where}'), ('e', 'He stayed at home [because he was ill]. {why}')],
  '', 'Find the adverbial: "We ate lunch in the park."', '{In the park}. It tells us where.'),
 ('The seven sentence patterns', 'JAMB calls this "clause and sentence patterns". Here is the secret: almost every sentence in English grows from one of these seven. S is the subject, V is the verb, O is the object, C is the complement, and A is the adverbial.',
  table(['Pattern', 'Example'], [('<b>S V</b>', 'The baby cried.'), ('<b>S V O</b>', 'She bought a car.'), ('<b>S V C</b>', 'He is a pilot.'), ('<b>S V A</b>', 'The keys are in the drawer.'), ('<b>S V O O</b>', 'I gave her a gift.'), ('<b>S V O C</b>', 'They made him chairman.'), ('<b>S V O A</b>', 'He put the plate on the table.')]),
  'The last one needs its adverbial. "He put the plate" is not complete. Put it where?',
  'Give the pattern: "The news made her sad."', '{S V O C}. Her = sad.')]),
('Phrases', [
 ('What is a phrase?', 'A <b>phrase</b> is a group of words that works as one unit, but it has <b>no subject and verb of its own</b>. So it can\'t be a full sentence.',
  table(['Name', 'Its main word', 'Example'], [('<b>noun phrase</b>', 'a noun', '{the tall boy} laughed'), ('<b>verb phrase</b>', 'a verb', 'she {has been reading}'), ('<b>adjectival phrase</b>', 'an adjective', 'he is {very proud of his son}'), ('<b>adverbial phrase</b>', 'an adverb', 'she ran {extremely fast}'), ('<b>prepositional phrase</b>', 'a preposition', 'the book is {on the table}')]),
  '', 'Is this a phrase? "the girl with the red bag"', '{Yes}. It is a noun phrase. There is no verb that tells us what she did.'),
 ('Find the head', 'In a noun phrase, one word is the boss. It is called the <b>head</b>. The other words only describe it. If you find the head, you can choose the correct verb.',
  [('e', 'the three old [men] at the gate {The head is "men".}'), ('r', 'The {box} of oranges {is} heavy. (The head is "box", so we use "is".)'), ('w', 'The box of oranges are heavy.')],
  '', 'What is the head of "the beautiful girls from Jos"?', '{Girls}.'),
 ('Name and function', 'This is where many students lose marks. The <b>name</b> is what the group of words <b>is</b>. The <b>function</b> is the <b>work</b> it is doing in the sentence.',
  table(['Words in green', 'Name', 'Function'], [('{The smell of rain} makes me happy.', 'noun phrase', 'subject of the verb "makes"'), ('I love {the smell of rain}.', 'noun phrase', 'object of the verb "love"'), ('The boy {with a limp} came.', 'prepositional phrase (working as an adjective)', 'qualifies the noun "boy"'), ('He came {with a limp}.', 'prepositional phrase (working as an adverb)', 'modifies the verb "came"')]),
  'Do you see it? The same words can have a different function in another sentence. So always mention the verb or the noun that it works with.',
  'In "We met a very tall man", give the name and function of "a very tall man".', 'It is a {noun phrase}. It is the {object of the verb "met"}.')]),
('Clauses', [
 ('What is a clause?', 'A <b>clause</b> has a subject <b>and</b> a verb. That is the difference between a clause and a phrase. There are two kinds.',
  table(['Kind', 'Can it stand alone?', 'Example'], [('<b>main clause</b>', 'Yes', '{She passed}'), ('<b>subordinate clause</b>', 'No. It is waiting for help.', '{because she worked hard}')]),
  'Think of a mother and a baby. The mother can walk alone. The baby must be carried. The main clause carries the subordinate clause.',
  'Find the main clause: "When the bell rang, we went home."', '{We went home}. "When the bell rang" can\'t stand alone.'),
 ('The noun clause', 'A <b>noun clause</b> does the work of a noun. To test it, replace the whole clause with "<b>something</b>" or "<b>it</b>". If the sentence still makes sense, it is a noun clause.',
  [('e', 'I know [that he lied]. {I know something.} It is the object of the verb "know".'), ('e', '[What you said] hurt me. {Something hurt me.} It is the subject of the verb "hurt".'), ('e', 'The truth is [that we are poor]. {It is the complement of the verb "is".}')],
  'It often begins with <b>that, what, who, how, why, where</b> or <b>whether</b>.',
  'Name and function: "Nobody knows where he lives."', 'The green part is "{where he lives}". Nobody knows something. So it is a {noun clause}, and it is the {object of the verb "knows"}.'),
 ('The adjectival clause', 'An <b>adjectival clause</b> describes a noun. It is also called a <b>relative clause</b>. It comes immediately after the noun, and it begins with <b>who, whom, whose, which</b> or <b>that</b>.',
  [('e', 'The man [who called] is my uncle. {Which man?} It qualifies the noun "man".'), ('e', 'The bag [which I bought] is torn. {Which bag?} It qualifies the noun "bag".')],
  'When it tells us <b>which one</b>, don\'t use commas: "My brother who lives in Kano is a doctor." (I have other brothers.) When it is only extra news, use commas: "My brother, who lives in Kano, is a doctor." (I am only adding news.) Never use "that" after such a comma.',
  'Name and function: "The girl whose phone was stolen is crying."', '"Whose phone was stolen" is an {adjectival clause}. It {qualifies the noun "girl"}.'),
 ('The adverbial clause', 'An <b>adverbial clause</b> tells us when, where, why, how or on what condition. It modifies the verb of the main clause. There are many kinds.',
  table(['Kind', 'Example'], [('<b>time</b>', '{When it rained}, we ran.'), ('<b>place</b>', 'Stay {where you are}.'), ('<b>reason</b>', 'He left {because he was angry}.'), ('<b>condition</b>', '{If you read}, you will pass.'), ('<b>contrast (concession)</b>', '{Although he is old}, he is strong.'), ('<b>purpose</b>', 'He reads {so that he can pass}.'), ('<b>result</b>', 'He was so tired {that he slept}.'), ('<b>manner</b>', 'Do {as I say}.'), ('<b>comparison</b>', 'He is taller {than I am}.')]),
  '', 'What kind of adverbial clause is in this sentence? "Unless you hurry, you will miss the bus."', 'An adverbial clause of {condition}.'),
 ('The same words, three different clauses', 'This is the hardest trick in this topic, but you can beat it. Don\'t judge a clause by its first word. Judge it by its <b>work</b>.',
  table(['Sentence', 'The test', 'Name'], [('I know {when he came}.', 'I know something.', 'noun clause'), ('The day {when he came} was Monday.', 'Which day?', 'adjectival clause'), ('I was asleep {when he came}.', 'I was asleep at what time?', 'adverbial clause')]),
  '', 'What is the green part in "This is the house {where I was born}"? Is it a noun, adjectival or adverbial clause?'.replace('{', '<b>').replace('}', '</b>').replace('green part', 'part in bold'), '{Adjectival clause}. It tells us which house.')]),
('Kinds of sentences', [
 ('Simple, compound, complex', 'We name a sentence by counting its clauses.',
  table(['Kind', 'What it has', 'Example'], [('<b>simple</b>', 'one main clause', 'The boy ran.'), ('<b>compound</b>', 'two or more main clauses', 'The boy ran, and the dog followed him.'), ('<b>complex</b>', 'one main clause and one or more subordinate clauses', 'The boy ran because the dog was barking.'), ('<b>compound-complex</b>', 'two or more main clauses and one or more subordinate clauses', 'The boy ran and the girl hid when the dog barked.')]),
  'A simple sentence is not always short. "The tall boy in the red shirt ran quickly down the dusty road to his father\'s shop" has one subject and one verb. So it is still simple.',
  'What kind of sentence is this? "I cooked, and she washed the plates."', '{Compound}. There are two main clauses, joined by "and".'),
 ('The four purposes', 'We can also name a sentence by what it wants to do.',
  table(['Name', 'It wants to', 'Example'], [('<b>declarative</b>', 'say something', 'It is raining.'), ('<b>interrogative</b>', 'ask something', 'Is it raining?'), ('<b>imperative</b>', 'give an order or make a request', 'Close the window.'), ('<b>exclamatory</b>', 'show a strong feeling', 'What a storm!')]),
  '', '"Please help me." Which one is it?', '{Imperative}. It is a request.'),
 ('Three broken sentences', 'These are mistakes. Learn to see them in your own writing.',
  table(['Mistake', 'What is wrong', 'Broken', 'Repaired'], [('<b>fragment</b>', 'a piece is missing', '~Because I was tired.~', 'I slept because I was tired.'), ('<b>run-on</b>', 'two sentences with nothing between them', '~I came he left.~', 'I came, and he left.'), ('<b>comma splice</b>', 'only a comma joins them', '~I came, he left.~', 'I came; he left.')]),
  '', 'Repair this: "The food was ready, nobody ate it."', 'The food was ready, {but} nobody ate it. You can also use a full stop or a semicolon.')]),
('Building strong sentences', [
 ('Turning the sentence around', 'When a sentence begins with a "no" word, the helping verb jumps in front of the subject. Books call this <b>inversion</b>.',
  [('e', 'I have never seen this. [Never have I] seen this.'), ('e', 'She rarely complains. [Rarely does she] complain.'), ('e', 'He not only sang but also danced. [Not only did he] sing, but he also danced.'), ('w', 'Never I have seen this.')],
  'These words cause it: <b>never, seldom, rarely, hardly, scarcely, no sooner, not only, little, under no circumstances, not until</b>. If there is no helping verb, borrow do, does or did.',
  'With "not until", the change happens in the <b>second</b> part: "Not until he left <b>did I understand</b>."',
  'Seldom ___ late. (he comes/does he come)', 'Seldom {does he come} late.'),
 ('So do I, neither do I', 'When you agree with a "yes" sentence, use <b>so</b>. When you agree with a "no" sentence, use <b>neither</b> or <b>nor</b>. The helping verb comes before the subject.',
  [('r', 'I like rice. {So do I.}'), ('r', 'She is tired. {So am I.}'), ('r', 'I can\'t swim. {Neither can I.}'), ('w', 'I can\'t swim. Me too.'), ('w', 'I like rice. So I do.')],
  '', '"I haven\'t eaten." You have not eaten too. What do you say?', '{Neither have I}. You can also say "Nor have I".'),
 ('Putting a light on one part', 'If you want people to notice one part of the sentence, use "<b>It is ... that</b>" or "<b>What ... is</b>".',
  [('e', 'Ngozi broke the glass on Monday.'), ('e', '[It was Ngozi] who broke the glass. {not Ada}'), ('e', '[It was on Monday] that Ngozi broke the glass. {not Tuesday}'), ('e', '[What Ngozi broke was] the glass. {not the plate}')],
  '', 'Put the light on "Kano": He was born in Kano.', '{It was in Kano} that he was born.'),
 ('Keep the same form', 'When you put things in a list, they should wear the same uniform. Books call this <b>parallel structure</b>.',
  [('w', 'She likes singing, dancing and to swim.'), ('r', 'She likes {singing, dancing and swimming}.'), ('w', 'He is honest, hardworking and has respect.'), ('r', 'He is {honest, hardworking and respectful}.')],
  '', 'Correct this: He told me to sit, to listen and that I should write.', 'He told me {to sit, to listen and to write}.'),
 ('Put words beside what they describe', 'If you put a describing phrase in the wrong place, your sentence can become very funny.',
  [('w', 'Walking to school, the rain beat me. (Was the rain walking to school?)'), ('r', 'Walking to school, {I} was beaten by the rain.'), ('w', 'She served rice to the children on paper plates. (Were the children on the plates?)'), ('r', 'She served the children {rice on paper plates}.')],
  'The rule is simple. When a sentence begins with an -ing phrase, the next person you mention must be the one who is doing that action.',
  'Correct this: Having finished the exam, the hall was empty.', 'Having finished the exam, {the students} left the hall. The hall did not write the exam!')])]
BODY = (
 sec('How words become a sentence', 'Think of how we build a house. Small blocks make a wall. Walls make a room. Rooms make a house.', table(['Building', 'English', 'Example'], [('a block', 'a {word}', 'boy'), ('a wall', 'a {phrase}', 'the small boy'), ('a room', 'a {clause}', 'the small boy cried'), ('a house', 'a {sentence}', 'The small boy cried because he was hungry.')]),
  'JAMB has "clause and sentence patterns" in its syllabus. WAEC and NECO also ask you to <b>name</b> a group of words and say its <b>function</b>. After this page, that question will be free marks for you.',
  turn('What is the difference between a phrase and a clause?', 'A clause has {a subject and a verb}. A phrase does not have both.'))
 + sec('Four steps to name any group of words', steps([('Look for a subject and a verb in it.', 'If you find both, it is a clause. If not, it is a phrase.'), ('If it is a clause, try to let it stand alone.', 'If it stands, it is a main clause. If it falls, it is a subordinate clause.'), ('Ask what work it is doing.', 'Can you replace it with "something"? Noun. Does it answer "which one?" Adjectival. Does it answer "when, why, how, where, if?" Adverbial.'), ('Write the full answer.', 'Give the name, then the function, and mention the verb or the noun.')]))
 + sec(f'{count(IDEAS)} ideas that will help you', "This topic has many names. Don't try to learn everything today. Read one idea, answer the question under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('How to write the answer in WAEC and NECO', 'The question: "<b>The man who sold the car</b> has travelled." (i) What grammatical name is given to the expression "who sold the car"? (ii) What is its function?', ex([('r', '(i) {Adjectival clause}. (ii) {It qualifies the noun "man".}'), ('w', '(ii) It describes.'), ('w', '(ii) It is an adjective.')]), 'The wrong ones lose the mark because they are not complete. Use these patterns:', table(['If it is', 'Write'], [('a noun phrase or clause', 'It is the {subject} of the verb "...", or the {object} of the verb "...", or the {complement} of the verb "..."'), ('an adjectival phrase or clause', 'It {qualifies the noun} "..."'), ('an adverbial phrase or clause', 'It {modifies the verb} "..."')]))
 + sec('Practise: name the green part', 'Cover the last two columns and try each one. This is how you become very good at it.', table(['Sentence', 'Name', 'Function'], [('{That he is honest} is clear.', 'noun clause', 'subject of the verb "is"'), ('I bought {a new pair of shoes}.', 'noun phrase', 'object of the verb "bought"'), ('The bus {that we missed} was the last one.', 'adjectival clause', 'qualifies the noun "bus"'), ('He slept {after he had eaten}.', 'adverbial clause of time', 'modifies the verb "slept"'), ('She asked {whether I was ready}.', 'noun clause', 'object of the verb "asked"'), ('He ran {as if a lion were chasing him}.', 'adverbial clause of manner', 'modifies the verb "ran"'), ('The problem is {that we have no water}.', 'noun clause', 'complement of the verb "is"'), ('They hid {under the bed}.', 'prepositional phrase, working as an adverb', 'modifies the verb "hid"')]))
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one aloud.', table(['Wrong', 'Correct'], [('~The man who he came is here.~', 'The man {who came} is here.'), ('~The book which I read it~', 'the book {which I read}'), ('~Never I will go there.~', 'Never {will I} go there.'), ('~Although he is rich. He is sad.~', 'Although he is rich{,} he is sad.'), ('~Who\'s bag is this?~', '{Whose} bag is this?'), ('~She is kind, clever and has beauty.~', 'She is kind, clever and {beautiful}.'), ('~Cooking the soup, the phone rang.~', 'While {I was} cooking the soup, the phone rang.'), ('~One of the boys who plays well~', 'one of the boys {who play} well')]), 'Look at the last one. "Who" stands for "boys", and boys are many. So we say "who <b>play</b>".')
 + sec('Let us solve eight together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('"I don\'t know <b>what he wants</b>." The part in bold is<br>A.&nbsp;an adjectival clause &nbsp; B.&nbsp;a noun clause<br>C.&nbsp;a noun phrase &nbsp; D.&nbsp;an adverbial clause', ['It has a subject (he) and a verb (wants). So it is a clause. C is out.', 'I replace it: "I don\'t know <b>something</b>." It works.', 'The answer is B, a {noun clause}. It is the object of the verb "know".']),
  ('"The dress <b>which she wore</b> was borrowed." The part in bold<br>A.&nbsp;modifies the verb "was"<br>B.&nbsp;is the subject of "was"<br>C.&nbsp;qualifies the noun "dress"<br>D.&nbsp;is the object of "wore"', ['It answers the question "Which dress?"', 'So it is an adjectival clause, and it describes the noun before it.', 'The answer is C.']),
  ('Which one is a complex sentence?<br>A.&nbsp;He came and sat down.<br>B.&nbsp;The very old man in the corner slept.<br>C.&nbsp;She smiled when she saw me.<br>D.&nbsp;I called, but he didn\'t answer.', ['I look for one main clause and one subordinate clause.', 'B is long, but it has only one verb. It is simple. In D, "but" joins two main clauses. It is compound.', 'In C, "she smiled" can stand alone, but "when she saw me" can\'t.', 'The answer is C.']),
  ('Give the pattern: "My father bought me a phone."<br>A.&nbsp;S V O C &nbsp; B.&nbsp;S V O A<br>C.&nbsp;S V O O &nbsp; D.&nbsp;S V C', ['Subject: my father. Verb: bought.', 'Bought what? A phone. For whom? Me. So there are two objects.', 'Is "me" the same as "a phone"? No, so it is not a complement.', 'The answer is C, {S V O O}.']),
  ('Under no circumstances ___ this door.<br>A.&nbsp;you should open &nbsp; B.&nbsp;should you open<br>C.&nbsp;you open &nbsp; D.&nbsp;open you should', ['"Under no circumstances" is a "no" expression at the beginning.', 'So the helping verb must jump in front of the subject.', 'The answer is B, {should you open}.']),
  ('"He spoke <b>so softly that nobody heard him</b>." The clause "that nobody heard him" shows<br>A.&nbsp;reason &nbsp; B.&nbsp;result<br>C.&nbsp;condition &nbsp; D.&nbsp;place', ['I see "so ... that".', 'First he spoke softly. Then what happened? Nobody heard him.', 'The answer is B, {result}.']),
  ('The teacher asked us to read, to think and ___.<br>A.&nbsp;writing &nbsp; B.&nbsp;that we write<br>C.&nbsp;we should write &nbsp; D.&nbsp;to write', ['There is a list: "to read", "to think".', 'The third one must wear the same uniform.', 'The answer is D, {to write}.']),
  ('Which sentence is correct?<br>A.&nbsp;Running to catch the bus, my bag fell.<br>B.&nbsp;Running to catch the bus, I dropped my bag.<br>C.&nbsp;Running to catch the bus, the bag was dropped.<br>D.&nbsp;Running to catch the bus, it fell.', ['Who was running? A person, not a bag.', 'So after the comma, I must see the person.', 'The answer is B.'])]))
 + sec('Choose the right words in this story', 'Tap the words that fit.', story('The woman (who*/which) lives beside us has a clever parrot. Nobody knows (where*/which) she bought it. Never (have I*/I have) seen such a bird. It can whistle, sing and (talk*/talking). One day, a man (whose*/who) car had broken down came to her gate. "Who is there?" the parrot asked. The man was so surprised (that*/because) he ran away. "I can\'t believe it," said my brother. "Neither (can I*/I can)," I replied. It was the parrot (that*/what) we were all talking about that night.'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Point', 'Remember'], [('phrase', 'no subject and verb of its own'), ('clause', 'a subject and a verb'), ('main clause', 'It can stand alone.'), ('noun clause', 'Replace it with "something".'), ('adjectival clause', 'Which one? It qualifies a noun.'), ('adverbial clause', 'When, why, how, where, if? It modifies a verb.'), ('simple sentence', 'one main clause'), ('compound sentence', 'two main clauses'), ('complex sentence', 'one main, one or more subordinate'), ('Never, rarely, not only', 'The helping verb comes before the subject.'), ('So do I, neither do I', 'yes, no'), ('a list', 'the same form')], 'sum')))
_q = asker(117)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
K = 'The part in bold is '
QUIZ = [
 q('"The boy <b>who won the race</b> is my cousin." ' + K, 'an adjectival clause', 'a noun clause/an adverbial clause/a noun phrase', 'It tells us which boy.'),
 q('"I believe <b>that she is honest</b>." ' + K, 'a noun clause', 'an adjectival clause/an adverbial clause/a main clause', 'I believe something. It is the object of "believe".'),
 q('"<b>When the rain stopped</b>, we left." ' + K, 'an adverbial clause', 'a noun clause/an adjectival clause/a prepositional phrase', 'It tells us when we left.'),
 q('"<b>The big house on the hill</b> was sold." ' + K, 'a noun phrase', 'a noun clause/a verb phrase/an adverbial phrase', 'It has no verb of its own, and its head is the noun "house".'),
 q('"She hid the money <b>under the mat</b>." ' + K, 'a prepositional phrase', 'a noun clause/an adjectival clause/a verb phrase', 'It begins with the preposition "under", and it has no verb.'),
 q('"They <b>have been waiting</b> since morning." ' + K, 'a verb phrase', 'a noun phrase/an adverbial phrase/a main clause', 'It is made of a main verb and its helpers.'),
 q('"<b>What he said</b> surprised us." The function of the part in bold is', 'subject of the verb "surprised"', 'object of the verb "surprised"/object of the verb "said"/qualifies the noun "us"', 'Something surprised us. It is the subject.'),
 q('"The phone <b>which I bought</b> is bad." The function of the part in bold is', 'qualifies the noun "phone"', 'modifies the verb "is"/subject of the verb "is"/object of the verb "bought"', 'It tells us which phone.'),
 q('"He cried <b>because he lost his bag</b>." The function of the part in bold is', 'modifies the verb "cried"', 'qualifies the noun "bag"/object of the verb "cried"/subject of the verb "cried"', 'It is an adverbial clause of reason. It tells us why he cried.'),
 q('"We saw <b>a very large snake</b>." The function of the part in bold is', 'object of the verb "saw"', 'subject of the verb "saw"/complement of the verb "saw"/modifies the verb "saw"', 'Saw what? A very large snake.'),
 q('"His dream is <b>to become a pilot</b>." The function of the part in bold is', 'complement of the verb "is"', 'object of the verb "is"/subject of the verb "is"/modifies the noun "pilot"', 'His dream = to become a pilot. They are the same thing.'),
 q('"Although he was tired, he continued." The first clause shows', 'contrast', 'reason/place/purpose', 'We expect a tired man to stop, but he continued.'),
 q('"He saved money so that he could travel." The clause "so that he could travel" shows', 'purpose', 'condition/place/time', 'It tells us his aim.'),
 q('"Wherever he goes, people follow him." The first clause is an adverbial clause of', 'place', 'time/reason/result', '"Wherever" is about a place.'),
 q('Which one is a main clause?', 'she laughed', 'when she laughed/because she laughed/who laughed at us', 'It can stand alone.'),
 q('Which one is a phrase?', 'after the long meeting', 'after we met/when they arrived/because he slept', 'It has no subject and verb.'),
 q('What kind of sentence is this? "The goat ate the yam, and the farmer chased it."', 'compound', 'simple/complex/compound-complex', 'Two main clauses are joined by "and".'),
 q('What kind of sentence is this? "The tired old farmer slept under the mango tree all afternoon."', 'simple', 'compound/complex/compound-complex', 'It is long, but there is only one subject and one verb.'),
 q('What kind of sentence is this? "I will call you when I arrive."', 'complex', 'simple/compound/compound-complex', 'There is one main clause and one subordinate clause.'),
 q('What kind of sentence is this? "When the music started, the boys danced and the girls clapped."', 'compound-complex', 'simple/compound/complex', 'There are two main clauses and one subordinate clause.'),
 q('"What a wonderful day it is!" This sentence is', 'exclamatory', 'interrogative/imperative/declarative', 'It shows a strong feeling.'),
 q('"Keep off the grass." This sentence is', 'imperative', 'interrogative/declarative/exclamatory', 'It gives an order.'),
 q('Give the pattern of "The soup smells good."', 'S V C', 'S V O/S V A/S V O O', '"Good" tells us about the soup, so it is a complement.'),
 q('Give the pattern of "She put the baby on the bed."', 'S V O A', 'S V O C/S V O O/S V C', '"The baby" is the object, and "on the bed" tells us where.'),
 q('Give the pattern of "They named the dog Bingo."', 'S V O C', 'S V O O/S V O A/S V C', 'The dog = Bingo. So "Bingo" is the object complement.'),
 q('Rarely ___ such a good player.', 'do we see', 'we see/we do see/see we', '"Rarely" is at the front, so the helping verb comes before the subject.'),
 q('Not only ___ late, but he also forgot his books.', 'did he come', 'he came/he did come/came he', '"Not only" is at the front, so borrow "did" and put it before "he".'),
 q('Not until I got home ___ that my wallet was missing.', 'did I realise', 'I realised/I did realise/realised I', 'With "not until", the change happens in the second part.'),
 q('"I don\'t like noise." "___."', 'Neither do I', 'So do I/Me too/Neither I do', 'The first speaker said no, so use "neither". The helping verb comes before "I".'),
 q('"My brother plays chess." "___."', 'So does mine', 'So mine does/Neither does mine/So is mine', 'It is a "yes" sentence with "plays", so use "so does".'),
 q('It was on Friday ___ the accident happened.', 'that', 'what/which/whom', 'The pattern is "It was ... that".'),
 q('She enjoys reading, cooking and ___.', 'travelling', 'to travel/travel/she travels', 'All the things in the list must have the same form.'),
 q('Which sentence is correct?', 'Entering the room, I saw a snake.', 'Entering the room, a snake was seen./Entering the room, a snake saw me there./Entering the room, the snake was seen by me.', 'The person who entered must come immediately after the comma.'),
 q('Which one is a fragment?', 'Because the road was bad.', 'The road was bad./The road was bad, so we walked./We walked because the road was bad.', 'It is waiting for a main clause.'),
 q('Which sentence has no mistake?', 'The woman whom I met is a nurse.', 'The woman whom I met her is a nurse./The woman which I met is a nurse./The woman whose I met is a nurse.', 'Don\'t repeat the person after "whom I met".'),
 q('He is one of the men who ___ the bridge.', 'built', 'was building/has built/is building', '"Who" stands for "men". They are many, so the other three, which are for one, don\'t fit.'),
 q('"My sister, who is a nurse, lives in Abuja." The commas show that the clause is', 'extra information', 'the main clause/a question/necessary to know which sister', 'You can remove it, and we still know who you mean.'),
 q('The head of the noun phrase "the three little birds in the nest" is', 'birds', 'nest/little/three', 'Everything else describes the birds.'),
 q('"We made him <b>our leader</b>." The part in bold is', 'an object complement', 'an indirect object/a subject/an adverbial', 'Him = our leader.'),
 q('"Ada gave <b>the beggar</b> some food." The part in bold is', 'the indirect object', 'the direct object/the subject/a complement', 'Food is what she gave. The beggar received it.'),
]
