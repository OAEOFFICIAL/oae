r"""The binomial theorem. Edit the words here, then run: python3 tools/build_notes.py"""
from fractions import Fraction as F
from math import comb
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, S, big, body, fhead, hero, maker, near, scr, sl
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = fhead('The binomial theorem', 'the-binomial-theorem', 'The binomial theorem: Pascal\'s triangle, the general term, approximations and fractional powers', 'Pascal\'s triangle, expanding brackets, the general term, the term without x, approximations and negative or fractional powers', 'Can you open (1 + x)<sup>10</sup> without multiplying ten brackets? Yes, in one line. And the same trick will give you 1.02<sup>10</sup> without a calculator.', 'Sequences, series and recurrence', 'sequences-series-and-recurrence')
HERO = hero('Pascal\'s triangle. Every number is the sum of the two above it. Choose a row.', '<svg viewBox="0 0 340 214" id="pt" aria-hidden="true"></svg>' + sl('pn', 'The power n', 0, 7, 4) + big('pa', 'pw'), '#pt{width:100%;max-width:460px;display:block;margin:10px auto 0}#pa{font-size:clamp(1.05rem,4.9vw,1.9rem)}', 'clamp(2.2rem,10.4vw,4.9rem)')
SCRIPT = scr(r'''const R=[[1]];for(let i=1;i<8;i++)R.push([1,...R[i-1].slice(1).map((v,j)=>v+R[i-1][j]),1]);const U='\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077';const go=()=>{const n=+$('pn').value;let s='';R.forEach((r,i)=>r.forEach((v,j)=>{const x=170+(j-i/2)*41,y=17+i*26;s+='<rect x="'+(x-18)+'" y="'+(y-12)+'" width="36" height="24" rx="7" fill="'+(i===n?'#ffc62b':i<n?'#eaf5ea':'#fff')+'" stroke="'+(i===n?'#121712':'#9ccf9c')+'" stroke-width="'+(i===n?2:1)+'"/>'+T(x,y+5,v,14,i>n?'#8a948b':'#121712')}));$('pt').innerHTML=s;$('pa').textContent='(1 + x)'+U[n]+' = '+R[n].map((v,j)=>j?(v>1?v:'')+'x'+(j>1?U[j]:''):1).join(' + ');$('pw').textContent='The numbers in row '+n+' add up to '+2**n+', which is 2'+U[n]+'.'};$('pn').oninput=go;go();''')
C = lambda n, r: rf'^{{{n}}}C_{{{r}}}'
def coef(a, b, n, p):
    """The coefficient of x^p in (a + b x)^n."""
    return comb(n, p)*a**(n-p)*b**p
def gb(n, k):
    r = F(1)
    for i in range(k): r = r*(F(n)-i)/(i+1)
    return r
IDEAS = [('Whole powers', [
 ('Look for the pattern', eq((r'(a + b)^2 = a^2 + 2ab + b^2', ''), (r'(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3', ''), (r'(a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4', '')), 'Three things to see: the powers of a go <b>down</b>, the powers of b go <b>up</b>, and they always add up to n. There are <b>n + 1</b> terms.', ex([('w', r'$(a + b)^3 = a^3 + b^3$'), ('r', 'The terms in the middle are also there. Test it with a = b = 1: 2³ = 8, and not 2.')]), r'How many terms are in the expansion of $(a + b)^9$?', '10'),
 ('Pascal\'s triangle', 'The numbers 1, 4, 6, 4, 1 come from <b>Pascal\'s triangle</b>. Each number is the sum of the two above it.', table(['n', 'Numbers'], [('2', '1, 2, 1'), ('3', '1, 3, 3, 1'), ('4', '1, 4, 6, 4, 1'), ('5', '1, 5, 10, 10, 5, 1'), ('6', '1, 6, 15, 20, 15, 6, 1')]), 'It is quick for small powers.', 'Write the row for n = 7.', '1, 7, 21, 35, 35, 21, 7, 1'),
 ('Using C instead', r'For a big n, don\'t draw the triangle. Each number is a combination:', eq((rf'{C("n","r")} = \frac{{n!}}{{r!(n - r)!}}', ''), (rf'{C(10,3)} = \frac{{10 \times 9 \times 8}}{{3 \times 2 \times 1}} = 120', '3 numbers on top, 3 at the bottom')), r'Why? In $(a + b)^{10}$, to make $a^7b^3$ you must <b>choose</b> which 3 of the 10 brackets will give b.', eq((rf'(a + b)^n = a^n + {C("n",1)}a^{{n - 1}}b + {C("n",2)}a^{{n - 2}}b^2 + \dots + b^n', 'the binomial theorem')), rf'Find ${C(8,2)}$.', r'$\frac{8 \times 7}{2} = 28$'),
 ('When the terms have numbers and signs', r'Expand $(2x - 3)^4$. Here a = 2x and b = −3. Put <b>brackets</b> round each one:', eq((r'(2x)^4 + 4(2x)^3(-3) + 6(2x)^2(-3)^2 + 4(2x)(-3)^3 + (-3)^4', ''), (r'= 16x^4 - 96x^3 + 216x^2 - 216x + 81', '')), ex([('w', r'$(2x)^4 = 2x^4$'), ('r', r'$(2x)^4 = 16x^4$. The 2 also gets the power.')]), 'With a minus inside, the signs go +, −, +, −.', r'Expand $(1 - 2x)^3$.', r'$1 - 6x + 12x^2 - 8x^3$')]),
('One term only', [
 ('The general term', 'You want only one term? Don\'t open everything. The term number r + 1 is:', eq((rf'T_{{r + 1}} = {C("n","r")}a^{{n - r}}b^r', '')), r'The 4th term of $(x + 2)^{10}$ has r = <b>3</b>:', eq((rf'{C(10,3)}x^7(2)^3 = 120 \times 8x^7 = 960x^7', '')), r'For the 6th term, what is r?', '5'),
 ('The coefficient of a power', r'Find the coefficient of $x^5$ in $(3 + 2x)^7$. The power 5 belongs to $2x$, so r = 5:', eq((rf'{C(7,5)}(3)^2(2x)^5 = 21 \times 9 \times 32x^5 = 6048x^5', '')), r'Find the coefficient of $x^2$ in $(1 + 3x)^5$.', '10 × 9 = 90'),
 ('The term without x', r'In $(x^2 + \frac{2}{x})^6$, the powers of x fight with each other. Write the power of x in the general term:', eq((rf'{C(6,"r")}(x^2)^{{6 - r}}(\frac{{2}}{{x}})^r', ''), (r'x^{12 - 2r - r} = x^{12 - 3r}', 'only the x part'), (r'12 - 3r = 0 \so r = 4', 'no x means power 0'), (rf'{C(6,4)} \times 2^4 = 15 \times 16 = 240', '')), r'In $(x + \frac{1}{x})^8$, which r gives the term without x?', r'$8 - 2r = 0$, so r = 4')]),
('Small numbers and strange powers', [
 ('Approximations', r'If x is very small, $x^3$ and $x^4$ are almost nothing. So a few terms are enough. For $1.02^{10}$, put x = 0.02:', eq((r'(1 + x)^{10} = 1 + 10x + 45x^2 + 120x^3 + \dots', ''), (r'\approx 1 + 0.2 + 0.018 + 0.00096', ''), (r'\approx 1.21896', 'the exact value begins 1.21899')), r'Use two terms to guess $1.01^{6}$.', '1 + 6 × 0.01 = 1.06'),
 ('Negative and fractional powers', r'The same law works for <b>every</b> power n, even $-1$ and $\frac{1}{2}$. But now it never ends, and x must be small: |x| < 1.', eq((r'(1 + x)^n = 1 + nx + \frac{n(n - 1)}{2!}x^2 + \frac{n(n - 1)(n - 2)}{3!}x^3 + \dots', '')), r'For $(1 + x)^{-1}$:', eq((r'1 - x + \frac{(-1)(-2)}{2}x^2 + \dots = 1 - x + x^2 - x^3 + \dots', '')), r'And $\sqrt{1 + x} = (1 + x)^{\frac{1}{2}}$:', eq((r'1 + \frac{1}{2}x - \frac{1}{8}x^2 + \frac{1}{16}x^3 - \dots', '')), r'Write the first three terms of $(1 - x)^{-1}$.', r'$1 + x + x^2$. It is the sum to infinity of a G.P.!'),
 ('When the first number is not 1', 'The endless law needs a <b>1</b> in front. So take the number out first, <b>with its power</b>.', eq((r'\sqrt{4 + x} = \sqrt{4(1 + \frac{x}{4})} = 2(1 + \frac{x}{4})^{\frac{1}{2}}', ''), (r'= 2(1 + \frac{x}{8} - \frac{x^2}{128} + \dots)', ''), (r'= 2 + \frac{x}{4} - \frac{x^2}{64} + \dots', 'valid for |x| < 4')), r'What will you take out of $(3 + x)^{-2}$?', r'$3^{-2} = \frac{1}{9}$')])]
WORK = [
 (r'Expand $(x + 2)^5$.', [eq((r'x^5 + 5x^4(2) + 10x^3(4) + 10x^2(8) + 5x(16) + 32', ''))], r'$x^5 + 10x^4 + 40x^3 + 80x^2 + 80x + 32$'),
 (r'Find the coefficient of $x^3$ in $(2 - x)^8$.', [eq((rf'{C(8,3)}(2)^5(-x)^3 = 56 \times 32 \times (-1)x^3', ''))], '−1 792'),
 (r'Find the term without x in $(3x - \frac{1}{x^2})^9$.', [r'The power of x is $9 - r - 2r = 9 - 3r$. So r = 3.', eq((rf'{C(9,3)}(3)^6(-1)^3 = -84 \times 729', ''))], '−61 236'),
 (r'In $(1 + ax)^6$, the coefficient of $x^2$ is 60, and a > 0. Find a.', [eq((r'15a^2 = 60 \so a^2 = 4', ''))], 'a = 2'),
 (r'Find the coefficient of $x^3$ in $(1 + 2x)(1 - x)^5$.', [r'$(1 - x)^5 = 1 - 5x + 10x^2 - 10x^3 + \dots$', r'Two ways to make $x^3$: $1 \times (-10x^3)$, and $2x \times 10x^2$.'], '−10 + 20 = 10'),
 (r'Use the expansion of $(1 + x)^{\frac{1}{2}}$ to find $\sqrt{1.04}$, correct to 4 decimal places.', [eq((r'1 + \frac{1}{2}(0.04) - \frac{1}{8}(0.0016)', ''), (r'= 1 + 0.02 - 0.0002', ''))], '1.0198'),
 (r'Simplify $(1 + \sqrt{2})^4 + (1 - \sqrt{2})^4$.', ['The odd terms cancel, and the even ones are doubled.', eq((r'2[1 + 6(\sqrt{2})^2 + (\sqrt{2})^4] = 2[1 + 12 + 4]', ''))], '34')]
assert coef(2, -1, 8, 3) == -1792 and -84*729 == -61236 and comb(9, 3) == 84 and near(1.04**.5, 1.0198, 5e-5) and round(1.02**10, 5) == 1.21899 and coef(3, 2, 7, 5) == 6048 and near((1+2**.5)**4+(1-2**.5)**4, 34) and near(1.00+.2+45*.0004+120*.000008, 1.21896, 1e-9)
assert [coef(-3, 2, 4, k) for k in range(5)] == [81, -216, 216, -96, 16] and [coef(2, 1, 5, k) for k in range(6)] == [32, 80, 80, 40, 10, 1]
EX = len(WORK)
BODY = body(sec('The triangle that travelled the world', 'We call it Pascal\'s triangle, after a Frenchman who wrote about it in 1654. But Chinese mathematicians like Yang Hui drew it about 400 years before him. In Persia, Al-Karaji and Omar Khayyam knew it too, and so did scholars in India.', 'Then, in 1665, there was a great sickness in England, and the university closed. A young student went home, and he used his free time to ask a strange question: "What if the power is a <b>fraction</b>?" His name was Isaac Newton. His answer is the last part of this page.', turn('What do the numbers in the row 1, 4, 6, 4, 1 add up to?', '16, which is 2⁴')), IDEAS, WORK,
 [('(a + b)³ = a³ + b³', 'The {middle terms} are there.'), ('(2x)⁴ = 2x⁴', 'It is {16}x⁴.'), ('The 4th term has r = 4', 'It has r = {3}.'), ('Losing the minus', 'Put {brackets} round −3.'), ('Using the endless law on (4 + x)½', 'First take out the {4}.'), ('Using it for a big x', 'It needs {|x| < 1}.')],
 [('terms', 'n + 1'), ('coefficient', r'$^nC_r = \frac{n!}{r!(n - r)!}$'), ('general term', r'$T_{r + 1} = {}^nC_r\,a^{n - r}b^r$'.replace('{}', '')), ('no x', 'make the power of x equal to 0'), ('sum of coefficients', 'put x = 1'), ('any power n', r'$1 + nx + \frac{n(n - 1)}{2!}x^2 + \dots$, for |x| < 1'), ('(1 + x)⁻¹', '1 − x + x² − x³ + …'), ('(1 − x)⁻¹', '1 + x + x² + x³ + …')])
q = maker(404)
LEVELS = {
'Easy': [
 q(r'How many terms are in the expansion of $(a + b)^{12}$?', '13', S(12, 11, 24), 'n + 1.', True),
 q('Which row comes after 1, 3, 3, 1 in Pascal\'s triangle?', '1, 4, 6, 4, 1', ['1, 4, 4, 1', '1, 3, 6, 3, 1', '1, 5, 10, 5, 1'], 'Add the neighbours.', [comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1]),
 q(rf'${C(6,2)} =$', '15', S(12, 30, 20), '6 × 5 ÷ 2.', comb(6, 2) == 15),
 q(r'Expand $(1 + x)^3$.', r'$1 + 3x + 3x^2 + x^3$', T('1 + x^3', '1 + 3x + x^3', r'1 + 2x + 2x^2 + x^3'), 'Row 3: 1, 3, 3, 1.', True),
 q(r'In $(x + y)^7$, one term has $x^4$. What is the power of y in it?', '3', S(4, 7, 11), 'The powers add up to 7.', True),
 q(r'$(2x)^3 =$', r'$8x^3$', T('2x^3', '6x^3', '6x'), 'The 2 is also cubed.', True),
 q(r'$(-3)^4 =$', '81', S(-81, 12, -12), 'Four minus signs make a plus.', (-3)**4 == 81),
 q(r'What is the coefficient of x in $(1 + x)^9$?', '9', S(1, 8, 10), 'It is always n.', True),
 q(r'What do the coefficients of $(1 + x)^5$ add up to?', '32', S(10, 16, 25), 'Put x = 1: 2⁵.', 2**5 == 32),
 q('For the 5th term, r is', '4', S(5, 6, 3), 'The first term has r = 0.', True),
 q(r'The last term of $(x + 2)^5$ is', '32', S(10, 2, 25), '2⁵.', True),
 q(r'Expand $(1 - x)^2$.', r'$1 - 2x + x^2$', T('1 - x^2', r'1 + 2x - x^2', r'1 - 2x - x^2'), 'The signs are +, −, +.', True),
 q(rf'${C(8,8)} =$', '1', S(8, 0, 64), 'There is only one way to choose all.', comb(8, 8) == 1),
 q(rf'${C(9,2)}$ is equal to', rf'${C(9,7)}$', T(C(9, 3), C(7, 2), C(9, 11)), 'Choosing 2 to take is the same as choosing 7 to leave.', comb(9, 2) == comb(9, 7)),
 q(r'For a small x, $(1 + x)^{5}$ is about', r'$1 + 5x$', T('1 + x', '5 + x', '1 + x^5'), 'The other terms are very small.', True),
],
'Medium': [
 q(r'Find the coefficient of $x^2$ in $(1 + 3x)^5$.', '90', S(10, 30, 270), '10 × 9.', coef(1, 3, 5, 2) == 90),
 q(r'Find the 4th term of $(x + 2)^{10}$.', r'$960x^7$', T('120x^7', '960x^6', '3360x^6'), 'r = 3: 120 × 8.', comb(10, 3)*8 == 960),
 q(r'Find the coefficient of $x^3$ in $(2 - x)^8$.', '−1 792', ['1 792', '−56', '−448'], '56 × 32, with a minus.', coef(2, -1, 8, 3) == -1792),
 q(r'Find the term without x in $(x + \frac{1}{x})^6$.', '20', S(15, 6, 1), 'r = 3.', comb(6, 3) == 20),
 q(r'In $(1 + ax)^6$, the coefficient of $x^2$ is 60, and a > 0. Find a.', '2', S(4, 10, 5), '15a² = 60.', 15*4 == 60),
 q(r'Find the coefficient of $x^4$ in $(2x - 3)^4$.', '16', S(2, 8, 81), '2⁴.', True),
 q(r'In $(2x - 3)^4$, the constant term is', '81', S(-81, 16, -3), '(−3)⁴.', True),
 q(r'The first three terms of $(1 + x)^{-1}$ are', r'$1 - x + x^2$', T('1 + x + x^2', r'1 - x - x^2', r'1 - x + \frac{x^2}{2}'), 'n = −1.', [gb(-1, k) for k in range(3)] == [1, -1, 1]),
 q(r'The coefficient of $x^2$ in $(1 + x)^{\frac{1}{2}}$ is', r'$-\frac{1}{8}$', T(r'\frac{1}{8}', r'-\frac{1}{4}', r'\frac{1}{2}'), '½ × (−½) ÷ 2.', gb(F(1, 2), 2) == F(-1, 8)),
 q(r'For which x is the expansion of $(1 + 2x)^{-3}$ valid?', r'$|x| < \frac{1}{2}$', ['|x| < 1', '|x| < 2', 'every x'], '|2x| < 1.', True),
 q(r'Use $1 + nx + \frac{n(n - 1)}{2}x^2$ to guess $1.01^8$.', '1.0828', S(1.08, 1.0856, 1.8), '1 + 0.08 + 28 × 0.0001.', near(1+.08+28*.0001, 1.0828, 1e-9)),
 q(r'The coefficients of $(3x - 1)^6$ add up to', '64', S(0, 729, 4096), 'Put x = 1: 2⁶.', 2**6 == 64),
 q(r'Find the coefficient of $x^5$ in $(3 + 2x)^7$.', '6 048', ['189', '672', '20 412'], '21 × 9 × 32.', coef(3, 2, 7, 5) == 6048),
 q(r'Find the coefficient of $x^3$ in $(1 + 2x)(1 - x)^5$.', '10', S(-10, 30, -30), '−10 + 2 × 10.', coef(1, -1, 5, 3)+2*coef(1, -1, 5, 2) == 10),
 q(r'$(1 + \sqrt{3})^3 =$', r'$10 + 6\sqrt{3}$', T(r'1 + 3\sqrt{3}', r'10 + 3\sqrt{3}', r'4 + 6\sqrt{3}'), '1 + 3√3 + 9 + 3√3.', near((1+3**.5)**3, 10+6*3**.5)),
],
'Hard': [
 q(r'Find the term without x in $(3x - \frac{1}{x^2})^9$.', '−61 236', ['61 236', '−84', '−2 268'], ['The power is 9 − 3r = 0, so r = 3.', r'$84 \times 3^6 \times (-1)^3$', '84 × 729 = 61 236, with a minus'], -comb(9, 3)*3**6 == -61236),
 q(r'In $(1 + x)^n$, the coefficients of $x^2$ and $x^3$ are equal. Find n.', '5', S(6, 4, 3), [r'$\frac{n(n - 1)}{2} = \frac{n(n - 1)(n - 2)}{6}$', 'n − 2 = 3'], comb(5, 2) == comb(5, 3)),
 q(r'In $(1 + ax)^n$, the first three terms are $1 + 12x + 64x^2$. Find n.', '9', S(8, 12, 6), ['na = 12 and n(n − 1)a²/2 = 64', '(na)² = 144, so n(n − 1)a² = 144 × (n − 1)/n = 128', '(n − 1)/n = 8/9, so n = 9. (a = 4/3)'], comb(9, 2)*F(16, 9) == 64 and 9*F(4, 3) == 12),
 q(r'Find the coefficient of $x^4$ in $(1 + x + x^2)^4$.'.replace('x^4$ in', 'x^2$ in'), '10', S(6, 4, 16), [r'Group: $[1 + (x + x^2)]^4 = 1 + 4(x + x^2) + 6(x + x^2)^2 + \dots$', r'$4x^2$ from the second, and $6x^2$ from the third.', '4 + 6 = 10'], sum(1 for a in range(3) for b in range(3) for c in range(3) for d in range(3) if a+b+c+d == 2) == 10),
 q(r'The remainder when $7^{100}$ is divided by 6 is', '1', S(0, 5, 2), [r'$7^{100} = (6 + 1)^{100}$', 'Each term has a 6 in it, and only the last one doesn\'t: 1.'], pow(7, 100, 6) == 1),
 q(r'Find $^{10}C_0 + {^{10}C_2} + {^{10}C_4} + \dots + {^{10}C_{10}}$.'.replace('{^{10}C_2}', '^{10}C_2').replace('{^{10}C_4}', '^{10}C_4').replace('{^{10}C_{10}}', '^{10}C_{10}'), '512', S(1024, 256, 511), ['Put x = 1 in (1 + x)¹⁰: all of them add up to 1 024.', 'Put x = −1: the even ones minus the odd ones is 0. So they are equal.', '1 024 ÷ 2'], sum(comb(10, k) for k in range(0, 11, 2)) == 512),
 q(r'The coefficient of $x^3$ in the expansion of $(1 - 2x)^{-2}$ is', '32', S(-32, 8, 24), [r'$\frac{(-2)(-3)(-4)}{6} = -4$', r'$-4 \times (-2)^3 = 32$'], gb(-2, 3)*(-2)**3 == 32),
 q(r'Find the first three terms of $\frac{1}{\sqrt{4 - x}}$.', r'$\frac{1}{2} + \frac{x}{16} + \frac{3x^2}{256}$', T(r'1 + \frac{x}{8} + \frac{3x^2}{128}', r'\frac{1}{2} - \frac{x}{16} + \frac{3x^2}{256}', r'2 + \frac{x}{4} + \frac{3x^2}{64}'), [r'$\frac{1}{2}(1 - \frac{x}{4})^{-\frac{1}{2}}$', r'$\frac{1}{2}(1 + \frac{x}{8} + \frac{3}{8} \times \frac{x^2}{16})$'], near(1/(4-.01)**.5, .5+.01/16+3*.0001/256, 1e-8)),
 q(r'In the expansion of $(1 + x)^{20}$, which coefficient is the biggest?', 'the one of $x^{10}$', [r'the one of $x^{20}$', r'the one of $x^{9}$', r'the one of $x^{11}$'], ['The numbers climb to the middle, and then they go down.', 'With 21 terms, the middle is term 11, where r = 10.'], max(range(21), key=lambda k: comb(20, k)) == 10),
 q(r'In $(2 + x)^{10}$, which two neighbouring powers have equal coefficients?'.replace('(2 + x)^{10}', '(2 + x)^{11}'), r'$x^3$ and $x^4$', [r'$x^5$ and $x^6$', r'$x^4$ and $x^5$', r'$x^2$ and $x^3$'], [r'$^{11}C_r 2^{11 - r} = {^{11}C_{r + 1}} 2^{10 - r}$'.replace('{^{11}C_{r + 1}}', '^{11}C_{r + 1}'), 'This gives 2(r + 1) = 11 − r, so r = 3', '165 × 256 = 330 × 128 = 42 240'], coef(2, 1, 11, 3) == coef(2, 1, 11, 4)),
 q(r'$(2 + \sqrt{3})^4 + (2 - \sqrt{3})^4 =$', '194', S(97, 388, 14), ['The terms with √3 cancel, and the others are doubled.', '2(16 + 6 × 4 × 3 + 9) = 2 × 97'], near((2+3**.5)**4+(2-3**.5)**4, 194)),
 q(r'Three coefficients that are neighbours in $(1 + x)^n$ are 1 : 2 : 3 in ratio. Find n.', '14', S(6, 12, 20), [r'$\frac{r + 1}{n - r} = \frac{1}{2}$ and $\frac{r + 2}{n - r - 1} = \frac{2}{3}$', 'n = 3r + 2 and 2n = 5r + 8, so r = 4 and n = 14', 'Check: 1 001, 2 002, 3 003'], (comb(14, 4), comb(14, 5), comb(14, 6)) == (1001, 2002, 3003)),
 q(r'If $x^3$ and higher powers are ignored, $\frac{1 + x}{1 - x}$ is', r'$1 + 2x + 2x^2$', T('1 + 2x + x^2', r'1 + x + x^2', r'1 + 2x - 2x^2'), [r'$(1 + x)(1 + x + x^2)$', r'$= 1 + 2x + 2x^2$, without the $x^3$'], near(1.001/.999, 1+.002+2e-6, 1e-8)),
 q(r'A machine loses 2% of its value each year. About what percentage is lost in 5 years, using three terms of $(1 - 0.02)^5$?', '9.6%', ['10%', '9.2%', '10.4%'], ['1 − 0.1 + 10 × 0.0004 = 0.904', '1 − 0.904 = 0.096'], near(1-(1-.1+10*.0004), .096, 1e-9)),
 q(r'The coefficient of $x^r$ in $(1 - x)^{-2}$ is', r'$r + 1$', T('r', '2r', r'(-1)^r(r + 1)'), ['Write a few terms: 1 + 2x + 3x² + 4x³ + …', 'It is what you get when you differentiate 1 + x + x² + x³ + …'], all(gb(-2, r)*(-1)**r == r+1 for r in range(9))),
]}
