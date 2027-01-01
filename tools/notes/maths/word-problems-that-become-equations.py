r"""Word problems that become equations. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import eq, ex, game, sec, steps, table, turn
from kit import D as T, N, S, SL, U, body, head, maker
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Word problems that become equations', 'word-problems-that-become-equations', 'Word problems that become equations: numbers, ages, money, shapes and journeys', 'How to turn a story into an equation: numbers, ages, money, perimeter, sharing and journeys', 'You already know how to solve an equation. Now you will learn to <b>translate</b>: from English to algebra, one small sentence at a time.', 'Graphs of straight lines', 'graphs-of-straight-lines')
HERO, SCRIPT = game('A number is called x. Which one says the same thing?', [
 ('5 more than the number', ['x + 5', '5x', '5 − x'], 0, '<b>x + 5</b>. "More than" is an addition.', 'good'),
 ('Twice the number', ['x + 2', '2x', 'x²'], 1, '<b>2x</b>. "Twice" means 2 times.', 'good'),
 ('7 less than the number', ['7 − x', 'x − 7', '7x'], 1, '<b>x − 7</b>. Be careful! You take 7 away <b>from</b> x.', 'good'),
 ('3 times the number, minus 4', ['3(x − 4)', '3x − 4', '4 − 3x'], 1, '<b>3x − 4</b>. First multiply, and then subtract.', 'good'),
 ('3 times the sum of the number and 4', ['3x + 4', '3(x + 4)', '3 + x + 4'], 1, '<b>3(x + 4)</b>. Add first, so you need a bracket.', 'good')])
HERO += SL + '.top h1{font-size:clamp(1.9rem,8.4vw,4rem)}</style>'
IDEAS = [('Translating', [
 ('From English to algebra', table(['English', 'Algebra'], [('the sum of x and 6', '$x + 6$'), ('4 more than x', '$x + 4$'), ('4 less than x', '$x - 4$'), ('the product of 5 and x', '$5x$'), ('half of x', r'$\frac{x}{2}$'), ('twice x', '$2x$'), ('the square of x', '$x^2$'), ('is, gives, is equal to', '$=$')]), ex([('w', '"4 less than x" is $4 - x$'), ('r', '"4 less than x" is $x - 4$. If x is 10, it is 6.')]), 'Translate: "8 less than three times a number is 13."', '$3x - 8 = 13$'),
 ('Five steps', steps([('Name it.', 'Let x be the thing that you don\'t know. Write it down in words.'), ('Write the others with x.', 'Every other unknown must use the same x.'), ('Find the sentence with "is".', 'It gives you the equals sign.'), ('Solve.', ''), ('Answer the question, and check in the story.', 'Not in the equation, because the equation itself may be wrong.')]), 'If you can, let x be the <b>smallest</b> one. Then you will have fewer minus signs.', 'Ada is 5 years older than Bola. What is the best choice for x?', 'Bola\'s age. Then Ada is $x + 5$.')]),
('The famous stories', [
 ('Numbers', '"I think of a number. I multiply it by 4 and subtract 7. The answer is 21."', eq((r'4x - 7 = 21', ''), (r'4x = 28 \so x = 7', '')), 'I think of a number, double it, and add 9. I get 31. What is the number?', '$2x + 9 = 31$, so 11'),
 ('Numbers that follow one another', 'Consecutive numbers are neighbours, such as 7, 8 and 9. So call them x, x + 1 and x + 2. For consecutive <b>even</b> or <b>odd</b> numbers, the step is 2: x, x + 2 and x + 4.', '"The sum of three consecutive odd numbers is 57."', eq((r'x + (x + 2) + (x + 4) = 57', ''), (r'3x + 6 = 57 \so x = 17', 'so 17, 19 and 21')), 'The sum of two consecutive numbers is 35. Find them.', '$2x + 1 = 35$: 17 and 18'),
 ('Ages', 'The most important word is <b>when</b>. Make a small table.', '"A father is 4 times as old as his son. In 6 years, he will be 3 times as old."', table(['', 'Now', 'In 6 years'], [('Son', 'x', 'x + 6'), ('Father', '4x', '4x + 6')]), eq((r'4x + 6 = 3(x + 6)', ''), (r'x = 12', 'the son is 12, and the father is 48')), ex([('w', 'Only the son grows: $4x = 3(x + 6)$'), ('r', '<b>Everybody</b> grows: $4x + 6 = 3(x + 6)$')]), 'Chi is x years old. How old was she 5 years ago, and how old will she be in 3 years?', '$x - 5$ and $x + 3$'),
 ('Money and things', '"10 notes, some ₦100 and some ₦200, make ₦1 400. How many are ₦200?" Let x be the number of ₦200 notes. Then the others are $10 - x$.', eq((r'200x + 100(10 - x) = 1400', 'number × value'), (r'100x + 1000 = 1400 \so x = 4', '')), 'Don\'t mix the <b>number</b> of notes with their <b>value</b>.', 'There are 12 animals, goats and hens. There are x goats. How many legs are there?', '$4x + 2(12 - x)$'),
 ('Shapes', '"A rectangle is 5 cm longer than it is wide. Its perimeter is 38 cm."', eq((r'2(x + x + 5) = 38', 'x is the width'), (r'4x + 10 = 38 \so x = 7', 'so it is 12 cm by 7 cm')), 'In a triangle, the angles always add up to 180°. That is the hidden sentence!', 'The angles of a triangle are x, 2x and 3x. Find x.', '$6x = 180$, so 30°'),
 ('Journeys', 'The hidden sentence is distance = speed × time. "Two cars leave the same town and go in opposite directions, at 50 km/h and 70 km/h. When will they be 360 km apart?"', eq((r'50t + 70t = 360', 'the two distances add up'), (r't = 3\text{ hours}', '')), 'If one is running after the other, the two distances are <b>equal</b>.', 'Two men are 30 km apart. They walk to meet each other at 4 km/h and 6 km/h. When will they meet?', '$10t = 30$: after 3 hours'),
 ('Two unknowns', '"2 pens and 3 books cost ₦1 300. 1 pen and 1 book cost ₦500."', eq((r'2p + 3b = 1300', ''), (r'p + b = 500 \so 2p + 2b = 1000', 'double it'), (r'b = 300,\quad p = 200', 'subtract')), 'Two stories, two letters, two equations.', 'The sum of two numbers is 20, and their difference is 6. Find them.', '13 and 7')])]
WORK = [
 ('When 5 is added to three times a number, the result is the same as when 17 is added to the number. Find it.', [eq((r'3x + 5 = x + 17', ''), (r'2x = 12', ''))], '6'),
 ('Share ₦5 000 among A, B and C. B gets ₦500 more than A, and C gets twice as much as B.', ['Let A get x. Then B gets x + 500, and C gets 2(x + 500).', eq((r'x + x + 500 + 2x + 1000 = 5000', ''), (r'4x = 3500 \so x = 875', ''))], '₦875, ₦1 375 and ₦2 750'),
 ('Five years ago, a mother was 7 times as old as her daughter. Now she is 4 times as old. How old is each one now?', ['Let the daughter be x now. The mother is 4x.', eq((r'4x - 5 = 7(x - 5)', 'five years ago'), (r'30 = 3x \so x = 10', ''))], '10 and 40'),
 ('A man rides a bicycle to town at 12 km/h and walks back at 4 km/h. The whole journey takes 4 hours. How far is the town?', ['Let it be x km.', eq((r'\frac{x}{12} + \frac{x}{4} = 4', 'time + time'), (r'x + 3x = 48 \so x = 12', 'multiply by 12'))], '12 km'),
 ('The angles of a triangle are $x$, $x + 20$ and $2x - 40$ degrees. Find the biggest angle.', [eq((r'4x - 20 = 180 \so x = 50', '')), 'The angles are 50°, 70° and 60°.'], '70°'),
 ('A test has 20 questions. A correct answer gives 5 marks, and a wrong one loses 2. Joy answered all and got 65. How many were correct?', [eq((r'5x - 2(20 - x) = 65', ''), (r'7x = 105 \so x = 15', ''))], '15'),
 ('A thief runs at 8 km/h. After half an hour, a policeman on a bicycle follows him at 12 km/h. How long will the policeman need to catch him?', ['Let the policeman ride for t hours. The thief has run for t + ½ hours.', eq((r'12t = 8(t + \frac{1}{2})', 'equal distances'), (r'4t = 4 \so t = 1', ''))], '1 hour')]
EX = len(WORK)
assert 875+1375+2750 == 5000 and 40-5 == 7*(10-5) and 12/12+12/4 == 4 and 15*5-10 == 65
BODY = body(sec('The age on the stone', 'They say that these words were written on the grave of Diophantus, an old Greek mathematician: "He was a child for one sixth of his life. After one twelfth more, he had a beard. After one seventh more, he married. Five years later, he had a son. The son lived for half of his father\'s life, and the father died four years after him."', 'How old was he? It looks like a poem. But let his life be x years, and the poem becomes one line of algebra. He lived for <b>84</b> years.', turn('Check it: what are one sixth, one twelfth, one seventh and one half of 84?', '14, 7, 12 and 42. And 14 + 7 + 12 + 5 + 42 + 4 = 84. Correct!')), IDEAS, WORK,
 [('"4 less than x" is $4 - x$', 'It is {x − 4}.'), ('Only one person grows in an age problem', '{Everybody} grows.'), ('Consecutive odd numbers: x, x + 1, x + 2', 'The step is {2}.'), ('Adding the number of notes to their value', 'Number {times} value.'), ('Giving x when they asked for another thing', 'Read the question {again}.'), ('Checking only in the equation', 'Check in the {story}.')],
 [('more than', '+'), ('less than', '−, and the order turns round'), ('twice, thrice', '2x, 3x'), ('is, gives', '='), ('consecutive', 'x, x + 1, x + 2'), ('consecutive odd or even', 'x, x + 2, x + 4'), ('in 5 years', '+ 5 for everybody'), ('the other part of 10', '10 − x'), ('journey', 'distance = speed × time'), ('triangle', 'the angles make 180°')])
q = maker(342)
LEVELS = {
'Easy': [
 q('Translate: "6 more than a number x".', '$x + 6$', T('6x', 'x - 6', '6 - x'), 'More than: add.', True),
 q('Translate: "3 less than a number x".', '$x - 3$', T('3 - x', '3x', 'x + 3'), 'Take 3 away from x.', True),
 q('Translate: "half of x is 10".', r'$\frac{x}{2} = 10$', T('2x = 10', r'\frac{2}{x} = 10', 'x - 2 = 10'), 'Half means divided by 2.', True),
 q('I think of a number and add 8. I get 20. What is the number?', '12', S(28, 2.5, 160), 'x + 8 = 20.', True),
 q('Twice a number is 18. What is the number?', '9', S(36, 16, 20), '2x = 18.', True),
 q('Ada is x years old. How old will she be in 5 years?', '$x + 5$', T('5x', 'x - 5', '5'), 'Everybody adds 5.', True),
 q('Ben is x years old, and his father is 3 times as old. How old is the father?', '$3x$', T('x + 3', 'x^3', r'\frac{x}{3}'), '3 times.', True),
 q('If the first of two consecutive numbers is x, what is the next one?', '$x + 1$', T('2x', 'x + 2', 'x - 1'), 'Neighbours.', True),
 q('The sum of a number and 15 is 40. Find the number.', '25', S(55, 600, 30), 'x + 15 = 40.', True),
 q('A pen costs ₦x. What is the cost of 7 pens?', '$7x$', T('x + 7', r'\frac{x}{7}', 'x^7'), '7 × x.', True),
 q('A rope is 20 m long. A piece of x m is cut off. How much is left?', '$20 - x$', T('x - 20', '20x', '20 + x'), 'Take x away from 20.', True),
 q('Three times a number, minus 1, is 14. Find the number.', '5', S(4, 15, 45), '3x = 15.', 3*5-1 == 14),
 q('Each side of a square is x cm, and its perimeter is 28 cm. Find x.', '7', S(14, 24, 112), '4x = 28.', True),
 q('There are 30 pupils, and x are boys. How many are girls?', '$30 - x$', T('30 + x', 'x - 30', '30x'), 'The others.', True),
 q('"The product of 4 and x is 36." Find x.', '9', S(32, 40, 144), '4x = 36.', True),
],
'Medium': [
 q('The sum of two consecutive numbers is 47. What is the bigger one?', '24', S(23, 25, 23.5), '2x + 1 = 47, so 23 and 24.', 23+24 == 47),
 q('The sum of three consecutive even numbers is 48. What is the smallest?', '14', S(16, 15, 18), '3x + 6 = 48.', 14+16+18 == 48),
 q('A rectangle is 5 cm longer than it is wide, and its perimeter is 38 cm. Find its length.', '12 cm', U('cm', 7, 16.5, 14), '4x + 10 = 38, so the width is 7.', 2*(7+12) == 38),
 q('Ada is twice as old as Bola. Together, they are 36. How old is Ada?', '24', S(12, 18, 72), '3x = 36.', 24+12 == 36),
 q('A father is 30 years older than his son. In 5 years, he will be 3 times as old as his son. How old is the son now?', '10', S(15, 12.5, 5), 'x + 35 = 3(x + 5).', 45 == 3*15),
 q('10 notes, some ₦100 and some ₦200, make ₦1 400. How many are ₦200?', '4', S(6, 7, 5), '200x + 100(10 − x) = 1 400.', 4*200+6*100 == 1400),
 q('The angles of a triangle are x, 2x and 3x degrees. What is the largest angle?', '90°', ['30°', '60°', '180°'], '6x = 180.', 30+60+90 == 180),
 q('Two cars leave the same place in opposite directions at 50 km/h and 70 km/h. After how long are they 360 km apart?', '3 hours', U('hours', 18, 6, 5), '120t = 360.', 120*3 == 360),
 q('When 7 is subtracted from 4 times a number, the result is equal to twice the number, plus 9. Find the number.', '8', S(1, 2, 16), '4x − 7 = 2x + 9.', 32-7 == 16+9),
 q('2 pens and 3 books cost ₦1 300. 1 pen and 1 book cost ₦500. What is the cost of a book?', '₦300', N(200, 500, 800), 'Double the second one and subtract.', 2*200+3*300 == 1300),
 q('Share ₦720 between two people, so that one gets ₦80 more than the other. What is the smaller share?', '₦320', N(400, 360, 280), '2x + 80 = 720.', 320+400 == 720),
 q('A third of a number is 5 more than a quarter of it. Find the number.', '60', S(35, 12, 20), r'$\frac{x}{3} - \frac{x}{4} = 5$, so $\frac{x}{12} = 5$.', 20-15 == 5),
 q('Six years ago, Dayo was half as old as he is now. How old is he now?', '12', S(6, 18, 9), r'$x - 6 = \frac{x}{2}$', 12-6 == 6),
 q('A taxi charges ₦400, plus ₦150 for each kilometre. The fare was ₦1 900. How many kilometres was it?', '10', S(12.7, 15, 3.5), '400 + 150x = 1 900.', 400+1500 == 1900),
 q('12 goats and hens have 34 legs. How many goats are there?', '5', S(7, 6, 8.5), '4x + 2(12 − x) = 34.', 20+14 == 34),
],
'Hard': [
 q('Five years ago, a mother was 7 times as old as her daughter. Now she is 4 times as old. How old is the mother now?', '40', S(10, 35, 28), ['$4x - 5 = 7(x - 5)$', '$30 = 3x$, so the daughter is 10', '4 × 10 = 40'], 35 == 7*5),
 q('A man rides to town at 12 km/h and walks back at 4 km/h. The whole journey takes 4 hours. How far is the town?', '12 km', U('km', 32, 16, 24), [r'$\frac{x}{12} + \frac{x}{4} = 4$', 'Multiply by 12: $x + 3x = 48$', '32 km is for a person who used the average, 8 km/h.'], 12/12+12/4 == 4),
 q('A number has two digits that add up to 11. If you exchange the digits, the number becomes 27 more. Find the number.', '47', S(74, 38, 56), ['Let the tens be x. The units are 11 − x.', '$10(11 - x) + x = 10x + (11 - x) + 27$', '$110 - 9x = 9x + 38$, so x = 4'], 74-47 == 27),
 q('20 questions: 5 marks for a correct answer, and −2 for a wrong one. Joy answered 18, left 2, and scored 62. How many were correct?', '14', S(15, 13, 16), ['$5x - 2(18 - x) = 62$', '$7x = 98$', 'The ones that she left give nothing.'], 5*14-2*4 == 62),
 q('A thief runs at 8 km/h. Half an hour later, a policeman follows him at 12 km/h. How far from the beginning will he catch him?', '12 km', U('km', 4, 8, 16), ['$12t = 8(t + \\frac{1}{2})$, so t = 1 hour'.replace('\\\\', '\\'), '12 × 1 = 12 km'], 12 == 8*1.5),
 q('The sum of five consecutive numbers is 5 times the middle one. If the sum is 135, what is the product of the smallest and the biggest?', '725', S(729, 625, 675), ['The middle one is 135 ÷ 5 = 27.', 'They are 25, 26, 27, 28 and 29.', '25 × 29 = 725'], sum(range(25, 30)) == 135 and 25*29 == 725),
 q('A tank has 200 litres, and it loses 8 litres a minute. Another one has 50 litres, and it gains 7 litres a minute. When will they have the same amount?', 'after 10 minutes', ['after 150 minutes', 'after 15 minutes', 'after 25 minutes'], ['$200 - 8t = 50 + 7t$', '$150 = 15t$'], 200-80 == 50+70),
 q('A man left half of his land to his wife, one third to his son, and the last 4 hectares to his daughter. How many hectares did he have?', '24', S(20, 12, 48), [r'$\frac{x}{2} + \frac{x}{3} + 4 = x$', r'$4 = \frac{x}{6}$'], 12+8+4 == 24),
 q('10 kg of rice at ₦1 200 a kg is mixed with some rice at ₦1 500 a kg. The mixture costs ₦1 300 a kg. How much of the second rice is there?', '5 kg', U('kg', 10, 3, 20), ['$1200 \\times 10 + 1500x = 1300(10 + x)$'.replace('\\\\', '\\'), '$200x = 1000$'], 12000+7500 == 1300*15),
 q('Ali is as old as Bose was when Chidi was born. Now Bose is 20 and Chidi is 8. How old is Ali?', '12', S(8, 28, 10), ['Chidi was born 8 years ago.', 'At that time, Bose was 20 − 8 = 12.', 'So Ali is 12 now.'], 20-8 == 12),
 q('The length of a rectangle is twice its width. If each side is increased by 3 cm, the area increases by 63 cm². Find the width.', '6 cm', U('cm', 12, 7, 9), ['$(2x + 3)(x + 3) - 2x^2 = 63$'.replace('\\\\', '\\'), '$9x + 9 = 63$'], 15*9-12*6 == 63),
 q('If I give you ₦300, we shall have the same amount. If you give me ₦300, I shall have 3 times as much as you. How much do I have now?', '₦1 500', N(900, 1200, 1800), ['I have x and you have y. x − 300 = y + 300, so x = y + 600', 'x + 300 = 3(y − 300)', 'y + 900 = 3y − 900, so y = 900 and x = 1 500'], 1500-300 == 900+300 and 1800 == 3*600),
 q('A boat goes 24 km down a river in 2 hours, and it comes back in 3 hours. What is the speed of the water?', '2 km/h', U('km/h', 4, 10, 1), ['Down: b + w = 12. Up: b − w = 8.', 'Subtract: 2w = 4'], (12-8)/2 == 2),
 q('A bag has red, blue and green balls. All but 9 are red, all but 11 are blue, and all but 12 are green. How many balls are there?', '16', S(32, 20, 12), ['blue + green = 9, red + green = 11, red + blue = 12', 'Add: 2 × all = 32', 'So there are 16.'], (9+11+12)/2 == 16),
 q('Three brothers share some money. The first gets half of it plus ₦100. The second gets half of the rest plus ₦100. The third gets the last ₦400. How much was the money?', '₦2 200', N(1200, 2000, 1800), ['Work backwards. Before the second one took: (400 + 100) × 2 = 1 000', 'Before the first one: (1 000 + 100) × 2 = 2 200'], 2200/2-100 == 1000 and 1000/2-100 == 400),
]}
