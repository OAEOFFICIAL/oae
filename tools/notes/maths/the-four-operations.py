r"""Adding, subtracting, multiplying and dividing, for beginners. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, eq, ex, sec, steps, table, turn
from kit import SL, body
NAME, OLD = 'The four operations', 'the-four-operations'
TITLE = 'Add, subtract, multiply and divide: beginner notes, examples and 45 questions'
DESC = 'Learn addition, subtraction, multiplication and division from zero in very simple English, with carrying, borrowing, times tables and long division. With worked examples and 45 Easy, Medium and Hard questions.'
LEAD = 'Everything in mathematics is made from only four actions: <b>add</b>, <b>subtract</b>, <b>multiply</b> and <b>divide</b>. Learn them well, and the rest will become lighter.'
NEXT = '<a href="/quizzes/study-notes/mathematics/factors-multiples-and-primes/">Next: Factors, multiples and primes</a>'
STYLE = ' for beginners'
HERO = '''<div class="play"><p>Multiplication is a rectangle. Change the rows and the columns.</p><div class="rc" id="rc" aria-hidden="true"></div><label class="sl" for="k1">Rows</label><input type="range" id="k1" min="1" max="12" value="4"><label class="sl" for="k2">In each row</label><input type="range" id="k2" min="1" max="12" value="6"><p class="big2" id="rt" aria-live="polite"></p><p class="say" id="rw"></p></div>''' + SL + '''.top h1{font-size:clamp(2.3rem,11vw,5rem)}.rc{display:grid;gap:4px;margin:14px 0;max-width:330px}.rc i{aspect-ratio:1;border-radius:50%;background:var(--gold);border:1.5px solid #b88608}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);const go=()=>{const a=+$('k1').value,b=+$('k2').value;$('rc').style.gridTemplateColumns='repeat(12,1fr)';$('rc').innerHTML=Array.from({length:a*b},(_,i)=>'<i style="grid-column:'+(i%b+1)+';grid-row:'+((i/b|0)+1)+'"></i>').join('');$('rt').textContent=a+' \\u00d7 '+b+' = '+a*b;$('rw').textContent='So '+a*b+' \\u00f7 '+a+' = '+b+', and '+a*b+' \\u00f7 '+b+' = '+a+'. One picture gives you three answers.'};$('k1').oninput=go;$('k2').oninput=go;go();
}</script>'''
IDEAS = [('Add and subtract', [
 ('Adding', 'To add is to <b>put together</b>. You have 3 mangoes, and your sister gives you 2 more. Now you have 5.', eq(('3 + 2 = 5', 'the answer is called the sum')), 'The order doesn\'t matter: 3 + 2 and 2 + 3 are the same. So start from the bigger one. For 2 + 9, say "nine" in your head, and then count two more: ten, eleven.', 'Find 3 + 8 quickly.', 'Start from 8: nine, ten, eleven. {11}'),
 ('Make a ten', 'These pairs make 10. Know them as you know your name:', eq(('1 + 9,\\quad 2 + 8,\\quad 3 + 7,\\quad 4 + 6,\\quad 5 + 5', '')), 'Now use them. For 8 + 5, take 2 from the 5 to make 8 into 10. What is left is 3. So 10 + 3 = 13.', 'Use this trick for 9 + 6.', '9 takes 1 from the 6. So 10 + 5 = 15.'),
 ('Adding big numbers: carry', 'Write the numbers under one another: ones under ones, tens under tens. Start from the <b>right</b>.', eq(('47 + 38', ''), ('7 + 8 = 15', 'write 5, and carry 1 ten'), ('4 + 3 + 1 = 8', 'don\'t forget the 1 that you carried'), ('47 + 38 = 85', '')), 'Why do we carry? Because 15 ones are 1 ten and 5 ones, and the ten must go to live with the other tens.', 'Find 256 + 178.', '6 + 8 = 14, 5 + 7 + 1 = 13, 2 + 1 + 1 = 4. So {434}.'),
 ('Subtracting', 'To subtract is to <b>take away</b>, or to find the <b>difference</b>. You have ₦50 and you spend ₦20. What is left is ₦30.', eq(('50 - 20 = 30', '')), 'Here, the order is important. 5 − 2 is 3, but 2 − 5 is not 3.', 'To check your answer, add back: 30 + 20 = 50. Correct!', 'Find 15 − 7. Check it.', '8, because 8 + 7 = 15.'),
 ('Borrowing', 'What if the top digit is too small? Go to your neighbour on the left, and borrow 1 ten.', eq(('52 - 27', ''), ('2 - 7', 'not enough, so borrow 1 ten'), ('12 - 7 = 5', '2 became 12, and 5 became 4'), ('4 - 2 = 2', ''), ('52 - 27 = 25', 'check: 25 + 27 = 52')), ex([('w', '52 − 27 = 35 (He did 7 − 2, because it was easier.)'), ('r', '52 − 27 = 25')]), 'If the neighbour has 0, go to the next neighbour. For 300 − 156, the 300 becomes 2 hundreds, 9 tens and 10 ones.', 'Find 300 − 156.', '10 − 6 = 4, 9 − 5 = 4, 2 − 1 = 1. So {144}.')]),
('Multiply and divide', [
 ('Multiplying', 'To multiply is to add the <b>same</b> number many times. Four children have 6 pencils each.', eq(('6 + 6 + 6 + 6 = 24', 'the long road'), ('4 \\times 6 = 24', 'the short road')), 'The answer is called the <b>product</b>. Any number × 1 stays the same. Any number × 0 is 0.', 'There are 5 bags, with 3 oranges in each. How many oranges?', '5 × 3 = 15'),
 ('The times table', 'This table will serve you for the rest of your life. Don\'t learn everything in one day. Learn one line each day, and sing it if you can.', table(['×', '6', '7', '8', '9'], [('<b>6</b>', '36', '42', '48', '54'), ('<b>7</b>', '42', '49', '56', '63'), ('<b>8</b>', '48', '56', '64', '72'), ('<b>9</b>', '54', '63', '72', '81')]), 'These are the difficult ones. A trick for 9: the two digits of each answer add up to 9. In 7 × 9 = 63, we have 6 + 3 = 9. And the first digit is one less than 7.', 'Use the trick for 8 × 9.', 'The first digit is 7. 7 + 2 = 9. So {72}.'),
 ('Multiplying by 10, 100 and 1000', 'Each digit moves to a bigger place. For a whole number, just write the zeros.', eq(('34 \\times 10 = 340', ''), ('34 \\times 100 = 3400', '')), 'This helps with others too. For 34 × 20, do 34 × 2 = 68, and then write one zero: 680.', 'Find 15 × 300.', '15 × 3 = 45. Write two zeros: {4500}.'),
 ('Long multiplication', 'Break one number into tens and ones. Multiply by each part, and then add.', eq(('46 \\times 23', ''), ('46 \\times 3 = 138', 'by the ones'), ('46 \\times 20 = 920', 'by the tens. Don\'t forget the zero'), ('138 + 920 = 1058', '')), 'Find 12 × 15.', '12 × 5 = 60, and 12 × 10 = 120. Together, {180}.'),
 ('Dividing', 'To divide is to <b>share equally</b>. 12 sweets for 3 children: each one gets 4.', eq(('12 \\div 3 = 4', 'because 3 × 4 = 12')), 'Division is multiplication walking backwards. So if you know your times table, you already know division.', 'Sometimes it doesn\'t finish. 14 ÷ 4 is 3, and 2 are left. We call the 2 the <b>remainder</b>.', 'One law: you can <b>never</b> divide by 0. You can\'t share 12 sweets among nobody.', 'Find 23 ÷ 5.', '4, remainder 3'),
 ('Long division', 'Start from the <b>left</b> this time. Four steps, again and again: <b>divide, multiply, subtract, bring down</b>.', eq(('936 \\div 4', ''), ('9 \\div 4 = 2, \\text{ remainder } 1', 'write 2'), ('13 \\div 4 = 3, \\text{ remainder } 1', 'the 1 and the 3 make 13. Write 3'), ('16 \\div 4 = 4', 'the 1 and the 6 make 16. Write 4'), ('936 \\div 4 = 234', 'check: 234 × 4 = 936')), 'If a number is too small to divide, write <b>0</b> in the answer. So 618 ÷ 6 = 103, and not 13.', 'Find 525 ÷ 5.', '5 ÷ 5 = 1, 2 ÷ 5 = 0, 25 ÷ 5 = 5. So {105}.')]),
('Using them together', [
 ('Which sign should I use?', 'The problem is often in the English, and not in the numbers.', table(['Words', 'Sign'], [('altogether, in all, total, more', '+'), ('left, remain, difference, change, how many more', '−'), ('each, times, of, in every', '×'), ('share, equally, each gets, how many groups', '÷')]), 'Be careful. One word can deceive you. "Ada has 5 <b>more</b> than Bola. Ada has 12. How many has Bola?" Here you must subtract: 12 − 5 = 7.', 'A bus carries 14 people. How many buses are needed for 50 people?', '50 ÷ 14 = 3, remainder 8. Those 8 people also need a bus. So {4}.'),
 ('The order of work', 'If there are many signs, do <b>brackets</b> first. Then × and ÷. Then + and −.', eq(('5 + 3 \\times 2', ''), ('= 5 + 6 = 11', 'multiply first. It is not 16'), ('(5 + 3) \\times 2 = 16', 'the bracket changes everything')), 'If you have only + and −, or only × and ÷, work from left to right.', 'Find 20 − 12 ÷ 4.', '12 ÷ 4 = 3 first. Then 20 − 3 = 17.')])]
WORK = [
 ('Add 2 467 and 1 985.', ['7 + 5 = 12: write 2, carry 1.', '6 + 8 + 1 = 15: write 5, carry 1.', '4 + 9 + 1 = 14: write 4, carry 1.', '2 + 1 + 1 = 4'], '4 452'),
 ('Find 5 003 − 1 647.', ['You can\'t do 3 − 7. The neighbours have 0, so go to the 5.', '5 003 becomes 4 thousands, 9 hundreds, 9 tens and 13 ones.', '13 − 7 = 6, 9 − 4 = 5, 9 − 6 = 3, 4 − 1 = 3'], '3 356'),
 ('Find 304 × 27.', ['304 × 7 = 2 128', '304 × 20 = 6 080', '2 128 + 6 080 = 8 208'], '8 208'),
 ('Find 1 547 ÷ 7.', ['15 ÷ 7 = 2, remainder 1.', '14 ÷ 7 = 2.', '7 ÷ 7 = 1.'], '221'),
 ('Tola buys 3 exercise books at ₦350 each, and a pen at ₦150. She pays with ₦2000. What is her change?', ['Books: 3 × 350 = 1050', 'Total: 1050 + 150 = 1200', 'Change: 2000 − 1200 = 800'], '₦800'),
 ('A number is multiplied by 6, and then 8 is added. The answer is 50. What is the number?', ['Walk backwards, and change each sign to its opposite.', '50 − 8 = 42', '42 ÷ 6 = 7'], '7'),
 ('Find 25 × 36 in your head.', ['36 is 4 × 9. And 25 × 4 = 100.', '100 × 9 = 900'], '900'),
 ('Find 98 + 57 quickly.', ['98 is nearly 100. Take 2 from the 57.', '100 + 55 = 155'], '155'),
 ('Evaluate 6 + 4 × (9 − 2) − 10 ÷ 5.', ['Bracket: 9 − 2 = 7', '4 × 7 = 28, and 10 ÷ 5 = 2', '6 + 28 − 2 = 32'], '32'),
 ('Share ₦900 between Ada and Bola, so that Ada gets ₦100 more than Bola.', ['First remove the extra ₦100: 800 is left.', 'Share it equally: 400 each.', 'Give Ada her extra 100.'], 'Ada ₦500, Bola ₦400')]
EX = len(WORK)
assert 2467+1985 == 4452 and 5003-1647 == 3356 and 304*27 == 8208 and 1547/7 == 221 and 6+4*7-2 == 32
BODY = body(sec('You already do it', 'When you buy bread and count your change, you subtract. When you share meat among brothers, you divide. When a trader says "three for ₦500", you multiply. So you have been a mathematician for a long time. Nobody told you.', 'On this page, we will only put it on paper, step by step.', turn('You have ₦200. You buy a biscuit for ₦150. Which action will you use to find your change?', 'Subtraction: 200 − 150 = 50. So it is {₦50}.')), IDEAS, WORK,
 [('Forgetting what you carried', 'Write the small number {on top}, so that you can see it.'), ('Subtracting the small digit from the big one, wherever it is', 'It is always {top minus bottom}. Borrow if you must.'), ('618 ÷ 6 = 13', '{103}. Write 0 when a digit is too small.'), ('Forgetting the zero in long multiplication', 'The tens line must end in {0}.'), ('7 × 0 = 7', '7 × 0 = {0}. Seven empty plates have no food.'), ('5 + 3 × 2 = 16', 'Multiply first: {11}.')],
 [('sum', 'the answer of +'), ('difference', 'the answer of −'), ('product', 'the answer of ×'), ('quotient', 'the answer of ÷'), ('add and multiply', 'start from the right'), ('divide', 'start from the left'), ('check − with', '+'), ('check ÷ with', '×'), ('order', 'brackets, then × ÷, then + −')])
_q = asker(317)
def q(s, right, others, why, ok): return _q(s, right, others, why, bool(ok))
S = lambda *x: [str(i) for i in x]
LEVELS = {
'Easy': [
 q('6 + 7 =', '13', S(12, 14, 67), '6 takes 4 from the 7 to make 10. 3 is left.', 6+7 == 13),
 q('14 − 6 =', '8', S(7, 9, 20), 'Because 8 + 6 = 14.', 14-6 == 8),
 q('7 × 8 =', '56', S(54, 15, 63), 'Remember: 5, 6, 7, 8. 56 = 7 × 8!', 7*8 == 56),
 q('36 ÷ 9 =', '4', S(5, 27, 6), 'Because 9 × 4 = 36.', 36/9 == 4),
 q('25 + 34 =', '59', S(69, 58, 9), '5 + 4 = 9, and 2 + 3 = 5.', 25+34 == 59),
 q('48 + 27 =', '75', S(65, 615, 74), '8 + 7 = 15. Write 5, and carry 1.', 48+27 == 75),
 q('63 − 28 =', '35', S(45, 41, 91), 'Borrow: 13 − 8 = 5, and 5 − 2 = 3.', 63-28 == 35),
 q('9 × 0 =', '0', S(9, 90, 1), 'Nine empty plates have no food.', 9*0 == 0),
 q('43 × 10 =', '430', S(4300, 53, 403), 'Write one zero.', 43*10 == 430),
 q('There are 8 rows of chairs, with 5 chairs in each row. How many chairs?', '40', S(13, 45, 35), '8 × 5 = 40.', 8*5 == 40),
 q('Share 24 oranges equally among 6 people. Each one gets', '4', S(18, 30, 3), '24 ÷ 6 = 4.', 24/6 == 4),
 q('The answer of a multiplication is called the', 'product', ['sum', 'difference', 'remainder'], 'Sum is for adding. Difference is for subtracting.', True),
 q('What is the remainder when you divide 17 by 5?', '2', S(3, 0, 5), '5 × 3 = 15, and 2 are left.', 17 % 5 == 2),
 q('Which one makes 10?', '3 + 7', ['4 + 5', '8 + 3', '6 + 6'], '3 and 7 are friends that make ten.', True),
 q('2 + 3 × 4 =', '14', S(20, 24, 9), 'Multiply first: 12. Then add 2.', 2+3*4 == 14),
],
'Medium': [
 q('1 265 + 3 478 =', '4 743', ['4 633', '4 733', '4 643'], '5 + 8 = 13, 6 + 7 + 1 = 14, 2 + 4 + 1 = 7, 1 + 3 = 4.', 1265+3478 == 4743),
 q('4 000 − 1 256 =', '2 744', ['3 256', '2 854', '2 754'], '4 000 becomes 3 thousands, 9 hundreds, 9 tens and 10 ones.', 4000-1256 == 2744),
 q('57 × 34 =', '1 938', ['399', '1 838', '1 948'], '57 × 4 = 228, and 57 × 30 = 1 710. Add them.', 57*34 == 1938),
 q('816 ÷ 4 =', '204', S(24, 214, 240), '8 ÷ 4 = 2. 1 is too small, so write 0. 16 ÷ 4 = 4.', 816/4 == 204),
 q('18 − 4 × 3 + 2 =', '8', S(44, 4, 14), '4 × 3 = 12. Then 18 − 12 + 2, from left to right.', 18-12+2 == 8),
 q('A crate holds 24 bottles. How many bottles are in 15 crates?', '360', S(39, 350, 240), '24 × 10 = 240, and 24 × 5 = 120.', 24*15 == 360),
 q('50 eggs are packed in boxes of 6. How many boxes will be <b>full</b>?', '8', S(9, 7, 44), '50 ÷ 6 = 8, remainder 2. The 2 can\'t fill a box.', 50//6 == 8),
 q('50 eggs are packed in boxes of 6. How many boxes are needed for <b>all</b> the eggs?', '9', S(8, 10, 7), 'The 2 eggs that are left also need a box.', -(-50//6) == 9),
 q('Ada has 15 sweets. She has 6 more than Bola. How many has Bola?', '9', S(21, 15, 6), '"More" is there, but Bola has fewer. So subtract.', 15-6 == 9),
 q('What number must be added to 378 to get 1 000?', '622', S(722, 1378, 632), '1 000 − 378 = 622.', 378+622 == 1000),
 q('35 × 200 =', '7 000', ['700', '70 000', '3 700'], '35 × 2 = 70. Write two zeros after it.', 35*200 == 7000),
 q('(7 + 5) ÷ (9 − 6) =', '4', S(3, 1, 12), '12 ÷ 3 = 4.', 12/3 == 4),
 q('Which number, divided by 8, gives 12?', '96', S(20, 4, 84), 'Go backwards: 12 × 8.', 96/8 == 12),
 q('Musa saves ₦250 every day. In how many days will he have ₦3 000?', '12', S(10, 15, 2750), '3 000 ÷ 250 = 12.', 3000/250 == 12),
 q('99 × 7 =', '693', S(637, 700, 792), '100 × 7 = 700. Take away one 7.', 99*7 == 693),
],
'Hard': [
 q('A number is divided by 7. The quotient is 12 and the remainder is 5. What is the number?', '89', S(84, 79, 60), ['12 × 7 = 84', 'Add the remainder: 84 + 5 = 89'], divmod(89, 7) == (12, 5)),
 q('1 + 2 + 3 + … + 20 =', '210', S(200, 190, 420), ['Pair them: 1 + 20, 2 + 19, 3 + 18. Each pair makes 21.', 'There are 10 pairs: 21 × 10 = 210'], sum(range(21)) == 210),
 q('A snail is at the bottom of a 10 m well. Each day it climbs 3 m, and each night it slips back 2 m. On which day does it get out?', 'day 8', ['day 10', 'day 9', 'day 7'], ['Each full day gives 1 m. After 7 days and nights, it is at 7 m.', 'On day 8, it climbs 3 m and reaches 10 m. It is out, so it doesn\'t slip again.', 'Most people say 10.'], 7+3 == 10),
 q('What is the last digit of 2 × 3 × 4 × 5 × 6 × 7?', '0', S(5, 2, 4), ['You don\'t need to multiply everything.', '2 × 5 = 10 is inside. So the answer ends in 0.'], 2*3*4*5*6*7 % 10 == 0),
 q('The sum of two numbers is 50, and their difference is 14. What is the bigger one?', '32', S(36, 18, 39), ['Remove the difference: 50 − 14 = 36', 'Share it: 18 each. So the small one is 18.', 'The bigger one is 18 + 14 = 32.'], 32+18 == 50 and 32-18 == 14),
 q('It takes 12 minutes to cut a log into 4 pieces. How long will it take to cut the same log into 8 pieces, at the same speed?', '28 minutes', ['24 minutes', '32 minutes', '21 minutes'], ['4 pieces need only <b>3</b> cuts. So each cut takes 4 minutes.', '8 pieces need 7 cuts: 7 × 4 = 28'], 7*4 == 28),
 q('Put the digits 1, 2, 3 and 4 in the boxes, once each: □□ × □□. What is the biggest product?', '1 312', ['1 302', '1 344', '1 333'], ['The tens must be 4 and 3.', '41 × 32 = 1 312, and 42 × 31 = 1 302. So give the bigger one the smaller digit.'], max(int(a+b)*int(c+d) for a in '1234' for b in '1234' for c in '1234' for d in '1234' if len({a, b, c, d}) == 4) == 1312),
 q('In a compound, there are goats and chickens. There are 10 heads and 28 legs. How many goats are there?', '4', S(6, 7, 5), ['If all were chickens, there would be 20 legs.', 'There are 8 extra legs, and each goat brings 2 extra.', '8 ÷ 2 = 4 goats'], 4*4+6*2 == 28),
 q('A man has ₦5 000. He spends ₦1 200, and then half of what is left. Then he receives ₦700. How much has he now?', '₦2 600', ['₦2 000', '₦1 900', '₦2 800'], ['5 000 − 1 200 = 3 800', 'Half of it is 1 900.', '1 900 + 700 = 2 600'], (5000-1200)/2+700 == 2600),
 q('What is the missing number? 48 ÷ (□ − 2) = 6', '10', S(8, 6, 46), ['48 ÷ 8 = 6. So the bracket must be 8.', '□ − 2 = 8, so □ = 10'], 48/(10-2) == 6),
 q('Five people shake hands with one another, once each. How many handshakes are there?', '10', S(25, 20, 5), ['Each of the 5 shakes 4 hands: 20.', 'But each handshake belongs to two people. So 20 ÷ 2 = 10.'], 5*4/2 == 10),
 q('999 + 998 + 997 + 6 =', '3 000', ['2 990', '3 006', '2 994'], ['999 needs 1, 998 needs 2, and 997 needs 3, to become 1 000 each.', '1 + 2 + 3 = 6. That is exactly what they gave you!'], 999+998+997+6 == 3000),
 q('Trees are planted along a straight road that is 100 m long, one every 10 m, and also at both ends. How many trees are there?', '11', S(10, 12, 9), ['100 ÷ 10 = 10 spaces.', 'But there is one more tree than spaces. Look at your hand: 5 fingers, and 4 spaces.'], len(range(0, 101, 10)) == 11),
 q('A clock takes 6 seconds to strike 4 times. How long will it take to strike 8 times?', '14 seconds', ['12 seconds', '16 seconds', '13 seconds'], ['4 strikes have 3 gaps between them. So each gap is 2 seconds.', '8 strikes have 7 gaps: 7 × 2 = 14'], 6/3*7 == 14),
 q('Which one is <b>wrong</b> for some numbers?', 'a − b = b − a', ['a + b = b + a', 'a × b = b × a', 'a + 0 = a'], ['Test with 5 and 3: 5 − 3 = 2, but 3 − 5 is below zero.', 'Adding and multiplying allow you to change the order. Subtracting doesn\'t.'], 5-3 != 3-5),
]}
