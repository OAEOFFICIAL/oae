r"""Estimating and rounding. Edit the words here, then run: python3 tools/build_notes.py"""
from decimal import Decimal as d, ROUND_HALF_UP
from math import sqrt
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, S, U, big, body, head, hero, maker, scr, sl
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Estimating and rounding', 'estimating-and-rounding', 'Estimating and rounding: significant figures, decimal places and standard form', 'Rounding to tens and hundreds, decimal places, significant figures, standard form, and making a good guess', 'Somebody asks, "How many people live in your town?" You don\'t say 248 913. You say, "About 250 000." That is not laziness. It is a <b>skill</b>.', 'Ratio, rate and percentage from zero', 'ratio-rate-and-percentage-from-zero')
HERO = hero('Choose a number, and see where it goes when you round it.', sl('ev', 'The number', 0, 9999, 6473) + '<div class="sw" id="eb"></div><svg viewBox="0 0 320 84" id="es" aria-hidden="true"></svg>' + big('et', 'ew'), '#es{width:100%;max-width:460px;display:block;margin:12px auto 0}')
SCRIPT = scr(r'''let p=100;[10,100,1000].forEach(n=>{const b=document.createElement('button');b.type='button';b.textContent='Nearest '+f(n);b.onclick=()=>{p=n;go()};b.dataset.n=n;$('eb').append(b)});
const go=()=>{const v=+$('ev').value,a=Math.floor(v/p)*p,b=a+p,r=Math.floor(v/p+.5)*p,x=30+(v-a)/p*260;document.querySelectorAll('#eb button').forEach(k=>k.setAttribute('aria-pressed',+k.dataset.n===p));
$('es').innerHTML='<path d="M30 40H290M30 30v20M290 30v20" stroke="#121712" stroke-width="2.5"/><path d="M160 32v16" stroke="#b00020" stroke-width="2" stroke-dasharray="3 3"/>'+T(r===a?30:290,70,f(r),16,'#008000')+T(r===a?290:30,70,f(r===a?b:a),13)+'<circle cx="'+x+'" cy="40" r="8" fill="#ffc62b" stroke="#121712" stroke-width="2.5"/>'+T(Math.min(285,Math.max(35,x)),20,f(v),13);
$('et').textContent=f(v)+' \u2248 '+f(r);$('ew').textContent=v===a?'It is already a round number.':v*2===a+b?'It is exactly in the middle. Everybody agreed to go up.':r===a?'It is nearer to '+f(a)+' than to '+f(b)+'. So it goes down.':'It is nearer to '+f(b)+' than to '+f(a)+'. So it goes up.'};$('ev').oninput=go;go();''')
IDEAS = [('Rounding', [
 ('To the nearest 10, 100 or 1 000', 'To round is to walk to the <b>nearest</b> friendly number. Look at the digit just <b>after</b> the place that you want.', steps([('0, 1, 2, 3 or 4:', 'leave the digit as it is.'), ('5, 6, 7, 8 or 9:', 'add 1 to the digit.'), ('Then', 'put zeros in the places after it.')]), table(['6 473 to the nearest', 'Look at', 'Answer'], [('10', '3', '6 470'), ('100', '7', '6 500'), ('1 000', '4', '6 000')]), 'Round 2 950 to the nearest 1 000.', 'Look at the 9. So 3 000.'),
 ('Decimal places', '"Correct to 2 decimal places" (2 d.p.) means: keep 2 digits after the point. Look at the third one to decide.', eq((r'3.14159 \approx 3.14', 'the next digit is 1'), (r'0.6789 \approx 0.68', 'the next digit is 8'), (r'2.96 \approx 3.0', 'to 1 d.p. Keep the zero')), 'Round 7.0852 to 2 decimal places.', 'The third digit is 5. So 7.09.'),
 ('Significant figures', 'The first <b>significant</b> figure is the first digit that is not zero, when you read from the left. It carries the biggest value, so it is the "chief" of the number.', table(['Number', 'How many significant figures?'], [('507', '3: a zero in the middle counts'), ('0.0045', '2: zeros at the beginning don\'t count'), ('0.0060', '2: the last zero counts, because somebody wrote it on purpose')]), eq((r'45678 \approx 46000', 'to 2 s.f. Don\'t forget the zeros'), (r'0.04567 \approx 0.046', 'to 2 s.f.')), ex([('w', '45 678 = 46, to 2 s.f.'), ('r', '45 678 ≈ 46 000. You can\'t change a big town to a small family!')]), 'Round 30 482 to 3 significant figures.', '30 500'),
 ('Don\'t round two times', 'Round 2.449 to 1 decimal place. The next digit is 4, so the answer is 2.4. But somebody rounds to 2.45 first, and then to 2.5. It is wrong! Always go back to the <b>first</b> number.', 'In a long calculation too, round only at the <b>end</b>.', 'Round 8.3496 to 1 decimal place.', '8.3')]),
('Estimating', [
 ('A quick guess before you calculate', 'Round each number to <b>1 significant figure</b>. Then work in your head.', eq((r'612 \times 38 \approx 600 \times 40 = 24000', 'the exact answer is 23 256'), (r'\frac{48.7 \times 5.1}{9.8} \approx \frac{50 \times 5}{10} = 25', '')), 'This will catch your mistakes. If your calculator says 232 560, you will know immediately that you pressed a wrong key.', 'Estimate 289 × 21.', '300 × 20 = 6 000'),
 ('Is my guess too big or too small?', 'If you rounded everything <b>up</b>, your guess is too big. If you rounded everything <b>down</b>, it is too small.', 'You have ₦18 000, and you want 9 shirts at ₦1 960 each. Is your money enough? 9 × 2 000 = 18 000. You rounded up, so the real price is less. So yes!', '52 × 31 is rounded to 50 × 30 = 1 500. Is the real answer more or less than 1 500?', 'More, because you rounded the two of them down.'),
 ('What was the number before?', 'A newspaper says that 300 people came, "to the nearest 100". The real number can be anything from 250 to 349.', eq((r'250 \le n \le 349', 'for whole numbers')), 'For measurements, a length of 8 cm "to the nearest cm" can be from 7.5 cm up to 8.5 cm. So go <b>half a step</b> to each side.', 'A number is 70 to the nearest 10. What is the smallest whole number that it can be?', '65')]),
('Very big and very small numbers', [
 ('Standard form', 'The sun is about 150 000 000 km away. It is easy to lose a zero. So scientists write it like this:', eq((r'150000000 = 1.5 \times 10^8', '')), 'The first number must be <b>from 1 to less than 10</b>. The small number tells you how many places the point moved.', table(['Number', 'Standard form'], [('6 500', r'$6.5 \times 10^3$'), ('0.00072', r'$7.2 \times 10^{-4}$')]), 'Big numbers have a positive power. Numbers less than 1 have a negative power.', 'Write 43 000 in standard form.', r'$4.3 \times 10^4$'),
 ('Calculating in standard form', 'To <b>multiply</b>, multiply the front numbers and <b>add</b> the powers. To <b>divide</b>, divide and <b>subtract</b>.', eq((r'(4 \times 10^3) \times (2 \times 10^2) = 8 \times 10^5', ''), (r'(6 \times 10^7) \div (3 \times 10^2) = 2 \times 10^5', '')), 'To <b>add</b>, change them to ordinary numbers first, or make the powers equal.', eq((r'5 \times 10^3 + 2 \times 10^2 = 5000 + 200 = 5.2 \times 10^3', '')), r'Find $(5 \times 10^4) \times (3 \times 10^2)$ in standard form.', r'$15 \times 10^6 = 1.5 \times 10^7$')])]
WORK = [
 ('Round 0.050 74 to (a) 2 decimal places and (b) 2 significant figures.', ['(a) Two digits after the point: 0.05, and the next digit is 0.', '(b) The first significant figure is 5. So 5 and 0, and the next digit is 7: go up.'], '0.05 and 0.051'),
 (r'Estimate $\frac{78.2 \times 6.13}{0.52}$.', [eq((r'\frac{80 \times 6}{0.5} = \frac{480}{0.5} = 960', 'dividing by 0.5 doubles'))], 'about 960'),
 ('The length of a room is 6 m and its width is 4 m, each to the nearest metre. Find the smallest and the biggest possible area.', [eq((r'5.5 \times 3.5 = 19.25', 'half a metre less'), (r'6.5 \times 4.5 = 29.25', 'half a metre more'))], 'From 19.25 m² up to 29.25 m². A small rounding can hide a big difference!'),
 (r'Write $0.35 \times 10^6$ in standard form.', ['0.35 is less than 1. So it is not in standard form yet.', eq((r'0.35 \times 10^6 = 3.5 \times 10^{-1} \times 10^6 = 3.5 \times 10^5', ''))], r'$3.5 \times 10^5$'),
 (r'Find $9.5 \times 10^4 + 8 \times 10^3$ in standard form.', [eq((r'95000 + 8000 = 103000', ''), (r'= 1.03 \times 10^5', ''))], r'$1.03 \times 10^5$'),
 ('Light travels $3 \\times 10^5$ km in one second. The sun is $1.5 \\times 10^8$ km away. How long does sunlight need to reach us?', [eq((r'\frac{1.5 \times 10^8}{3 \times 10^5} = 0.5 \times 10^3 = 500', 'seconds'))], '500 seconds, a little more than 8 minutes')]
EX = len(WORK)
def rd(x, p): return d(x).quantize(d(p), ROUND_HALF_UP)
def sf(x, n):
    x = d(x); e = x.adjusted()-n+1; return (x/d(10)**e).quantize(d(1), ROUND_HALF_UP)*d(10)**e
assert sf('0.05074', 2) == d('0.051') and 612*38 == 23256
BODY = body(sec('The dinosaur in the museum', 'A visitor asked the guard, "How old are these bones?" The guard said, "70 million years and 3 months." The visitor was surprised. "How do you know it so exactly?" The guard said, "When I started work here, they told me that they were 70 million years old. And I have been here for 3 months!"', 'Why do we laugh? Because 70 million was only a <b>rounded</b> number. Three months are nothing beside it. Good mathematics knows when to be exact, and when "about" is enough.', turn('A bag of rice weighs about 50 kg. You add one grain. Should you say 50.000 025 kg?', 'No. "About 50 kg" is still the honest answer.')), IDEAS, WORK,
 [('45 678 = 46, to 2 s.f.', 'Put the zeros: {46 000}.'), ('Counting the zeros at the beginning of 0.0045', 'They are {not} significant.'), ('Rounding 2.449 to 2.45 and then to 2.5', 'Go back to the {first} number: 2.4.'), (r'$15 \times 10^6$ is in standard form', 'The front number must be {less than 10}.'), ('Writing 2.96 ≈ 3, to 1 d.p.', 'Write {3.0}.'), ('Adding the powers when you add numbers', 'Powers are added only when you {multiply}.')],
 [('round', 'look at the next digit only'), ('0 to 4', 'leave it'), ('5 to 9', 'go up'), ('d.p.', 'count after the point'), ('s.f.', 'count from the first digit that is not 0'), ('estimate', 'round each to 1 s.f.'), ('range', 'half a step to each side'), ('standard form', r'$a \times 10^n$, with $1 \le a < 10$'), ('multiply', 'add the powers'), ('divide', 'subtract the powers')])
q = maker(337)
LEVELS = {
'Easy': [
 q('Round 47 to the nearest 10.', '50', S(40, 45, 48), 'The next digit is 7. Go up.', True),
 q('Round 342 to the nearest 100.', '300', S(340, 400, 350), 'Look at the 4. Leave the 3.', True),
 q('Round 6 781 to the nearest 1 000.', '7 000', ['6 000', '6 800', '6 780'], 'Look at the 7. Go up.', True),
 q('What is the first significant figure of 0.0045?', '4', S(0, 5, 45), 'It is the first digit that is not zero.', True),
 q('Round 3.14159 to 2 decimal places.', '3.14', S(3.15, 3.1, 3.142), 'The third digit is 1.', rd('3.14159', '.01') == d('3.14')),
 q('How many significant figures does 507 have?', '3', S(2, 1, 5), 'A zero between two digits counts.', True),
 q('Round 85 to the nearest 10.', '90', S(80, 85, 100), '5 goes up.', True),
 q('Estimate 49 × 21.', '1 000', ['800', '1 500', '100'], '50 × 20.', True),
 q('Estimate 998 + 503.', '1 500', ['1 400', '1 600', '15 000'], '1 000 + 500.', True),
 q('Round 2.96 to 1 decimal place.', '3.0', S(2.9, 2.96, 3.1), 'The 9 becomes 10, so 1 more whole.', True),
 q('Round 45 678 to 2 significant figures.', '46 000', ['46', '45 000', '45 700'], 'The next digit is 6. Put zeros after.', sf('45678', 2) == 46000),
 q('Write 5 000 in standard form.', r'$5 \times 10^3$', T(r'5 \times 10^4', r'50 \times 10^2', r'0.5 \times 10^4'), 'The point moves 3 places.', True),
 q(r'$3.2 \times 10^2 =$', '$320$', T(32, 3200, 0.032), '3.2 × 100.', True),
 q('Round ₦249.60 to the nearest naira.', '₦250', ['₦249', '₦249.70', '₦300'], '60 kobo is more than half.', True),
 q('Which one is in standard form?', r'$4.5 \times 10^6$', T(r'45 \times 10^5', r'0.45 \times 10^7', r'4.5 \times 6^{10}'), 'The front number is from 1 to less than 10, and the base is 10.', True),
],
'Medium': [
 q('Round 0.045 67 to 2 significant figures.', '0.046', S(0.05, 0.045, 0.0457), 'Start counting from the 4.', sf('0.04567', 2) == d('0.046')),
 q('Write 0.000 72 in standard form.', r'$7.2 \times 10^{-4}$', T(r'7.2 \times 10^4', r'7.2 \times 10^{-3}', r'72 \times 10^{-5}'), 'The point moves 4 places to the right.', d('7.2')*d(10)**-4 == d('.00072')),
 q('Estimate 612 × 38.', '24 000', ['2 400', '18 000', '240 000'], '600 × 40.', True),
 q(r'Estimate $\frac{48.7 \times 5.1}{9.8}$.', '25', S(2.5, 250, 50), '50 × 5 ÷ 10.', True),
 q(r'$6.5 \times 10^4 =$', '65 000', ['6 500', '650 000', '6.50000'], 'The point moves 4 places to the right.', True),
 q('Round 99.96 to 3 significant figures.', '100', S(99.9, 99.96, 101), '99.96 goes up to 100.0, and with 3 s.f. we write 100.', sf('99.96', 3) == 100),
 q('A whole number is 250 to the nearest 10. What is the smallest that it can be?', '245', S(240, 249, 244), '245 is in the middle, and it goes up to 250. 244 goes to 240.', True),
 q('A whole number is 250 to the nearest 10. What is the largest that it can be?', '254', S(255, 259, 260), '255 goes up to 260.', True),
 q(r'$1.2 \times 10^3 + 3 \times 10^2 =$', r'$1.5 \times 10^3$', T(r'4.2 \times 10^5', r'4.2 \times 10^3', r'1.5 \times 10^5'), '1 200 + 300 = 1 500.', 1200+300 == 1500),
 q('How many significant figures does 0.040 80 have?', '4', S(2, 3, 6), '4, 0, 8 and the last 0. The zeros before the 4 don\'t count.', True),
 q('14 678 people were at a match, but a newspaper wrote 15 000. How did it round?', 'to the nearest 1 000', ['to the nearest 100', 'to the nearest 10', 'to 3 significant figures'], 'To the nearest 100, it would be 14 700. And to 3 s.f. it is also 14 700.', True),
 q(r'Write $\frac{22}{7}$ correct to 3 significant figures.', '3.14', S(3.143, 3.15, 3.142), '3.1428…', sf(str(22/7), 3) == d('3.14')),
 q(r'$(4 \times 10^3) \times (2 \times 10^2) =$', r'$8 \times 10^5$', T(r'8 \times 10^6', r'6 \times 10^5', r'8 \times 100^5'), '4 × 2, and 3 + 2.', True),
 q('Round 0.995 to 2 decimal places.', '1.00', S(0.99, 0.10, 1.01), 'The third digit is 5, so 0.99 goes up to 1.00.', rd('0.995', '.01') == 1),
 q('52 × 31 is estimated as 50 × 30 = 1 500. The real answer is', 'more than 1 500', ['less than 1 500', 'exactly 1 500', 'more than 2 000'], 'The two numbers were rounded down. It is 1 612.', 52*31 == 1612),
],
'Hard': [
 q('The side of a square is 8 cm, to the nearest cm. What is the <b>smallest</b> possible perimeter?', '30 cm', U('cm', 32, 31.5, 28), ['The side can be as small as 7.5 cm.', '4 × 7.5 = 30', '31.5 is for a person who rounded the perimeter and not the side.'], 4*7.5 == 30),
 q('Round 2.449 to 1 decimal place.', '2.4', S(2.5, 2.45, 2.0), ['The next digit is 4. Stop there.', 'If you go to 2.45 first, you will get 2.5, and it is wrong.'], rd('2.449', '.1') == d('2.4')),
 q(r'$(6 \times 10^5) \div (3 \times 10^{-2}) =$', r'$2 \times 10^7$', T(r'2 \times 10^3', r'2 \times 10^{-7}', r'18 \times 10^3'), ['6 ÷ 3 = 2', 'Subtract the powers: 5 − (−2) = 7'], 6e5/3e-2 == 2e7),
 q('How many whole numbers become 300 when you round them to the nearest 100?', '100', S(99, 50, 101), ['From 250 to 349.', '349 − 250 + 1 = 100'], sum((n+50)//100 == 3 for n in range(1000)) == 100),
 q('Round 0.009 99 to 2 significant figures.', '0.010', S(0.0099, 0.01, '0.10'), ['The first two are 9 and 9, and the next one is 9. So go up.', '0.0099 + 0.0001 = 0.0100. To show 2 s.f., write 0.010.', '0.01 shows only one significant figure.'], sf('0.00999', 2) == d('.01')),
 q('A bag of rice weighs 50 kg, and one grain weighs about 0.025 g. About how many grains are in the bag?', r'$2 \times 10^6$', T(r'2 \times 10^3', r'2 \times 10^5', r'1.25 \times 10^6'), ['50 kg = 50 000 g', '50 000 ÷ 0.025 = 2 000 000', 'Two million grains!'], 50000/.025 == 2e6),
 q('Three sticks are 2.4 m each. Ali rounds each one to the nearest metre, and then adds. Bisi adds first, and then rounds. What is the difference between their answers?', '1 m', U('m', 0, 0.4, 1.2), ['Ali: 2 + 2 + 2 = 6', 'Bisi: 7.2, which becomes 7', 'So round only at the end.'], round(3*2.4)-3*round(2.4) == 1),
 q(r'Find $(5 \times 10^3)^2$ in standard form.', r'$2.5 \times 10^7$', T(r'25 \times 10^6', r'2.5 \times 10^6', r'1 \times 10^7'), [r'$25 \times 10^6$', r'25 is too big for standard form: $2.5 \times 10^7$'], 5000**2 == 2.5e7),
 q('You have ₦20 000. You want 11 books at ₦1 790 each. Without exact multiplication, which reason <b>proves</b> that the money is enough?', '11 × 1 800 = 19 800, and the real price is less than that.', ['10 × 1 790 = 17 900, and it is less than 20 000.', '10 × 2 000 = 20 000.', '11 × 1 700 = 18 700, and it is less than 20 000.'], ['To prove that the money is enough, your guess must be <b>higher</b> than the real price.', 'The others use numbers that are too small, so they prove nothing.'], 11*1790 < 19800 <= 20000),
 q('A number becomes 0.05 when it is rounded to 1 significant figure. Which one can it be?', '0.0549', S(0.0448, 0.055, 0.0561), ['0.0549: the next digit is 4, so leave the 5.', '0.0448 gives 0.04, and the other two give 0.06.'], sf('0.0549', 1) == d('.05') and sf('0.0448', 1) == d('.04') and sf('.055', 1) == d('.06')),
 q('Which one is the biggest?', r'$1.1 \times 10^6$', T(r'9.9 \times 10^5', r'99 \times 10^4', r'0.0098 \times 10^8'), ['In ordinary numbers: 1 100 000, 990 000, 990 000 and 980 000.', 'Look at the power only after all of them are in standard form.'], 1.1e6 > 9.9e5 > .0098e8),
 q('The length of a rectangle is 10 cm and its width is 6 cm, each to the nearest cm. The area is <b>less than</b>', '68.25 cm²', U('cm²', 60, 77, 60.5), ['The length is less than 10.5, and the width is less than 6.5.', '10.5 × 6.5 = 68.25'], 10.5*6.5 == 68.25),
 q('√50.3 is nearest to which whole number?', '7', S(25, 8, 5), ['7 × 7 = 49 and 8 × 8 = 64.', '50.3 is very close to 49.'], round(sqrt(50.3)) == 7),
 q('3.□7 becomes 3.5 when it is rounded to 1 decimal place. What digit is in the box?', '4', S(5, 3, 6), ['The digit after the box is 7, so the box goes up by 1.', 'It becomes 5. So it was 4.'], rd('3.47', '.1') == d('3.5')),
 q(r'A number in standard form is $a \times 10^n$. We multiply it by 100, and the front number doesn\'t change. What is the new power?'.replace("\\'", "'"), '$n + 2$', T('100n', '2n', 'n + 100'), [r'$100 = 10^2$', r'$10^n \times 10^2 = 10^{n + 2}$'], True),
]}
