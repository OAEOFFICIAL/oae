r"""Base two. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, S, big, body, head, hero, maker, scr
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Base two', 'base-two', 'Base two: binary numbers, changing bases, adding, subtracting and multiplying', 'Binary numbers: what they mean, changing to and from base ten, adding, subtracting, multiplying, and how computers use them', 'Your phone plays music, sends pictures and knows your name. But inside, it knows only <b>two</b> digits: 0 and 1. Let us learn its language.', 'Collecting data', 'collecting-data')
HERO = hero('Six lamps. Tap them to switch them on and off. Each one has its own value.', '<div id="bb"></div>' + big('bt', 'bw') + '<div class="sw"><button type="button" id="ba" class="go1">Add 1</button><button type="button" id="bz">Switch all off</button></div>', '#bb{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin-top:14px;max-width:460px}#bb button{border:2px solid var(--ink);border-radius:10px;background:#e9efe9;padding:10px 0;font:800 clamp(1.3rem,6.5vw,2rem)/1.1 Archivo,sans-serif;color:#5f6b61;min-height:76px;transition:background .2s}#bb small{display:block;font-size:14px;font-weight:700;margin-top:4px}#bb [aria-pressed=true]{background:var(--gold);color:var(--ink);box-shadow:0 0 0 4px #ffc62b55}', 'clamp(2.6rem,13vw,5.6rem)')
SCRIPT = scr(r'''let n=13;const V=[32,16,8,4,2,1];V.forEach(v=>{const b=document.createElement('button');b.type='button';b.onclick=()=>{n^=v;go()};$('bb').append(b)});
const go=()=>{[...$('bb').children].forEach((b,i)=>{const o=!!(n&V[i]);b.setAttribute('aria-pressed',o);b.innerHTML=(o?1:0)+'<small>'+V[i]+'</small>'});const on=V.filter(v=>n&v);$('bt').textContent=n.toString(2)+' in base two = '+n;$('bw').textContent=!n?'All the lamps are off: 0.':on.length===1?'Only one lamp is on, and its value is '+n+'.':'Add the values of the lamps that are on: '+on.join(' + ')+' = '+n+'.'};$('ba').onclick=()=>{n=(n+1)%64;go()};$('bz').onclick=()=>{n=0;go()};go();''')
b = lambda n: f'${bin(n)[2:]}_2$'
IDEAS = [('The idea', [
 ('Why do we count in tens?', 'You have ten fingers. So people made ten digits: 0 to 9. When you pass 9, the digits finish, and you move to a new place: 10. This is <b>base ten</b>.', 'In base ten, each place is 10 times the one on its right:', eq((r'352 = 3 \times 100 + 5 \times 10 + 2 \times 1', '')), 'A computer has no fingers. It has very small switches, and each one is either <b>off</b> (0) or <b>on</b> (1). So it counts in <b>base two</b>. We also call it <b>binary</b>.', 'Which digits can we use in base two?', 'Only 0 and 1. Each one is called a <b>bit</b>.'),
 ('The places in base two', 'In base two, each place is <b>2</b> times the one on its right.', table(['32', '16', '8', '4', '2', '1'], [('', '', '1', '1', '0', '1')]), r'So $1101_2$ has one 8, one 4, no 2, and one 1. It is 8 + 4 + 1 = 13. We write a small 2 to show the base.', ex([('w', r'$1101_2$ is "one thousand, one hundred and one".'), ('r', r'We say "one, one, zero, one, base two". It is only 13!')]), r'What is $110_2$ in base ten?', '4 + 2 = 6'),
 ('Counting', table(['Base ten', 'Base two'], [(str(i), bin(i)[2:]) for i in range(9)]), 'Look at the last digit: 0, 1, 0, 1. So an <b>even</b> number ends in 0, and an <b>odd</b> number ends in 1.', 'What comes after 111 in base two?', '1000, because 7 + 1 = 8')]),
('Changing bases', [
 ('From base two to base ten', steps([('Write the values above the digits,', 'from the right: 1, 2, 4, 8, 16, …'), ('Keep only the ones that have 1 under them.', ''), ('Add.', '')]), eq((r'10110_2 = 16 + 4 + 2 = 22', '')), r'Change $10011_2$ to base ten.', '16 + 2 + 1 = 19'),
 ('From base ten to base two', 'Divide by 2 again and again, and write the <b>remainders</b>. Stop when you reach 0. Then read the remainders from the <b>bottom to the top</b>.', table(['Divide', 'Answer', 'Remainder'], [('13 ÷ 2', '6', '1'), ('6 ÷ 2', '3', '0'), ('3 ÷ 2', '1', '1'), ('1 ÷ 2', '0', '1')]), eq((r'13 = 1101_2', 'from the bottom: 1, 1, 0, 1')), ex([('w', r'Reading from the top: $1011_2$, which is 11'), ('r', r'Reading from the bottom: $1101_2$, which is 13')]), 'Another way: take the biggest value that can enter. 13 = 8 + 4 + 1.', 'Change 20 to base two.', '16 + 4: $10100_2$')]),
('Working in base two', [
 ('Adding', 'There are only four things to know:', eq((r'0 + 0 = 0,\quad 0 + 1 = 1', ''), (r'1 + 1 = 10', 'write 0, and carry 1'), (r'1 + 1 + 1 = 11', 'write 1, and carry 1')), r'For $1011_2 + 110_2$, start from the right:', table(['', '', '', '', ''], [('', '1', '0', '1', '1'), ('+', '', '1', '1', '0'), ('{1}', '{0}', '{0}', '{0}', '{1}')]), eq((r'1011_2 + 110_2 = 10001_2', 'check: 11 + 6 = 17')), r'Find $101_2 + 11_2$.', r'$1000_2$. Check: 5 + 3 = 8.'),
 ('Subtracting', 'When you borrow in base ten, you get 10. In base two, you borrow a <b>two</b>.', eq((r'10 - 1 = 1', 'in base two: 2 − 1 = 1'), (r'1100_2 - 101_2 = 111_2', 'check: 12 − 5 = 7')), 'If subtraction troubles you, add back to check: 111 + 101 = 1100.', r'Find $1000_2 - 1_2$.', r'$111_2$. Check: 8 − 1 = 7.'),
 ('Multiplying', 'This is the sweetest one. You multiply only by 0 or 1! So copy the number, or write nothing. Then add.', eq((r'1011_2 \times 101_2', '11 × 5'), (r'= 1011 + 101100', 'the second one is moved 2 places'), (r'= 110111_2', 'check: 32 + 16 + 4 + 2 + 1 = 55')), 'To multiply by 2, just write one <b>0</b> at the end, as we do for 10 in base ten.', r'Find $111_2 \times 10_2$.', r'$1110_2$. Check: 7 × 2 = 14.'),
 ('Dividing', 'Do long division as you always do. At each step, ask only one question: can it enter, yes (1) or no (0)?', eq((r'1111_2 \div 11_2 = 101_2', 'check: 15 ÷ 3 = 5')), 'If you are lost, change the two numbers to base ten, divide, and change the answer back.', r'Find $1100_2 \div 100_2$.', r'$11_2$. Check: 12 ÷ 4 = 3.')]),
('Beyond', [
 ('Bits, bytes and phones', '8 bits together make one <b>byte</b>. One byte can hold the numbers from 0 to 255:', eq((r'11111111_2 = 255', '128 + 64 + 32 + 16 + 8 + 4 + 2 + 1')), 'Every letter has a number too. In the code that most computers use, the capital letter A is 65, which is 01000001. So when you send "HI" to a friend, 16 small switches travel.', 'With 3 bits, how many different numbers can you write?', '2 × 2 × 2 = 8: from 000 to 111, which is 0 to 7'),
 ('Other bases', 'The same idea works for any base. In base 5, the digits are 0 to 4, and the places are 1, 5, 25, 125.', eq((r'243_5 = 2 \times 25 + 4 \times 5 + 3 = 73', '')), 'You will meet all of them in the topic Number bases.', r'Change $32_5$ to base ten.', '15 + 2 = 17')])]
WORK = [
 (r'Change $110101_2$ to base ten.', [eq((r'32 + 16 + 4 + 1', 'the values of the 1s'))], '53'),
 ('Change 45 to base two.', ['45 = 32 + 8 + 4 + 1', 'Under 32, 16, 8, 4, 2, 1 write 1, 0, 1, 1, 0, 1.'], r'$101101_2$'),
 (r'Find $1101_2 + 1011_2 + 11_2$.', [eq((r'1101_2 + 1011_2 = 11000_2', '13 + 11 = 24'), (r'11000_2 + 11_2 = 11011_2', '24 + 3 = 27'))], r'$11011_2$'),
 (r'Find $10010_2 - 1011_2$.', [eq((r'18 - 11 = 7', 'check in base ten')), 'Borrow carefully from the left.'], r'$111_2$'),
 (r'Find $(101_2)^2$.', [eq((r'101_2 \times 101_2 = 101 + 10100 = 11001_2', 'check: 5 × 5 = 25'))], r'$11001_2$'),
 ('What is the largest number that you can write with 6 bits?', [eq((r'111111_2 = 64 - 1 = 63', 'the next number, 1000000, is 64'))], '63')]
EX = len(WORK)
assert 0b110101 == 53 and bin(45)[2:] == '101101' and 0b1101+0b1011+0b11 == 0b11011 and 0b10010-0b1011 == 0b111 and 0b1011*0b101 == 0b110111 and 0b1111//0b11 == 0b101 and ord('A') == 0b01000001
BODY = body(sec('The king and the chessboard', 'They say that a wise man made the game of chess for a king. The king was happy. "Ask for anything!" The man said, "Put 1 grain of rice on the first square of the board, 2 on the second, 4 on the third, and double it for each square."', 'The king laughed. So small a gift! But there are 64 squares. On the last one alone, there would be more than 9 million million million grains. All the rice farms of the world could not pay it. That is the power of <b>doubling</b>: 1, 2, 4, 8, 16. And these are exactly the places of base two.', turn('How many grains are there altogether on the first 4 squares?', '1 + 2 + 4 + 8 = 15, which is 1111 in base two')), IDEAS, WORK,
 [('Reading the remainders from the top', 'Read from the {bottom}.'), ('Using the digit 2 in base two', 'Only {0 and 1}.'), ('1 + 1 = 2, in base two', 'It is {10}.'), ('Borrowing 10 in base two as ten', 'You borrow a {two}.'), ('Starting the values from the left', 'Start from the {right}: 1, 2, 4, 8.'), ('Forgetting the small 2', r'Without it, 101 means one hundred and {one}.')],
 [('digits', '0 and 1'), ('places', '…, 32, 16, 8, 4, 2, 1'), ('to base ten', 'add the values of the 1s'), ('to base two', 'divide by 2, read the remainders upwards'), ('1 + 1', '10'), ('1 + 1 + 1', '11'), ('× 2', 'write a 0 at the end'), ('ends in 0', 'even'), ('ends in 1', 'odd'), ('n bits', '2ⁿ numbers, from 0 to 2ⁿ − 1')])
q = maker(348)
B = lambda *x: [b(i) for i in x]
LEVELS = {
'Easy': [
 q('Which digits do we use in base two?', '0 and 1', ['1 and 2', '0, 1 and 2', '0 to 9'], 'Off and on.', True),
 q(r'Change $101_2$ to base ten.', '5', S(101, 3, 6), '4 + 1.', 0b101 == 5),
 q(r'Change $11_2$ to base ten.', '3', S(11, 2, 4), '2 + 1.', True),
 q('Change 4 to base two.', b(4), B(2, 8, 5), 'One 4, no 2, and no 1.', True),
 q('Change 7 to base two.', b(7), B(6, 5, 15), '4 + 2 + 1.', True),
 q('In base two, 1 + 1 =', b(2), ['$2_2$', b(1), b(3)], 'Write 0, and carry 1.', True),
 q(r'In $1000_2$, what is the value of the 1?', '8', S(4, 1000, 16), 'The places are 8, 4, 2 and 1.', True),
 q('Which number is even?', b(10), B(9, 5, 7), 'It ends in 0.', True),
 q('What is another name for base two?', 'binary', ['decimal', 'percentage', 'standard form'], '"Bi" means two.', True),
 q(r'What comes after $101_2$?', b(6), B(7, 4, 10), '5 and then 6.', True),
 q('In base two, each place is how many times the place on its right?', '2', S(10, 1, 8), '1, 2, 4, 8, …', True),
 q(r'Change $1001_2$ to base ten.', '9', S(5, 10, 17), '8 + 1.', 0b1001 == 9),
 q('How many bits make one byte?', '8', S(2, 10, 16), 'One byte is 8 switches.', True),
 q(r'$100_2 + 11_2 =$', b(7), B(5, 6, 8), '4 + 3 = 7.', True),
 q(r'$11_2 \times 10_2 =$', b(6), B(5, 3, 12), 'Write a 0 at the end: 3 × 2 = 6.', True),
],
'Medium': [
 q(r'Change $10110_2$ to base ten.', '22', S(26, 13, 20), '16 + 4 + 2.', 0b10110 == 22),
 q('Change 20 to base two.', b(20), B(18, 24, 10), '16 + 4.', True),
 q('Change 45 to base two.', b(45), B(43, 53, 37), '32 + 8 + 4 + 1.', True),
 q(r'$1011_2 + 110_2 =$', b(17), B(16, 19, 29), '11 + 6 = 17.', 11+6 == 17),
 q(r'$1100_2 - 101_2 =$', b(7), B(5, 9, 3), '12 − 5 = 7.', True),
 q(r'$1000_2 - 1_2 =$', b(7), B(3, 9, 15), '8 − 1 = 7.', True),
 q(r'$101_2 \times 11_2 =$', b(15), B(13, 8, 11), '5 × 3 = 15.', True),
 q(r'$1111_2 \div 11_2 =$', b(5), B(3, 4, 6), '15 ÷ 3 = 5.', True),
 q('What is the largest number that 4 bits can show?', '15', S(16, 8, 1111), r'$1111_2 = 8 + 4 + 2 + 1$', True),
 q('Which one is the biggest?', b(18), ['17 in base ten', b(15), b(16)], 'They are 18, 17, 15 and 16.', True),
 q(r'$111_2 + 111_2 =$', b(14), B(7, 15, 49), '7 + 7 = 14. Doubling writes a 0 at the end.', True),
 q('How many digits does 32 have in base two?', '6', S(5, 2, 32), '100000.', len(bin(32))-2 == 6),
 q(r'$1101_2 + 1_2 =$', b(14), B(12, 15, 27), '13 + 1 = 14.', True),
 q(r'Find $(11_2)^2$.', b(9), B(6, 5, 12), '3 × 3 = 9.', True),
 q(r'Change $1000001_2$ to base ten.', '65', S(33, 129, 64), '64 + 1. In computers, it is the letter A.', 0b1000001 == 65),
],
'Hard': [
 q(r'$1_2 + 11_2 + 111_2 + 1111_2 =$', b(26), B(25, 30, 24), ['1 + 3 + 7 + 15 = 26', '26 = 16 + 8 + 2'], 1+3+7+15 == 26),
 q(r'If $1x01_2 = 13$, what is the digit x?', '1', ['0', '2', 'either 0 or 1'], ['8 + 4x + 1 = 13', '4x = 4'], 0b1101 == 13),
 q(r'$110_n = 42$ in base ten. Find the base n.', '6', S(2, 7, 5), ['$n^2 + n = 42$', '36 + 6 = 42'], 36+6 == 42),
 q('How many numbers in base two have <b>exactly</b> 5 digits? (The first digit is not 0.)', '16', S(32, 31, 15), ['From 10000 to 11111: 16 to 31.', '31 − 16 + 1 = 16'], sum(len(bin(i))-2 == 5 for i in range(200)) == 16),
 q(r'$10101_2 \times 101_2 =$', b(105), B(101, 107, 85), ['21 × 5 = 105', '105 = 64 + 32 + 8 + 1'], 21*5 == 105),
 q('Every time you write a 0 at the end of a base two number, it is multiplied by 2. What happens if you write a 1 at the end?', 'It is doubled, and then 1 is added.', ['It is doubled.', '1 is added.', 'It is multiplied by 10.'], [r'$101_2 = 5$, and $1011_2 = 11$', '2 × 5 + 1 = 11'], all(int(bin(n)[2:]+'1', 2) == 2*n+1 for n in range(1, 50))),
 q('A number in base two ends in 00. It is always divisible by', '4', S(8, 10, 100), ['The places before the last two are 4, 8, 16, and so on.', 'All of them are multiples of 4.'], True),
 q(r'Find $11011_2 - 1110_2$.', b(13), B(11, 14, 15), ['27 − 14 = 13', '13 = 8 + 4 + 1'], 27-14 == 13),
 q('Five friends switch lamps to send secret numbers. With 5 lamps, how many different messages can they send, if all lamps off is also a message?', '32', S(10, 31, 25), ['Each lamp has 2 ways.', '2 × 2 × 2 × 2 × 2 = 32'], 2**5 == 32),
 q(r'Arrange from the smallest: $1010_2$, $21_3$, 9.', r'$21_3$, 9, $1010_2$', [r'9, $21_3$, $1010_2$', r'$1010_2$, 9, $21_3$', r'$21_3$, $1010_2$, 9'], [r'$1010_2 = 10$', r'$21_3 = 2 \times 3 + 1 = 7$', '7, 9, 10'], 2*3+1 == 7),
 q('You have weights of 1, 2, 4, 8 and 16 kg, one of each. Which weights will balance 21 kg of rice?', '16, 4 and 1', ['16, 2 and 1', '8, 4 and 1', '16 and 8'], [r'$21 = 10101_2$', 'The 1s tell you which weights to take.'], 16+4+1 == 21),
 q('From the last question, what is the heaviest load that you can balance with the five weights?', '31 kg', ['16 kg', '32 kg', '30 kg'], ['1 + 2 + 4 + 8 + 16 = 31', r'It is $11111_2$, and every weight from 1 to 31 is possible.'], sum((1, 2, 4, 8, 16)) == 31),
 q(r'In $11111111_2$, how much is lost if the <b>first</b> 1 on the left is changed to 0?', '128', S(1, 127, 256), ['The places are 128, 64, 32, 16, 8, 4, 2, 1.', 'The first one carries more than all the others together.'], 255-127 == 128),
 q(r'$x_{10}$ is a whole number. In base two it has three 1s and two 0s, and it has 5 digits. What is the <b>smallest</b> that it can be?', '19', S(7, 28, 21), ['The first digit must be 1: 16.', 'Put the other 1s as far to the right as possible: 10011', '16 + 2 + 1'], min(n for n in range(16, 32) if bin(n).count('1') == 3) == 19),
 q('A paper is 0.1 mm thick. You fold it into two 10 times. How thick is it now?', 'about 10 cm', ['1 mm', '2 mm', 'about 1 m'], ['Each fold doubles it: 2¹⁰ = 1 024', '1 024 × 0.1 mm = 102.4 mm', 'Try it! You will not be able to fold an ordinary sheet more than 7 or 8 times.'], 2**10*.1 == 102.4),
]}
