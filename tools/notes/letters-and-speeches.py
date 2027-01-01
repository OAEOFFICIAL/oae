"""Letters, articles, speeches and reports. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, ex, game, rules, sec, solve, steps, story, table, turn
NAME, OLD = 'Letters, articles and speeches', 'letters articles-speeches-and-reports'
STYLE = ' for you'
TITLE = 'Letters, articles, speeches and reports: formats, examples and 30 questions'
DESC = 'Formal, semi-formal and informal letters, articles, speeches, reports, minutes and emails explained in very simple English for WAEC and NECO students, with full examples and 30 questions.'
LEAD = 'Each kind of writing has its own <b>form</b>, like clothes. You don\'t wear pyjamas to a wedding. Here you will learn what each one should wear.'
NEXT = '<a href="/quizzes/study-notes/english/summary-writing/">Next: Summary writing</a>'
HERO, SCRIPT = game('What kind of letter is this?', [
 ('Dear Sir,', ['Formal', 'Informal'], 0, 'You don\'t know him, or he is an official. End with "Yours faithfully".', 'good'),
 ('Hi Tunde, how far?', ['Formal', 'Informal'], 1, 'You are talking to a friend, so you can relax.', 'good'),
 ('I write to apply for the post of a clerk.', ['Formal', 'Informal'], 0, 'It is about a job. The language is serious.', 'good'),
 ("You won't believe what happened!", ['Formal', 'Informal'], 1, 'It has a short form, and it sounds like a friend talking.', 'good'),
 ('Yours faithfully,', ['Formal', 'Informal'], 0, 'This is how a formal letter ends.', 'good')])
HERO += '<style>.top h1{font-size:clamp(2.3rem,10.6vw,4.8rem)}</style>'
FORMAL = '''<div class="paper"><div class="r"><p><small>1</small>12, Unity Road,<br>Yaba,<br>Lagos.<br><small>2</small>5 March 2027.</p></div>
<p><small>3</small>The Principal,<br>Hope College,<br>Surulere,<br>Lagos.</p><p><small>4</small>Dear Sir,</p><p class="hd"><small>5</small>REQUEST FOR PERMISSION TO BE ABSENT FROM SCHOOL</p>
<p><small>6</small>I write to ask for permission to be absent from school from Wednesday, 10 March, to Friday, 12 March 2027.</p><p>My elder sister is getting married in Enugu, and my whole family will travel together. I have spoken to my class teacher, and a classmate has promised to copy the notes for me. I will return to school on Monday, 15 March.</p><p>I will be grateful if you approve my request.</p>
<div class="r"><p><small>7</small>Yours faithfully,<br><small>8</small><i>K. Adeyemi</i><br>Kemi Adeyemi.</p></div></div>'''
INFORMAL = '''<div class="paper"><div class="r"><p>12, Unity Road,<br>Yaba,<br>Lagos.<br>5 March 2027.</p></div><p>Dear Tunde,</p>
<p>How are you, and how is your new school? I hope they have stopped calling you "Lagos boy". Here, nothing has changed. Our goat still thinks it is a dog.</p><p>I have big news. My sister is getting married next week! My mother has been shouting at everybody since Monday, and my father is hiding in his shop. You must come. If you don't, I will eat your share of the meat, and I won't be sorry.</p><p>Greet your parents for me. Write soon.</p>
<div class="r"><p>Yours sincerely,<br>Kemi.</p></div></div>'''
SPEECH = '''<div class="paper"><p class="hd">A SPEECH BY THE SENIOR PREFECT ON THE DANGERS OF LATENESS</p><p>The Principal, the Vice-Principal, members of staff, fellow students, good morning.</p><p>I stand before you to talk about something that we all know well: lateness. Look at the gate this morning. How many of us were on the wrong side of it?</p><p>...</p><p>So, my friends, let us try one small thing. Tonight, let us put our phones away by ten o'clock. Tomorrow, let us meet on the right side of the gate. Thank you.</p></div>'''
REPORT = '''<div class="paper"><p class="hd">REPORT ON THE FIRE INCIDENT IN THE SCIENCE LABORATORY ON 4 MAY 2027</p><p><b>1. What happened:</b> At about 2:15 p.m. on Tuesday, 4 May 2027, a small fire started in the Chemistry laboratory.</p><p><b>2. Cause:</b> A student left a burner on after a practical class, and it touched a curtain.</p><p><b>3. Action taken:</b> Mr Bala, the laboratory assistant, put out the fire with an extinguisher. All the students left the room safely.</p><p><b>4. Damage:</b> Two curtains and one table were burned. Nobody was hurt.</p><p><b>5. Recommendation:</b> A teacher should check every burner before the room is locked.</p><p><i>A. Yusuf</i><br>Aisha Yusuf,<br>Laboratory Prefect.<br>5 May 2027.</p></div>'''
ARTICLE = '''<div class="paper"><p class="hd">WHO IS KILLING OUR LIBRARY?</p><p>Walk into our library at noon. You will find forty chairs, one fan and nobody. Ten years ago, students used to queue for a seat. What went wrong?</p><p>...</p><p>A library does not die in one day. It dies when one person after another stops coming. Will you be the first to return?</p><p>Chidi Okafor,<br>SS3 Science,<br>Hope College, Lagos.</p></div>'''
IDEAS = [('Letters', [
 ('Three kinds of letters', 'First ask yourself, "Who am I writing to?" The answer tells you which letter to write.',
  table(['Kind', 'Who will read it', 'How it sounds'], [('<b>Formal</b>', 'a principal, a company, an editor, a government office', 'serious and respectful'), ('<b>Semi-formal</b>', 'an older person you know: your uncle, your teacher, your friend\'s parent', 'polite but warm'), ('<b>Informal</b>', 'a friend, a brother, a sister', 'relaxed, like talking')]),
  '', 'You want to write to the chairman of your local government about a bad road. Which kind is it?', '{Formal}. He is an official.'),
 ('The formal letter', 'Look at this letter. Each number is a part that you must not forget.', FORMAL,
  table(['Number', 'The part'], [('1', 'your address, on the right'), ('2', 'the date'), ('3', 'the title and address of the person who will receive it, on the left'), ('4', 'the greeting: Dear Sir, or Dear Madam,'), ('5', 'the heading. It tells him what the letter is about.'), ('6', 'the body, in serious language'), ('7', 'the ending: Yours faithfully,'), ('8', 'your signature, then your full name')]),
  'Don\'t use short forms like "don\'t" and "I\'m". Don\'t ask about his family. Go straight to the point.',
  'How many addresses does a formal letter have?', '{Two}: yours and the receiver\'s.'),
 ('The informal letter', 'Now look at a letter to a friend. What is missing?', INFORMAL,
  'There is only <b>one</b> address, and there is <b>no heading</b>. You can use short forms and jokes. Sign with your first name only. But it is still an exam! Don\'t write "u" for "you", "4" for "for", or "LOL".',
  'Your friend Tunde is called Babatunde Ojo. How will you begin your letter to him?', '{Dear Tunde,} not "Dear Babatunde Ojo,".'),
 ('The semi-formal letter', 'This one stands in the middle. It has one address and the date. You write the person\'s name with respect, and you sign your full name.',
  table(['Part', 'Example'], [('Greeting', 'Dear Mr Bello, or Dear Uncle Femi,'), ('Heading', 'none'), ('Language', 'polite. Avoid slang. Use few short forms.'), ('Ending', 'Yours sincerely,'), ('Name', 'your full name')]),
  '', 'You are writing to your friend\'s father to thank him. How will you begin?', '{Dear Mr Bello,} or whatever his surname is. Don\'t call him by his first name.'),
 ('Faithfully or sincerely?', 'This small thing costs many students their marks. The rule is easy.',
  [('e', 'You didn\'t write a name (Dear Sir, Dear Madam): end with {Yours faithfully,}'), ('e', 'You wrote a name (Dear Mr Bello, Dear Tunde): end with {Yours sincerely,}')],
  'Four things to watch: Yours has a capital Y. "Faithfully" and "sincerely" have small letters. There is <b>no apostrophe</b> in "Yours". And a comma comes after it.',
  [('w', 'Your\'s Faithfully.'), ('r', 'Yours faithfully,')],
  'A letter begins with "Dear Madam,". How does it end?', '{Yours faithfully,}. There is no name in the greeting.'),
 ('Three formal letters you may be asked to write', 'The form is the same. Only the body changes.',
  table(['Letter', 'What to put in the body'], [('<b>Application for a job</b>', 'the post, where you heard about it, your age and school, what you can do, and when you can come for an interview'), ('<b>Complaint</b>', 'the problem, how long it has lasted, how it affects people, and what you want them to do'), ('<b>Letter to an editor</b>', 'the matter, why the public should care, and what should be done')]),
  'In a complaint, don\'t insult anybody. A calm letter is stronger than an angry one.',
  'In a letter of complaint about water, what should the last paragraph say?', 'It should say {what you want them to do}.')]),
('Writing for many people', [
 ('The article', 'An <b>article</b> is written for a newspaper or a magazine. Many people will read it.', ARTICLE,
  'It has a <b>title</b> that catches the eye, and the <b>writer\'s name</b> at the end. For a school magazine, add your class and school. It has no address, no "Dear", and no "Yours faithfully".',
  'Does an article have a receiver\'s address?', '{No}. It is not a letter.'),
 ('The speech', 'A <b>speech</b> is written to be spoken. People will hear it, so your sentences should be short.', SPEECH,
  'Greet people in order, from the highest person to the others. Say "we", "us" and "you", because you are talking to people. End with "Thank you". There is no address and no signature.',
  'Whom should you greet first in a school: the students or the principal?', 'The {principal}. Start from the highest person.'),
 ('The report', 'A <b>report</b> gives facts. It tells people what happened. It is not a story, so don\'t add feelings or jokes.', REPORT,
  'Use the past tense. Give the date, the time and the place. At the end, sign it and add your name, your position and the date.',
  'Which one belongs in a report: "It was the scariest day of my life" or "Nobody was hurt"?', '{"Nobody was hurt."} A report gives facts, not feelings.')]),
('Short and useful ones', [
 ('Minutes of a meeting', '<b>Minutes</b> are a written record of a meeting. The secretary writes them. They follow this order:',
  [('e', '<b>1.</b> The heading: which group, the date, the time and the place'), ('e', '<b>2.</b> The people who came, and those who sent apologies'), ('e', '<b>3.</b> Opening: who opened the meeting, and at what time'), ('e', '<b>4.</b> Reading of the last minutes'), ('e', '<b>5.</b> Matters arising: things from the last meeting'), ('e', '<b>6.</b> New matters and decisions'), ('e', '<b>7.</b> Closing, and two signatures: the secretary\'s and the chairman\'s')],
  'Write what was <b>decided</b>. You don\'t need to write every word that people said.',
  'Who usually writes the minutes?', 'The {secretary}.'),
 ('Notices and emails', 'These are short. Every word must work.',
  table(['', 'Notice', 'Email'], [('<b>Start</b>', 'the name of the group and the word NOTICE', 'a clear subject line'), ('<b>Middle</b>', 'what, when, where, who', 'a greeting, then one matter only'), ('<b>End</b>', 'name, position and date', 'a polite ending and your name')]),
  'A bad subject line says "Hello". A good one says "Request for my 2026 result".',
  'What four things must a notice tell people?', '{What, when, where and who}.')])]
BODY = (
 sec('Why does the form matter?', 'Imagine that you receive a letter that says, "Hey Principal, what\'s up? I won\'t be in school tomorrow, LOL." Will the principal smile? No. The message is clear, but the form is wrong.',
  'In the exam, the correct form gives you marks under <b>organisation</b>. These are easy marks. You only need to remember the parts. So let us learn them one by one.',
  turn('Your ideas are good, but you wrote an article in the form of a letter. What will happen?', 'You will {lose marks} for organisation.'))
 + sec('All of them in one table', 'Come back to this table whenever you forget.', table(['', 'Formal', 'Semi-formal', 'Informal'], [('<b>Addresses</b>', 'two', 'one', 'one'), ('<b>Greeting</b>', 'Dear Sir,', 'Dear Mr Bello,', 'Dear Tunde,'), ('<b>Heading</b>', 'yes', 'no', 'no'), ('<b>Short forms</b>', 'no', 'few', 'yes'), ('<b>Ending</b>', 'Yours faithfully,', 'Yours sincerely,', 'Yours sincerely,'), ('<b>Name</b>', 'signature and full name', 'full name', 'first name')]),
  table(['', 'Article', 'Speech', 'Report'], [('<b>Start</b>', 'title', 'greeting', 'title with the date'), ('<b>Address</b>', 'no', 'no', 'no'), ('<b>Language</b>', 'lively', 'spoken, "we" and "you"', 'facts only'), ('<b>End</b>', 'your name', 'Thank you.', 'signature, name, position, date')]))
 + sec(f'{count(IDEAS)} lessons that will help you', "Don't rush. Read one lesson, do the exercise under it, then go to the next.", rules(IDEAS), id='ideas')
 + sec('Say it in the formal way', 'Cover the second column and try each one.', table(['To a friend', 'In a formal letter'], [('I\'m writing because ...', '{I write to} ...'), ('Sorry for the trouble.', '{I apologise for} the inconvenience.'), ('I want this job.', '{I wish to apply for} the post of ...'), ('The road is terrible!', 'The road {is in a very bad state}.'), ('Do something fast!', '{I would be grateful if you could act quickly}.'), ('Thanks a lot!', '{Thank you for your attention}.'), ('Can I come and see you?', '{I would like to request} a meeting.')]))
 + sec('Common mistakes', 'Read the wrong one, find the problem, then read the correct one.', table(['Wrong', 'Correct'], [('~Your\'s faithfully~', '{Yours} faithfully,'), ('~Yours Sincerely~', 'Yours {sincerely},'), ('~Dear Sir, ... Yours sincerely,~', 'Dear Sir, ... Yours {faithfully},'), ('~Dear Mr Femi~ (Femi is his first name)', 'Dear Mr {Adeyemi}, or Dear {Uncle Femi},'), ('~A heading in a letter to a friend~', '{No heading}'), ('~An address on an article~', '{A title}, and your name at the end'), ('~I am writing you to tell you that I am writing~', '{I write to} ...'), ('~hope to see u soon~', 'I hope to see {you} soon')]))
 + sec('Let us solve six together', 'Cover the steps with your hand first, and try each one yourself.', solve([
  ('"Write a letter to the editor of a newspaper on the high cost of food." What form will you use?', ['Who will read it? An editor. I don\'t know him.', 'So it is a formal letter: two addresses, "Dear Sir," and a heading.', 'I will end with "Yours faithfully," my signature and my full name.']),
  ('"Write an article for publication in a national newspaper on drug abuse." What form will you use?', ['The word "article" is the key. It is not a letter.', 'So I need a title, lively paragraphs, and my name at the end.', 'No address and no "Dear Editor".']),
  ('"Write a letter to your uncle, asking him to help you to pay your exam fee." How will you begin and end?', ['He is older than me, and I know him. So it is semi-formal.', 'I begin with "Dear Uncle Femi," after my address and the date.', 'I end with "Yours sincerely," and my full name.']),
  ('"As the senior prefect, write the speech you will give on prize-giving day." Who should you greet first?', ['I think of the most important person in the hall. Maybe it is the special guest or the chairman.', 'Then the principal, the teachers, the parents and the students.', 'Example: "The Chairman, the Principal, members of staff, parents, fellow students, good morning."']),
  ('Write a heading for a letter that complains about a broken transformer.', ['The heading must be short, and it must show the matter.', 'I write it in capital letters.', '"COMPLAINT ABOUT THE FAULTY TRANSFORMER ON UNITY ROAD"']),
  ('Repair this sentence for a formal letter: "I can\'t stand this nonsense anymore."', ['"Can\'t" is a short form. "Nonsense" is an insult.', 'I say the same thing calmly.', '"The situation has become very difficult for us."'])]))
 + sec('Choose the right words', 'Tap the words that fit.', story('A letter to a company is (formal*/informal). It has (two*/one) addresses. If it begins with "Dear Sir," it ends with "Yours (faithfully*/sincerely),". A letter to a friend has (no*/a) heading. An article has a (title*/greeting) at the top. A speech ends with "(Thank you*/Yours faithfully)". A report gives (facts*/feelings). The person who writes the minutes of a meeting is the (secretary*/speaker).'))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['Point', 'Remember'], [('Formal letter', 'two addresses, heading, Yours faithfully'), ('Semi-formal letter', 'one address, Dear Mr Bello, Yours sincerely'), ('Informal letter', 'one address, first name, relaxed'), ('No name in the greeting', 'faithfully'), ('A name in the greeting', 'sincerely'), ('Yours', 'no apostrophe'), ('Article', 'title and name'), ('Speech', 'greeting and "Thank you"'), ('Report', 'facts, past tense, signature'), ('Minutes', 'decisions, two signatures'), ('Notice', 'what, when, where, who')], 'sum')))
_q = asker(142)
def q(s, right, others, why): return _q(s, right, others.split('/'), why)
QUIZ = [
 q('How many addresses are there in a formal letter?', 'two', 'one/three/none', 'Your own, and that of the person who will receive it.'),
 q('A letter that begins with "Dear Sir," should end with', 'Yours faithfully,', 'Yours sincerely,/Your friend,/Thank you.', 'There is no name in the greeting, so use "faithfully".'),
 q('A letter that begins with "Dear Mrs Obi," should end with', 'Yours sincerely,', 'Yours faithfully,/Yours truely,/Your\'s sincerely,', 'There is a name in the greeting, so use "sincerely".'),
 q('Which ending is written correctly?', 'Yours faithfully,', 'Your\'s faithfully,/Yours Faithfully./yours Faithfully,', 'Capital Y, small f, no apostrophe, and a comma at the end.'),
 q('Which letter needs a heading?', 'a letter to a bank manager', 'a letter to your sister/a letter to your friend/a letter to your mother', 'A heading belongs to a formal letter.'),
 q('In a formal letter, the heading comes', 'after "Dear Sir,"', 'before your address/after your signature/before the date', 'First the greeting, then the heading, then the body.'),
 q('Which sentence fits a formal letter?', 'I would be grateful for a quick reply.', 'Reply me sharp sharp./I can\'t wait to hear from you, guy!/Hope you\'re cool.', 'It is polite, and it has no short form or slang.'),
 q('Which sentence fits a letter to a friend?', 'You won\'t believe what happened yesterday!', 'I write to inform you of an incident./Permit me to draw your attention to an event./I refer to your letter of last month.', 'It sounds like a friend talking.'),
 q('A letter to your former class teacher, Mr Ade, is', 'semi-formal', 'informal/an article/a report', 'You know him, but you must show respect.'),
 q('In an informal letter, you sign with your', 'first name only', 'full name and signature/position/class number', 'Your friend knows you.'),
 q('Where do you write your own address in a formal letter?', 'at the top, on the right', 'at the bottom/after the heading/on the back', 'That is the traditional form.'),
 q('What comes immediately after your address?', 'the date', 'your signature/the heading/the body', 'The date stands under your address.'),
 q('An article for publication must have', 'a title and the writer\'s name', 'two addresses/a greeting and an ending/a signature and a stamp', 'It is not a letter.'),
 q('Which one is the best title for an article on noise?', 'WILL OUR TOWN EVER SLEEP?', 'AN ARTICLE/NOISE NOISE NOISE IS BAD AND I HATE IT/DEAR EDITOR', 'It is short, and it makes you curious.'),
 q('A speech should end with', '"Thank you."', '"Yours faithfully,"/your address/the date', 'You are talking to people, so you thank them.'),
 q('Which greeting is in the correct order?', 'The Principal, members of staff, fellow students', 'Fellow students, members of staff, the Principal/Members of staff, fellow students, the Principal/Fellow students, the Principal, members of staff', 'Start from the highest person.'),
 q('Which words are common in a speech?', 'we, us, you', 'Dear Sir/Yours sincerely/matters arising', 'The speaker is talking directly to people.'),
 q('Which one belongs in a report?', 'The accident happened at 8 a.m. on Monday.', 'I was so scared that I cried all night!/Once upon a time, there was an accident./Guess what happened, my friend!', 'A report gives facts: what, when and where.'),
 q('Most reports are written in the', 'past tense', 'future tense/present continuous/imperative', 'The event has already happened.'),
 q('At the end of a report, you write your', 'name, position and date', 'greeting/address and "Yours sincerely"/favourite quotation', 'People should know who wrote it, and when.'),
 q('The written record of a meeting is called the', 'minutes', 'seconds/article/notice', 'The secretary writes the minutes.'),
 q('"Matters arising" in the minutes means things from', 'the last meeting', 'the next meeting/the newspaper/the chairman\'s house', 'They come out of the last minutes.'),
 q('Who signs the minutes?', 'the secretary and the chairman', 'only the visitors/every member\'s parents/the editor', 'The two signatures show that the record is correct.'),
 q('A good notice tells people', 'what, when, where and who', 'a long story/the writer\'s feelings/only the date', 'They need these facts to act.'),
 q('Which is the best subject line for an email to a school?', 'Application for the post of teacher', 'Hello/Urgent!!!/Me again', 'The reader knows at once what it is about.'),
 q('In a letter of complaint, you should', 'say what you want them to do', 'insult the manager/hide the problem/tell jokes', 'A complaint without a request goes nowhere.'),
 q('Which of these should NOT be in a formal letter?', 'I\'m', 'I am/I have/I would', 'Don\'t use short forms in a formal letter.'),
 q('"Write a letter to the Commissioner for Education." What is the greeting?', 'Dear Sir, or Dear Madam,', 'Hi Commissioner,/Dear friend,/My dear,', 'It is a formal letter.'),
 q('Which one has a greeting but no address?', 'a speech', 'a formal letter/an informal letter/a semi-formal letter', 'A speech begins by greeting the people in the hall.'),
 q('Choosing the right form gives you marks mainly under', 'organisation', 'spelling/handwriting/content only', 'Form and paragraphs belong to organisation.'),
]
