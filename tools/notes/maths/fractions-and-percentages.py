r"""Fractions, decimals, approximation, percentages and business maths. Edit the words here, then run: python3 tools/build_notes.py"""
from fractions import Fraction as F
from __main__ import asker, count, eq, ex, rules, sec, steps, table, turn, work
NAME, OLD = 'Fractions and percentages', 'fractions-and-percentages'
TITLE = 'Fractions, percentages and business maths: notes, worked examples and 45 questions'
DESC = 'Fractions, decimals, approximation, percentages, profit and loss, interest, ratio, rates, shares and VAT in very simple English for JAMB and WAEC students, with worked examples and 45 Easy, Medium and Hard questions.'
LEAD = 'This is the mathematics of the market. Prices, discounts, change, interest and sharing money are all <b>parts of a whole</b>.'
NEXT = '<a href="/quizzes/study-notes/mathematics/indices-logarithms-and-surds/">Next: Indices, logarithms and surds</a>'
HERO = '''<div class="play hun"><p>There are 100 small squares. Colour some of them.</p><div class="gd" id="hg" aria-hidden="true"></div><label class="sl" for="hr">Move this</label><input type="range" id="hr" min="0" max="100" value="40"><div class="tri" aria-live="polite"><p><small>Fraction</small><b id="h1"></b></p><p><small>Decimal</small><b id="h2"></b></p><p><small>Percentage</small><b id="h3"></b></p></div></div>
<style>.top h1{font-size:clamp(2.1rem,10vw,4.8rem)}.gd{display:grid;grid-template-columns:repeat(20,1fr);gap:3px;margin:14px 0}.gd i{aspect-ratio:1;background:#d9e6d9;border-radius:2px;transition:background .2s}.gd .on{background:var(--gold)}.sl{display:block;font-weight:700;font-size:15px}.hun input{width:100%;height:44px;accent-color:var(--g)}.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.tri p{margin:0!important}.tri small{display:block;font-size:15px;color:var(--mute)}.tri b{font:800 clamp(1.4rem,6.4vw,2.1rem)/1.3 Archivo,sans-serif;letter-spacing:-.02em}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i);for(let i=0;i<100;i++)$('hg').append(document.createElement('i'));
const g=(a,b)=>b?g(b,a%b):a,show=()=>{const v=+$('hr').value,d=g(v,100);[...$('hg').children].forEach((x,i)=>x.className=i<v?'on':'');$('h1').textContent=v===0?'0':v===100?'1':v/d+'/'+100/d;$('h2').textContent=v/100;$('h3').textContent=v+'%'};$('hr').oninput=show;show();
}</script>'''
IDEAS = [('Fractions and decimals', [
 ('What is a fraction?', r'You cut one loaf into 8 equal slices and eat 3. You ate $\frac{3}{8}$ of it. The bottom number (<b>denominator</b>) tells you how many equal parts there are. The top number (<b>numerator</b>) tells you how many parts you took.',
  r'$\frac{3}{8}$, $\frac{6}{16}$ and $\frac{30}{80}$ are the same amount. You may multiply or divide the top and the bottom by the <b>same</b> number, and nothing changes.',
  r'Write $\frac{18}{24}$ in its lowest terms.', r'Divide both by 6: $\frac{3}{4}$.'),
 ('Adding and subtracting', 'You can\'t add slices of different sizes. First cut them to the same size. So find a common denominator (the L.C.M.).',
  eq((r'\frac{2}{3} + \frac{1}{4} = \frac{8}{12} + \frac{3}{12}', 'the L.C.M. of 3 and 4 is 12'), (r'= \frac{11}{12}', 'add the tops only')),
  r'Never add the bottoms. $\frac{1}{2} + \frac{1}{2}$ is a whole loaf, not $\frac{2}{4}$.', r'Find $\frac{5}{6} - \frac{1}{2}$.', r'$\frac{5}{6} - \frac{3}{6} = \frac{2}{6} = \frac{1}{3}$'),
 ('Multiplying and dividing', 'To multiply, go straight: top times top, bottom times bottom. To divide, turn the <b>second</b> fraction upside down and multiply.',
  eq((r'\frac{3}{4} \times \frac{2}{9} = \frac{6}{36} = \frac{1}{6}', ''), (r'\frac{3}{4} \div \frac{2}{9} = \frac{3}{4} \times \frac{9}{2} = \frac{27}{8} = 3\frac{3}{8}', '')),
  r'Change a mixed number first. $2\frac{1}{3}$ is $\frac{2 \times 3 + 1}{3} = \frac{7}{3}$.', r'Find $1\frac{1}{2} \div \frac{3}{4}$.', r'$\frac{3}{2} \times \frac{4}{3} = 2$'),
 ('BODMAS: the order of work', 'When many signs come together, follow this order: <b>B</b>rackets, <b>O</b>f, <b>D</b>ivision, <b>M</b>ultiplication, <b>A</b>ddition, <b>S</b>ubtraction.',
  eq((r'\frac{1}{2} + \frac{1}{4} \text{ of } \frac{2}{3} \div \frac{1}{3}', ''), (r'= \frac{1}{2} + \frac{1}{6} \div \frac{1}{3}', 'of comes first'), (r'= \frac{1}{2} + \frac{1}{2}', 'then division'), (r'= 1', 'then addition')),
  'Division and multiplication have the same strength, so work from left to right. Addition and subtraction are the same.', r'Find $12 - 6 \div 2$.', r'Divide first: $12 - 3 = 9$.'),
 ('Fractions, decimals and percentages are triplets', 'They are three ways to write one amount.',
  table(['To change', 'Do this', 'Example'], [('fraction to decimal', 'divide the top by the bottom', r'$\frac{3}{8} = 0.375$'), ('decimal to %', 'multiply by 100', r'$0.375 = 37.5\%$'), ('% to fraction', 'put it over 100', r'$45\% = \frac{45}{100} = \frac{9}{20}$')]),
  r'For a repeating decimal, like 0.777…, let it be x and multiply by 10:', eq((r'x = 0.777\dots', ''), (r'10x = 7.777\dots', ''), (r'9x = 7,\quad x = \frac{7}{9}', 'subtract the first from the second')),
  r'Change 0.35 to a fraction.', r'$\frac{35}{100} = \frac{7}{20}$')]),
('Approximation', [
 ('Decimal places', 'Count the digits <b>after the point</b>. Look at the next digit. If it is 5 or more, add 1 to the last one you keep. If it is 4 or less, leave it.',
  eq((r'4.3762 \approx 4.38', 'to 2 decimal places: the next digit is 6'), (r'4.3762 \approx 4.376', 'to 3 decimal places: the next digit is 2')), 'Write 7.0951 to 2 decimal places.', 'The next digit is 5, so 9 goes up to 10. It becomes {7.10}. Keep the zero!'),
 ('Significant figures', 'Begin to count from the <b>first digit that is not zero</b>. After that, every digit counts, even zero.',
  table(['Number', 'To 2 significant figures', 'Why'], [('0.004067', '0.0041', 'the zeros in front do not count'), ('53 812', '54 000', 'fill the empty places with zeros'), ('3.02', '3.0', 'the zero in the middle counts')]),
  ex([('w', '53 812 is 54 to 2 significant figures.'), ('r', '53 812 is 54 000 to 2 significant figures.')]), 'Write 0.050 74 to 3 significant figures.', 'Count from 5: 5, 0, 7. The next digit is 4. So it is {0.0507}.'),
 ('Percentage error', 'You measured something, but you were not perfect. How bad was the mistake?',
  eq((r'\text{error} = \text{the difference between the two values}', ''), (r'\text{percentage error} = \frac{\text{error}}{\text{actual value}} \times 100\%', 'put the actual value at the bottom')),
  'A student measured a 20 cm line as 19.5 cm.', eq((r'\frac{0.5}{20} \times 100\% = 2.5\%', '')), 'The most common mistake is to divide by the measured value, 19.5. Always divide by the <b>true</b> one.',
  'A 50 kg bag was weighed as 52 kg. Find the percentage error.', r'$\frac{2}{50} \times 100\% = 4\%$')]),
('Percentages and money', [
 ('Percentage of an amount, increase and decrease', r'"Per cent" means "out of 100". So 15% of ₦4000 is $\frac{15}{100} \times 4000 = 600$.',
  'For an increase or a decrease, there is a quick way. Think of the old amount as 100%.', eq((r'\text{increase by } 15\%: \quad \times 1.15', '100% + 15% = 115%'), (r'\text{decrease by } 15\%: \quad \times 0.85', '100% − 15% = 85%')),
  'Now a trap. A price goes up by 10%, then comes down by 10%. Is it back to the same price? <b>No.</b> ₦1000 becomes ₦1100, then ₦990. The second 10% was taken from a bigger amount.',
  'Increase ₦800 by 25%.', r'$800 \times 1.25 = 1000$. So it is ₦1000.'),
 ('Going back to the old price', 'After a 20% increase, rice costs ₦60 000. What was the old price? Many people take 20% off ₦60 000. That is wrong.',
  eq((r'120\% \text{ is } 60000', 'the new price is 120% of the old one'), (r'\text{old price} = \frac{60000}{1.2} = 50000', 'divide, don\'t subtract')),
  'Check: 20% of ₦50 000 is ₦10 000, and they add up to ₦60 000. Correct.', 'After a 10% discount, a shoe costs ₦9000. Find the old price.', r'$\frac{9000}{0.9} = 10000$. So it was ₦10 000.'),
 ('Profit and loss', 'The <b>cost price</b> (C.P.) is what the trader paid. The <b>selling price</b> (S.P.) is what you paid the trader.',
  eq((r'\text{profit} = S.P. - C.P.', ''), (r'\text{profit } \% = \frac{\text{profit}}{C.P.} \times 100\%', 'always over the cost price')),
  'She bought a bag for ₦5000 and sold it for ₦6500. The profit is ₦1500.', eq((r'\frac{1500}{5000} \times 100\% = 30\%', '')), 'He bought a phone for ₦80 000 and sold it for ₦72 000. Find the percentage loss.', r'The loss is ₦8000. $\frac{8000}{80000} \times 100\% = 10\%$'),
 ('Simple interest', 'You keep money in a bank, and the bank pays you for it. That payment is the <b>interest</b>. In simple interest, you earn the same amount each year.',
  eq((r'I = \frac{P \times R \times T}{100}', 'P is the money, R is the rate per year, T is the time in years'), (r'A = P + I', 'A is the total amount')),
  'If the time is in months, divide by 12 first. Nine months is $\\frac{9}{12} = \\frac{3}{4}$ of a year. This is the trap they use most.',
  'Find the simple interest on ₦20 000 for 3 years at 5%.', r'$\frac{20000 \times 5 \times 3}{100} = 3000$. So it is ₦3000.'),
 ('Compound interest', 'Here, the interest also earns interest. Each year, you begin with a bigger amount.',
  eq((r'A = P(1 + \frac{R}{100})^n', 'n is the number of years'), (r'A = 10000 \times 1.1^2 = 12100', '₦10 000 for 2 years at 10%')),
  'So the compound interest is ₦2100. Simple interest would give only ₦2000. The ₦100 more is the interest on the first year\'s interest.', 'Find the compound interest on ₦5000 for 2 years at 20%.', r'$5000 \times 1.2^2 = 7200$. So the interest is ₦2200.')]),
('Sharing and comparing', [
 ('Ratio', 'A ratio compares amounts in the <b>same unit</b>. 50 kobo to ₦2 is 50 : 200, which is 1 : 4. It is not 50 : 2.',
  'To share money in a ratio, add the parts first.', eq((r'\text{share } 12000 \text{ in the ratio } 1 : 2 : 3', ''), (r'1 + 2 + 3 = 6 \text{ parts}', ''), (r'\text{one part} = 12000 \div 6 = 2000', ''), (r'2000,\quad 4000,\quad 6000', 'check: they add up to 12 000')),
  'Share ₦900 in the ratio 4 : 5.', 'One part is ₦100. So {₦400 and ₦500}.'),
 ('Joining two ratios', 'If A : B is 2 : 3 and B : C is 4 : 5, what is A : B : C? B has two different numbers, 3 and 4. Make them the same. The L.C.M. is 12.',
  eq((r'A : B = 2 : 3 = 8 : 12', 'multiply by 4'), (r'B : C = 4 : 5 = 12 : 15', 'multiply by 3'), (r'A : B : C = 8 : 12 : 15', '')), 'If P : Q = 1 : 2 and Q : R = 3 : 1, find P : Q : R.', '3 : 6 and 6 : 2, so it is {3 : 6 : 2}.'),
 ('Rates and workers', 'If 4 men finish a job in 6 days, how long will 8 men take? More men, <b>fewer</b> days. So first find the total work.',
  eq((r'4 \times 6 = 24 \text{ man-days}', 'the size of the job'), (r'24 \div 8 = 3 \text{ days}', '')), 'If two people work at different speeds, add what each one does in <b>one day</b>.',
  eq((r'\frac{1}{3} + \frac{1}{6} = \frac{1}{2}', 'one person takes 3 days, and the other takes 6'), (r'\text{together: } 2 \text{ days}', 'half the job each day')), '5 women weave a mat in 8 days. How long will 10 women take?', r'$5 \times 8 = 40$, and $40 \div 10 = 4$ days.'),
 ('Shares and dividends', 'A company cuts itself into small pieces called <b>shares</b>. If you buy some, you own a small part. Each year, the company may share its profit with you. That money is called a <b>dividend</b>.',
  eq((r'\text{number of shares} = \frac{\text{your money}}{\text{price of one share}}', ''), (r'\text{dividend} = \text{number of shares} \times \text{dividend on one share}', '')),
  'With ₦30 000, you buy shares at ₦1.50 each. That is 20 000 shares. If the dividend is 10k on each share, you get ₦2000.',
  'You have 500 shares, and the dividend is 20k per share. How much do you get?', r'$500 \times 0.20 = 100$. So it is ₦100.'),
 ('V.A.T.', 'Value Added Tax is a small percentage that you pay to the government when you buy things. The question will give you the rate.',
  eq((r'\text{you pay} = \text{price} \times (1 + \frac{\text{rate}}{100})', '')), 'Read the question well. "₦5000 plus VAT" means VAT is <b>not</b> inside it yet. "₦5000, VAT included" means it is already inside, so you must <b>divide</b> to find the real price.',
  'A bag costs ₦4000 plus VAT at 7.5%. How much will you pay?', r'$4000 \times 1.075 = 4300$. So you will pay ₦4300.')])]
WORK = [
 (r'Simplify $3\frac{1}{2} - 1\frac{2}{3} \times \frac{3}{5}$.', ['Multiplication comes before subtraction.', eq((r'1\frac{2}{3} \times \frac{3}{5} = \frac{5}{3} \times \frac{3}{5} = 1', ''), (r'3\frac{1}{2} - 1 = 2\frac{1}{2}', ''))], r'$2\frac{1}{2}$'),
 (r'Simplify $\frac{\frac{2}{3} + \frac{1}{2}}{\frac{3}{4} - \frac{1}{6}}$.', ['Solve the top and the bottom separately.', eq((r'\frac{2}{3} + \frac{1}{2} = \frac{7}{6}', 'top'), (r'\frac{3}{4} - \frac{1}{6} = \frac{7}{12}', 'bottom'), (r'\frac{7}{6} \times \frac{12}{7} = 2', 'turn the bottom one over'))], '$2$'),
 (r'Evaluate $\frac{0.036 \times 0.5}{0.0009}$.', ['Clear the points. Multiply the top and the bottom by 10 000.', eq((r'0.036 \times 0.5 = 0.018', ''), (r'\frac{0.018}{0.0009} = \frac{180}{9} = 20', ''))], '$20$'),
 ('Change 0.272727… to a fraction.', ['Two digits repeat, so multiply by 100.', eq((r'100x = 27.2727\dots', ''), (r'x = 0.2727\dots', ''), (r'99x = 27', 'subtract'), (r'x = \frac{27}{99} = \frac{3}{11}', ''))], r'$\frac{3}{11}$'),
 ('A boy spent ⅓ of his money on food and ¼ of the <b>remainder</b> on transport. He had ₦6000 left. How much did he have at first?', ['Watch the word "remainder". The second fraction is not taken from all the money.', eq((r'\text{after food: } \frac{2}{3}', ''), (r'\text{transport: } \frac{1}{4} \times \frac{2}{3} = \frac{1}{6}', ''), (r'\text{left: } \frac{2}{3} - \frac{1}{6} = \frac{1}{2}', '')), r'Half of the money is ₦6000.'], '₦12 000'),
 ('A rod was measured as 2.55 m, but its real length is 2.50 m. Find the percentage error.', [eq((r'\frac{2.55 - 2.50}{2.50} \times 100\% = \frac{0.05}{2.50} \times 100\%', ''), (r'= 2\%', ''))], '2%'),
 ('By selling a radio for ₦13 200, a trader made a profit of 10%. For how much should she sell it to make 25%?', ['First, go back to the cost price.', eq((r'C.P. = \frac{13200}{1.10} = 12000', ''), (r'S.P. = 12000 \times 1.25 = 15000', ''))], '₦15 000'),
 ('At what rate will ₦40 000 give a simple interest of ₦4500 in 18 months?', ['18 months is 1.5 years.', eq((r'R = \frac{100 \times I}{P \times T}', ''), (r'= \frac{100 \times 4500}{40000 \times 1.5} = \frac{450000}{60000} = 7.5', ''))], '7.5% per year'),
 ('₦46 000 was shared among Ade, Bola and Chidi. Ade : Bola is 2 : 3, and Bola : Chidi is 2 : 5. How much did Chidi get?', ['Make Bola the same. The L.C.M. of 3 and 2 is 6.', eq((r'A : B = 4 : 6,\quad B : C = 6 : 15', ''), (r'A : B : C = 4 : 6 : 15', 'total 25 parts'), (r'\frac{15}{25} \times 46000 = 27600', ''))], '₦27 600'),
 ('Tap A fills a tank in 4 hours. Tap B fills it in 6 hours. A hole at the bottom empties a full tank in 12 hours. If all three are open, how long will it take to fill the tank?', ['Find the work done in one hour. The hole removes water, so subtract it.', eq((r'\frac{1}{4} + \frac{1}{6} - \frac{1}{12} = \frac{3 + 2 - 1}{12} = \frac{1}{3}', 'one-third of the tank each hour'))], '3 hours'),
 ('A meal costs ₦8600, and 7.5% VAT is already inside. How much is the VAT?', ['Don\'t take 7.5% of ₦8600. That amount is 107.5% already.', eq((r'\text{real price} = \frac{8600}{1.075} = 8000', ''), (r'\text{VAT} = 8600 - 8000 = 600', ''))], '₦600')]
EX = len(WORK)
BODY = (
 sec('Three people, one loaf', 'Three people look at the same piece of bread. The first says, "You ate <b>half</b>." The second says, "You ate <b>0.5</b> of it." The third says, "You ate <b>50%</b>." Are they fighting? No. They said the same thing in three ways.',
  'In an exam, choose the way that makes the work easy. To find 25% of ₦800, don\'t press the calculator. Say "one-quarter of ₦800", and the answer is ₦200.',
  turn('What is the easy way to find 75% of ₦1200?', r'75% is $\frac{3}{4}$. One-quarter is ₦300, so three-quarters is {₦900}.'))
 + sec('Know these by heart', 'They will save you minutes in the exam.', table(['Fraction', 'Decimal', 'Percentage'], [(r'$\frac{1}{2}$', '0.5', '50%'), (r'$\frac{1}{3}$', '0.333…', r'$33\frac{1}{3}\%$'), (r'$\frac{1}{4}$', '0.25', '25%'), (r'$\frac{1}{5}$', '0.2', '20%'), (r'$\frac{1}{8}$', '0.125', r'$12\frac{1}{2}\%$'), (r'$\frac{3}{4}$', '0.75', '75%'), (r'$\frac{2}{3}$', '0.666…', r'$66\frac{2}{3}\%$')]))
 + sec(f'{count(IDEAS)} lessons', 'Take a pen. Read one lesson, answer the question under it, then go to the next.', rules(IDEAS), id='ideas')
 + sec(f'{EX} worked examples', 'They begin gently and become harder. Cover the steps, try each one on paper, then compare.', work(WORK), id='examples')
 + sec('Mistakes that steal your marks', table(['Mistake', 'Correct it'], [('Adding the bottoms of fractions', 'Use the {L.C.M.}'), ('Counting the zeros in front as significant figures', 'Start from the first digit that is {not zero}.'), ('Percentage error over the measured value', 'Put the {actual} value at the bottom.'), ('Profit % over the selling price', 'Put the {cost} price at the bottom.'), ('Using months as years', 'Divide by {12}.'), ('Subtracting to find the old price', '{Divide} by 1.2, 0.9 and so on.'), ('Missing the word "remainder"', 'Find what is left {first}.')]))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['You need', 'Use this'], [('percentage error', r'$\frac{\text{error}}{\text{actual}} \times 100\%$'), ('profit %', r'$\frac{\text{profit}}{C.P.} \times 100\%$'), ('simple interest', r'$\frac{PRT}{100}$'), ('compound amount', r'$P(1 + \frac{R}{100})^n$'), ('increase by r%', r'$\times (1 + \frac{r}{100})$'), ('the old price', r'$\div (1 + \frac{r}{100})$'), ('sharing in a ratio', 'add the parts first'), ('two people working', 'add the work they do in one day'), ('number of shares', r'$\frac{\text{money}}{\text{price of one}}$')], 'sum')))
_q = asker(303)
def q(s, right, others, why, ok): return _q(s, right, others, why, ok)
T = lambda *x: [f'${i}$' for i in x]
N = lambda *x: [f'₦{i}' for i in x]
LEVELS = {
'Easy': [
 q(r'Write $\frac{24}{36}$ in its lowest terms.', r'$\frac{2}{3}$', T(r'\frac{3}{4}', r'\frac{12}{18}', r'\frac{6}{8}'), 'Divide the top and the bottom by 12.', F(24, 36) == F(2, 3)),
 q(r'Find $\frac{1}{3} + \frac{2}{5}$.', r'$\frac{11}{15}$', T(r'\frac{3}{8}', r'\frac{3}{15}', r'\frac{7}{15}'), r'$\frac{5}{15} + \frac{6}{15} = \frac{11}{15}$.', F(1, 3)+F(2, 5) == F(11, 15)),
 q(r'Find $\frac{4}{5} \div \frac{2}{5}$.', '$2$', T(r'\frac{8}{25}', r'\frac{1}{2}', r'\frac{2}{5}'), r'$\frac{4}{5} \times \frac{5}{2} = 2$.', F(4, 5)/F(2, 5) == 2),
 q(r'Write $\frac{5}{8}$ as a percentage.', '62.5%', ['58%', '60%', '65.5%'], r'$\frac{5}{8} \times 100 = 62.5$.', 5/8 == .625),
 q('Write 0.08 as a fraction in its lowest terms.', r'$\frac{2}{25}$', T(r'\frac{4}{5}', r'\frac{8}{10}', r'\frac{1}{8}'), r'$\frac{8}{100} = \frac{2}{25}$.', F(8, 100) == F(2, 25)),
 q('Write 6.2849 to 2 decimal places.', '6.28', ['6.29', '6.3', '6.285'], 'The next digit is 4, so leave the 8 as it is.', round(6.2849, 2) == 6.28),
 q('Write 0.006 382 to 2 significant figures.', '0.0064', ['0.01', '0.0063', '0.64'], 'Begin to count from 6. The next digit is 8, so 3 becomes 4.', f'{.006382:.2g}' == '0.0064'),
 q('Find 15% of ₦6000.', '₦900', N(90, 750, 400), r'$\frac{15}{100} \times 6000 = 900$.', .15*6000 == 900),
 q('A shirt costs ₦4000. There is a 20% discount. How much will you pay?', '₦3200', N(800, 3800, 4800), r'$4000 \times 0.8 = 3200$.', 4000*.8 == 3200),
 q('Mama Tope bought a basket of tomatoes for ₦8000 and sold it for ₦10 000. Find the percentage profit.', '25%', ['20%', '2%', '80%'], r'The profit is ₦2000. $\frac{2000}{8000} \times 100\% = 25\%$. If you got 20%, you divided by the selling price.', 2000/8000 == .25),
 q('Find the simple interest on ₦15 000 for 2 years at 6% per year.', '₦1800', N(900, 180, '16 800'), r'$\frac{15000 \times 6 \times 2}{100} = 1800$.', 15000*.12 == 1800),
 q('Share ₦3500 in the ratio 3 : 4. What is the bigger share?', '₦2000', N(1500, 2500, 500), 'There are 7 parts, and one part is ₦500. The bigger share is 4 parts.', 3500//7*4 == 2000),
 q('Write 40 minutes : 2 hours in its simplest form.', '1 : 3', ['20 : 1', '40 : 2', '2 : 3'], '2 hours is 120 minutes. 40 : 120 is 1 : 3.', F(40, 120) == F(1, 3)),
 q('6 men dig a well in 10 days. How many days will 12 men take, at the same speed?', '5', ['20', '10', '15'], r'$6 \times 10 = 60$ man-days, and $60 \div 12 = 5$.', 60/12 == 5),
 q(r'Find $20 - 8 \div 4 \times 2$.', '$16$', T(6, 19, 1), [r'Division and multiplication first, from left to right: $8 \div 4 = 2$, and $2 \times 2 = 4$', r'$20 - 4 = 16$'], 20 - 8/4*2 == 16),
],
'Medium': [
 q(r'Simplify $4\frac{3}{4} - 2\frac{1}{2} \times 1\frac{1}{5} + 1\frac{1}{4}$.', '$3$', T(r'3\frac{9}{20}', r'1\frac{3}{4}', r'5\frac{1}{2}'), [r'$\frac{5}{2} \times \frac{6}{5} = 3$', r'$4\frac{3}{4} - 3 + 1\frac{1}{4} = 3$'], F(19, 4) - F(5, 2)*F(6, 5) + F(5, 4) == 3),
 q(r'Evaluate $\frac{0.48 \times 0.05}{0.012}$.', '$2$', T('0.2', 20, '0.02'), r'$0.48 \times 0.05 = 0.024$, and $0.024 \div 0.012 = 2$.', F(48, 100)*F(5, 100)/F(12, 1000) == 2),
 q('Write 0.454545… as a fraction.', r'$\frac{5}{11}$', T(r'\frac{9}{20}', r'\frac{45}{100}', r'\frac{4}{9}'), [r'$100x - x = 45$', r'$x = \frac{45}{99} = \frac{5}{11}$'], F(45, 99) == F(5, 11)),
 q('A student measured a line as 7.6 cm. The true length is 8.0 cm. Find the percentage error.', '5%', ['5.26%', '4%', '0.4%'], r'$\frac{0.4}{8.0} \times 100\% = 5\%$. If you got 5.26%, you divided by the measured value.', F(4, 80) == F(5, 100)),
 q('After a 15% increase, the transport fare became ₦920. What was it before?', '₦800', N(782, 805, 780), r'$920 \div 1.15 = 800$.', F(920)/F(115, 100) == 800),
 q('A trader sold a fan for ₦17 000 and lost 15%. What was the cost price?', '₦20 000', N('19 550', '14 450', '18 500'), r'₦17 000 is 85% of the cost. $17000 \div 0.85 = 20000$.', F(17000)/F(85, 100) == 20000),
 q('How long will ₦25 000 take to give a simple interest of ₦3000 at 8% per year?', r'$1\frac{1}{2}$ years', ['15 years', r'$1\frac{1}{5}$ years', '2 years'], r'$T = \frac{100 \times 3000}{25000 \times 8} = \frac{300000}{200000} = 1.5$.', 300000/200000 == 1.5),
 q('What amount will ₦80 000 become in 9 months at 10% simple interest per year?', '₦86 000', N('152 000', '88 000', '6000'), [r'9 months is $\frac{3}{4}$ of a year.', r'$I = \frac{80000 \times 10 \times 0.75}{100} = 6000$', 'The question asked for the amount, so add: ₦86 000.'], 80000*1.075 == 86000),
 q('Find the compound interest on ₦20 000 for 2 years at 5%.', '₦2050', N(2000, '22 050', 1025), [r'$20000 \times 1.05^2 = 22050$', 'Take away the ₦20 000. It leaves ₦2050.'], F(20000)*F(105, 100)**2 - 20000 == 2050),
 q('If A : B = 3 : 4 and B : C = 6 : 7, find A : C.', '9 : 14', ['3 : 7', '18 : 7', '1 : 2'], ['Make B the same, which is 12: A : B = 9 : 12, and B : C = 12 : 14.', 'So A : C is 9 : 14.'], F(3, 4)*F(6, 7) == F(9, 14)),
 q('Musa paints a room in 6 hours, and Joy paints it in 3 hours. How long will they take together?', '2 hours', ['4.5 hours', '9 hours', '3 hours'], r'$\frac{1}{6} + \frac{1}{3} = \frac{1}{2}$ of the room each hour. So 2 hours.', F(1, 6)+F(1, 3) == F(1, 2)),
 q('Shares cost ₦2.50 each. A woman invests ₦50 000, and the dividend is 15k per share. How much does she get?', '₦3000', N('20 000', 7500, 300), [r'$50000 \div 2.50 = 20000$ shares', r'$20000 \times 0.15 = 3000$'], F(50000)/F(5, 2)*F(15, 100) == 3000),
 q('A generator costs ₦240 000 plus VAT at 7.5%. What is the total?', '₦258 000', N('247 500', '18 000', '257 500'), r'$240000 \times 1.075 = 258000$.', F(240000)*F(1075, 1000) == 258000),
 q('Joy gave ⅖ of her money to her mother and ⅓ of the remainder to her brother. What fraction is left?', r'$\frac{2}{5}$', T(r'\frac{4}{15}', r'\frac{1}{5}', r'\frac{11}{15}'), [r'After her mother, $\frac{3}{5}$ is left.', r'She kept $\frac{2}{3}$ of that: $\frac{2}{3} \times \frac{3}{5} = \frac{2}{5}$'], F(3, 5)*F(2, 3) == F(2, 5)),
 q('A car used 24 litres of fuel for 300 km. How many litres will it need for 425 km?', '34', ['36', '32', '30'], r'$300 \div 24 = 12.5$ km per litre, and $425 \div 12.5 = 34$.', F(425)/F(300, 24) == 34),
],
'Hard': [
 q('A price was increased by 20%. Later, the new price was reduced by 20%. What is the overall change?', 'a 4% decrease', ['no change', 'a 4% increase', 'a 2% decrease'], [r'$1.2 \times 0.8 = 0.96$', 'So the final price is 96% of the first one. It went down by 4%.'], F(12, 10)*F(8, 10) == F(96, 100)),
 q('A man sold two phones for ₦60 000 each. On one he gained 20%, and on the other he lost 20%. What happened in all?', 'He lost ₦5000', ['He neither gained nor lost', 'He gained ₦5000', 'He lost ₦2400'], [r'First phone: $60000 \div 1.2 = 50000$', r'Second phone: $60000 \div 0.8 = 75000$', 'He paid ₦125 000 and received ₦120 000.', 'So he lost ₦5000. The two percentages are equal, but the cost prices are not.'], 120000 - (F(60000)/F(12, 10) + F(60000)/F(8, 10)) == -5000),
 q('The length of a rectangle increased by 25%. By what percentage must the width reduce, so that the area does not change?', '20%', ['25%', '15%', r'$33\frac{1}{3}\%$'], [r'$1.25 \times w = 1$', r'$w = \frac{1}{1.25} = 0.8$', 'The width must be 80% of the old one. So reduce it by 20%.'], 1/F(5, 4) == F(4, 5)),
 q('A sum of money doubles itself in 8 years at simple interest. In how many years will it become <b>three times</b> itself?', '16 years', ['12 years', '24 years', '13 years'], ['To double, the interest must be equal to P. That takes 8 years.', 'To become 3P, the interest must be 2P.', 'So it takes twice the time: 16 years. If you said 12 or 24, you counted the amount and not the interest.'], 2*8 == 16),
 q('The difference between the compound interest and the simple interest on a sum for 2 years at 10% is ₦250. Find the sum.', '₦25 000', N('2500', '12 500', '50 000'), [r'Compound: $P(1.1^2 - 1) = 0.21P$', r'Simple: $0.2P$', r'$0.01P = 250$, so $P = 25000$'], F(25000)*(F(121, 100)-1) - F(25000)*F(2, 10) == 250),
 q('A trader writes a price that is 40% above the cost price. Then she gives a 25% discount. What is her profit?', '5%', ['15%', '10%', '65%'], [r'Let the cost be 100. The written price is 140.', r'$140 \times 0.75 = 105$', 'She gains 5. Never do 40 − 25.'], 140*.75 == 105),
 q('x is 25% more than y. By what percentage is y less than x?', '20%', ['25%', '75%', '80%'], [r'Let $y = 100$. Then $x = 125$.', r'The difference is 25, but now compare it with x: $\frac{25}{125} = 20\%$'], F(25, 125) == F(1, 5)),
 q('12 men can build a wall in 15 days. After 5 days, 2 men leave. How many <b>more</b> days will the others need?', '12', ['10', '18', '13'], [r'Total work: $12 \times 15 = 180$ man-days', r'Done in 5 days: $12 \times 5 = 60$. So 120 is left.', r'10 men remain: $120 \div 10 = 12$'], (180-60)/10 == 12),
 q('Ada and Bayo can do a job in 6 days together. Ada alone takes 10 days. How long will Bayo take alone?', '15 days', ['4 days', '16 days', '8 days'], [r'$\frac{1}{6} - \frac{1}{10} = \frac{5 - 3}{30} = \frac{1}{15}$', 'Bayo does one-fifteenth each day.'], F(1, 6)-F(1, 10) == F(1, 15)),
 q('A 40-litre mixture of milk and water has milk : water = 3 : 1. How much water must be added to make it 2 : 1?', '5 litres', ['10 litres', '15 litres', '4 litres'], ['Milk is 30 litres, and water is 10 litres.', 'Only the water changes. For 2 : 1, 30 litres of milk needs 15 litres of water.', r'$15 - 10 = 5$'], F(30, 10+5) == 2),
 q(r'Simplify $1 + \frac{1}{1 + \frac{1}{1 + \frac{1}{2}}}$.', r'$\frac{8}{5}$', T(r'\frac{5}{3}', r'\frac{5}{8}', r'\frac{13}{8}'), ['Start from the deepest part and climb up.', r'$1 + \frac{1}{2} = \frac{3}{2}$', r'$1 + \frac{2}{3} = \frac{5}{3}$', r'$1 + \frac{3}{5} = \frac{8}{5}$'], 1+1/(1+1/(1+F(1, 2))) == F(8, 5)),
 q('Write 0.1666… + 0.8333… as one number.', '$1$', T('0.9999', r'\frac{99}{100}', r'\frac{5}{6}'), [r'$0.1666\dots = \frac{1}{6}$', r'$0.8333\dots = \frac{5}{6}$', 'Together they make exactly 1.'], F(1, 6)+F(5, 6) == 1),
 q('In a school, 60% of the students are girls. 30% of the girls and 45% of the boys wear glasses. If 720 students wear glasses, how many students are in the school?', '2000', ['1920', '960', '2400'], [r'Girls with glasses: $0.3 \times 0.6 = 0.18$', r'Boys with glasses: $0.45 \times 0.4 = 0.18$', r'Together, $0.36$ of the school is 720. $720 \div 0.36 = 2000$'], F(720)/(F(3, 10)*F(6, 10)+F(45, 100)*F(4, 10)) == 2000),
 q('A rectangle was measured as 10 cm by 5 cm, each to the nearest cm. What is the smallest possible area?', r'$42.75 \text{ cm}^2$', T(r'50 \text{ cm}^2', r'57.75 \text{ cm}^2', r'49 \text{ cm}^2'), ['The smallest length that rounds to 10 is 9.5. The smallest width that rounds to 5 is 4.5.', r'$9.5 \times 4.5 = 42.75$'], 9.5*4.5 == 42.75),
 q('The price of fuel rose by 25%. By what percentage must a driver cut the amount he buys, if he wants to spend only 10% more than before?', '12%', ['15%', '20%', '10%'], [r'Cost = price × amount. So $1.25 \times a = 1.10$.', r'$a = \frac{1.10}{1.25} = 0.88$', 'He must buy 88% of the old amount. That is a 12% cut, not 25 − 10 = 15.'], F(110, 125) == F(88, 100)),
]}
