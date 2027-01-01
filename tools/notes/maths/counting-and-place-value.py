r"""Counting and place value, for complete beginners. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, eq, ex, sec, steps, table, turn
from kit import SL, body, nline
NAME, OLD = 'Counting and place value', 'counting-and-place-value'
TITLE = 'Counting and place value for beginners: simple notes, examples and 45 questions'
DESC = 'Learn numbers from zero in very simple English: counting, tens and ones, big numbers up to billions, comparing and rounding. With worked examples and 45 Easy, Medium and Hard questions.'
LEAD = 'This is where mathematics begins. You need nothing before this page. If you can count your fingers, you can start.'
NEXT = '<a href="/quizzes/study-notes/mathematics/the-four-operations/">Next: The four operations</a>'
STYLE = ' for beginners'
HERO = '''<div class="play"><p>Add beads. What happens when you reach ten?</p><div class="ab" id="ab" aria-hidden="true"></div><p class="big2" id="an" aria-live="polite"></p><p class="say" id="aw"></p><div class="sw"><button type="button" class="go1" id="a1">Add 1</button><button type="button" id="a10">Add 10</button><button type="button" id="a0">Start again</button></div></div>''' + SL + '''.top h1{font-size:clamp(2.2rem,10.4vw,4.8rem)}.ab{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:14px;border-bottom:4px solid var(--ink)}.ab div{display:flex;flex-direction:column-reverse;align-items:center;gap:2px;height:170px;position:relative}.ab div::before{content:"";position:absolute;inset:0 auto 0 calc(50% - 2px);width:4px;background:#cfdccf}.ab i{width:44px;height:16px;border-radius:9px;background:var(--gold);border:2px solid #b88608;position:relative}.ab div:nth-child(2) i{background:var(--g);border-color:var(--deep)}.ab div:nth-child(1) i{background:#121712;border-color:#121712}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);let n=7;const O=['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen'],T=['','','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety'],w=v=>v<20?O[v]:v<100?T[v/10|0]+(v%10?'-'+O[v%10]:''):O[v/100|0]+' hundred'+(v%100?' and '+w(v%100):'');
const go=m=>{const d=[n/100|0,(n/10|0)%10,n%10];$('ab').innerHTML=d.map(k=>'<div>'+'<i></i>'.repeat(k)+'</div>').join('');$('an').textContent=n+': '+w(n);$('aw').textContent=m||d[0]+' hundreds, '+d[1]+' tens and '+d[2]+' ones.'};
const add=k=>{const o=n;n=Math.min(999,n+k);go(k===1&&o%10===9&&n>o?'Ten ones became 1 ten. So the ones side is empty, and we write 0.':'')};$('a1').onclick=()=>add(1);$('a10').onclick=()=>add(10);$('a0').onclick=()=>{n=0;go('Nothing is here. We write 0.')};go();
}</script>'''
IDEAS = [('Small numbers', [
 ('Counting', 'To count is to give <b>one</b> number to <b>one</b> thing. Touch each thing only once. The last number that you say is the answer.', table(['Number', 'Word', 'Count'], [('1', 'one', '●'), ('2', 'two', '● ●'), ('3', 'three', '● ● ●'), ('4', 'four', '● ● ● ●'), ('5', 'five', '● ● ● ● ●')]), 'It doesn\'t matter where you begin. Five oranges are five from the left, and five from the right.', 'How many days are in a week?', '7'),
 ('Zero', 'You have 3 sweets. You eat 3. What is left? Nothing. We write nothing as <b>0</b>, and we call it <b>zero</b>.', 'Zero is small, but it has a big job. It keeps an empty place. Without it, 205 would look like 25!', 'There are 4 birds on a tree, and all of them fly away. How many are left?', '0'),
 ('We use only ten digits', 'The <b>digits</b> are 0, 1, 2, 3, 4, 5, 6, 7, 8 and 9. With these ten, we can write every number in the world. It is like the alphabet: 26 letters can write every English word.', 'How many digits are in the number 407?', 'Three: 4, 0 and 7'),
 ('Tens and ones', 'When you have ten ones, tie them together. Now you have <b>1 ten</b>.', table(['Number', 'Tens', 'Ones'], [('10', '1', '0'), ('14', '1', '4'), ('20', '2', '0'), ('37', '3', '7')]), 'So 37 is 3 tens and 7 ones. The 3 doesn\'t mean three. It means <b>thirty</b>.', 'How many tens and ones are in 58?', '5 tens and 8 ones')]),
('Big numbers', [
 ('Place value', 'Each place is <b>ten times</b> bigger than the place on its right.', table(['Thousands', 'Hundreds', 'Tens', 'Ones'], [('1000', '100', '10', '1'), ('4', '0', '7', '2')]), 'The number is 4072. Read it: four thousand and seventy-two.', eq(('4072 = 4000 + 0 + 70 + 2', 'each digit takes the value of its place')), 'There are two different questions. The <b>place</b> of 7 is "tens". The <b>value</b> of 7 is "70". Read the question carefully.', 'What is the value of 6 in 3651?', '600, because 6 is in the hundreds place.'),
 ('Thousands, millions and billions', 'For big numbers, group the digits in <b>threes</b>, from the right. Each group has a name.', table(['Number', 'How to read it'], [('1 000', 'one thousand'), ('1 000 000', 'one million: a thousand thousands'), ('1 000 000 000', 'one billion: a thousand millions')]), 'Let us read 25 306 418. The groups are 25, 306 and 418.', 'Say: twenty-five <b>million</b>, three hundred and six <b>thousand</b>, four hundred and eighteen.', 'You will also see commas: 25,306,418. It is the same number.', 'Write this in figures: two million, forty thousand and five.', '2 040 005. Each empty place takes a 0.'),
 ('Odd and even', 'Put your shoes in pairs. If nothing is left alone, the number is <b>even</b>. If one is left alone, it is <b>odd</b>.', table(['Kind', 'The last digit'], [('even', '0, 2, 4, 6 or 8'), ('odd', '1, 3, 5, 7 or 9')]), 'Look only at the <b>last</b> digit. 73 518 is even, because 8 is even.', 'Is 9 990 001 odd or even?', 'Odd. The last digit is 1.')]),
('Comparing numbers', [
 ('Which one is bigger?', 'First count the digits. The one with more digits is bigger. If they have the same number of digits, compare from the <b>left</b>.', eq(('7254 \\text{ and } 7249', ''), ('7 = 7,\\quad 2 = 2,\\quad 5 > 4', 'the third digit decides'), ('7254 > 7249', '')), 'The sign > means "is greater than". The sign < means "is less than". The open mouth always eats the bigger one.', 'Put the correct sign: 809 ___ 890', '809 < 890'),
 ('The number line', 'Put the numbers on a road. As you walk to the <b>right</b>, they become bigger.', nline(0, 10, [(3, 3, True, True), (8, 8, True, True)], 'A number line with 3 and 8 marked'), 'If the temperature falls below 0, we need numbers on the left of zero: −1, −2, −3. They are called <b>negative</b> numbers.', 'Which number is 4 steps to the right of 5?', '9'),
 ('Rounding', 'Sometimes we don\'t need the exact number. We say "about 500 people came". To round, look at the <b>next</b> digit on the right.', table(['Next digit', 'What to do'], [('0, 1, 2, 3 or 4', 'stay'), ('5, 6, 7, 8 or 9', 'go up by 1')]), eq(('467 \\to 470', 'to the nearest ten: the next digit is 7, so go up'), ('467 \\to 500', 'to the nearest hundred: the next digit is 6, so go up'), ('432 \\to 400', 'to the nearest hundred: the next digit is 3, so stay')), 'Then fill the empty places with zeros.', 'Round 3 849 to the nearest hundred.', '3 800. The next digit is 4, so stay.')])]
WORK = [
 ('Write 6 305 in words.', ['6 is in the thousands place, and 3 is in the hundreds place.', 'There are no tens. So go straight to the 5.'], 'Six thousand, three hundred and five'),
 ('Write in figures: four hundred and nine.', ['4 hundreds, 0 tens and 9 ones.', 'If you forget the tens, you will write 49, and that is wrong.'], '409'),
 ('What is the value of each 5 in 5 552?', ['From the left: 5000, 500 and 50.', 'They are the same digit, but each place gives a different value.'], '5000, 500 and 50'),
 ('Arrange from the smallest to the biggest: 312, 213, 321, 231.', ['Look at the hundreds: 213 and 231 begin with 2. They come first.', '213 is smaller than 231, because 1 ten is less than 3 tens.', 'In the same way, 312 is smaller than 321.'], '213, 231, 312, 321'),
 ('Use the digits 4, 0 and 7 once each. What are the biggest and the smallest three-digit numbers?', ['Biggest: put the big digits first. 740.', 'Smallest: 047 is really 47, and it has only two digits. So 0 can\'t be first. 407.'], '740 and 407'),
 ('What comes next? 85, 90, 95, 100, …', ['We add 5 each time.'], '105'),
 ('How many tens are in 340?', ['Each hundred has 10 tens. So 3 hundreds have 30 tens.', '30 + 4 = 34'], '34'),
 ('Round 2 975 to the nearest hundred.', ['The hundreds digit is 9, and the next digit is 7. So go up.', '9 hundreds and 1 more make 10 hundreds, which is 1 thousand.'], '3 000'),
 ('A number has 7 in the thousands place, 2 in the tens place, and 0 in every other place. What is it?', ['Thousands 7, hundreds 0, tens 2, ones 0.'], '7 020'),
 ('How many numbers are there from 15 to 30, if you count both 15 and 30?', ['30 − 15 = 15. But that leaves out the first one.', 'Add 1. Test it with a small one: from 1 to 3 there are 3 numbers, and 3 − 1 is only 2.'], '16')]
EX = len(WORK)
BODY = body(sec('Before you begin', 'Maybe somebody told you that mathematics is not for you. That person was wrong. Mathematics is like a <b>ladder</b>. People fall only because one of the lower steps was missing. So we will start from the lowest step, and we will not skip any.', 'Take a paper and a pen. If you have some beans, stones or bottle tops, bring them too. They are very good teachers.', turn('Count the letters in the word "MATHS". How many are there?', '5')), IDEAS, WORK,
 [('Writing four hundred and nine as 49', '{409}. Keep the empty place with 0.'), ('Writing two thousand and six as 20006', '{2006}'), ('Mixing up place and value', 'The place is "tens". The value is "70".'), ('Thinking 99 is bigger than 101', 'Count the {digits} first.'), ('Looking at the first digit to know odd or even', 'Look at the {last} digit.'), ('Rounding 449 to 500', 'The next digit is 4, so it {stays}: 400.')],
 [('10 ones', '1 ten'), ('10 tens', '1 hundred'), ('10 hundreds', '1 thousand'), ('1000 thousands', '1 million'), ('1000 millions', '1 billion'), ('even', 'the last digit is 0, 2, 4, 6 or 8'), ('bigger number', 'more digits, or a bigger digit from the left'), ('rounding', '4 or less: stay. 5 or more: go up')])
_q = asker(316)
def q(s, right, others, why, ok): return _q(s, right, others, why, bool(ok))
S = lambda *x: [str(i) for i in x]
LEVELS = {
'Easy': [
 q('What number comes after 19?', '20', S(18, 21, 29), 'Nineteen, twenty. Ten ones make a new ten.', 19+1 == 20),
 q('How many ones are in 1 ten?', '10', S(1, 100, 5), 'Ten ones tied together make one ten.', True),
 q('Write "thirty-six" in figures.', '36', S(63, 306, 30), '3 tens and 6 ones.', True),
 q('Which number has 4 tens and 2 ones?', '42', S(24, 402, 6), '4 tens is 40. Add 2.', 40+2 == 42),
 q('Which number is the biggest?', '91', S(19, 89, 78), '9 tens is more than 8 tens, 7 tens or 1 ten.', max(91, 19, 89, 78) == 91),
 q('Which number is even?', '48', S(27, 35, 61), 'It ends in 8.', 48 % 2 == 0),
 q('There are 6 cups on a table. Somebody takes all of them. How many are left?', '0', S(6, 1, 5), 'Nothing is left, and we write nothing as zero.', True),
 q('What comes next? 2, 4, 6, 8, …', '10', S(9, 12, 11), 'We add 2 each time.', 8+2 == 10),
 q('What is the value of 3 in 35?', '30', S(3, 5, 35), 'It is in the tens place.', True),
 q('One hundred and five in figures is', '105', S(1005, 150, 15), '1 hundred, 0 tens and 5 ones.', True),
 q('Put the correct sign: 56 ___ 65', '<', ['>', '=', '+'], '5 tens is less than 6 tens.', 56 < 65),
 q('What number comes just before 100?', '99', S(101, 90, 98), 'Count: 98, 99, 100.', 100-1 == 99),
 q('Round 23 to the nearest ten.', '20', S(30, 25, 23), 'The ones digit is 3, so stay.', round(23, -1) == 20),
 q('How many digits does the number 2 046 have?', '4', S(3, 5, 12), '2, 0, 4 and 6. Zero is also a digit.', len('2046') == 4),
 q('Which of these is odd?', '17', S(20, 34, 58), 'It ends in 7.', 17 % 2),
],
'Medium': [
 q('Write "seven thousand and forty" in figures.', '7 040', ['7 400', '70 040', '7 004'], '7 thousands, 0 hundreds, 4 tens and 0 ones.', 7000+40 == 7040),
 q('What is the value of 8 in 38 214?', '8 000', ['800', '80 000', '8'], 'From the right: ones, tens, hundreds, <b>thousands</b>.', 38214//1000 % 10 == 8),
 q('Which list goes from the smallest to the biggest?', '508, 580, 805, 850', ['508, 805, 580, 850', '850, 805, 580, 508', '580, 508, 805, 850'], 'Compare the hundreds first, and then the tens.', [508, 580, 805, 850] == sorted([850, 508, 805, 580])),
 q('Round 6 372 to the nearest hundred.', '6 400', ['6 300', '6 370', '6 000'], 'The tens digit is 7, so the 3 goes up to 4.', round(6372, -2) == 6400),
 q('How many hundreds are in 4 600?', '46', S(6, 4, 460), 'Each thousand has 10 hundreds. 40 + 6 = 46.', 4600//100 == 46),
 q('What is the biggest three-digit number?', '999', S(100, 900, 1000), 'Put the biggest digit, 9, in every place.', True),
 q('1 000 000 is', 'one million', ['one billion', 'ten thousand', 'one hundred thousand'], 'It is a thousand thousands. It has six zeros.', True),
 q('What is 1 more than 7 999?', '8 000', ['7 9910', '79 100', '7 000'], 'Each 9 becomes 10, and a new bag is carried to the left.', 7999+1 == 8000),
 q('Which number is 10 less than 503?', '493', S(403, 513, 502), 'Take away 1 ten. There are no tens, so open 1 hundred.', 503-10 == 493),
 q('What is the next number? 1 100, 1 050, 1 000, 950, …', '900', S(850, 940, 905), 'We take away 50 each time.', 950-50 == 900),
 q('Use 2, 9 and 5 once each to make the biggest <b>even</b> number.', '952', S(925, 592, 295), 'It must end in 2. Then put 9 first.', max(int(a+b+c) for a in '295' for b in '295' for c in '295' if len({a, b, c}) == 3 and c == '2') == 952),
 q('In which number does 4 have the value 400?', '7 421', ['4 217', '1 742', '2 714'], '4 must be in the hundreds place.', 7421//100 % 10 == 4),
 q('How many even numbers are there between 10 and 20, if you don\'t count 10 and 20?', '4', S(5, 6, 9), '12, 14, 16 and 18.', len([i for i in range(11, 20) if i % 2 == 0]) == 4),
 q('"Nineteen thousand and ninety" in figures is', '19 090', ['19 900', '1 990', '19 009'], 'The group for thousands is 19, and the next group is 090.', True),
 q('A town has 48 620 people. What is it to the nearest thousand?', '49 000', ['48 000', '50 000', '48 600'], 'The hundreds digit is 6, so 48 goes up to 49.', round(48620, -3) == 49000),
],
'Hard': [
 q('A number becomes 500 when it is rounded to the nearest hundred. What is the <b>smallest</b> whole number that it can be?', '450', S(500, 499, 451), ['The next digit must make it go up to 5. So the tens digit must be 5 or more.', 'The smallest one is 450. 449 would go down to 400.'], (450+50)//100 == 5 and (449+50)//100 == 4),
 q('How many times do you write the digit 7 when you write all the numbers from 1 to 100?', '20', S(10, 11, 19), ['In the ones place: 7, 17, 27, … 97. That is 10 times.', 'In the tens place: 70, 71, … 79. That is 10 more.', '77 has two 7s, and both are counted.'], ''.join(map(str, range(1, 101))).count('7') == 20),
 q('I am a two-digit number. My digits add up to 9. If you change their places, I become 27 bigger. What number am I?', '36', S(63, 45, 27), ['Numbers with digits that add up to 9: 18, 27, 36, 45, …', '18 to 81 is 63 more. 27 to 72 is 45 more. 36 to 63 is 27 more.'], 63-36 == 27 and 3+6 == 9),
 q('How many three-digit numbers can you make with 0, 3 and 8, if you use each one once?', '4', S(6, 3, 5), ['You may think of 6 arrangements. But 038 and 083 begin with 0, so they are really two-digit numbers.', 'What is left: 308, 380, 803 and 830.'], 6-2 == 4),
 q('A book has 120 pages. How many digits do you need to number all the pages?', '252', S(120, 240, 360), ['Pages 1 to 9: 9 digits', 'Pages 10 to 99: 90 pages with 2 digits each = 180', 'Pages 100 to 120: 21 pages with 3 digits each = 63', '9 + 180 + 63 = 252. Did you count 20 pages and not 21?'], len(''.join(map(str, range(1, 121)))) == 252),
 q('What is the difference between the <b>value</b> of the two 6s in 6 463?', '5 940', ['0', '6 060', '5 400'], ['The first 6 is 6000. The second one is in the tens place: 60.', '6000 − 60 = 5940'], 6000-60 == 5940),
 q('What is the largest number with 4 <b>different</b> digits?', '9 876', ['9 999', '9 870', '9 786'], ['"Different" means that no digit comes back.', 'Use the four biggest: 9, 8, 7 and 6, in that order.'], True),
 q('An odd number plus an odd number is always', 'even', ['odd', 'bigger than 10', 'a number that ends in 0'], ['Each odd number has one that stands alone.', 'The two that are alone make a pair. So nobody is alone again!', '3 + 5 = 8.'], all((a+b) % 2 == 0 for a in range(1, 20, 2) for b in range(1, 20, 2))),
 q('The product of five whole numbers is odd. How many of the five are odd?', 'all five', ['only one', 'three', 'we can\'t know'], ['If even one of them is even, the whole product becomes even.', 'So no even number is allowed.'], True),
 q('How many whole numbers are <b>between</b> 99 and 1000?', '900', S(901, 899, 1000), ['They are 100, 101, … 999: all the three-digit numbers.', '999 − 100 = 899, and we add 1 because we count both ends.'], 999-100+1 == 900),
 q('A number is rounded to the nearest ten, and the answer is 3 000. Which one can it be?', '2 996', ['2 994', '3 005', '2 950'], ['2 996: the ones digit is 6, so it goes up to 3 000.', '2 994 goes to 2 990, and 3 005 goes to 3 010. 2 950 stays at 2 950.'], (2996+5)//10*10 == 3000 and (3005+5)//10*10 == 3010),
 q('In a queue, Ada is 8th from the front and 13th from the back. How many people are in the queue?', '20', S(21, 19, 5), ['8 + 13 = 21. But Ada was counted two times.', '21 − 1 = 20'], 7+1+12 == 20),
 q('What is the smallest whole number that you can write with digits that add up to 20?', '299', S(992, 389, 488), ['Two digits can give at most 9 + 9 = 18. So you need three.', 'Make the first digit as small as possible: 20 − 18 = 2. Then 9 and 9.'], min(i for i in range(2000) if sum(map(int, str(i))) == 20) == 299),
 q('One million seconds is about', '11 and a half days', ['11 and a half years', '1 day', '100 days'], ['One day has 24 × 60 × 60 = 86 400 seconds.', '1 000 000 ÷ 86 400 is about 11.6.', 'One <b>billion</b> seconds is more than 31 years! That is how far a billion is from a million.'], 11.5 < 1e6/86400 < 11.6),
 q('You write the numbers 1, 2, 3, 4, … in a long line: 1234567891011… What is the 15th digit?', '2', S(5, 1, 3), ['The first 9 digits are 1 to 9.', 'Then 10 uses the 10th and 11th, 11 uses the 12th and 13th, and 12 uses the 14th and 15th.', 'So the 15th digit is the 2 of 12.'], ''.join(map(str, range(1, 30)))[14] == '2'),
]}
