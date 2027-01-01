r"""Ratio, rate and percentage from zero. Edit the words here, then run: python3 tools/build_notes.py"""
from fractions import Fraction as F
from __main__ import eq, ex, sec, steps, table, turn
from kit import N, S, U, big, body, fr, head, hero, maker, scr, sl, svg
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Ratio, rate and percentage from zero', 'ratio-rate-and-percentage-from-zero', 'Ratio, rate and percentage: sharing, speed, proportion and percentages', 'Ratio, sharing, rate, speed, direct and inverse proportion, and percentages', 'One cup of rice needs two cups of water. Cook for 2 people or for 200 people, and that <b>law</b> doesn\'t change. A law like this is called a ratio.', 'Simple interest, discount and bills', 'simple-interest-discount-and-bills')
HERO = hero('Mix your juice. What is the ratio, and how strong is it?', '<svg viewBox="0 0 320 150" id="rj" aria-hidden="true"></svg>' + sl('ra', 'Cups of juice', 1, 12, 3) + sl('rb', 'Cups of water', 0, 12, 9) + big('rt', 'rw'), '#rj{width:100%;max-width:420px;display:block;margin:10px auto 0}', 'clamp(1.9rem,8.6vw,4.1rem)')
SCRIPT = scr(r'''const g=(a,b)=>b?g(b,a%b):a;
const go=()=>{const a=+$('ra').value,b=+$('rb').value,t=a+b,k=a/t;let h='';for(let i=0;i<t;i++)h+='<rect x="'+(8+(i%12)*17.5)+'" y="'+(20+(i/12|0)*48)+'" width="14" height="38" rx="2" fill="'+(i<a?'#e07b00':'#8cc9ea')+'" stroke="#121712" stroke-width="1.5"/>';$('rj').innerHTML=h+'<path d="M238 20l10 110h50l10-110z" fill="rgba(224,123,0,'+(.12+.88*k).toFixed(2)+')" stroke="#121712" stroke-width="3" stroke-linejoin="round"/>';const d=g(a,b)||1;
$('rt').textContent='juice : water = '+a/d+' : '+b/d;$('rw').textContent=b===0?'This is pure juice: 100%.':'Juice is '+a+' out of '+t+' cups, which is '+ +(k*100).toFixed(1)+'%.'+(d>1?' '+a+' : '+b+' is the same as '+a/d+' : '+b/d+'. The taste is the same.':'')};$('ra').oninput=go;$('rb').oninput=go;go();''')
BX = svg('Five equal boxes: two for Ada and three for Bola', ''.join(f'<rect class="{"fs" if i < 2 else "fp"}" x="{45+i*50}" y="12" width="50" height="36"/><text x="{70+i*50}" y="36">₦400</text>' for i in range(5)) + '<text x="95" y="70">Ada</text><text x="220" y="70">Bola</text>', t=82)
IDEAS = [('Ratio', [
 ('What is a ratio?', 'A <b>ratio</b> compares two things. There are 2 teachers and 30 students. We write the ratio of teachers to students as 2 : 30, and we read it as "2 to 30".', 'The <b>order</b> is important. Students to teachers is 30 : 2.', 'To make it simple, divide the two sides by the same number, as you do in fractions.', eq((r'2 : 30 = 1 : 15', 'one teacher for each 15 students')), 'Simplify 12 : 18.', 'Divide by 6: 2 : 3'),
 ('Use the same unit', 'What is the ratio of 50 cm to 2 m? It is not 50 : 2! First make them one unit.', eq((r'50\text{ cm} : 200\text{ cm} = 1 : 4', 'a ratio has no unit')), 'Find the ratio of 20 minutes to 1 hour.', '20 : 60 = 1 : 3'),
 ('Sharing in a ratio', 'Share ₦2 000 between Ada and Bola in the ratio 2 : 3.', steps([('Add the parts.', '2 + 3 = 5 boxes'), ('Find one box.', '2 000 ÷ 5 = ₦400'), ('Give out the boxes.', 'Ada: 2 × 400 = ₦800. Bola: 3 × 400 = ₦1 200.')]), BX, 'Check: 800 + 1 200 = 2 000. Correct.', 'Share 35 sweets in the ratio 3 : 4.', '35 ÷ 7 = 5. So 15 and 20.'),
 ('When you know only one side', 'The ratio of boys to girls is 2 : 3, and there are 18 girls. How many boys are there?', eq((r'3\text{ boxes} = 18 \so 1\text{ box} = 6', ''), (r'\text{boys} = 2 \times 6 = 12', '')), ex([('w', '18 ÷ 5 = 3.6'), ('r', '18 is only the girls. So divide by 3.')]), 'Read well: did they give you the <b>total</b>, or only one side?', 'Cement : sand = 1 : 4, and there are 20 buckets of sand. How many buckets of cement are there?', '20 ÷ 4 = 5')]),
('Rate and proportion', [
 ('Rate', 'A <b>rate</b> compares two different units. "For each <b>one</b>" is the secret: naira for 1 kg, words in 1 minute, kilometres in 1 hour.', eq((r'\text{speed} = \frac{\text{distance}}{\text{time}}', ''), (r'\frac{150\text{ km}}{2.5\text{ h}} = 60\text{ km/h}', '')), 'From it: distance = speed × time, and time = distance ÷ speed.', 'A car moves at 80 km/h. How far does it go in 3 hours?', '240 km'),
 ('Direct proportion', 'If you buy <b>more</b> oranges, you pay <b>more</b>. The two go up together. Find one, and then multiply.', eq((r'5\text{ books} = ₦1500 \so 1\text{ book} = ₦300', ''), (r'8\text{ books} = ₦2400', '')), '6 eggs are needed for 4 cakes. How many eggs are needed for 10 cakes?', '6 ÷ 4 = 1.5, and 1.5 × 10 = 15'),
 ('Inverse proportion', 'If <b>more</b> men come to work, the work needs <b>fewer</b> days. One goes up, and the other goes down. So first find the <b>total work</b>.', eq((r'12\text{ men} \times 10\text{ days} = 120\text{ man-days}', ''), (r'120 \div 8\text{ men} = 15\text{ days}', '')), ex([('w', '12 men need 10 days, so 24 men need 20 days.'), ('r', '24 men need only 5 days.')]), 'Food is enough for 20 people for 6 days. How long will it last for 30 people?', '120 ÷ 30 = 4 days')]),
('Percentage', [
 ('Out of a hundred', '<b>Per cent</b> means "out of 100". So 35% is 35 out of 100.', table(['Percentage', 'Fraction', 'Decimal'], [('50%', fr(1, 2), '0.5'), ('25%', fr(1, 4), '0.25'), ('20%', fr(1, 5), '0.2'), ('10%', fr(1, 10), '0.1'), ('12½%', fr(1, 8), '0.125')]), 'To change a fraction to a percentage, multiply by 100.', f'Change {fr(3, 5)} to a percentage.', '3 ÷ 5 × 100 = 60%'),
 ('A percentage of a number', eq((r'15\%\text{ of }240 = \frac{15}{100} \times 240 = 36', '')), 'In your head, start from 10%. 10% of 240 is 24. Half of it, 5%, is 12. Together, 36.', 'Find 30% of 90.', '10% is 9. So 27.'),
 ('One number as a percentage of another', 'You scored 18 out of 24. What percentage is it?', eq((r'\frac{18}{24} \times 100\% = 75\%', '')), 'So you can compare two tests. 18 out of 25 is 72%, and 30 out of 40 is 75%. The second one is better.', 'There are 90 pupils, and 9 are absent. What percentage is it?', '10%'),
 ('Going up and coming down', 'The price of a ₦200 pen goes up by 15%. Add the 15% to the 100% that was there: 115%.', eq((r'200 \times \frac{115}{100} = 230', 'an increase'), (r'80 \times \frac{75}{100} = 60', 'a decrease of 25%: 75% is left')), 'To find a percentage change, divide by the <b>old</b> number:', eq((r'\frac{\text{change}}{\text{old}} \times 100\%', '')), 'A price goes from ₦500 to ₦600. Find the percentage increase.', r'$\frac{100}{500} \times 100\% = 20\%$')])]
WORK = [
 ('Share ₦4 500 in the ratio 2 : 3 : 4.', [eq((r'2 + 3 + 4 = 9', ''), (r'4500 \div 9 = 500', ''))], '₦1 000, ₦1 500 and ₦2 000'),
 ('The ages of a father and his son are in the ratio 7 : 2. The father is 30 years older. Find their ages.', ['The difference is 7 − 2 = 5 boxes.', eq((r'5\text{ boxes} = 30 \so 1\text{ box} = 6', ''))], '42 and 12'),
 ('A : B = 2 : 3 and B : C = 4 : 5. Find A : B : C.', ['B must be the same number in the two ratios. The L.C.M. of 3 and 4 is 12.', eq((r'A : B = 8 : 12', '× 4'), (r'B : C = 12 : 15', '× 3'))], '8 : 12 : 15'),
 ('On a map, 1 cm means 50 000 cm. Two villages are 4 cm apart on the map. Find the real distance in km.', [eq((r'4 \times 50000 = 200000\text{ cm}', ''), (r'= 2000\text{ m} = 2\text{ km}', ''))], '2 km'),
 ('20% of a number is 14. Find the number.', [eq((r'20\% = 14 \so 10\% = 7 \so 100\% = 70', ''))], '70'),
 ('After an increase of 10%, a bag costs ₦5 500. What was the old price?', ['₦5 500 is 110% of the old price.', eq((r'1\% = 5500 \div 110 = 50', ''), (r'100\% = 5000', ''))], '₦5 000. (Don\'t take 10% of ₦5 500!)'),
 ('A bus leaves at 9:20 a.m. and travels 210 km at 60 km/h. When does it arrive?', [eq((r'210 \div 60 = 3.5\text{ hours}', '3 hours 30 minutes'))], '12:50 p.m.')]
EX = len(WORK)
BODY = body(sec('The soup that lost its taste', 'Aunty Rose cooks soup for 5 people with 2 spoons of salt. It is perfect. One day, 20 visitors came. She used 4 times as much water, 4 times as much meat, and... the same 2 spoons of salt. Nobody finished the soup.', 'What went wrong? She broke the <b>ratio</b>. When one side is multiplied by 4, the other side must also be multiplied by 4. So she needed 8 spoons.', turn('She wants to cook the same soup for 15 people. How many spoons of salt does she need?', '15 is 3 times 5. So 3 × 2 = 6 spoons.')), IDEAS, WORK,
 [('50 cm to 2 m is 50 : 2', 'Use {one unit}: 1 : 4.'), ('Dividing one side by the total of the parts', 'If 18 is only the girls, divide by the {girls\'} part.'), ('More men, more days', 'More men need {fewer} days.'), ('Dividing the change by the new price', 'Divide by the {old} price.'), ('To go back after a 10% rise, take away 10%', 'Divide by {110}, and multiply by 100.'), ('Writing the ratio in the wrong order', 'Follow the order of the {words}.')],
 [('ratio', 'simplify it like a fraction'), ('share', 'total ÷ sum of the parts'), ('speed', 'distance ÷ time'), ('direct', 'find one, then multiply'), ('inverse', 'find the total work, then divide'), ('x%', r'$\frac{x}{100}$'), ('A as a % of B', r'$\frac{A}{B} \times 100\%$'), ('increase by 15%', '× 1.15'), ('decrease by 25%', '× 0.75'), ('% change', r'$\frac{\text{change}}{\text{old}} \times 100\%$')])
q = maker(338)
LEVELS = {
'Easy': [
 q('Simplify 6 : 9.', '2 : 3', ['3 : 2', '1 : 3', '3 : 6'], 'Divide the two by 3.', F(6, 9) == F(2, 3)),
 q('What fraction is 25%?', fr(1, 4), [fr(2, 5), fr(1, 25), fr(1, 5)], '25 out of 100.', True),
 q('Find 10% of 300.', '30', S(3, 290, 310), '300 ÷ 10.', True),
 q('Find 50% of 80.', '40', S(50, 30, 130), 'Half of 80.', True),
 q('Something is shared in the ratio 3 : 5. How many parts are there altogether?', '8', S(2, 15, 5), '3 + 5.', True),
 q(f'Write {fr(7, 100)} as a percentage.', '7%', ['70%', '0.7%', '93%'], 'Per cent means out of 100.', True),
 q('Share 20 mangoes in the ratio 1 : 3. What is the bigger share?', '15', S(5, 10, 12), '20 ÷ 4 = 5, and 3 × 5 = 15.', True),
 q('A car goes 120 km in 2 hours. What is its speed?', '60 km/h', U('km/h', 240, 122, 30), '120 ÷ 2.', True),
 q('30 out of 60 pupils are boys. What percentage is it?', '50%', ['30%', '60%', '20%'], 'It is half.', True),
 q(f'Change {fr(1, 5)} to a percentage.', '20%', ['5%', '15%', '50%'], '100 ÷ 5.', True),
 q('Write 0.35 as a percentage.', '35%', ['3.5%', '0.35%', '350%'], '0.35 × 100.', True),
 q('5 books cost ₦1 000. How much is one book?', '₦200', N(500, 995, 5000), '1 000 ÷ 5.', True),
 q('4 : x = 2 : 3. Find x.', '6', S(5, 3, 8), '2 became 4, so 3 becomes 6.', F(4, 6) == F(2, 3)),
 q('Find 1% of 500.', '5', S(50, 499, 0.5), '500 ÷ 100.', True),
 q('What is the ratio of 50 cm to 1 m?', '1 : 2', ['50 : 1', '2 : 1', '1 : 50'], '50 cm : 100 cm.', True),
],
'Medium': [
 q('Share ₦4 500 in the ratio 2 : 3 : 4. What is the largest share?', '₦2 000', N(1500, 500, 1800), '500 for one part, and 4 parts.', 4500/9*4 == 2000),
 q('Find 15% of 240.', '36', S(24, 16, 360), '24 + 12.', .15*240 == 36),
 q('A girl scored 18 out of 24. What percentage is it?', '75%', ['18%', '72%', '80%'], f'{fr(3, 4)} of 100.', 18/24 == .75),
 q('Increase ₦200 by 15%.', '₦230', N(215, 30, 245), '200 + 30.', 200*115/100 == 230),
 q('Decrease 80 by 25%.', '60', S(55, 20, 100), '80 − 20.', 80*.75 == 60),
 q('12 men can do a job in 10 days. How long will 8 men need?', '15 days', U('days', 12, 7, 6), '120 man-days ÷ 8.', 12*10/8 == 15),
 q('The ratio of boys to girls is 2 : 3, and there are 18 girls. How many boys are there?', '12', S(27, 6, 9), '3 parts are 18, so 1 part is 6.', 18/3*2 == 12),
 q('A bus travels 300 km at 75 km/h. How long does it take?', '4 hours', U('hours', 5, 3, 2.5), '300 ÷ 75.', 300/75 == 4),
 q('What is the ratio of 45 minutes to 2 hours?', '3 : 8', ['45 : 2', '9 : 24', '8 : 3'], '45 : 120. Divide by 15. (9 : 24 is not in the simplest form.)', F(45, 120) == F(3, 8)),
 q('6 eggs make 5 cakes. How many eggs make 15 cakes?', '18', S(16, 12, 30), '15 is 3 times 5.', True),
 q('What fraction is 12½%?', fr(1, 8), [fr(1, 12), fr(1, 6), fr(2, 25)], '12.5 is half of 25, and 25% is a quarter.', F(125, 1000) == F(1, 8)),
 q('20% of a number is 14. Find the number.', '70', S(2.8, 34, 280), '10% is 7, so 100% is 70.', 70*.2 == 14),
 q('A typist types 45 words in a minute. How long will she need for 900 words?', '20 minutes', U('minutes', 45, 18, 25), '900 ÷ 45.', 900/45 == 20),
 q('The scale of a map is 1 : 50 000. What real distance does 4 cm show?', '2 km', U('km', 20, 200, 0.2), '4 × 50 000 = 200 000 cm.', 4*50000/100000 == 2),
 q('A price goes from ₦800 to ₦1 000. What is the percentage increase?', '25%', ['20%', '200%', '80%'], '200 ÷ 800. Divide by the old price.', 200/800 == .25),
],
'Hard': [
 q('A : B = 2 : 3 and B : C = 4 : 5. Find A : C.', '8 : 15', ['2 : 5', '4 : 5', '6 : 20'], ['Make B equal: 8 : 12 and 12 : 15.', 'So A : C = 8 : 15.'], F(2, 3)*F(4, 5) == F(8, 15)),
 q('A price goes up by 20%, and then it comes down by 20%. What is the final change?', 'a decrease of 4%', ['no change', 'an increase of 4%', 'a decrease of 2%'], ['Start with ₦100. It goes up to ₦120.', '20% of 120 is 24, so ₦96.'], 120*.8 == 96),
 q('40 litres of a mixture have milk and water in the ratio 3 : 1. How much water must be added to make the ratio 3 : 2?', '10 litres', U('litres', 20, 15, 8), ['Milk: 30. Water: 10.', 'The milk doesn\'t change: 3 parts are 30, so 1 part is 10.', 'The water must be 20. Add 10.'], F(30, 20) == F(3, 2)),
 q('60% of a class are girls. 25% of the girls and 50% of the boys wear glasses. What percentage of the class wears glasses?', '35%', ['75%', '37.5%', '30%'], ['Imagine 100 students: 60 girls and 40 boys.', '15 girls and 20 boys: 35.'], .25*60+.5*40 == 35),
 q('Two friends share some money in the ratio 5 : 3. One gets ₦400 more than the other. How much did they share?', '₦1 600', N(3200, 1000, 800), ['The difference is 2 parts, and it is ₦400.', '1 part is ₦200, and there are 8 parts.'], 8*200 == 1600),
 q('12 men who work 8 hours a day finish a job in 9 days. How many days will 8 men need, if they work 6 hours a day?', '18 days', U('days', 6, 8, 13.5), ['The total work is 12 × 8 × 9 = 864 hours.', 'In one day, they do 8 × 6 = 48 hours.', '864 ÷ 48 = 18'], 12*8*9/48 == 18),
 q('After a 10% increase, a bag costs ₦5 500. What was the price before?', '₦5 000', N(4950, 5400, 6050), ['₦5 500 is 110%.', '1% is ₦50, so 100% is ₦5 000.', '₦4 950 is for a person who took 10% of the new price.'], 5000*1.1 == 5500 or round(5000*1.1) == 5500),
 q('What is 30% of 50% of a number?', '15% of it', ['80% of it', '20% of it', '1.5% of it'], ['Take 100. 50% is 50.', '30% of 50 is 15.'], .3*50 == 15),
 q('A watermelon weighs 10 kg, and 99% of it is water. After some days in the sun, 98% of it is water. What does it weigh now?', '5 kg', U('kg', 9.9, 9, 9.8), ['The part that is not water is 1% of 10 kg = 0.1 kg. It doesn\'t dry.', 'Now that 0.1 kg is 2% of the watermelon.', '0.1 ÷ 0.02 = 5. Surprising, but true!'], round(.1/.02, 9) == 5),
 q('The ages of a father and his son are in the ratio 3 : 1. In 10 years, the ratio will be 2 : 1. How old is the father now?', '30', S(40, 45, 24), ['Let them be 3 boxes and 1 box.', r'$3b + 10 = 2(b + 10)$, so $b = 10$', 'The father is 30. Check: 40 and 20.'], F(30+10, 10+10) == 2),
 q('x is 25% more than y. By what percentage is y less than x?', '20%', ['25%', '75%', '30%'], ['Let y = 100. Then x = 125.', 'The difference, 25, out of 125 is 20%.', 'We divide by 125 now, because we compare with x.'], 25/125 == .2),
 q('Two numbers are in the ratio 3 : 4. If you add 6 to each one, the ratio becomes 6 : 7. What is the bigger number?', '8', S(6, 14, 12), ['Try the pairs 3 and 4, 6 and 8, 9 and 12.', '6 + 6 = 12 and 8 + 6 = 14, and 12 : 14 = 6 : 7.'], F(12, 14) == F(6, 7)),
 q('50% of a number is 12 more than 30% of the same number. Find the number.', '60', S(24, 40, 120), ['The difference is 20% of the number.', '20% is 12, so 100% is 60.'], .5*60-.3*60 == 12),
 q('A man walks to work at 4 km/h and returns on the same road at 6 km/h. The whole journey takes 1 hour. How far is his work?', '2.4 km', U('km', 2.5, 5, 2), ['Try 12 km: 3 hours going and 2 hours returning make 5 hours.', 'He has only 1 hour. So 12 ÷ 5 = 2.4 km.', 'The mean speed is not 5 km/h.'], abs(2.4/4+2.4/6-1) < 1e-9),
 q('A shop adds 50% to its cost price. Then it sells at a discount of 20%. What is its profit, as a percentage of the cost?', '20%', ['30%', '40%', '10%'], ['Cost ₦100. Marked price ₦150.', '20% of 150 is 30, so it sells at ₦120.', 'Profit: ₦20 on ₦100.'], 150*.8 == 120),
]}
