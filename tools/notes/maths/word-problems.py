r"""Word problems. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, eq, ex, game, sec, steps, table, turn
from kit import S, SL, bdesc, body, fr, svg
NAME, OLD = 'Word problems', 'word-problems'
TITLE = 'Word problems: how to read them, draw them and solve them, with 45 questions'
DESC = bdesc('Word problems: how to read a story, choose the right sign, draw boxes, work backwards and check your answer')
LEAD = 'You can add. You can divide. But when the numbers are hiding inside a <b>story</b>, you freeze. Don\'t worry. There is a way to open every story.'
NEXT = '<a href="/quizzes/study-notes/mathematics/directed-numbers/">Next: Directed numbers</a>'
STYLE = ' for beginners'
HERO, SCRIPT = game('Which sign does the story need?', [
 ('Ada has 7 mangoes. Her uncle gives her 5 more. How many does she have now?', ['+', '−', '×', '÷'], 0, '7 + 5 = <b>12</b>. She received more.', 'good'),
 ('6 boxes have 8 pencils each. How many pencils are there?', ['+', '−', '×', '÷'], 2, '6 × 8 = <b>48</b>. The same number comes again and again.', 'good'),
 ('Sam is 12. He is 3 years older than Joy. How old is Joy?', ['+', '−', '×', '÷'], 1, '12 − 3 = <b>9</b>. "Older" is a trap! Joy is the younger one.', 'good'),
 ('28 sweets are shared equally among 4 children. How many does each one get?', ['+', '−', '×', '÷'], 3, '28 ÷ 4 = <b>7</b>. Equal sharing is division.', 'good'),
 ('A book has 90 pages. Musa has read 35. How many remain?', ['+', '−', '×', '÷'], 1, '90 − 35 = <b>55</b>. What is left is a subtraction.', 'good')])
HERO += SL + '.top h1{font-size:clamp(2.4rem,11.4vw,5.3rem)}</style>'
def boxes(label, rows, t=None):
    """rows = (name, [(width in units, text, coloured)])."""
    o = ''
    for i, (n, l) in enumerate(rows):
        x, y = 78, 12 + i * 48; o += f'<text x="36" y="{y + 23}">{n}</text>'
        for w, s, c in l: o += f'<rect class="{"fs" if c else "fp"}" x="{x}" y="{y}" width="{w}" height="34"/><text x="{x + w / 2}" y="{y + 23}">{s}</text>'; x += w
    return svg(label, o, t=14 + len(rows) * 48)
B1 = boxes('Bola has one box, and Ada has the same box and 8 more', [('Bola', [(110, '?', 1)]), ('Ada', [(110, '?', 1), (60, '8', 0)])])
B2 = boxes('Three boxes for the father and one box for the son', [('Son', [(62, '?', 1)]), ('Father', [(62, '', 1), (62, '', 1), (62, '', 1)])])
IDEAS = [('Opening the story', [
 ('Four steps for every story', 'Good doctors don\'t give medicine before they ask questions. Do the same with a story.', steps([('Read it two times.', 'The first time, just see the picture in your head. The second time, look for the numbers.'), ('What do they want?', 'Find the question. Say it in your own words.'), ('Draw, and choose the sign.', 'A small drawing is better than a big guess.'), ('Solve and check.', 'Put your answer back into the story. Does it make sense?')]), '"A farmer had 50 hens. He sold 18. How many hens does he have now?" The picture: some hens are leaving. So 50 − 18 = 32. Check: 32 + 18 = 50.', 'What is the first thing that you should do with a word problem?', 'Read it two times. Don\'t touch the numbers yet.'),
 ('Words that help you', '', table(['If the story is about', 'Think of'], [('putting together, in all, altogether', '+'), ('leaving, spending, remaining, the difference', '−'), ('the same number again and again, each, every', '×'), ('sharing equally, making equal groups', '÷')]), 'They are helpers, and not laws. The next lesson shows you why.', 'A bus makes 6 journeys a day, and it carries 14 people each time. Which sign is it?', '6 × 14 = 84'),
 ('Words that deceive you', 'Look at these two stories. The word "more" is in the two of them!', table(['Story', 'Answer'], [('Ada has 5. Bola has 3 <b>more</b> than Ada. How many has Bola?', '5 + 3 = 8'), ('Ada has 5. She has 3 <b>more</b> than Bola. How many has Bola?', '5 − 3 = {2}')]), 'So don\'t look at one word and run. Ask: "Who has the <b>bigger</b> number?" In the second story, Ada has the bigger one. So Bola must get a smaller answer.', 'Chi scored 40. It is 12 less than Dan\'s score. What did Dan score?', 'Dan has the bigger score: 40 + 12 = 52'),
 ('Too much information, or too little', 'Some stories give you numbers that you don\'t need. "Uche is 10 years old. He buys 3 pens at ₦100 each. How much does he pay?" His age has nothing to do with it! The answer is ₦300.', 'Other stories don\'t give you enough. "A bag has red and blue balls. 7 are red. How many are blue?" Nobody can know.', 'A 40-year-old driver carries 12 people in a bus with 18 seats. How many seats are empty?', '18 − 12 = 6. We don\'t need his age.')]),
('Ways to solve', [
 ('Draw boxes', 'When you don\'t know a number, draw a <b>box</b> for it.', 'Ada and Bola have 30 sweets. Ada has 8 more than Bola. How many does each one have?', B1, 'Remove the 8: 30 − 8 = 22. Now there are two equal boxes. So one box is 11. Bola has 11, and Ada has 19.', ex([('w', '30 ÷ 2 = 15, so Ada has 15 + 8 = 23 and Bola has 15.'), ('r', '11 and 19. Together, they make 30, and the difference is 8.')]), 'Two numbers add up to 20, and their difference is 4. Find them.', '20 − 4 = 16, and 16 ÷ 2 = 8. So 8 and 12.'),
 ('Times as many', 'A father is 3 times as old as his son. Together, they are 48 years old.', B2, 'Count the boxes: 1 + 3 = 4 boxes. So one box is 48 ÷ 4 = 12. The son is 12, and the father is 36.', 'Two sisters have ₦600. One has two times as much as the other. How much does each one have?', '3 boxes. ₦200 and ₦400.'),
 ('Two steps', 'Some stories hide a small question inside the big one. Find the hidden question first.', '"Kemi buys 4 books at ₦300 each. She pays with ₦2 000. What is her change?" The hidden question is: how much did the books cost?', eq((r'4 \times 300 = 1200', 'the hidden question'), (r'2000 - 1200 = 800', 'the real question')), 'There are 5 bags with 12 oranges each. 7 oranges are bad. How many are good?', '60 − 7 = 53'),
 ('Work backwards', 'If you know the <b>end</b> of the story and you want the beginning, walk backwards. Turn each step into its opposite.', '"I think of a number. I multiply it by 3, and then I add 4. I get 25. What is my number?"', eq((r'25 - 4 = 21', 'the opposite of + 4'), (r'21 \div 3 = 7', 'the opposite of × 3')), 'Check by walking forward: 7 × 3 + 4 = 25.', 'A boy spent ₦200, and then his aunt doubled what was left. Now he has ₦600. How much did he have at first?', '600 ÷ 2 = 300, and 300 + 200 = ₦500'),
 ('Guess, and then make it better', 'Guessing is allowed, if you learn from each guess.', '"There are 20 animals on a farm, hens and goats. They have 56 legs. How many are goats?"', table(['Goats', 'Hens', 'Legs', ''], [('5', '15', '20 + 30 = 50', 'too few'), ('10', '10', '40 + 20 = 60', 'too many'), ('{8}', '{12}', '32 + 24 = {56}', 'correct!')]), 'There is a faster way too. If all the 20 were hens, there would be 40 legs. We need 16 more. Each goat brings 2 more legs. So 16 ÷ 2 = 8 goats.', '10 animals, hens and goats, have 26 legs. How many goats are there?', '10 hens have 20 legs. 6 more legs: 3 goats.'),
 ('What will you do with the remainder?', '30 ÷ 4 = 7, remainder 2. But the answer of the story may be 7, 8 or 7½. The <b>story</b> decides.', table(['Story', 'Answer'], [('30 people, 4 in each taxi. How many taxis?', '{8}: the last 2 also need a taxi'), ('₦30, and one pen is ₦4. How many pens?', '{7}: you can\'t buy a part of a pen'), ('30 loaves for 4 families. How many each?', '{7½}: you can cut bread')]), 'An egg box holds 12. How many <b>full</b> boxes can you make from 100 eggs?', '100 ÷ 12 = 8, remainder 4. So 8 full boxes.')]),
('Finishing well', [
 ('Does it make sense?', 'Before you leave a question, ask three things:', steps([('Did I answer the question?', 'They asked for the change, and not for the price.'), ('Is the size possible?', 'A child can\'t be 140 years old. A teacher can\'t have 23½ students.'), ('Did I write the unit?', '₦, kg, cm, hours…')]), 'A student found that a man walked from Lagos to Ibadan in 2 minutes. He said, "But my calculation is correct!" The calculation may be correct, but the answer is <b>impossible</b>. So go back.', '45 students are shared into 6 groups. A boy says, "7.5 students in each group." What is wrong?', 'You can\'t have half of a student. Three groups will have 8, and three groups will have 7.')])]
WORK = [
 ('A trader had 85 yams. She sold 38 in the morning and 27 in the afternoon. How many remain?', [eq((r'38 + 27 = 65', 'sold altogether'), (r'85 - 65 = 20', ''))], '20 yams'),
 ('A hall has 15 rows with 24 chairs in each. 310 people are sitting. How many chairs are empty?', [eq((r'15 \times 24 = 360', 'all the chairs'), (r'360 - 310 = 50', ''))], '50 chairs'),
 ('Tolu is two times as old as Femi. Femi is 3 years older than Gbenga. Gbenga is 9. How old is Tolu?', [eq((r'9 + 3 = 12', 'Femi'), (r'2 \times 12 = 24', 'Tolu'))], '24 years'),
 ('I think of a number. I subtract 6, and then I divide by 4. I get 5. What is the number?', ['Walk backwards.', eq((r'5 \times 4 = 20', ''), (r'20 + 6 = 26', ''))], '26'),
 ('You are number 7 from the front of a queue, and number 5 from the back. How many people are in the queue?', ['There are 6 people before you, and 4 people after you.', eq((r'6 + 1 + 4 = 11', 'don\'t forget yourself, but count yourself only once'))], '11'),
 ('4 workers can finish a job in 6 days. How long will it take 3 workers?', [eq((r'4 \times 6 = 24', 'one worker needs 24 days'), (r'24 \div 3 = 8', '')), 'It makes sense: fewer workers need more time.'], '8 days'),
 ('Three numbers follow one another, and their sum is 48. Find them.', ['The middle one is 48 ÷ 3 = 16.'], '15, 16 and 17'),
 (f'Zainab spent half of her money. Then she spent ₦100. She has ₦250 left. How much did she have at first?', [eq((r'250 + 100 = 350', 'before she spent the ₦100'), (r'350 \times 2 = 700', 'this was only half'))], '₦700')]
EX = len(WORK)
BODY = body(sec('The girl who never rushed', 'The teacher said, "A rope is 20 metres long. If you cut it into 5 equal pieces, how long is each piece?" Before he finished, one boy shouted, "Twenty-five!" He heard two numbers, and he added them.', 'But Halima closed her eyes. She saw the rope. She saw the knife cutting it. She saw five short pieces. "Each piece must be shorter than 20," she thought. Then she said, "4 metres, sir." The boy was faster, but Halima was <b>correct</b>.', turn('How could the boy know that 25 was wrong, without doing any calculation?', 'A piece of a rope can\'t be longer than the whole rope.')), IDEAS, WORK,
 [('Running to calculate before you finish reading', 'Read it {two} times.'), ('Seeing "more" and adding at once', 'Ask who has the {bigger} number.'), ('Stopping after the first step', 'Did you answer the {real} question?'), ('Dividing the total by 2 when one has more', 'Remove the extra {first}.'), ('Leaving the remainder without thinking', 'Let the {story} decide.'), ('Writing a number without a unit', 'Write ₦, kg, years or {the thing}.')],
 [('first', 'read two times, and see the picture'), ('altogether', '+'), ('left, difference', '−'), ('each, every', '×'), ('share equally', '÷'), ('sum and difference', 'remove the extra, then divide by 2'), ('times as many', 'count the boxes'), ('you know the end', 'work backwards'), ('remainder', 'the story decides'), ('last', 'put the answer back into the story')])
_q = asker(335)
def q(s, right, others, why, ok): return _q(s, right, others, why, bool(ok))
def left(n, k):
    for _ in range(k): n -= n/2+.5
    return n
LEVELS = {
'Easy': [
 q('Ada has 14 sweets, and she eats 5. How many are left?', '9', S(19, 8, 70), '14 − 5.', True),
 q('There are 6 boxes, with 8 pencils in each. How many pencils are there?', '48', S(14, 42, 2), '6 × 8.', True),
 q('35 oranges are shared equally among 7 children. How many does each one get?', '5', S(28, 42, 6), '35 ÷ 7.', True),
 q('Tolu is 9 years old. His sister is 4 years older than him. How old is she?', '13', S(5, 36, 12), '9 + 4.', True),
 q('A book has 120 pages. Bola has read 45 pages. How many pages are left?', '75', S(165, 85, 65), '120 − 45.', 120-45 == 75),
 q('There are 23 boys and 19 girls in a class. How many children are there?', '42', S(32, 4, 52), '23 + 19.', True),
 q('Ali has 12 books. He has 3 more than Sam. How many does Sam have?', '9', S(15, 36, 4), 'Ali has the bigger number. So Sam has 12 − 3.', True),
 q('There are 18 people in a bus. 5 get down, and 7 enter. How many are in the bus now?', '20', S(30, 16, 6), '18 − 5 + 7.', 18-5+7 == 20),
 q('4 hens lay 3 eggs each. How many eggs are there?', '12', S(7, 1, 43), '4 × 3.', True),
 q('Kola has 15 marbles. Dayo has two times as many. How many does Dayo have?', '30', S(17, 13, 7.5), '2 × 15.', True),
 q('I had ₦50. I bought a sweet, and ₦32 remained. How much was the sweet?', '₦18', ['₦82', '₦22', '₦28'], '50 − 32.', 50-32 == 18),
 q('There are 5 packs of 10 biscuits, and 3 more biscuits. How many biscuits are there?', '53', S(18, 80, 50), '5 × 10 + 3.', 53 == 5*10+3),
 q('Half of the 24 children in a class are girls. How many girls are there?', '12', S(22, 48, 6), '24 ÷ 2.', True),
 q('3 friends share 27 mangoes equally. How many does each one get?', '9', S(24, 30, 81), '27 ÷ 3.', True),
 q('Which sign do you need? "There are 12 red cups and 9 blue cups. How many cups are there altogether?"', '+', ['−', '×', '÷'], 'We are putting two groups together.', True),
],
'Medium': [
 q('I think of a number. I multiply it by 3, and then I add 4. I get 25. What is the number?', '7', S(63, 79, 9), '25 − 4 = 21, and 21 ÷ 3 = 7.', 7*3+4 == 25),
 q('45 people want to travel, and each taxi carries 4. How many taxis do they need?', '12', S(11, 11.25, 180), '45 ÷ 4 = 11, remainder 1. That one person also needs a taxi.', -(-45//4) == 12),
 q('A box holds 12 eggs. How many <b>full</b> boxes can you make from 100 eggs?', '8', S(9, 8.3, 88), '100 ÷ 12 = 8, remainder 4.', 100//12 == 8),
 q('A father is 36, and his son is 9. How many times as old as the son is the father?', '4', S(27, 45, 3), '36 ÷ 9.', True),
 q('Ada has 30 mangoes. She gives one third of them to her friend, and then she sells 8. How many are left?', '12', S(20, 2, 22), '30 − 10 = 20, and 20 − 8 = 12.', 30-10-8 == 12),
 q('Two numbers add up to 20, and their difference is 4. What is the bigger one?', '12', S(16, 8, 14), '(20 + 4) ÷ 2.', 12+8 == 20 and 12-8 == 4),
 q('Zainab spent half of her money, and then ₦100. She has ₦250 left. How much did she have at first?', '₦700', ['₦600', '₦350', '₦500'], '250 + 100 = 350, and 2 × 350 = 700.', 700/2-100 == 250),
 q('6 chickens and some goats have 24 legs altogether. How many goats are there?', '3', S(4, 6, 12), 'The chickens have 12 legs. 12 legs remain: 3 goats.', 6*2+3*4 == 24),
 q('A girl reads 12 pages every day. How many days will she need for a book of 180 pages?', '15', S(168, 16, 12), '180 ÷ 12.', 180/12 == 15),
 q('4 workers finish a job in 6 days. How many days will 1 worker need, working at the same speed?', '24', S(1.5, 6, 10), 'One worker needs 4 times as long.', True),
 q('Ayo is 8 years old. His brother is 3 times as old as he is. How old will his brother be in 4 years?', '28', S(24, 36, 15), '24 + 4. Only 4 years pass, so don\'t multiply 12 by 3.', 8*3+4 == 28),
 q('In a queue, Ben is number 7 from the front and number 5 from the back. How many people are in the queue?', '11', S(12, 13, 10), '6 before him, 4 after him, and Ben himself.', 6+4+1 == 11),
 q('5 people meet. Each one shakes hands once with every other person. How many handshakes are there?', '10', S(20, 25, 5), '4 + 3 + 2 + 1.', 4+3+2+1 == 10),
 q('6 pens cost ₦900. How much do 4 pens cost?', '₦600', ['₦150', '₦898', '₦1 350'], 'One pen is ₦150.', 900/6*4 == 600),
 q('Three whole numbers follow one another, and their sum is 48. What is the biggest?', '17', S(16, 18, 15), 'The middle one is 16.', 15+16+17 == 48),
],
'Hard': [
 q('A farm has 20 animals, hens and goats. They have 56 legs. How many goats are there?', '8', S(12, 14, 10), ['If all of them were hens, there would be 40 legs.', 'We need 16 more, and each goat brings 2 more.', '16 ÷ 2 = 8'], 8*4+12*2 == 56),
 q('A plant covers a part of a lake, and it doubles in size every day. After 30 days, it covers the whole lake. After how many days did it cover <b>half</b> of the lake?', '29', S(15, 20, 28), ['Work backwards. Tomorrow, it will be two times as big as today.', 'So one day before the lake was full, it was half full: day 29.'], True),
 q('A mother is 30, and her daughter is 6. In how many years will the mother be exactly 2 times as old as her daughter?', '18', S(12, 24, 9), ['The difference is always 24 years.', 'When the mother is 2 boxes and the daughter is 1 box, one box is 24.', 'The daughter will be 24, so 24 − 6 = 18 years.'], 30+18 == 2*(6+18)),
 q('5 machines make 5 shirts in 5 minutes. How many minutes will 100 machines need to make 100 shirts?', '5', S(100, 1, 20), ['5 machines make 5 shirts in 5 minutes. So each machine makes 1 shirt in 5 minutes.', '100 machines work at the same time, and each one makes 1 shirt: 5 minutes.'], True),
 q('A woman sells half of her oranges and half an orange more to the first buyer. She does exactly the same with the second buyer and with the third one. Now she has none, and she never cut an orange. How many did she have?', '7', S(8, 6, 15), ['Work backwards. Before the third buyer, half of them and ½ made everything. So she had 1.', 'Before the second buyer: (1 + ½) × 2 = 3', 'Before the first buyer: (3 + ½) × 2 = 7'], left(7, 3) == 0),
 q('A dark room has a box with 10 black socks and 10 white socks. You can\'t see. What is the smallest number that you must take to be <b>sure</b> of two socks of the same colour?', '3', S(2, 11, 10), ['The first two may be black and white.', 'The third one must match one of them.', 'If you said 11, you were thinking about getting two <b>different</b> colours.'], True),
 q('How many digits do you write when you number the pages of a book from 1 to 100?', '192', S(100, 189, 200), ['1 to 9: 9 digits', '10 to 99: 90 × 2 = 180 digits', '100: 3 digits', '9 + 180 + 3 = 192'], sum(len(str(i)) for i in range(1, 101)) == 192),
 q('A farmer had 17 sheep. All but 9 ran away. How many were left?', '9', S(8, 17, 26), ['"All but 9" means "all, except 9".', 'So 9 didn\'t run. If you answered 8, you saw two numbers and subtracted.'], True),
 q('A number has two digits. The digits add up to 9. If you exchange them, the new number is 27 more than the old one. What is the old number?', '36', S(63, 45, 27), ['The pairs are 18, 27, 36, 45, and so on.', '63 − 36 = 27', 'In 45, the difference is only 9.'], [n for n in range(10, 100) if n//10+n % 10 == 9 and (n % 10)*10+n//10 == n+27] == [36]),
 q('One tap fills a tank in 4 hours. A hole empties the full tank in 6 hours. The tank is empty, the tap is open, and nobody closed the hole. How long will it take to fill it?', '12 hours', ['2 hours', '10 hours', 'It will never be full.'], [f'In one hour, {fr(1, 4)} enters and {fr(1, 6)} goes out.', f'{fr(3, 12)} − {fr(2, 12)} = {fr(1, 12)} of the tank remains.', 'So 12 hours.'], 12/4-12/6 == 1),
 q('A boy climbs from the 1st floor to the 4th floor in 30 seconds. At the same speed, how long will he take from the 1st floor to the 8th floor?', '70 seconds', ['60 seconds', '80 seconds', '75 seconds'], ['From 1 to 4, there are only 3 staircases. So each one takes 10 seconds.', 'From 1 to 8, there are 7 staircases.', '7 × 10 = 70'], 30/3*7 == 70),
 q('In a party, everybody shook hands once with everybody else. There were 28 handshakes. How many people were there?', '8', S(7, 14, 28), ['7 + 6 + 5 + 4 + 3 + 2 + 1 = 28', 'The first person shook 7 hands. So there were 8 people.'], 8*7/2 == 28),
 q('Two fathers and two sons share ₦900 equally. Each one gets ₦300. How is it possible?', 'They are only 3 people.', ['One of them didn\'t get anything.', 'There was more money.', 'One father got his part two times.'], ['A grandfather, his son, and his grandson.', 'The one in the middle is a father <b>and</b> a son.', '900 ÷ 300 = 3 people'], 900/300 == 3),
 q('A basket has some eggs, more than 1. If you count them in twos, threes or fours, 1 egg always remains. What is the smallest number of eggs?', '13', S(25, 7, 9), ['The smallest number that 2, 3 and 4 can divide is 12.', 'Add the 1 that remains: 13'], next(n for n in range(2, 99) if all(n % k == 1 for k in (2, 3, 4))) == 13),
 q('A man has a goat, a lion and a basket of yams. His boat carries him and only <b>one</b> of them. If he leaves them alone, the lion will eat the goat, or the goat will eat the yams. What is the smallest number of crossings that takes everything to the other side?', '7', S(5, 3, 9), ['He takes the goat, and returns alone: 2', 'He takes the lion, and brings the <b>goat</b> back: 4', 'He takes the yams, and returns alone: 6', 'He takes the goat again: 7'], True),
]}
