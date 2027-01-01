r"""Number bases and modular arithmetic. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, count, eq, ex, rules, sec, steps, table, turn, work
NAME, OLD = 'Number bases', 'number-bases'
TITLE = 'Number bases and modular arithmetic: notes, worked examples and 45 questions'
DESC = 'Number bases and modular arithmetic explained in very simple English for JAMB and WAEC students, with worked examples and 45 Easy, Medium and Hard questions with full solutions.'
LEAD = 'We count in tens because we have ten fingers. But you can also count in twos, fives or eights. That is all a <b>number base</b> is: <b>how many you put in one bag</b>.'
NEXT = '<a href="/quizzes/study-notes/mathematics/fractions-and-percentages/">Next: Fractions and percentages</a>'
HERO = '''<div class="play bulb"><p>Tap the bulbs. Each one that is on adds its number.</p><div class="bl5" id="bl"></div><p class="big2" id="b2" aria-live="polite"></p><p class="say" id="bs"></p></div>
<style>.top h1{font-size:clamp(2.7rem,13.4vw,5.6rem)}.bl5{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:16px 0}.bl5 button{border:0;background:none;padding:0;display:grid;justify-items:center;gap:6px;font-weight:700}.bl5 i{width:min(54px,13vw);aspect-ratio:1;border-radius:50%;background:#cfdccf;transition:background .25s,box-shadow .25s;display:grid;place-items:center;font:800 1.4rem/1 Archivo;color:#5d6b60}.bl5 [aria-pressed=true] i{background:var(--gold);color:#1f1a08;box-shadow:0 0 0 7px #ffe9a8}.big2{font:800 clamp(1.5rem,7vw,2.3rem)/1.3 Archivo,sans-serif;letter-spacing:-.02em}.big2 sub{font-size:.6em}.bulb .say{min-height:3.4em}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),P=[16,8,4,2,1],on=[0,1,0,1,1];
const show=()=>{const s=on.reduce((a,x,i)=>a+x*P[i],0),two=on.join('').replace(/^0+(?=.)/,'');$('b2').innerHTML=two+'<sub>two</sub> = '+s+'<sub>ten</sub>';const l=P.filter((x,i)=>on[i]);$('bs').textContent=l.length?l.join(' + ')+' = '+s:'All the bulbs are off, so the number is 0.'};
P.forEach((v,i)=>{const b=document.createElement('button');b.type='button';b.innerHTML='<i></i><span>'+v+'</span>';const u=()=>{b.setAttribute('aria-pressed',!!on[i]);b.firstChild.textContent=on[i];b.setAttribute('aria-label','Bulb '+v)};b.onclick=()=>{on[i]=1-on[i];u();show()};u();$('bl').append(b)});show();
}</script>'''
IDEAS = [('Understanding bases', [
 ('What does 243 really mean?', 'You read it as "two hundred and forty-three" without thinking. But look inside it. Each place has a value, and each place is <b>ten times</b> bigger than the one on its right.',
  eq((r'243 = 2 \times 100 + 4 \times 10 + 3 \times 1', 'hundreds, tens, ones'), (r'243 = 2 \times 10^2 + 4 \times 10^1 + 3 \times 10^0', 'the same thing, with powers of ten')),
  r'Remember that any number to the power 0 is 1. So $10^0 = 1$.',
  'Now change the ten to five. In base five, the places are 1, 5, 25, 125 and so on. So:', eq((r'243_{five} = 2 \times 5^2 + 4 \times 5^1 + 3 \times 5^0', ''), (r'= 50 + 20 + 3 = 73', 'the same digits, but a different value')),
  r'What are the first four places in base 8, from the right?', r'1, 8, 64 and 512. They are $8^0$, $8^1$, $8^2$ and $8^3$.'),
 ('Which digits can you use?', 'In base ten, we use ten digits: 0 to 9. There is no single digit for ten. When we reach ten, we pack them in a bag and write 10. It is the same in every base.',
  table(['Base', 'Digits allowed'], [('two (binary)', '0, 1'), ('three', '0, 1, 2'), ('five', '0, 1, 2, 3, 4'), ('eight (octal)', '0 to 7'), ('ten (decimal)', '0 to 9')]),
  'So the biggest digit is always <b>one less than the base</b>. This simple idea can answer an exam question in five seconds.',
  ex([('w', r'$3521_{four}$ (There is a 5. Base four has only 0, 1, 2 and 3.)'), ('r', r'$3521_{six}$ (The biggest digit is 5, so it is allowed.)')])
  , r'What is the smallest base that $2406$ can be written in?', r'{Base 7}. The biggest digit is 6, so the base must be more than 6.'),
 ('How do we read it?', r'We read $243_{five}$ as "two, four, three, base five". Don\'t say "two hundred and forty-three base five". There are no hundreds in it.',
  r'If you see no base, it is base ten.', r'How do you read $1011_{two}$?', '"One, zero, one, one, base two."')]),
('Changing from one base to another', [
 ('From any base to base ten: multiply by the powers', 'Write the powers above the digits, starting with 0 <b>on the right</b>. Multiply, then add.',
  eq((r'1101_{two}', 'four digits, so the powers are 3, 2, 1, 0'), (r'= 1 \times 2^3 + 1 \times 2^2 + 0 \times 2^1 + 1 \times 2^0', ''), (r'= 8 + 4 + 0 + 1', ''), (r'= 13_{ten}', '')),
  'The most common mistake is to start the powers from the left, or to start from 1 instead of 0. Always begin with <b>0 on the right</b>.',
  r'Change $34_{five}$ to base ten.', r'$3 \times 5 + 4 \times 1 = 19$'),
 ('From base ten to any base: divide and keep the remainders', 'Keep dividing by the new base. Write down the remainder each time. Stop when you reach 0. Then read the remainders <b>from the bottom to the top</b>.',
  table(['Divide 47 by 5', 'Answer', 'Remainder'], [(r'$47 \div 5$', '9', '2'), (r'$9 \div 5$', '1', '4'), (r'$1 \div 5$', '0', '1')]),
  eq((r'47_{ten} = 142_{five}', 'read upwards: 1, 4, 2')),
  r'Check it: $1 \times 25 + 4 \times 5 + 2 = 47$. Always check. It takes ten seconds and saves two marks.',
  r'Change $13$ to base two.', r'The remainders are 1, 0, 1, 1. Read upwards: $1101_{two}$.'),
 ('From one strange base to another: pass through ten', r'To change $132_{four}$ to base six, don\'t jump directly. Go to base ten first, like changing a bus at a junction.',
  eq((r'132_{four} = 1 \times 16 + 3 \times 4 + 2 = 30_{ten}', 'first bus'), (r'30 \div 6 = 5 \text{ remainder } 0,\quad 5 \div 6 = 0 \text{ remainder } 5', 'second bus'), (r'132_{four} = 50_{six}', '')),
  r'Change $21_{three}$ to base two.', r'$21_{three} = 7_{ten} = 111_{two}$.'),
 ('A shortcut between base 2 and base 8', r'Eight is $2^3$. So <b>three</b> binary digits make <b>one</b> octal digit. Group the digits in threes <b>from the right</b>.',
  eq((r'1101011_{two} \to 1 \quad 101 \quad 011', 'group in threes from the right'), (r'1 \to 1,\quad 101 \to 5,\quad 011 \to 3', ''), (r'= 153_{eight}', '')),
  r'In the same way, base 2 and base 4 use groups of <b>two</b>, because $4 = 2^2$. And base 3 and base 9 use groups of two, because $9 = 3^2$.',
  r'Change $52_{eight}$ to base two.', r'5 is 101, and 2 is 010. So it is $101010_{two}$.'),
 ('Fractions in other bases', 'After the point, the powers become negative. The first place is one over the base. The second is one over the base squared.',
  eq((r'0.11_{two} = 1 \times 2^{-1} + 1 \times 2^{-2}', ''), (r'= \frac{1}{2} + \frac{1}{4} = \frac{3}{4} = 0.75', '')),
  'To go back from base ten, <b>multiply</b> by the new base. Take the whole number each time, and read <b>downwards</b>.',
  table(['Change 0.375 to base two', 'Whole number'], [(r'$0.375 \times 2 = 0.75$', '0'), (r'$0.75 \times 2 = 1.5$', '1'), (r'$0.5 \times 2 = 1.0$', '1')]),
  eq((r'0.375_{ten} = 0.011_{two}', 'read downwards: 0, 1, 1')),
  r'Change $0.4_{five}$ to a fraction in base ten.', r'$4 \times 5^{-1} = \frac{4}{5}$.')]),
('Working in other bases', [
 ('Addition', r'Add as usual. But when you reach the base, make a bag and carry it. In base five, $4 + 3 = 7$. That is one bag of five and 2 left. So write 2 and carry 1.',
  eq((r'234_{five} + 143_{five}', ''), (r'4 + 3 = 7 = 1 \times 5 + 2', 'write 2, carry 1'), (r'3 + 4 + 1 = 8 = 1 \times 5 + 3', 'write 3, carry 1'), (r'2 + 1 + 1 = 4', 'write 4'), (r'= 432_{five}', '')),
  r'Find $101_{two} + 11_{two}$.', r'$1000_{two}$. Check: $5 + 3 = 8$.'),
 ('Subtraction', 'When you borrow, you don\'t borrow ten. You borrow <b>the base</b>. This is the mistake that costs the most marks.',
  eq((r'412_{six} - 145_{six}', ''), (r'2 - 5: \text{ borrow } 6,\quad 2 + 6 - 5 = 3', 'we borrowed six, not ten'), (r'0 - 4: \text{ borrow } 6,\quad 0 + 6 - 4 = 2', '1 became 0 after we borrowed from it'), (r'3 - 1 = 2', '4 became 3'), (r'= 223_{six}', '')),
  r'Find $32_{four} - 13_{four}$.', r'$13_{four}$. Check: $14 - 7 = 7$, and $13_{four} = 7$.'),
 ('Multiplication', 'Multiply as usual, then change every answer to bags of the base.',
  eq((r'23_{four} \times 3_{four}', ''), (r'3 \times 3 = 9 = 2 \times 4 + 1', 'write 1, carry 2'), (r'2 \times 3 + 2 = 8 = 2 \times 4 + 0', 'write 20'), (r'= 201_{four}', '')),
  r'If you fear this, change both numbers to base ten, multiply, then change the answer back. $23_{four} = 11$, and $11 \times 3 = 33 = 201_{four}$.',
  r'Find $12_{three} \times 2_{three}$.', r'$5 \times 2 = 10 = 101_{three}$.'),
 ('Division', 'The safest way is to pass through base ten.',
  eq((r'1100_{two} \div 11_{two}', ''), (r'= 12 \div 3 = 4', 'in base ten'), (r'= 100_{two}', 'back to base two')),
  r'Find $44_{five} \div 3_{five}$.', r'$24 \div 3 = 8 = 13_{five}$.')]),
('Finding an unknown base', [
 ('When the base is a letter', 'Write each side in powers of the letter. You will get an ordinary equation. Solve it, then <b>reject</b> any answer that makes no sense.',
  eq((r'35_x = 23_{ten}', 'find x'), (r'3x + 5 = 23', ''), (r'3x = 18', ''), (r'x = 6', 'check: 5 is less than 6, so it is allowed')),
  'With three digits, you will get a quadratic equation:', eq((r'132_x = 42_{ten}', ''), (r'x^2 + 3x + 2 = 42', ''), (r'x^2 + 3x - 40 = 0', ''), (r'(x + 8)(x - 5) = 0', ''), (r'x = 5 \text{ or } x = -8', 'a base cannot be negative, so x = 5')),
  'Remember two laws. A base cannot be negative, and it must be bigger than every digit in the number.',
  r'If $24_y = 16_{ten}$, find y.', r'$2y + 4 = 16$, so $y = 6$.')]),
('Modular arithmetic', [
 ('The clock that never stops', r'It is 10 o\'clock now. What will the time be after 5 hours? You say 3 o\'clock, not 15. You threw away 12. That is <b>modular arithmetic</b>: divide, and keep only the <b>remainder</b>.',
  eq((r'15 \div 12 = 1 \text{ remainder } 3', ''), (r'15 = 3 \text{ (mod 12)}', 'we say "15 is 3, mod 12"')),
  r'Some books write ≡ and not =. So $15 \equiv 3 \text{ (mod 12)}$ means the same thing.', r'In mod 7, the only numbers are 0, 1, 2, 3, 4, 5 and 6. The days of the week are mod 7.',
  r'Find $23 \text{ (mod 5)}$.', r'$23 = 4 \times 5 + 3$. So it is {3}.'),
 ('Adding, subtracting and multiplying in mod', 'Do the work first, then divide by the mod and keep the remainder.',
  eq((r'5 + 6 = 11 = 4 \text{ (mod 7)}', ''), (r'5 \times 6 = 30 = 2 \text{ (mod 7)}', r'because 30 = 4 × 7 + 2')),
  'If the answer is negative, <b>keep adding</b> the mod until it is 0 or more.', eq((r'3 - 5 = -2', ''), (r'-2 + 7 = 5 \text{ (mod 7)}', '')),
  r'Find $-10 \text{ (mod 6)}$.', r'$-10 + 6 = -4$, then $-4 + 6 = 2$. So it is {2}.'),
 ('Equations in mod', r'In $3x = 2 \text{ (mod 5)}$, you can\'t just divide. But x can only be 0, 1, 2, 3 or 4. So try them.',
  table(['x', r'$3x$', 'mod 5'], [('0', '0', '0'), ('1', '3', '3'), ('2', '6', '1'), ('3', '9', '4'), ('4', '12', '{2}')]),
  r'So $x = 4$. In an exam, try the four options. It is faster.',
  r'Solve $2x = 1 \text{ (mod 3)}$.', r'Try $x = 2$: $4 = 1 \text{ (mod 3)}$. So {x = 2}.')])]
WORK = [
 (r'Convert $1011101_{two}$ to base ten.', [r'There are seven digits, so the powers run from 6 down to 0.', eq((r'1 \times 64 + 0 \times 32 + 1 \times 16 + 1 \times 8 + 1 \times 4 + 0 \times 2 + 1', '')), r'Add: $64 + 16 + 8 + 4 + 1$.'], r'$93$'),
 (r'Convert $250$ to base eight.', [eq((r'250 \div 8 = 31 \text{ r } 2', ''), (r'31 \div 8 = 3 \text{ r } 7', ''), (r'3 \div 8 = 0 \text{ r } 3', '')), 'Read the remainders upwards: 3, 7, 2.', r'Check: $3 \times 64 + 7 \times 8 + 2 = 192 + 56 + 2 = 250$.'], r'$372_{eight}$'),
 (r'Convert $10.11_{two}$ to base ten.', ['Before the point, the powers are 1 and 0. After it, they are −1 and −2.', eq((r'1 \times 2 + 0 \times 1 + 1 \times \frac{1}{2} + 1 \times \frac{1}{4}', '')), r'$2 + 0.5 + 0.25$'], r'$2.75$'),
 (r'Evaluate $1011_{two} + 1101_{two} - 111_{two}$.', [r'In base two, $1 + 1 = 10$. Write 0 and carry 1.', eq((r'1011 + 1101 = 11000', 'check: 11 + 13 = 24'), (r'11000 - 111 = 10001', 'check: 24 − 7 = 17'))], r'$10001_{two}$'),
 (r'Find $(101_{two})^2$, and leave the answer in base two.', [r'$101_{two} = 5$, and $5^2 = 25$.', r'$25 = 16 + 8 + 1$, so put a 1 in the places for 16, 8 and 1.'], r'$11001_{two}$'),
 (r'If $2x5_{six} = 89_{ten}$, find the digit x.', ['Here the base is known, and a <b>digit</b> is missing. Write it in powers of 6.', eq((r'2 \times 36 + 6x + 5 = 89', ''), (r'77 + 6x = 89', ''), (r'6x = 12', '')), 'The digit must be less than 6, and 2 is fine.'], r'$x = 2$'),
 (r'If $55_x + 52_x = 77_{ten}$, find x.', ['Change both numbers to powers of x.', eq((r'(5x + 5) + (5x + 2) = 77', ''), (r'10x + 7 = 77', ''), (r'x = 7', '')), 'The biggest digit is 5, and 7 is more than 5. So it is allowed.'], r'$x = 7$'),
 (r'If $124_x = 232_{four}$, find x.', [r'First, $232_{four} = 2 \times 16 + 3 \times 4 + 2 = 46$.', eq((r'x^2 + 2x + 4 = 46', ''), (r'x^2 + 2x - 42 = 0', '')), r'Does it factorise? We need two numbers that multiply to give −42 and add to give 2. There are none. So look again: $x = \sqrt{43} - 1$, which is about 5.6. A base must be a whole number.', 'So <b>no such base exists</b>. A good mathematician is not afraid to say so. In an exam, go back and check if you copied the question correctly.'], 'There is no whole-number base.'),
 (r'Solve for x and y: $32_x + 21_y = 24_{ten}$ and $32_x - 21_y = 10_{ten}$.', ['Write them in powers.', eq((r'(3x + 2) + (2y + 1) = 24 \quad \to \quad 3x + 2y = 21', ''), (r'(3x + 2) - (2y + 1) = 10 \quad \to \quad 3x - 2y = 9', '')), r'Add the two: $6x = 30$, so $x = 5$.', r'Put it back: $15 + 2y = 21$, so $y = 3$.', r'Check the digits: $32_5$ is fine, and $21_3$ is fine.'], r'$x = 5,\ y = 3$'),
 (r'Today is Friday. What day will it be after 100 days?', ['The week repeats after 7 days, so this is mod 7.', eq((r'100 = 14 \times 7 + 2', 'the remainder is 2')), 'Fourteen full weeks bring us back to Friday. Then we count 2 more days.'], 'Sunday'),
 (r'Find the remainder when $7^{50}$ is divided by 5.', [r'Nobody will calculate $7^{50}$. Work in mod 5: $7 = 2$.', eq((r'2^1 = 2,\quad 2^2 = 4,\quad 2^3 = 8 = 3,\quad 2^4 = 16 = 1', 'mod 5')), r'The pattern is 2, 4, 3, 1, and it repeats after every 4. Now $50 = 12 \times 4 + 2$.', 'So we take the second one in the pattern: 4.'], '4')]
EX = len(WORK)
BODY = (
 sec('Think about eggs', 'You have 23 eggs, and you want to pack them. If each crate holds <b>ten</b>, you fill 2 crates and 3 eggs are left. You write <b>23</b>.',
  'Now your friend brings small crates that hold only <b>five</b>. He fills 4 crates, and 3 eggs are left. He writes <b>43</b>. Who is right? Both of them! The eggs are the same. Only the size of the crate has changed.',
  eq((r'23_{ten} = 43_{five}', 'the same eggs, in different crates')), 'The small word at the bottom tells you the size of the crate. That size is the <b>base</b>.',
  turn('You have 17 eggs and crates of six. How will you write the number?', r'2 full crates, and 5 eggs are left. So $17_{ten} = 25_{six}$.'))
 + sec('Why should you care?', 'Your phone uses base two. Inside it, there are billions of tiny switches, and each one is either on (1) or off (0). Every song, every picture and every message is a long line of 1s and 0s. So this topic is not only for JAMB. It is the language of computers.')
 + sec(f'{count(IDEAS)} lessons', 'Take a pen. Read one lesson, answer the question under it, then go to the next.', rules(IDEAS), id='ideas')
 + sec(f'{EX} worked examples', 'They begin gently and become harder. Cover the steps, try each one on paper, then compare.', work(WORK), id='examples')
 + sec('Mistakes that steal your marks', table(['Mistake', 'Correct it'], [('Starting the powers from 1', 'The last digit always has power {0}.'), ('Reading the remainders downwards', 'Read them {upwards}. Only fractions are read downwards.'), ('Borrowing 10 in base six', 'Borrow {6}.'), ('Writing a digit that is too big', 'In base 5, you will never see a {5}.'), ('Keeping a negative base', '{Reject} it.'), (r'Saying $-3 = 3$ in mod 7', r'$-3 + 7 = 4$.')]))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['To do this', 'Remember'], [('any base to base ten', 'multiply by the powers, and add'), ('base ten to any base', 'divide, and read the remainders upwards'), ('base to base', 'pass through ten'), ('base 2 to base 8', 'group in threes from the right'), ('a fraction to base ten', 'negative powers'), ('a fraction from base ten', 'multiply, and read downwards'), ('an unknown base', 'make an equation, then reject the bad answer'), ('mod', 'keep the remainder'), ('a negative number in mod', 'keep adding the mod')], 'sum')))
B = lambda s, b: int(s, b)
def to(n, b):
    o = ''
    while n: n, r = divmod(n, b); o = str(r) + o
    return o or '0'
_q = asker(301)
def q(s, right, others, why, ok): return _q(s, right, others, why, ok)
T = lambda *x: [f'${i}$' for i in x]
LEVELS = {
'Easy': [
 q(r'Which digits are used in base five?', '0, 1, 2, 3, 4', ['1, 2, 3, 4, 5', '0, 1, 2, 3, 4, 5', '1, 2, 3, 4'], 'The biggest digit is always one less than the base, and 0 is always there.', True),
 q(r'Convert $110_{two}$ to base ten.', '$6$', T(5, 7, 12), r'$1 \times 4 + 1 \times 2 + 0 = 6$.', B('110', 2) == 6),
 q(r'Convert $23_{four}$ to base ten.', '$11$', T(14, 23, 9), r'$2 \times 4 + 3 = 11$.', B('23', 4) == 11),
 q(r'Convert $14_{ten}$ to base two.', '$1110_{two}$', T('1100_{two}', '1010_{two}', '1111_{two}'), r'$14 = 8 + 4 + 2$, so the places for 8, 4 and 2 have a 1.', to(14, 2) == '1110'),
 q(r'Convert $38_{ten}$ to base five.', '$123_{five}$', T('321_{five}', '132_{five}', '113_{five}'), [r'$38 \div 5 = 7$ remainder 3', r'$7 \div 5 = 1$ remainder 2', r'$1 \div 5 = 0$ remainder 1', 'Read upwards: 1, 2, 3.'], to(38, 5) == '123'),
 q(r'Which number cannot be in base six?', r'$462_6$', T('451_6', '305_6', '555_6'), 'Base six uses only 0 to 5. There is a 6 in this one.', True),
 q(r'Evaluate $101_{two} + 10_{two}$.', '$111_{two}$', T('101_{two}', '110_{two}', '1001_{two}'), r'$5 + 2 = 7$, and $7 = 111_{two}$.', to(5 + 2, 2) == '111'),
 q(r'Evaluate $24_{five} + 12_{five}$.', '$41_{five}$', T('36_{five}', '31_{five}', '42_{five}'), [r'$4 + 2 = 6 = 1 \times 5 + 1$. Write 1, carry 1.', r'$2 + 1 + 1 = 4$.'], to(B('24', 5) + B('12', 5), 5) == '41'),
 q(r'Find $17 \text{ (mod 5)}$.', '$2$', T(3, 5, 12), r'$17 = 3 \times 5 + 2$. Keep the remainder.', 17 % 5 == 2),
 q(r'Find $6 + 5 \text{ (mod 8)}$.', '$3$', T(11, 2, 5), r'$11 = 8 + 3$.', 11 % 8 == 3),
 q(r'What is the value of the digit 3 in $325_{six}$, in base ten?', '$108$', T(18, 300, 36), r'The 3 is in the place of $6^2 = 36$. So it is $3 \times 36 = 108$.', 3 * 36 == 108),
 q(r'Convert $0.1_{two}$ to base ten.', r'$0.5$', T('0.1', '0.2', '0.25'), r'$1 \times 2^{-1} = \frac{1}{2}$.', True),
 q(r'If $12_x = 7_{ten}$, find x.', '$5$', T(6, 7, 3), r'$x + 2 = 7$, so $x = 5$.', B('12', 5) == 7),
 q(r'It is 9 o\'clock. What will a 12-hour clock show after 7 hours?', '4 o\'clock', ['16 o\'clock', '2 o\'clock', '5 o\'clock'], r'$9 + 7 = 16$, and $16 - 12 = 4$.', 16 % 12 == 4),
 q(r'Convert $100_{eight}$ to base ten.', '$64$', T(8, 100, 80), r'$1 \times 8^2 = 64$.', B('100', 8) == 64),
],
'Medium': [
 q(r'Convert $2143_{five}$ to base ten.', '$298$', T(288, 303, 198), r'$2 \times 125 + 1 \times 25 + 4 \times 5 + 3 = 250 + 25 + 20 + 3 = 298$.', B('2143', 5) == 298),
 q(r'Convert $121_{three}$ to base two.', '$10000_{two}$', T('1111_{two}', '10001_{two}', '1000_{two}'), [r'$121_{three} = 9 + 6 + 1 = 16$', r'$16 = 2^4 = 10000_{two}$'], to(B('121', 3), 2) == '10000'),
 q(r'Evaluate $432_{five} - 244_{five}$.', '$133_{five}$', T('188_{five}', '143_{five}', '233_{five}'), ['Borrow 5, not 10.', r'$2 + 5 - 4 = 3$', r'The 3 is now 2: $2 + 5 - 4 = 3$', r'The 4 is now 3: $3 - 2 = 1$'], to(B('432', 5) - B('244', 5), 5) == '133'),
 q(r'Evaluate $110_{two} \times 101_{two}$.', '$11110_{two}$', T('11010_{two}', '10110_{two}', '11100_{two}'), r'$6 \times 5 = 30$, and $30 = 16 + 8 + 4 + 2 = 11110_{two}$.', to(30, 2) == '11110'),
 q(r'If $43_x = 31_{ten}$, find x.', '$7$', T(6, 8, 9), r'$4x + 3 = 31$, so $4x = 28$ and $x = 7$.', B('43', 7) == 31),
 q(r'If $125_x = 50_{ten}$, find x.', 'There is no such whole-number base', ['$5$', '$7$', '$6$'], [r'$x^2 + 2x + 5 = 50$, so $x^2 + 2x - 45 = 0$.', r'Try $x = 6$: $36 + 12 - 45 = 3$. Too big.', r'Try $x = 5$: $25 + 10 - 45 = -10$. Too small.', 'No whole number works. Always test your answer!'], all(x * x + 2 * x + 5 != 50 for x in range(2, 40))),
 q(r'If $134_x = 44_{ten}$, find x.', '$5$', T(6, 7, 8), [r'$x^2 + 3x + 4 = 44$', r'$x^2 + 3x - 40 = 0$', r'$(x + 8)(x - 5) = 0$', r'A base can\'t be negative, so $x = 5$.'], B('134', 5) == 44),
 q(r'Convert $1101110_{two}$ to base eight.', '$156_{eight}$', T('651_{eight}', '334_{eight}', '146_{eight}'), ['Group in threes from the right: 1, 101, 110.', '1 is 1, 101 is 5, and 110 is 6.'], to(B('1101110', 2), 8) == '156'),
 q(r'Convert $11.01_{two}$ to base ten.', '$3.25$', T('3.5', '3.1', '2.25'), r'$2 + 1 + 0 \times \frac{1}{2} + 1 \times \frac{1}{4} = 3.25$.', 2 + 1 + .25 == 3.25),
 q(r'Convert $0.625_{ten}$ to base two.', '$0.101_{two}$', T('0.110_{two}', '0.011_{two}', '0.111_{two}'), [r'$0.625 \times 2 = 1.25$: take 1', r'$0.25 \times 2 = 0.5$: take 0', r'$0.5 \times 2 = 1.0$: take 1', 'Read downwards: 1, 0, 1.'], .5 + .125 == .625),
 q(r'Solve $4x = 3 \text{ (mod 5)}$.', '$2$', T(3, 4, 1), r'Try 2: $4 \times 2 = 8$, and $8 = 3 \text{ (mod 5)}$.', 8 % 5 == 3),
 q(r'Find $4 - 9 \text{ (mod 7)}$.', '$2$', T(-5, 5, 3), r'$4 - 9 = -5$. Add 7: $-5 + 7 = 2$.', (4 - 9) % 7 == 2),
 q(r'Today is Wednesday. What day will it be after 45 days?', 'Saturday', ['Friday', 'Sunday', 'Thursday'], r'$45 = 6 \times 7 + 3$. Three days after Wednesday is Saturday.', 45 % 7 == 3),
 q(r'Evaluate $(23_{four})^2$ in base four.', '$1321_{four}$', T('1231_{four}', '1311_{four}', '1121_{four}'), [r'$23_{four} = 11$', r'$11^2 = 121$', r'$121 = 1 \times 64 + 3 \times 16 + 2 \times 4 + 1$'], to(121, 4) == '1321'),
 q(r'If $32_x = 26_{ten}$, what is $23_x$ in base ten?', '$19$', T(23, 27, 21), [r'$3x + 2 = 26$, so $x = 8$', r'$23_{eight} = 2 \times 8 + 3 = 19$'], B('32', 8) == 26 and B('23', 8) == 19),
],
'Hard': [
 q(r'If $44_x + 35_x = 65_{ten}$, find x.', '$8$', T(6, 7, 9), [r'$(4x + 4) + (3x + 5) = 65$', r'$7x + 9 = 65$', r'$x = 8$. The biggest digit is 5, so 8 is allowed.'], B('44', 8) + B('35', 8) == 65),
 q(r'If $24_x \times 2 = 103_x$, find x.', '$5$', T(6, 7, 8), [r'Use powers of x: $2(2x + 4) = x^2 + 3$', r'$x^2 - 4x - 5 = 0$', r'$(x - 5)(x + 1) = 0$, so $x = 5$', r'Check: $24_{five} = 14$, and $103_{five} = 28$.'], B('24', 5) * 2 == B('103', 5)),
 q(r'$32_x = 25_y$ and $x + y = 16$. Find x and y.', r'$x = 7,\ y = 9$', T(r'x = 9,\ y = 7', r'x = 8,\ y = 8', r'x = 6,\ y = 10'), [r'$3x + 2 = 2y + 5$, so $3x - 2y = 3$', r'Put $y = 16 - x$: $3x - 32 + 2x = 3$', r'$5x = 35$, so $x = 7$ and $y = 9$', r'Check: $32_7 = 23$ and $25_9 = 23$.'], B('32', 7) == B('25', 9)),
 q(r'If $2_9 \times (Y3)_9 = 3_5 \times (Y3)_5$, find the digit Y.', '$1$', T(2, 3, 4), [r'$(Y3)_9 = 9Y + 3$ and $(Y3)_5 = 5Y + 3$', r'$2(9Y + 3) = 3(5Y + 3)$', r'$18Y + 6 = 15Y + 9$, so $Y = 1$', r'Check: $2 \times 12 = 24$ and $3 \times 8 = 24$.'], 2 * (9 + 3) == 3 * (5 + 3)),
 q(r'Solve for x and y: $23_x + 31_y = 30_{ten}$ and $23_x - 31_y = 4_{ten}$.', r'$x = 7,\ y = 4$', T(r'x = 5,\ y = 6', r'x = 7,\ y = 5', r'x = 6,\ y = 4'), [r'Add the two equations: $2 \times 23_x = 34$, so $23_x = 17$', r'$2x + 3 = 17$, so $x = 7$', r'$31_y = 30 - 17 = 13$', r'$3y + 1 = 13$, so $y = 4$. The digits of $31_4$ are allowed.'], B('23', 7) + B('31', 4) == 30 and B('23', 7) - B('31', 4) == 4),
 q(r'A number has the digits $ab$ in base 7 and $ba$ in base 4, and a is not 0. What is the number in base ten?', '$9$', T(12, 15, 18), [r'In base 7, it is $7a + b$. In base 4, it is $4b + a$.', r'$7a + b = 4b + a$, so $6a = 3b$ and $b = 2a$', r'In base 4, no digit is bigger than 3. So $a = 1$ and $b = 2$.', r'$12_7 = 9$. Check: $21_4 = 9$.'], [7 * a + b for a in range(1, 4) for b in range(4) if 7 * a + b == 4 * b + a] == [9]),
 q(r'Find the remainder when $3^{100}$ is divided by 7.', '$4$', T(1, 2, 6), [r'Write the powers of 3 in mod 7: 3, 2, 6, 4, 5, 1.', 'The pattern repeats after every 6.', r'$100 = 16 \times 6 + 4$', 'The fourth one in the pattern is 4.'], pow(3, 100, 7) == 4),
 q(r'What is the last digit of $7^{2027}$?', '$3$', T(7, 9, 1), ['The last digit is the number in mod 10.', 'The pattern is 7, 9, 3, 1, and it repeats after every 4.', r'$2027 = 506 \times 4 + 3$', 'Take the third one: 3.'], pow(7, 2027, 10) == 3),
 q(r'Convert $0.2_{ten}$ to base two.', 'The digits never end: 0.0011 0011 …', [r'It is exactly $0.0011_{two}$', r'It is exactly $0.01_{two}$', r'It is exactly $0.1_{two}$'], [r'$0.2 \times 2 = 0.4$: take 0', r'$0.4 \times 2 = 0.8$: take 0', r'$0.8 \times 2 = 1.6$: take 1', r'$0.6 \times 2 = 1.2$: take 1. What is left is 0.2, so we are back at the beginning.', 'It repeats for ever. This is why a computer can make tiny mistakes with money.'], True),
 q(r'In what base is $4 \times 5 = 32$?', 'base 6', ['base 7', 'base 8', 'base 9'], [r'In base ten, $4 \times 5 = 20$.', r'$32_x = 3x + 2 = 20$', r'$3x = 18$, so $x = 6$.'], B('32', 6) == 20),
 q(r'Simplify $\frac{1101_{two} \times 11_{two}}{1001_{two}}$, and give the answer in base ten.', r'$4\frac{1}{3}$', T(r'3\frac{1}{3}', r'4\frac{2}{3}', '5'), [r'$1101 = 13$, $11 = 3$ and $1001 = 9$', r'$\frac{13 \times 3}{9} = \frac{39}{9} = \frac{13}{3}$', r'$= 4\frac{1}{3}$'], 13 * 3 * 3 == 13 * 9),
 q(r'$144_x$ is a perfect square in every base bigger than 4. Why?', r'because $144_x = (x + 2)^2$', [r'because $144_x = 12 \times 12$ in base ten only', r'because $144_x = (x + 4)^2$', 'because x is always even'], [r'$144_x = x^2 + 4x + 4$', r'This factorises to $(x + 2)^2$.', r'So $144_x = 12_x \times 12_x$ in every base that allows the digit 4.'], all(B('144', x) == (x + 2) ** 2 for x in range(5, 11))),
 q(r'Find the smallest positive x for which $5x = 4 \text{ (mod 7)}$ and $x = 1 \text{ (mod 3)}$.', '$19$', T(5, 12, 26), [r'First equation: $5 \times 5 = 25 = 4 \text{ (mod 7)}$. So x can be 5, 12, 19, 26 and so on.', 'Second equation: x must leave 1 when we divide it by 3.', '5 leaves 2. 12 leaves 0. 19 leaves 1.', 'So the smallest is 19.'], next(x for x in range(1, 99) if 5 * x % 7 == 4 and x % 3 == 1) == 19),
 q(r'Find x if $41_x = 2 \times 16_x - 3$.', 'There is no such base', ['$4$', '$8$', '$7$'], [r'$4x + 1 = 2(x + 6) - 3$', r'$4x + 1 = 2x + 9$, so $x = 4$', r'Now look at $16_x$. It has a 6, so the base must be more than 6. We must reject 4.', 'This is the real trap: the algebra is correct, but the answer is not allowed.'], all(4 * x + 1 != 2 * (x + 6) - 3 for x in range(7, 99))),
 q(r'What is the largest four-digit number in base five, written in base ten?', '$624$', T(625, 4444, 999), [r'The largest digit in base five is 4, so the number is $4444_{five}$.', r'The next number is $10000_{five} = 5^4 = 625$.', r'So $4444_{five} = 625 - 1 = 624$.'], B('4444', 5) == 624),
]}
