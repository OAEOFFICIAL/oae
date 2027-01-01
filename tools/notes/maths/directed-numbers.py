r"""Directed numbers. Edit the words here, then run: python3 tools/build_notes.py"""
from itertools import combinations
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, big, body, head, hero, maker, nline, scr, sl
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Directed numbers', 'directed-numbers', 'Directed numbers: positive and negative numbers, and the order of operations', 'Positive and negative numbers: adding, subtracting, multiplying, dividing, and the order of operations', 'You have ₦200, but you owe ₦500. How much do you really have? There is a number for it, and it lives <b>below zero</b>.', 'Estimating and rounding', 'estimating-and-rounding')
HERO = hero('Start somewhere, and then walk. Right is plus. Left is minus.', '<svg viewBox="0 0 340 110" id="ns" aria-hidden="true"></svg>' + sl('na', 'Start at', -8, 8, 3) + sl('nb', 'Walk', -8, 8, -5) + big('nt', 'nw'), '#ns{width:100%;max-width:480px;display:block;margin:10px auto 0}')
SCRIPT = scr(r'''const X=v=>170+v*9.6;
const go=()=>{const a=+$('na').value,b=+$('nb').value,c=a+b,m=X(a+b/2);let h='<path d="M8 76H332" stroke="#5f6b61" stroke-width="2"/>';for(let i=-16;i<=16;i+=4)h+='<path d="M'+X(i)+' 70v12" stroke="#5f6b61" stroke-width="2"/>'+T(X(i),100,M(i),12);if(b)h+='<path d="M'+X(a)+' 70Q'+m+' '+(70-Math.min(60,Math.abs(b)*9+14))+' '+X(c)+' 70" fill="none" stroke="'+(b>0?'#008000':'#b00020')+'" stroke-width="4"/>';$('ns').innerHTML=h+'<circle cx="'+X(a)+'" cy="76" r="7" fill="#fff" stroke="#121712" stroke-width="2.5"/><circle cx="'+X(c)+'" cy="76" r="7" fill="#ffc62b" stroke="#121712" stroke-width="2.5"/>';
$('nt').textContent=M(a)+(b<0?' − '+-b:' + '+b)+' = '+M(c);$('nw').textContent=b===0?'You did not move.':'You started at '+M(a)+' and walked '+Math.abs(b)+(Math.abs(b)===1?' step':' steps')+' to the '+(b>0?'right':'left')+'. You are now '+(c===0?'exactly at zero.':c<0?'below zero.':'above zero.')};$('na').oninput=go;$('nb').oninput=go;go();''')
IDEAS = [('Below zero', [
 ('What is a negative number?', 'Numbers above zero are <b>positive</b>. Numbers below zero are <b>negative</b>, and we write a minus sign before them. Zero is neither.', table(['Life', 'Positive', 'Negative'], [('money', 'what you have: +500', 'what you owe: −500'), ('weather', '8° above zero: +8', '8° below zero: −8'), ('a building', 'floor 3: +3', '3 floors under the ground: −3')]), 'Because they have a direction (up or down, right or left), we call them <b>directed</b> numbers.', 'You are 12 m under the sea. Write it as a directed number.', '−12 m'),
 ('Which one is bigger?', 'On the number line, the one on the <b>right</b> is always bigger.', nline(-5, 5, [(-4, -4, True, True), (-1, -1, True, True)], 'A number line with points at -4 and -1'), 'So −1 is bigger than −4. Think of debts: the man who owes ₦1 is richer than the man who owes ₦4.', ex([('w', '−9 is bigger than −2, because 9 is bigger than 2.'), ('r', '−2 is bigger than −9.')]), 'Arrange from the smallest: 3, −7, 0, −2.', '−7, −2, 0, 3'),
 ('Opposites, and the size of a number', 'The <b>opposite</b> of 5 is −5. They are on different sides of zero, but at the same distance. When you add them, you get 0.', r'The <b>absolute value</b> is the distance from zero. We use two bars: $|-9| = 9$ and $|9| = 9$. A distance is never negative.', r'What is the opposite of −8, and what is $|-8|$?', 'The two answers are 8.')]),
('Adding and subtracting', [
 ('Adding', 'Put a finger on the first number. To add a positive number, walk to the right. To add a negative number, walk to the left.', eq((r'-3 + 5 = 2', ''), (r'4 + (-6) = -2', 'the same as 4 − 6'), (r'-3 + (-5) = -8', 'two debts make a bigger debt')), 'A quick way: if the signs are the <b>same</b>, add the sizes and keep the sign. If they are <b>different</b>, subtract the sizes, and take the sign of the bigger one.', 'Find −9 + 4.', '9 − 4 = 5, and the 9 is bigger, so −5'),
 ('Subtracting a negative number', 'This is the one that confuses people: $5 - (-3)$.'.replace('$5 - (-3)$', r'$5 - (-3)$'), 'Your mother says, "I have removed your debt of ₦3." Are you richer or poorer? Richer! So taking away a minus is the same as adding.', eq((r'5 - (-3) = 5 + 3 = 8', 'two minus signs side by side make a plus'), (r'-7 - (-12) = -7 + 12 = 5', '')), 'Find −2 − (−6).', '−2 + 6 = 4'),
 ('The difference between two numbers', 'The temperature was 12° in the afternoon and −7° in the night. By how much did it fall?', eq((r'12 - (-7) = 19', '12 steps to zero, and 7 more')), 'If one is above zero and the other is below it, <b>add</b> the two distances.', 'A bird is 20 m above the sea, and a fish is 6 m under it. How far apart are they?', '20 − (−6) = 26 m')]),
('Multiplying and dividing', [
 ('The law of signs', table(['Signs', 'Answer', 'Example'], [('same: + and +, or − and −', '{+}', r'$-5 \times (-2) = 10$'), ('different: + and −', '{−}', r'$-4 \times 3 = -12$')]), 'Division has the same law: $-20 \\div (-5) = 4$.', 'Why do two minuses give a plus? Look at the pattern. Each answer goes up by 2:', eq((r'2 \times (-2) = -4', ''), (r'1 \times (-2) = -2', ''), (r'0 \times (-2) = 0', ''), (r'-1 \times (-2) = 2', 'the pattern must continue')), 'But be careful. This law is for × and ÷ only. −3 − 5 is −8, and not +8.', 'Find −18 ÷ 3, and −6 × (−7).', '−6 and 42'),
 ('Powers of negative numbers', 'Count the minus signs. An <b>even</b> number of them gives +. An <b>odd</b> number gives −.', eq((r'(-3)^2 = (-3)(-3) = 9', ''), (r'(-2)^3 = (-2)(-2)(-2) = -8', '')), 'The bracket is important:', ex([('w', r'$-3^2 = 9$'), ('r', r'$-3^2 = -9$, because only the 3 is squared. But $(-3)^2 = 9$.')]), r'Find $(-1)^{10}$ and $(-1)^{11}$.', '1 and −1'),
 ('Which one should I do first?', 'If a question has many signs, everybody in the world follows the same order. Remember <b>BODMAS</b>.', steps([('B, O:', 'brackets, and then powers ("of" or "orders").'), ('D, M:', 'division and multiplication, from left to right.'), ('A, S:', 'addition and subtraction, from left to right.')]), eq((r'20 - 3 \times (7 - 2)', ''), (r'= 20 - 3 \times 5', 'the bracket'), (r'= 20 - 15 = 5', 'multiply before you subtract')), ex([('w', '5 + 2 × 3 = 7 × 3 = 21'), ('r', '5 + 2 × 3 = 5 + 6 = 11')]), 'Find 12 ÷ 4 × 3.', 'D and M are equal. Go from left to right: 3 × 3 = 9.')])]
WORK = [
 ('Find −15 + 8 − 6.', [eq((r'-15 + 8 = -7', ''), (r'-7 - 6 = -13', ''))], '−13'),
 ('Find −4 × (−3) × (−2).', ['There are 3 minus signs. 3 is odd, so the answer is negative.', '4 × 3 × 2 = 24'], '−24'),
 (r'Find $\frac{-24}{-2 \times 3}$.', [eq((r'-2 \times 3 = -6', 'the bottom first'), (r'-24 \div (-6) = 4', ''))], '4'),
 ('The temperature is 10°. It falls by 3° every hour. What will it be after 6 hours?', [eq((r'10 - 6 \times 3 = 10 - 18 = -8', ''))], '−8°'),
 (r'If $a = -2$ and $b = 5$, find $a^2 - 3b$ and $ab - a$.', [eq((r'(-2)^2 - 3(5) = 4 - 15 = -11', 'put a in a bracket'), (r'-2(5) - (-2) = -10 + 2 = -8', ''))], '−11 and −8'),
 ('Musa owes ₦2 500. He earns ₦4 000 and then buys a book for ₦1 800. Write his money as a directed number.', [eq((r'-2500 + 4000 - 1800 = -300', ''))], '−₦300. He still owes ₦300.'),
 ('In a test, a correct answer gives +4, and a wrong answer gives −1. Ngozi answered 15 questions, and 11 were correct. What was her score?', [eq((r'11 \times 4 + 4 \times (-1) = 44 - 4', '15 − 11 = 4 wrong answers'))], '40')]
EX = len(WORK)
BODY = body(sec('The man who had less than nothing', 'Long ago, people laughed at negative numbers. "How can you have less than nothing?" they asked. But traders in China and India didn\'t laugh. They used red and black sticks: one colour for the money they had, and the other for the money they <b>owed</b>.', 'A man with ₦0 is not in the worst place. The man who owes ₦5 000 must work hard just to <b>reach</b> zero! That man lives at −5 000, and now you can calculate for him.', turn('Who is richer, a man with ₦0 or a man who owes ₦100?', 'The man with ₦0. Zero is bigger than −100.')), IDEAS, WORK,
 [('−9 is bigger than −2', '−2 is on the {right}, so it is bigger.'), ('−3 − 5 = 8', 'Two debts: {−8}. The law of signs is for × and ÷.'), ('5 − (−3) = 2', 'Two minuses side by side: 5 + 3 = {8}.'), ('(−3)² = −9', '(−3) × (−3) = {9}.'), ('5 + 2 × 3 = 21', 'Multiply {first}: 11.'), ('Putting a negative number in a formula without a bracket', 'Write {(−2)²}, and not −2².')],
 [('on the number line', 'right is bigger'), ('same signs, adding', 'add, and keep the sign'), ('different signs, adding', 'subtract, and take the bigger one\'s sign'), ('− (−)', '+'), ('same signs, × or ÷', '+'), ('different signs, × or ÷', '−'), ('even number of minuses', '+'), ('odd number of minuses', '−'), ('order', 'brackets, powers, ÷ ×, + −')])
q = maker(336)
LEVELS = {
'Easy': [
 q('−3 + 5 =', '$2$', T(-8, 8, -2), 'Start at −3, and walk 5 steps to the right.', -3+5 == 2),
 q('4 − 9 =', '$-5$', T(5, 13, -13), 'You pass zero, and go 5 steps below it.', 4-9 == -5),
 q('−2 − 6 =', '$-8$', T(8, 4, -4), 'You are below zero, and you still go down.', -2-6 == -8),
 q('5 − (−3) =', '$8$', T(2, -8, -2), 'Two minuses side by side make a plus.', 5+3 == 8),
 q('−4 × 3 =', '$-12$', T(12, -1, -7), 'Different signs give a minus.', -4*3 == -12),
 q('−5 × (−2) =', '$10$', T(-10, -7, 7), 'Same signs give a plus.', True),
 q('−12 ÷ 4 =', '$-3$', T(3, -8, -48), 'Different signs give a minus.', True),
 q('−20 ÷ (−5) =', '$4$', T(-4, -25, 100), 'Same signs give a plus.', True),
 q('Which number is the smallest?', '$-7$', T(-2, 0, 3), 'It is the farthest to the left.', True),
 q('What is the opposite of −8?', '$8$', T(-8, 0, r'\frac{1}{8}'), 'The same distance, on the other side of zero.', True),
 q('The temperature is −3°, and it rises by 10°. What is it now?', '7°', ['13°', '−13°', '−7°'], '−3 + 10.', -3+10 == 7),
 q('0 − 6 =', '$-6$', T(6, 0, -60), '6 steps below zero.', True),
 q(r'$|-9| =$', '$9$', T(-9, 0, 18), 'The distance from zero is never negative.', True),
 q('What number is 1 less than −4?', '$-5$', T(-3, 3, 5), 'Less means to the left.', True),
 q('You owe ₦700. Which number shows your money?', '$-700$', T(700, 0, 7), 'What you owe is negative.', True),
],
'Medium': [
 q('−7 − (−12) =', '$5$', T(-19, -5, 19), '−7 + 12.', -7+12 == 5),
 q('3 × (−4) + 20 =', '$8$', T(48, 32, -8), '−12 + 20.', 3*-4+20 == 8),
 q(r'$(-3)^2 =$', '$9$', T(-9, -6, 6), '(−3) × (−3).', True),
 q(r'$-5^2 =$', '$-25$', T(25, -10, 10), 'Only the 5 is squared. Then the minus comes.', -5**2 == -25),
 q(r'$(-2)^3 =$', '$-8$', T(8, -6, 6), 'Three minuses give a minus.', (-2)**3 == -8),
 q('−15 + 8 − 6 =', '$-13$', T(-1, -29, 17), '−7 − 6.', -15+8-6 == -13),
 q('What is the difference between 12° and −7°?', '19°', ['5°', '−19°', '84°'], '12 steps to zero, and 7 more.', 12+7 == 19),
 q('18 ÷ (−3) − 4 =', '$-10$', T(-2, 2, 10), '−6 − 4.', 18/-3-4 == -10),
 q('Find the mean of −6, −2, 5 and 7.', '$1$', T(4, 5, -1), 'The sum is 4, and 4 ÷ 4 = 1.', (-6-2+5+7)/4 == 1),
 q('−2 × (5 − 9) =', '$8$', T(-8, -19, -28), 'The bracket is −4.', -2*(5-9) == 8),
 q('5 − 3 × 4 =', '$-7$', T(8, 7, -17), 'Multiply first: 5 − 12.', 5-12 == -7),
 q('A diver is at −12 m. He comes up 5 m. Where is he now?', '−7 m', ['−17 m', '7 m', '17 m'], '−12 + 5.', -12+5 == -7),
 q('20 − 12 ÷ 4 × 2 =', '$14$', T(4, 18.5, 1), '12 ÷ 4 = 3, and 3 × 2 = 6. Then 20 − 6.', 20-12/4*2 == 14),
 q(r'If $x = -3$, find $x^2 + 2x$.', '$3$', T(-15, 15, -3), '9 − 6.', 9-6 == 3),
 q('Which product is negative?', r'$(-2) \times 3 \times 5$', [r'$(-2) \times (-3) \times 5$', r'$(-2) \times (-3)$', r'$(-1) \times (-1) \times 7$'], 'It has an odd number of minus signs.', True),
],
'Hard': [
 q(r'$(-1)^{101} + (-1)^{100} =$', '$0$', T(-1, 2, 1), ['101 is odd, so the first one is −1.', '100 is even, so the second one is 1.', '−1 + 1 = 0'], (-1)**101+(-1)**100 == 0),
 q('Find the sum of all the whole numbers from −50 to 52.', '$103$', T(2, 102, 0), ['−50 cancels 50, −49 cancels 49, and so on.', 'Only 51 and 52 remain: 103.'], sum(range(-50, 53)) == 103),
 q(r'If $a = -2$ and $b = 3$, find $a^2b - ab^2$.', '$30$', T(-6, -30, 6), [r'$a^2b = 4 \times 3 = 12$', r'$ab^2 = -2 \times 9 = -18$', '12 − (−18) = 30'], 4*3-(-2)*9 == 30),
 q('In a test of 20 questions, a correct answer gives +4 and a wrong one gives −1. A girl answered all of them and scored 50. How many were correct?', '$14$', T(12, 15, 16), ['If all were correct, she would have 80.', 'Each wrong one loses 5: the 4 that she didn\'t get, and 1 more.', '30 ÷ 5 = 6 wrong, so 14 correct.'], 14*4-6 == 50),
 q('Two numbers have a product of −24 and a sum of 5. What is the bigger number?', '$8$', T(3, 6, 12), ['The product is negative, so one is positive and the other is negative.', '8 × (−3) = −24, and 8 + (−3) = 5'], 8*-3 == -24 and 8-3 == 5),
 q('1 − 2 + 3 − 4 + 5 − 6 + … + 99 − 100 =', '$-50$', T(50, -100, 0), ['Put them in pairs: (1 − 2), (3 − 4), …', 'Each pair is −1, and there are 50 pairs.'], sum(i if i % 2 else -i for i in range(1, 101)) == -50),
 q('a is a negative number. Which one is <b>always</b> negative?', '$a^3$', T('a^2', '-a', 'a^2 - a'), ['Try a = −2.', r'$a^3 = -8$, $a^2 = 4$, $-a = 2$ and $a^2 - a = 6$', 'The sign −a doesn\'t mean that the number is negative!'], True),
 q('Choose three of these numbers and multiply them: −6, −3, 2, 5. What is the greatest product that you can get?', '$90$', T(30, 60, 180), ['Use the two negative ones, because they give a plus: 18.', 'Then the biggest positive one: 18 × 5 = 90.'], max(a*b*c for a, b, c in combinations((-6, -3, 2, 5), 3)) == 90),
 q(r'$(-2)^5 + (-2)^4 =$', '$-16$', T(48, 16, -48), ['−32 + 16 = −16'], (-2)**5+(-2)**4 == -16),
 q('The mean temperature of 5 nights was −2°. Four of them were −5°, 1°, 0° and −8°. What was the fifth?', '2°', ['−2°', '−10°', '3°'], ['The sum must be 5 × (−2) = −10.', 'The four make −12.', '−10 − (−12) = 2'], -12+2 == -10),
 q('−8 is exactly halfway between −20 and another number. What is the other number?', '$4$', T(-28, -4, 12), ['From −20 to −8 is 12 steps.', 'Walk 12 more: −8 + 12 = 4'], (-20+4)/2 == -8),
 q(r'$3 - |-5 - 2| =$', '$-4$', T(10, 0, 4), ['Inside the bars: −7', 'Its distance from zero is 7.', '3 − 7 = −4'], 3-abs(-7) == -4),
 q('−48 ÷ (−4) ÷ (−3) =', '$-4$', T(4, -36, 36), ['Go from left to right: −48 ÷ (−4) = 12', '12 ÷ (−3) = −4'], -48/-4/-3 == -4),
 q(r'x is negative and $x^2 = 49$. Find $1 - x$.', '$8$', T(-6, 6, -8), ['x can be 7 or −7. It is negative, so −7.', '1 − (−7) = 8'], 1+7 == 8),
 q('Put brackets in 8 − 5 − 2 + 1 to get the biggest possible answer. What is it?', '$6$', T(2, 4, 16), ['Without brackets, it is 2.', '8 − (5 − 2) + 1 = 8 − 3 + 1 = 6', '8 − (5 − 2 + 1) = 4, and 8 − 5 − (2 + 1) = 0. So 6 is the biggest.'], max(8-5-2+1, 8-(5-2)+1, 8-(5-2+1), 8-5-(2+1), 8-(5-(2+1)), (8-5)-2+1) == 6),
]}
