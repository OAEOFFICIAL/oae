r"""Decimals from zero. Edit the words here, then run: python3 tools/build_notes.py"""
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction as F
from __main__ import asker, eq, ex, sec, steps, table, turn
from kit import S, SL, bdesc, body, fr, svg
NAME, OLD = 'Decimals from zero', 'decimals-from-zero'
TITLE = 'Decimals from zero: place value, adding, multiplying and dividing, with 45 questions'
DESC = bdesc('Decimals from the very beginning: tenths and hundredths, comparing, fractions, adding, multiplying, dividing and rounding')
LEAD = 'You have ₦5 and 50 kobo. You are 1.75 metres tall. What is that small <b>point</b> doing in the number? It shows you where the whole ends and the small pieces begin.'
NEXT = '<a href="/quizzes/study-notes/mathematics/money-and-change/">Next: Money and change</a>'
STYLE = ' for beginners'
HERO = '''<div class="play"><p>This big square is 1 whole. It has 100 small squares. Colour some of them.</p><svg viewBox="0 0 212 212" id="dq" aria-hidden="true"></svg><label class="sl" for="dk">Small squares to colour</label><input type="range" id="dk" min="0" max="100" value="37"><p class="big2" id="dx" aria-live="polite"></p><p class="say" id="dy"></p></div>''' + SL + '''.top h1{font-size:clamp(2.2rem,10.2vw,4.8rem)}#dq{width:100%;max-width:240px;display:block;margin:10px auto 0}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);
const go=()=>{const k=+$('dk').value,t=k/10|0,o=k%10;let h='';for(let i=0;i<100;i++)h+='<rect x="'+(6+(i/10|0)*20)+'" y="'+(6+(i%10)*20)+'" width="20" height="20" fill="'+(i<t*10?'#008000':i<k?'#ffc62b':'#fff')+'" stroke="#9fb39f"/>';$('dq').innerHTML=h+'<rect x="6" y="6" width="200" height="200" fill="none" stroke="#121712" stroke-width="2.5"/>';
$('dx').textContent=(k/100).toFixed(2)+' = '+k+'/100';$('dy').textContent=k===100?'Everything is coloured. It is 1 whole.':k===0?'Nothing is coloured.':(t?t+(t===1?' full column is ':' full columns are ')+t+(t===1?' tenth':' tenths'):'There is no full column, so there are 0 tenths')+(o?', and '+o+(o===1?' small square is ':' small squares are ')+o+(o===1?' hundredth.':' hundredths.'):'.')};$('dk').oninput=go;go();
}</script>'''
NL = svg('A line from 0 to 1, divided into ten tenths', '<line class="fl" x1="20" y1="40" x2="320" y2="40"/>' + ''.join(f'<line class="fl" x1="{20+i*30}" y1="{32 if i % 5 else 26}" x2="{20+i*30}" y2="48"/><text style="font-size:12px" x="{20+i*30}" y="68">{i/10:g}</text>' for i in range(11)) + '<circle class="fo" cx="230" cy="40" r="7"/>', t=80)
IDEAS = [('Reading the point', [
 ('Tenths', 'Cut 1 whole into <b>10</b> equal parts. Each part is one <b>tenth</b>. We write it as 1/10, or as <b>0.1</b>.', NL, f'The gold point is at 7 tenths: 0.7 = {fr(7, 10)}.', 'The 0 before the point says, "There is no whole one here."', 'Write 3 tenths as a decimal.', '0.3'),
 ('Hundredths and thousandths', 'Cut each tenth into 10 again. Now one whole has 100 parts. Each part is one <b>hundredth</b>: 0.01. Cut again, and you get <b>thousandths</b>: 0.001.', table(['Tens', 'Ones', '.', 'Tenths', 'Hundredths', 'Thousandths'], [('2', '3', '.', '4', '5', '6')]), 'This is 23.456. Read the numbers after the point one by one: "twenty-three point four five six". Don\'t say "point four hundred and fifty-six".', 'In 23.456, what is the value of the 5?', f'5 hundredths, which is {fr(5, 100)} or 0.05'),
 ('Zeros: which one matters?', 'A zero at the <b>end</b>, after the point, changes nothing. 0.5 = 0.50 = 0.500. Five tenths are the same as fifty hundredths.', 'But a zero <b>between</b> the point and a digit changes everything. 0.5 is ten times as big as 0.05.', ex([('w', '0.05 = 0.5'), ('r', '0.50 = 0.5')]), 'Is 3.04 the same as 3.4?', 'No. 3.04 has 4 hundredths, and 3.4 has 4 tenths.'),
 ('Which one is bigger?', 'Many people think that 0.45 is bigger than 0.5, because 45 is bigger than 5. It is a trap. Give them the same number of digits by adding zeros at the end.', eq((r'0.5 = 0.50', ''), (r'0.50 > 0.45', 'now you can see it')), 'So compare from the left: first the whole numbers, then the tenths, then the hundredths.', 'Put them in order, from the smallest: 0.3, 0.27, 0.303.', '0.270, 0.300, 0.303. So 0.27, 0.3, 0.303.'),
 ('Decimals and fractions', 'From a <b>decimal to a fraction</b>, count the digits after the point. One digit means tenths. Two digits mean hundredths.', eq((r'0.35 = \frac{35}{100} = \frac{7}{20}', '')), 'From a <b>fraction to a decimal</b>, divide the top by the bottom.', eq((r'\frac{3}{4} = 3 \div 4 = 0.75', '')), 'Know these ones as you know your name:', table(['Fraction', 'Decimal'], [(fr(1, 2), '0.5'), (fr(1, 4), '0.25'), (fr(3, 4), '0.75'), (fr(1, 5), '0.2'), (fr(1, 8), '0.125'), (fr(1, 3), '0.333… (it never ends)')]), f'Change {fr(2, 5)} to a decimal.', '2 ÷ 5 = 0.4')]),
('Working with decimals', [
 ('Adding and subtracting', 'There is only one law: <b>points under points</b>. Then tenths meet tenths, and ones meet ones. Fill the empty places with zeros.', eq((r'12.5 + 3.75', ''), (r'12.50 + 3.75 = 16.25', 'write 12.5 as 12.50'), (r'5 - 1.28 = 5.00 - 1.28 = 3.72', 'a whole number hides its point at the end')), ex([('w', '12.5 + 3.75: put the 5 under the 5'), ('r', 'Put the point under the point')]), 'Find 7 − 2.6.', '7.0 − 2.6 = 4.4'),
 ('Multiplying by 10, 100 and 1 000', 'The number becomes bigger, so each digit moves to a bigger place. It looks as if the point jumps to the <b>right</b>: one jump for each zero.', eq((r'3.456 \times 10 = 34.56', ''), (r'3.456 \times 100 = 345.6', ''), (r'3.4 \times 100 = 340', 'when there are no more digits, write 0')), 'In division, it jumps to the <b>left</b>.', eq((r'56.2 \div 10 = 5.62', ''), (r'56.2 \div 1000 = 0.0562', '')), 'Find 0.07 × 100, and 8 ÷ 100.', '7, and 0.08'),
 ('Multiplying decimals', steps([('Forget the points.', 'Multiply as whole numbers.'), ('Count.', 'How many digits are after the points, in the two numbers together?'), ('Put the point back.', 'The answer must have the same number of digits after it.')]), eq((r'0.3 \times 0.04', ''), (r'3 \times 4 = 12', 'forget the points'), (r'1 + 2 = 3 \text{ digits}', ''), (r'0.012', 'we added a zero to make 3 digits')), 'Did you see that the answer is smaller than 0.3? If you multiply by a number that is less than 1, the answer becomes <b>smaller</b>.', 'Find 1.2 × 0.5.', '12 × 5 = 60. Two digits: 0.60 = 0.6.'),
 ('Dividing by a whole number', 'Divide as you always do. When you reach the point, put a point in the answer too.', eq((r'7.2 \div 4 = 1.8', ''), (r'5 \div 8 = 5.000 \div 8 = 0.625', 'add zeros until it finishes')), 'Find 9.6 ÷ 3.', '3.2'),
 ('Dividing by a decimal', 'Nobody likes to divide by a decimal. So change it to a whole number. Multiply <b>both</b> numbers by 10 or 100.', eq((r'4.2 \div 0.6 = 42 \div 6 = 7', 'both × 10'), (r'3 \div 0.05 = 300 \div 5 = 60', 'both × 100')), 'Why is 60 bigger than 3? Because we asked, "How many 0.05s are inside 3?" They are very small, so there are many.', 'Find 2.4 ÷ 0.03.', '240 ÷ 3 = 80'),
 ('Rounding', 'To round is to take the nearest simple number. Look at the <b>next</b> digit only. If it is 5 or more, go up. If it is 4 or less, leave it.', table(['Round 6.473 to', 'Look at', 'Answer'], [('a whole number', '4', '6'), ('1 decimal place', '7', '6.5'), ('2 decimal places', '3', '6.47')]), 'Round from the <b>first</b> number each time. Don\'t round again a number that you have already rounded.', 'Round 2.965 to 1 decimal place.', 'The next digit is 6. So 3.0. Write the 0, because it shows that you rounded to 1 place.'),
 ('Decimals that never finish', f'Divide 1 by 3. You will get 0.3333…, and it never ends. It is called a <b>recurring</b> decimal. We put a dot on the number that repeats, or we just write 0.333…', 'These are common:', table(['Fraction', 'Decimal'], [(fr(1, 3), '0.333…'), (fr(2, 3), '0.666…'), (fr(1, 9), '0.111…'), (fr(1, 6), '0.1666…')]), 'If the exact answer is important, keep the fraction.', f'What is {fr(1, 9)} × 5 as a decimal?', '0.555…')])]
WORK = [
 ('Write 0.06 as a fraction in its simplest form.', ['Two digits after the point: hundredths.', eq((r'\frac{6}{100} = \frac{3}{50}', ''))], fr(3, 50)),
 ('Arrange from the smallest: 0.8, 0.75, 0.08, 0.805.', ['Give them three digits: 0.800, 0.750, 0.080, 0.805.'], '0.08, 0.75, 0.8, 0.805'),
 ('Find 23.4 + 0.56 + 7.', [eq((r'23.40 + 0.56 + 7.00', 'points under points'))], '30.96'),
 ('Find 2.5 × 0.16.', ['25 × 16 = 400', 'There is 1 digit after the first point, and there are 2 after the second. So 3 digits: 0.400.'], '0.4'),
 ('Find 0.0729 ÷ 0.09.', ['Multiply both by 100.', eq((r'7.29 \div 9 = 0.81', ''))], '0.81'),
 ('A rope is 10 m long. Three pieces of 2.35 m are cut from it. What is left?', [eq((r'3 \times 2.35 = 7.05', ''), (r'10.00 - 7.05 = 2.95', ''))], '2.95 m'),
 (f'Change {fr(5, 6)} to a decimal, correct to 2 decimal places.', ['5 ÷ 6 = 0.8333…', 'The third digit is 3, so leave the second one.'], '0.83'),
 ('36 × 24 = 864. Without multiplying again, find 3.6 × 2.4 and 86.4 ÷ 24.', ['In 3.6 × 2.4, there are two digits after the points: 8.64.', '864 ÷ 24 = 36. And 86.4 is ten times smaller than 864, so the answer is 3.6.'], '8.64 and 3.6')]
EX = len(WORK)
d = D
assert d('0.0729')/d('0.09') == d('0.81') and d('2.5')*d('0.16') == d('0.4') and 10-3*d('2.35') == d('2.95') and d('23.4')+d('0.56')+7 == d('30.96')
def rnd(x, p): return D(x).quantize(D(p), ROUND_HALF_UP)
BODY = body(sec('The point that was in the wrong place', 'A nurse must give a child 0.5 ml of a medicine. She reads it in a hurry, and she gives 5 ml. It is the same digit, but it is <b>ten times</b> as much. The child can be in danger.', 'That is how powerful the small point is. It is smaller than a grain of rice, but it can change ₦100.00 to ₦10 000. So when you write decimals, write the point clearly, and always put a 0 before it: 0.5, and not .5.', turn('A shop wrote the price of a pen as ₦15000. The owner says, "I forgot the point. It is two digits from the end." What is the real price?', '₦150.00, which is ₦150')), IDEAS, WORK,
 [('0.45 is bigger than 0.5, because 45 is bigger than 5', 'Write 0.50. Now {0.50} is bigger.'), ('Reading 0.35 as "point thirty-five"', 'Say "point {three five}".'), ('Not putting point under point when you add', 'Points must stand in {one line}.'), ('0.3 × 0.2 = 0.6', 'Two digits after the points: {0.06}.'), ('Moving the point in only one number when you divide', 'Do the same thing to {both}.'), ('Thinking that multiplying always makes a number bigger', '× 0.5 makes it {smaller}.')],
 [('0.1', fr(1, 10)), ('0.01', fr(1, 100)), ('zeros at the end', 'change nothing: 0.5 = 0.50'), ('compare', 'give them the same number of digits'), ('+ and −', 'point under point'), ('× 10', 'the point goes 1 place right'), ('÷ 10', 'the point goes 1 place left'), ('×', 'multiply, then count the digits after the points'), ('÷ by a decimal', 'make it a whole number first'), ('round', '5 or more, go up')])
_q = asker(328)
def q(s, right, others, why, ok): return _q(s, right, others, why, bool(ok))
LEVELS = {
'Easy': [
 q('0.7 is the same as', fr(7, 10), [fr(7, 100), fr(1, 7), '7'], 'One digit after the point means tenths.', True),
 q('In 3.45, what is the value of the 5?', '5 hundredths', ['5 tenths', '5 ones', '5 tens'], 'The second place after the point is for hundredths.', True),
 q('Which one is the biggest?', '0.5', S(0.45, 0.09, 0.123), 'Write 0.500, 0.450, 0.090 and 0.123.', max(.5, .45, .09, .123) == .5),
 q('0.3 + 0.4 =', '0.7', S(0.07, 0.12, 7), '3 tenths and 4 tenths are 7 tenths.', d('.3')+d('.4') == d('.7')),
 q(f'Which decimal is equal to {fr(1, 2)}?', '0.5', S(1.2, 0.2, 0.12), f'{fr(1, 2)} = {fr(5, 10)}', True),
 q('2.6 × 10 =', '26', S(2.60, 260, 0.26), 'The point moves one place to the right.', d('2.6')*10 == 26),
 q('45 ÷ 10 =', '4.5', S(450, 0.45, 35), 'The point moves one place to the left.', True),
 q('0.25 is the same as', fr(1, 4), [fr(2, 5), fr(1, 25), fr(1, 2)], f'{fr(25, 100)} = {fr(1, 4)}', F('0.25') == F(1, 4)),
 q('1.5 + 2.25 =', '3.75', S(3.30, 2.40, 3.7), '1.50 + 2.25', d('1.5')+d('2.25') == d('3.75')),
 q('5 − 1.2 =', '3.8', S(4.2, 4.8, 3.2), '5.0 − 1.2', 5-d('1.2') == d('3.8')),
 q('Which one is equal to 0.50?', '0.5', S(0.05, 5.0, 0.500001), 'A zero at the end changes nothing.', True),
 q('How do we write "3 tenths" as a decimal?', '0.3', S(3.10, 0.03, 30), 'Tenths live in the first place after the point.', True),
 q('0.2 × 4 =', '0.8', S(0.08, 8, 0.24), '2 × 4 = 8, and one digit after the point.', d('.2')*4 == d('.8')),
 q('0.9 + 0.1 =', '1', S(0.10, 0.91, 0.01), '10 tenths make 1 whole. It is not 0.10.', d('.9')+d('.1') == 1),
 q('Round 3.7 to the nearest whole number.', '4', S(3, 3.5, 7), '7 is more than 5, so go up.', rnd('3.7', '1') == 4),
],
'Medium': [
 q('0.3 × 0.2 =', '0.06', S(0.6, 0.5, 6), '3 × 2 = 6, with two digits after the point.', d('.3')*d('.2') == d('.06')),
 q('4.2 ÷ 0.6 =', '7', S(0.7, 70, 2.52), '42 ÷ 6.', d('4.2')/d('.6') == 7),
 q(f'Change {fr(3, 8)} to a decimal.', '0.375', S(0.38, 3.8, 2.667), '3 ÷ 8.', 3/8 == .375),
 q('12.5 − 7.85 =', '4.65', S(5.35, 5.65, 4.75), '12.50 − 7.85', d('12.5')-d('7.85') == d('4.65')),
 q('Write 0.35 as a fraction in its simplest form.', fr(7, 20), [fr(35, 10), fr(3, 5), fr(7, 25)], f'{fr(35, 100)}. Divide by 5.', F('0.35') == F(7, 20)),
 q('1.25 × 8 =', '10', S(8.25, 100, 9.25), f'1.25 is {fr(5, 4)}. Or 125 × 8 = 1 000, with two digits after the point.', d('1.25')*8 == 10),
 q('Round 4.567 to 2 decimal places.', '4.57', S(4.56, 4.6, 5), 'The third digit is 7, so go up.', rnd('4.567', '.01') == d('4.57')),
 q('0.048 × 1 000 =', '48', S(4.8, 480, 0.48), 'The point moves three places to the right.', d('.048')*1000 == 48),
 q('6.4 ÷ 100 =', '0.064', S(0.64, 640, 0.0064), 'The point moves two places to the left.', d('6.4')/100 == d('.064')),
 q('Which list goes from the smallest to the biggest?', '0.07, 0.17, 0.7, 0.71', ['0.7, 0.07, 0.17, 0.71', '0.17, 0.07, 0.71, 0.7', '0.07, 0.7, 0.17, 0.71'], 'Write 0.07, 0.17, 0.70 and 0.71.', sorted([.7, .07, .17, .71]) == [.07, .17, .7, .71]),
 q('2.4 × 1.5 =', '3.6', S(36, 2.9, 0.36), '24 × 15 = 360, with two digits after the point.', d('2.4')*d('1.5') == d('3.6')),
 q('Four friends share ₦7 250 equally. How much does each one get?', '₦1 812.50', ['₦1 812.20', '₦1 812.05', '₦1 850'], '7 250.00 ÷ 4.', d(7250)/4 == d('1812.5')),
 q('5 + 0.5 + 0.05 =', '5.55', S(5.10, 5.505, 0.15), '5.00 + 0.50 + 0.05', True),
 q('A pencil costs ₦62.50. How much will 4 pencils cost?', '₦250', ['₦248.50', '₦240', '₦2 500'], '4 × 62.50.', 4*d('62.5') == 250),
 q('0.36 ÷ 0.4 =', '0.9', S(9, 0.09, 0.144), '3.6 ÷ 4.', d('.36')/d('.4') == d('.9')),
],
'Hard': [
 q('36 × 24 = 864. What is 3.6 × 0.24?', '0.864', S(8.64, 86.4, 0.0864), ['There is 1 digit after the first point, and there are 2 after the second.', 'So the answer has 3 digits after the point.'], d('3.6')*d('.24') == d('.864')),
 q('√0.09 =', '0.3', S(0.03, 0.045, 0.81), ['Which number times itself gives 0.09?', '0.3 × 0.3 = 0.09', '0.03 × 0.03 is only 0.0009.'], d('.3')**2 == d('.09')),
 q('0.777… is equal to', fr(7, 9), [fr(7, 10), fr(77, 100), fr(3, 4)], [f'{fr(1, 9)} = 0.111…', 'So 7 of them make 0.777…', f'{fr(7, 10)} is exactly 0.7, and it is smaller.'], abs(7/9-.7777777) < 1e-6),
 q('0.5 ÷ 0.02 =', '25', S(0.25, 2.5, 0.01), ['Multiply both by 100: 50 ÷ 2 = 25', 'We divided by a very small number, so the answer is big.'], d('.5')/d('.02') == 25),
 q('Which number is exactly halfway between 0.3 and 0.31?', '0.305', S(0.35, 0.3005, 0.315), ['Write them as 0.300 and 0.310.', 'The middle is 0.305.'], (d('.3')+d('.31'))/2 == d('.305')),
 q('0.2 × 0.2 × 0.2 =', '0.008', S(0.8, 0.6, 0.08), ['2 × 2 × 2 = 8', 'Three digits after the points: 0.008'], d('.2')**3 == d('.008')),
 q('A number is multiplied by 0.1, and the answer is divided by 0.01. What happened to the number?', 'It became 10 times as big.', ['It became 10 times smaller.', 'It did not change.', 'It became 1 000 times smaller.'], ['Try it with 5. 5 × 0.1 = 0.5', '0.5 ÷ 0.01 = 50', '5 became 50.'], 5*d('.1')/d('.01') == 50),
 q('A boy bought 0.75 kg of meat for ₦4 500. How much will 2.5 kg cost?', '₦15 000', ['₦11 250', '₦8 437.50', '₦13 500'], ['1 kg costs 4 500 ÷ 0.75 = 450 000 ÷ 75 = ₦6 000', '2.5 × 6 000 = ₦15 000'], 4500/d('.75')*d('2.5') == 15000),
 q('Which one gives an answer that is <b>less than</b> 8?', '8 × 0.9', ['8 ÷ 0.9', '8 × 1.1', '8 + 0.9'], ['× by a number less than 1 makes it smaller: 7.2', '÷ by a number less than 1 makes it bigger: 8.88…'], 8*.9 < 8 < 8/.9),
 q('2.4 ÷ (0.3 × 0.4) =', '20', S(2, 3.2, 0.2), ['The bracket: 0.12', '2.4 ÷ 0.12 = 240 ÷ 12 = 20', 'If you forget the bracket, 2.4 ÷ 0.3 × 0.4 gives 3.2.'], d('2.4')/(d('.3')*d('.4')) == 20),
 q('How many decimal numbers are there between 0.4 and 0.5?', 'They have no end.', ['9', '1', '99'], ['0.41, 0.42, … And between 0.41 and 0.42 you can find 0.411, 0.412, …', 'You can continue for ever.'], True),
 q('Round 4.96 to 1 decimal place.', '5.0', S(4.9, '4.10', 5.1), ['The next digit is 6, so the 9 goes up.', '9 tenths and 1 more tenth make 1 whole: 5.0', 'Keep the 0, because it shows that you rounded to 1 place.'], str(rnd('4.96', '.1')) == '5.0'),
 q('7 ÷ 11 = 0.636363… What is the 50th digit after the point?', '3', S(6, 5, 0), ['The digits are 6, 3, 6, 3, and so on.', 'The 1st, 3rd and 5th are 6. The 2nd, 4th and 6th are 3.', '50 is even. So it is 3.'], str(7*10**50//11)[-1] == '3'),
 q('A girl forgot the decimal point in a number. So her number became 10 times as big, and it was 32.4 more than the correct one. What is the correct number?', '3.6', S(3.24, 36, 2.9), ['10 times the number, minus the number, is 9 times the number.', '32.4 ÷ 9 = 3.6', 'Check: 36 − 3.6 = 32.4'], 36-d('3.6') == d('32.4')),
 q('What must you add to 0.999 to get 1.1?', '0.101', S(0.111, 0.11, 0.001), ['1.100 − 0.999', '= 0.101'], d('1.1')-d('.999') == d('.101')),
]}
