r"""Factors, multiples, primes, H.C.F. and L.C.M. Edit the words here, then run: python3 tools/build_notes.py"""
import math
from __main__ import asker, eq, ex, sec, steps, table, turn
from kit import SL, body
NAME, OLD = 'Factors, multiples and primes', 'factors-multiples-and-primes'
TITLE = 'Factors, multiples, primes, H.C.F. and L.C.M.: notes, examples and 45 questions'
DESC = 'Factors, multiples, prime numbers, tests of divisibility, H.C.F. and L.C.M. in very simple English, with worked examples and 45 Easy, Medium and Hard questions with full solutions.'
LEAD = 'Every number has a secret. Some can be broken into smaller ones. Some refuse to break. The ones that refuse are called <b>prime numbers</b>.'
NEXT = '<a href="/quizzes/study-notes/mathematics/fractions-from-zero/">Next: Fractions from zero</a>'
STYLE = ' for beginners'
HERO = '''<div class="play"><p>Tap a number. Its multiples will light up.</p><div class="sv" id="sv"></div><p class="big2" id="st" aria-live="polite"></p><p class="say" id="su"></p></div>''' + SL + '''.top h1{font-size:clamp(2.1rem,9.8vw,4.6rem)}.sv{display:grid;grid-template-columns:repeat(8,1fr);gap:5px;margin-top:14px;max-width:430px}.sv button{aspect-ratio:1;border:0;border-radius:7px;background:var(--soft);font:700 16px Archivo,sans-serif;padding:0;transition:background .2s}.sv .on{background:var(--gold)}.sv .me{background:var(--g);color:#fff}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),B=[];for(let i=1;i<=48;i++){const b=document.createElement('button');b.type='button';b.textContent=i;b.onclick=()=>go(i);$('sv').append(b);B.push(b)}
const go=n=>{const f=[];for(let i=1;i<=n;i++)if(n%i===0)f.push(i);B.forEach((b,i)=>b.className=i+1===n?'me':(i+1)%n===0?'on':'');$('st').textContent='Factors of '+n+': '+f.join(', ');$('su').textContent=n===1?'1 has only one factor, so it is not prime.':f.length===2?n+' has exactly two factors. It is a prime number.':n+' has '+f.length+' factors, so it is not prime.'};go(6);
}</script>'''
IDEAS = [('Factors and multiples', [
 ('Factors', 'A <b>factor</b> of a number divides it, and nothing is left. What can divide 12? 1, 2, 3, 4, 6 and 12.', 'To find them all, look for <b>pairs</b> that multiply to give the number:', eq(('1 \\times 12,\\quad 2 \\times 6,\\quad 3 \\times 4', 'stop here, because the next one is 4, and we already have it')), '1 and the number itself are always factors.', 'List the factors of 18.', '1, 2, 3, 6, 9 and 18'),
 ('Multiples', 'The <b>multiples</b> of a number are its times table. The multiples of 5 are 5, 10, 15, 20, 25, and they never end.', table(['Word', 'Size', 'How many?'], [('factors', 'small: never bigger than the number', 'they finish'), ('multiples', 'big: never smaller than the number', 'they never finish')]), 'To remember: <b>f</b>actors are <b>f</b>ew, and <b>m</b>ultiples are <b>m</b>any.', 'Write the first four multiples of 7.', '7, 14, 21 and 28'),
 ('Quick tests', 'Do you want to know if 7 218 can be divided by 3, without dividing? Use these tests.', table(['Divide by', 'Test'], [('2', 'the last digit is even'), ('3', 'the digits add up to a multiple of 3'), ('4', 'the last two digits make a multiple of 4'), ('5', 'the last digit is 0 or 5'), ('6', 'it passes the tests for 2 and 3'), ('9', 'the digits add up to a multiple of 9'), ('10', 'the last digit is 0')]), '7 + 2 + 1 + 8 = 18, and 18 is a multiple of 3. So yes. It is also a multiple of 9.', 'Can 5 124 be divided by 4?', 'Yes. 24 is a multiple of 4.')]),
('Prime numbers', [
 ('What is a prime number?', 'A <b>prime number</b> has exactly <b>two</b> factors: 1 and itself.', 'The primes below 50 are: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 and 47.', table(['Number', 'Factors', 'Prime?'], [('1', '1', 'No. It has only one factor'), ('2', '1, 2', '{Yes}. It is the only even prime'), ('9', '1, 3, 9', 'No'), ('13', '1, 13', '{Yes}')]), 'A number with more than two factors is called <b>composite</b>.', 'Is 51 prime?', 'No. 5 + 1 = 6, so 3 divides it: 51 = 3 × 17. Many people fall into this trap.'),
 ('How to test a number', 'Is 97 prime? You don\'t need to try every number. Try only the primes whose square is not more than 97: 2, 3, 5 and 7. (11 × 11 is 121, which is too big.)', 'None of them divides 97. So it is prime.', 'Why can we stop? If 97 had a big factor, it would also have a small partner, and we would have seen it already.', 'Is 91 prime?', 'Try 7: 7 × 13 = 91. So {no}.'),
 ('Prime factors', 'You can build every whole number above 1 by multiplying primes. Primes are like the blocks of a house. To find them, keep dividing by the smallest prime that can enter.', eq(('60 \\div 2 = 30', ''), ('30 \\div 2 = 15', ''), ('15 \\div 3 = 5', ''), ('5 \\div 5 = 1', 'stop at 1'), ('60 = 2 \\times 2 \\times 3 \\times 5 = 2^2 \\times 3 \\times 5', '')), 'And here is something beautiful: each number has only <b>one</b> set of prime factors. No other number has the same set.', 'Write 36 as a product of primes.', r'$2^2 \times 3^2$')]),
('H.C.F. and L.C.M.', [
 ('Highest common factor', 'The <b>H.C.F.</b> is the biggest number that can divide all of them. For 12 and 18:', eq(('12: 1, 2, 3, 4, 6, 12', ''), ('18: 1, 2, 3, 6, 9, 18', ''), ('\\text{in both}: 1, 2, 3, 6', 'the biggest is 6')), 'For big numbers, use primes. Take only what is in <b>both</b>, with the <b>smaller</b> power.', eq(('72 = 2^3 \\times 3^2,\\quad 120 = 2^3 \\times 3 \\times 5', ''), ('\\text{H.C.F.} = 2^3 \\times 3 = 24', '5 is not in both, so leave it')), 'Find the H.C.F. of 20 and 30.', '10'),
 ('Lowest common multiple', 'The <b>L.C.M.</b> is the smallest number that all of them can divide. For 4 and 6:', eq(('4: 4, 8, 12, 16, 20, 24', ''), ('6: 6, 12, 18, 24', ''), ('\\text{the first one in both is } 12', '')), 'With primes, take <b>everything</b>, with the <b>bigger</b> power.', eq(('72 = 2^3 \\times 3^2,\\quad 120 = 2^3 \\times 3 \\times 5', ''), ('\\text{L.C.M.} = 2^3 \\times 3^2 \\times 5 = 360', '')), 'You need the L.C.M. to add fractions.', 'Find the L.C.M. of 6 and 8.', '24'),
 ('Which one does the question want?', 'This is the real exam. Look at the story.', table(['The story', 'Use'], [('cut, share or arrange into the <b>biggest</b> equal groups', 'H.C.F.'), ('things that <b>happen together</b> again, or the smallest number that…', 'L.C.M.')]), 'One bell rings every 6 minutes, and another rings every 8 minutes. They ring together now. They will ring together again after the L.C.M., which is 24 minutes.', 'You have 12 pens and 18 books. What is the greatest number of equal packs you can make, with nothing left?', 'The H.C.F. is {6}. Each pack has 2 pens and 3 books.'),
 ('A useful friendship', 'For any <b>two</b> numbers:', eq(('\\text{H.C.F.} \\times \\text{L.C.M.} = \\text{first number} \\times \\text{second number}', '')), 'Check with 12 and 18: the H.C.F. is 6 and the L.C.M. is 36. 6 × 36 = 216, and 12 × 18 = 216.', 'This works for two numbers only. Don\'t use it for three.', 'The H.C.F. of two numbers is 4 and their L.C.M. is 60. One number is 12. Find the other.', '4 × 60 ÷ 12 = 20')]),
('Square numbers', [
 ('Squares and square roots', 'Multiply a number by itself, and you get a <b>square number</b>: 1, 4, 9, 16, 25, 36, 49, 64, 81, 100.', 'To go back is to find the <b>square root</b>. √49 = 7, because 7 × 7 = 49.', 'With primes, it is easy. A number is a perfect square if all its powers are <b>even</b>.', eq(('144 = 2^4 \\times 3^2', 'both powers are even'), ('\\sqrt{144} = 2^2 \\times 3 = 12', 'halve each power')), 'Find √225. (225 = 3² × 5²)', '3 × 5 = 15')])]
WORK = [
 ('List all the factors of 48.', ['Pairs: 1 × 48, 2 × 24, 3 × 16, 4 × 12, 6 × 8.', '7 doesn\'t divide 48, and the next is 8, which we already have.'], '1, 2, 3, 4, 6, 8, 12, 16, 24, 48'),
 ('Is 3 741 divisible by 9? Is it divisible by 3?', ['3 + 7 + 4 + 1 = 15', '15 is a multiple of 3, but it is not a multiple of 9.'], 'By 3, yes. By 9, no.'),
 ('Write 360 as a product of prime factors.', ['360 ÷ 2 = 180, ÷ 2 = 90, ÷ 2 = 45', '45 ÷ 3 = 15, ÷ 3 = 5, ÷ 5 = 1'], r'$2^3 \times 3^2 \times 5$'),
 ('Find the H.C.F. and the L.C.M. of 24, 36 and 60.', [eq(('24 = 2^3 \\times 3', ''), ('36 = 2^2 \\times 3^2', ''), ('60 = 2^2 \\times 3 \\times 5', '')), r'H.C.F.: the smaller powers of what is in all: $2^2 \times 3 = 12$.', r'L.C.M.: the bigger powers of everything: $2^3 \times 3^2 \times 5 = 360$.'], '12 and 360'),
 ('A floor is 420 cm by 300 cm. What is the biggest square tile that can cover it without cutting?', ['The side of the tile must divide both. So we need the H.C.F.', eq(('420 = 2^2 \\times 3 \\times 5 \\times 7', ''), ('300 = 2^2 \\times 3 \\times 5^2', ''), ('2^2 \\times 3 \\times 5 = 60', ''))], '60 cm'),
 ('Three buses leave a park together at 8:00 a.m. They leave again every 10, 12 and 15 minutes. When will they next leave together?', ['We need the L.C.M. of 10, 12 and 15.', eq(('2^2 \\times 3 \\times 5 = 60', '')), '60 minutes is one hour.'], '9:00 a.m.'),
 ('What is the smallest number that leaves a remainder of 3 when it is divided by 5, 6 or 8?', ['The L.C.M. of 5, 6 and 8 is 120.', 'Add the remainder: 120 + 3.', '(3 itself also works, so questions often say "bigger than 3".)'], '123, if the number must be bigger than 3'),
 ('What is the smallest number you can multiply 72 by, to make a perfect square?', [eq(('72 = 2^3 \\times 3^2', '')), 'The power of 2 is odd. It needs one more 2.', '72 × 2 = 144 = 12 × 12'], '2')]
EX = len(WORK)
assert math.gcd(24, 36, 60) == 12 and math.lcm(24, 36, 60) == 360 and math.gcd(420, 300) == 60 and math.lcm(10, 12, 15) == 60 and math.lcm(5, 6, 8) == 120
BODY = body(sec('Arrange the chairs', 'You have 12 chairs, and you want equal rows. You can make 3 rows of 4, or 2 rows of 6, or 1 row of 12. Now try it with 13 chairs. You can make only <b>one</b> long row!', '12 breaks easily. 13 refuses. That is the difference between a <b>composite</b> number and a <b>prime</b> number.', 'Today, prime numbers protect your bank card and your WhatsApp messages. The locks on the internet are built with very big primes.', turn('Can you arrange 7 chairs in equal rows, with more than one chair in each row and more than one row?', 'No. 7 is prime.')), IDEAS, WORK,
 [('Saying that 1 is a prime number', 'It has only {one} factor.'), ('Saying that 2 is not prime because it is even', '2 is the only {even} prime.'), ('Thinking that 51, 57 and 91 are primes', '3 × 17, 3 × 19 and 7 × 13'), ('Mixing up factors and multiples', 'Factors are {few}. Multiples are {many}.'), ('Using the bigger powers for the H.C.F.', 'H.C.F.: {smaller} powers. L.C.M.: {bigger} powers.'), ('Giving an H.C.F. that is bigger than the numbers', 'The H.C.F. can\'t be bigger than the smallest number.')],
 [('factor', 'divides the number'), ('multiple', 'the times table of the number'), ('prime', 'exactly two factors'), ('divide by 3', 'add the digits'), ('H.C.F. with primes', 'what is in all, smaller powers'), ('L.C.M. with primes', 'everything, bigger powers'), ('biggest equal groups', 'H.C.F.'), ('happen together again', 'L.C.M.'), ('two numbers', 'H.C.F. × L.C.M. = their product'), ('perfect square', 'all the powers are even')])
_q = asker(318)
def q(s, right, others, why, ok): return _q(s, right, others, why, bool(ok))
S = lambda *x: [str(i) for i in x]
pr = lambda n: n > 1 and all(n % i for i in range(2, int(n**.5)+1))
fc = lambda n: [i for i in range(1, n+1) if n % i == 0]
LEVELS = {
'Easy': [
 q('Which one is a factor of 20?', '5', S(3, 40, 8), '5 × 4 = 20.', 20 % 5 == 0),
 q('Which one is a multiple of 6?', '42', S(3, 16, 26), '6 × 7 = 42.', 42 % 6 == 0),
 q('Which number is prime?', '17', S(15, 21, 27), 'Only 1 and 17 can divide it.', pr(17) and not any(map(pr, (15, 21, 27)))),
 q('How many factors does a prime number have?', '2', S(1, 3, 0), '1 and itself.', True),
 q('What is the only even prime number?', '2', S(0, 4, 6), 'Every other even number can be divided by 2.', pr(2)),
 q('Find the H.C.F. of 8 and 12.', '4', S(2, 24, 96), 'The factors in both are 1, 2 and 4.', math.gcd(8, 12) == 4),
 q('Find the L.C.M. of 3 and 5.', '15', S(1, 8, 30), 'The multiples of 5 are 5, 10, 15. And 3 divides 15.', math.lcm(3, 5) == 15),
 q('Which number can be divided by 5?', '735', S(553, 752, 501), 'It ends in 5.', 735 % 5 == 0),
 q('Which one is <b>not</b> a factor of 24?', '9', S(8, 6, 3), '9 × 2 = 18, and 9 × 3 = 27. It misses 24.', 24 % 9 != 0),
 q('What is the square of 9?', '81', S(18, 3, 99), '9 × 9 = 81.', 9*9 == 81),
 q('√64 =', '8', S(32, 6, 16), '8 × 8 = 64.', 8*8 == 64),
 q('Which number is a factor of every whole number?', '1', S(0, 2, 10), '1 divides everything.', True),
 q('How many factors does 10 have?', '4', S(2, 3, 5), '1, 2, 5 and 10.', len(fc(10)) == 4),
 q('Which one is a square number?', '49', S(48, 50, 40), '7 × 7 = 49.', 7*7 == 49),
 q('The third multiple of 8 is', '24', S(16, 11, 32), '8, 16, 24.', 8*3 == 24),
],
'Medium': [
 q('Which number can be divided by both 3 and 2?', '534', S(531, 436, 512), 'It is even, and 5 + 3 + 4 = 12.', 534 % 6 == 0 and all(i % 6 for i in (531, 436, 512))),
 q('Write 84 as a product of primes.', r'$2^2 \times 3 \times 7$', [r'$2 \times 3 \times 7$', r'$4 \times 21$', r'$2^3 \times 7$'], '84 ÷ 2 = 42, ÷ 2 = 21, ÷ 3 = 7, ÷ 7 = 1. In 4 × 21, the numbers are not prime.', 4*21 == 84),
 q('Find the H.C.F. of 36, 54 and 90.', '18', S(9, 6, 540), r'$2 \times 3^2 = 18$.', math.gcd(36, 54, 90) == 18),
 q('Find the L.C.M. of 12, 15 and 20.', '60', S(120, 5, 180), r'$2^2 \times 3 \times 5$.', math.lcm(12, 15, 20) == 60),
 q('What is the sum of the prime numbers between 10 and 20?', '60', S(41, 75, 47), '11 + 13 + 17 + 19 = 60. 15 is not prime.', sum(filter(pr, range(11, 20))) == 60),
 q('Which one is <b>not</b> prime?', '87', S(83, 89, 79), '8 + 7 = 15, so 3 divides it: 3 × 29.', not pr(87) and all(map(pr, (83, 89, 79)))),
 q('The H.C.F. of two numbers is 6, and their L.C.M. is 72. One number is 18. Find the other.', '24', S(12, 36, 432), '6 × 72 ÷ 18 = 24.', 6*72/18 == 24 and math.gcd(18, 24) == 6),
 q('How many factors does 36 have?', '9', S(8, 10, 6), '1, 2, 3, 4, 6, 9, 12, 18 and 36. 6 is its own partner.', len(fc(36)) == 9),
 q('What is the biggest number that can divide 45 and 60 with nothing left?', '15', S(5, 180, 30), 'It is the H.C.F.', math.gcd(45, 60) == 15),
 q('Two lights blink every 9 seconds and every 12 seconds. They blink together now. After how many seconds will they blink together again?', '36', S(108, 21, 3), 'The L.C.M. of 9 and 12.', math.lcm(9, 12) == 36),
 q('What digit must be in the box to make 4□6 divisible by 9?', '8', S(9, 1, 7), '4 + 6 = 10, and 10 + 8 = 18.', 486 % 9 == 0),
 q('√576 =', '24', S(26, 288, 34), r'$576 = 2^6 \times 3^2$. Halve the powers: $2^3 \times 3$.', 24*24 == 576),
 q('What is the smallest prime factor of 77?', '7', S(11, 3, 1), '77 = 7 × 11. And 1 is not prime.', 77 == 7*11),
 q('What is the smallest number that 4, 6 and 9 can all divide?', '36', S(18, 72, 216), r'$2^2 \times 3^2$.', math.lcm(4, 6, 9) == 36),
 q('24 boys and 32 girls are put in equal groups. Each group has the same number of boys and the same number of girls. What is the greatest number of groups?', '8', S(4, 56, 96), 'H.C.F. of 24 and 32. Each group has 3 boys and 4 girls.', math.gcd(24, 32) == 8),
],
'Hard': [
 q('What is the smallest number that leaves a remainder of 1 when divided by 2, 3, 4, 5 and 6, but leaves nothing when divided by 7?', '301', S(61, 121, 421), ['The L.C.M. of 2, 3, 4, 5 and 6 is 60. So the number is 60k + 1: 61, 121, 181, 241, 301, …', 'Now test 7: 301 = 7 × 43.'], next(n for n in range(7, 9999, 7) if all(n % i == 1 for i in (2, 3, 4, 5, 6))) == 301),
 q(r'How many factors does $2^3 \times 3^2 \times 5$ have?', '24', S(6, 12, 30), ['To build a factor, choose how many 2s (0, 1, 2 or 3), how many 3s (0, 1 or 2) and how many 5s (0 or 1).', '4 × 3 × 2 = 24. Add 1 to each power, and multiply.'], len(fc(360)) == 24),
 q('How many numbers from 1 to 50 have <b>exactly three</b> factors?', '4', S(7, 3, 15), ['Only squares of primes have exactly three factors: 1, p and p².', '4, 9, 25 and 49.', '16 is a square, but it has five factors.'], sum(len(fc(n)) == 3 for n in range(1, 51)) == 4),
 q('What is the smallest number you can multiply 540 by, to make a perfect square?', '15', S(5, 3, 30), [r'$540 = 2^2 \times 3^3 \times 5$', 'The 3 and the 5 have odd powers. Each needs one more.', '3 × 5 = 15'], next(k for k in range(1, 99) if math.isqrt(540*k)**2 == 540*k) == 15),
 q('The H.C.F. of two numbers is 12, and their sum is 60. How many pairs of numbers are possible?', '2', S(1, 3, 4), ['Let them be 12a and 12b. Then a + b = 5.', 'a and b must share no factor: 1 and 4, or 2 and 3.', 'So 12 and 48, or 24 and 36.'], len([a for a in range(1, 30) if math.gcd(a, 60-a) == 12]) == 2),
 q('100 lockers are closed. Student 1 opens all. Student 2 changes every 2nd one. Student 3 changes every 3rd one, and so on up to student 100. How many lockers are open at the end?', '10', S(50, 25, 1), ['Locker n is changed once for each of its factors.', 'It ends open if the number of factors is <b>odd</b>.', 'Factors come in pairs, except in square numbers. The squares up to 100 are 10.'], sum(len(fc(n)) % 2 for n in range(1, 101)) == 10),
 q('What is the largest prime factor of 1 001?', '13', S(11, 7, 91), ['Try 7: 1 001 ÷ 7 = 143', '143 = 11 × 13', 'So 7 × 11 × 13. 91 is not prime.'], 7*11*13 == 1001),
 q('How many zeros are at the end of 1 × 2 × 3 × … × 25?', '6', S(5, 2, 25), ['Each zero comes from a 2 and a 5. There are many 2s, so count the 5s.', '5, 10, 15, 20 and 25. But 25 has two 5s!', '4 + 2 = 6'], len(str(math.factorial(25)))-len(str(math.factorial(25)).rstrip('0')) == 6),
 q('p and q are different prime numbers. What is the L.C.M. of p and q?', 'p × q', ['1', 'p + q', 'the bigger one'], ['They share nothing except 1.', 'So their H.C.F. is 1, and their L.C.M. is the product.'], math.lcm(7, 11) == 77),
 q('When 97, 121 and 145 are divided by a number, the remainder is the same each time. What is the <b>greatest</b> number that can do this?', '24', S(12, 48, 1), ['If the remainders are the same, the number divides the <b>differences</b>.', '121 − 97 = 24, and 145 − 121 = 24', 'So the greatest is 24. Each time, the remainder is 1.'], 97 % 24 == 121 % 24 == 145 % 24 == 1),
 q('The sum of two prime numbers is 39. What is their product?', '74', S(380, 39, 78), ['39 is odd. So one of the primes must be even, and the only even prime is 2.', 'The other is 37, and 2 × 37 = 74.'], pr(37) and 2*37 == 74),
 q('Which one is <b>always</b> divisible by 6?', 'the product of three consecutive whole numbers', ['the sum of three consecutive whole numbers', 'the product of two consecutive whole numbers', 'the square of an even number'], ['Among three in a row, at least one is even, and exactly one is a multiple of 3.', 'Test the others: 1 + 2 + 3 = 6, but 2 + 3 + 4 = 9. And 1 × 2 = 2. And 2² = 4.'], all(n*(n+1)*(n+2) % 6 == 0 for n in range(1, 200))),
 q('What is the smallest number with exactly 6 factors?', '12', S(18, 16, 20), ['1, 2, 3, 4, 6 and 12.', r'The power rule: $6 = 3 \times 2$, so $2^2 \times 3 = 12$.'], next(n for n in range(1, 99) if len(fc(n)) == 6) == 12),
 q('A three-digit number 5A4 is divisible by 8. How many values can the digit A take?', '3', S(1, 2, 5), ['Test 504, 514, 524, 534, 544, 554, 564, 574, 584 and 594.', '504 = 8 × 63, 544 = 8 × 68 and 584 = 8 × 73'], sum((504+10*a) % 8 == 0 for a in range(10)) == 3),
 q('Two numbers have an H.C.F. of 1. Which statement must be true?', 'They have no common prime factor', ['Both of them are prime', 'One of them is 1', 'Their L.C.M. is 1'], ['8 and 9 have an H.C.F. of 1, but neither of them is prime.', 'Numbers like these are called <b>co-prime</b>.'], math.gcd(8, 9) == 1),
]}
