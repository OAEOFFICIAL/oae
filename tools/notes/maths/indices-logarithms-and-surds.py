r"""Indices, logarithms and surds. Edit the words here, then run: python3 tools/build_notes.py"""
import math
from __main__ import asker, count, eq, ex, rules, sec, steps, table, turn, work
NAME, OLD = 'Indices, logarithms and surds', 'indices-logarithms-and-surds'
TITLE = 'Indices, logarithms and surds: notes, worked examples and 45 questions'
DESC = 'Indices, standard form, logarithms and surds explained in very simple English for JAMB and WAEC students, with worked examples and 45 Easy, Medium and Hard questions with full solutions.'
LEAD = 'Three topics, one family. An <b>index</b> is a power. A <b>logarithm</b> finds the power. A <b>surd</b> is a root that refuses to become a neat number.'
NEXT = '<a href="/quizzes/study-notes/mathematics/sets/">Next: Sets</a>'
HERO = '''<div class="play fold"><p>Fold a sheet of paper in two, again and again. How many layers?</p><div class="ly" id="fl" aria-hidden="true"></div><p class="big2" id="fb" aria-live="polite"></p><p class="say" id="fs"></p><div class="opts"><button type="button" id="fa">Fold it</button><button type="button" class="nx" id="fr">Open it</button></div></div>
<style>.top h1{font-size:clamp(2.2rem,10.4vw,4.6rem)}.ly{height:132px;display:flex;flex-direction:column-reverse;justify-content:flex-start;align-items:center;border-bottom:4px solid var(--ink);margin-top:14px;overflow:hidden}.ly i{flex:0 0 auto;border:1px solid #b88608;background:var(--gold);border-radius:2px;transition:width .4s,height .4s}.big2{font:800 clamp(1.6rem,7.6vw,2.5rem)/1.3 Archivo,sans-serif;letter-spacing:-.02em;margin-top:14px}.big2 sup{font-size:.6em}.fold .say{min-height:5em}.fold .opts{display:flex;gap:10px}.fold .opts button{min-height:50px;padding:0 20px;border:2px solid var(--g);border-radius:8px;background:var(--g);color:#fff;font-weight:700}.fold .opts .nx{background:#fff;color:var(--deep)}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),T=['One sheet. Nothing has happened yet.','Two layers.','Four layers. It doubles each time.','Eight layers.','Sixteen layers. It is becoming hard to fold.','Thirty-two layers.','Sixty-four layers. You need strong hands now.','If you could fold it 42 times, it would be thick enough to reach the moon!'];let n=0;
const show=()=>{const c=Math.min(2**n,64);$('fl').innerHTML='';for(let i=0;i<c;i++){const e=document.createElement('i');e.style.cssText='height:'+Math.max(2,Math.min(14,124/c-1))+'px;width:'+Math.max(56,250-n*32)+'px';$('fl').append(e)}$('fb').innerHTML='2<sup>'+n+'</sup> = '+2**n;$('fs').textContent=T[n];$('fa').disabled=n===7;$('fa').style.opacity=n===7?.4:1};
$('fa').onclick=()=>{if(n<7){n++;show()}};$('fr').onclick=()=>{if(n){n--;show()}};show();
}</script>'''
IDEAS = [('Indices', [
 ('What is an index?', r'Instead of writing $2 \times 2 \times 2 \times 2 \times 2$, we write $2^5$. The 2 is the <b>base</b>. The small 5 is the <b>index</b>, or the power. It tells you how many times to write the base.',
  eq((r'2^5 = 2 \times 2 \times 2 \times 2 \times 2 = 32', 'not 2 × 5 = 10')), 'The word "indices" is only the plural of "index".',
  r'What is $3^4$?', r'$3 \times 3 \times 3 \times 3 = 81$'),
 ('The laws, and why they are true', 'Don\'t cram these. Look at the small examples, and you will never forget them.',
  table(['Law', 'Why?'], [(r'$a^m \times a^n = a^{m+n}$', r'$2^3 \times 2^2 = (2 \cdot 2 \cdot 2)(2 \cdot 2) = 2^5$'.replace('\\cdot', '\\dot')), (r'$a^m \div a^n = a^{m-n}$', r'$\frac{2^5}{2^3}$: three 2s cancel, and two are left'), (r'$(a^m)^n = a^{mn}$', r'$(2^3)^2 = 2^3 \times 2^3 = 2^6$'), (r'$(ab)^n = a^n b^n$', r'$(2 \times 3)^2 = 2^2 \times 3^2$')]),
  'The bases must be the <b>same</b>. You cannot join $2^3 \\times 3^2$. And there is <b>no law for addition</b>: $2^3 + 2^2$ is $8 + 4 = 12$, not $2^5$.',
  r'Simplify $x^7 \div x^3$.', r'$x^{7-3} = x^4$'),
 ('Zero, negative and fraction powers', 'These three look strange, but they come from the laws.',
  table(['Rule', 'Where it comes from'], [(r'$a^0 = 1$', r'$\frac{2^3}{2^3} = 1$, and the law gives $2^{3-3} = 2^0$'), (r'$a^{-n} = \frac{1}{a^n}$', r'$\frac{2^2}{2^5} = \frac{1}{2^3}$, and the law gives $2^{-3}$'), (r'$a^{\frac{1}{n}} = \sqrt[n]{a}$', r'$9^{\frac{1}{2}} \times 9^{\frac{1}{2}} = 9$, so $9^{\frac{1}{2}} = 3$'), (r'$a^{\frac{m}{n}} = (\sqrt[n]{a})^m$', r'$8^{\frac{2}{3}} = (\sqrt[3]{8})^2 = 4$')]),
  r'A negative power does <b>not</b> make the answer negative. $2^{-3}$ is $\frac{1}{8}$, not −8. And a fraction with a negative power turns upside down: $(\frac{2}{3})^{-2} = (\frac{3}{2})^2$.',
  r'For a fraction power, take the <b>root first</b>, then the power. The numbers stay small.',
  r'Find $27^{\frac{2}{3}}$.', r'The cube root of 27 is 3, and $3^2 = 9$.'),
 ('Equations with indices', 'The secret is to make the two bases <b>the same</b>. When the bases are equal, the powers must be equal.',
  eq((r'8^x = 32', ''), (r'(2^3)^x = 2^5', 'write both in base 2'), (r'2^{3x} = 2^5', ''), (r'3x = 5,\quad x = \frac{5}{3}', 'the powers are equal')),
  'So learn these by heart: the powers of 2 up to 1024, the powers of 3 up to 243, and the powers of 5 up to 625.',
  r'Solve $9^x = 27$.', r'$3^{2x} = 3^3$, so $x = \frac{3}{2}$.'),
 ('When the equation is hiding a quadratic', r'Look for the same thing with its square. $4^x$ is $(2^x)^2$. So let $2^x = y$.',
  eq((r'4^x - 5(2^x) + 4 = 0', ''), (r'y^2 - 5y + 4 = 0', r'y stands for 2 to the power x'), (r'(y - 1)(y - 4) = 0', ''), (r'y = 1 \text{ or } y = 4', ''), (r'2^x = 1 \text{ or } 2^x = 4', 'go back to x'), (r'x = 0 \text{ or } x = 2', '')),
  'Don\'t stop at y! The question asked for x. And if y is negative, reject it, because a power of 2 can never be negative.',
  r'If $3^x = y$, write $9^x$ with y.', r'$9^x = (3^x)^2 = y^2$'),
 ('Standard form', r'A number in <b>standard form</b> looks like $a \times 10^n$, where a is from 1 up to (but not including) 10. Scientists use it for very big and very small numbers.',
  table(['Number', 'Standard form', 'Why'], [('45 000', r'$4.5 \times 10^4$', 'the point moved 4 places to the left'), ('0.00032', r'$3.2 \times 10^{-4}$', 'the point moved 4 places to the right')]),
  r'After you multiply, check a again. $(5 \times 10^3)(4 \times 10^2) = 20 \times 10^5$. But 20 is too big, so write $2 \times 10^6$.',
  'Write 0.0507 in standard form.', r'$5.07 \times 10^{-2}$')]),
('Logarithms', [
 ('What is a logarithm?', r'A logarithm is a <b>question</b>. $\log_2 8$ asks, "To what power must I raise 2 to get 8?" The answer is 3.',
  eq((r'2^3 = 8 \quad \text{and} \quad \log_2 8 = 3', 'two ways to say the same thing')),
  r'So $\log_a N = x$ means $a^x = N$. If no base is written, the base is 10.', r'You can\'t find the log of 0 or of a negative number. No power of 2 can give you −8.',
  r'Find $\log_5 125$.', r'$5^3 = 125$, so the answer is {3}.'),
 ('The laws of logarithms', 'A logarithm is a power. So these laws are the same as the laws of indices.',
  table(['Law', 'In words'], [(r'$\log_a (MN) = \log_a M + \log_a N$', 'times becomes plus'), (r'$\log_a \frac{M}{N} = \log_a M - \log_a N$', 'divide becomes minus'), (r'$\log_a M^p = p \log_a M$', 'the power comes down to the front'), (r'$\log_a a = 1$', r'because $a^1 = a$'), (r'$\log_a 1 = 0$', r'because $a^0 = 1$'), (r'$\log_a b = \frac{\log_c b}{\log_c a}$', 'change of base')]),
  ex([('w', r'$\log(M + N) = \log M + \log N$'), ('w', r'$\frac{\log M}{\log N} = \log M - \log N$')]), 'These two mistakes look very sweet. Examiners put them in the options every year.',
  r'Simplify $\log_{10} 5 + \log_{10} 2$.', r'$\log_{10} (5 \times 2) = \log_{10} 10 = 1$'),
 ('Change of base', r'To find $\log_8 32$, change both to base 2.',
  eq((r'\log_8 32 = \frac{\log_2 32}{\log_2 8} = \frac{5}{3}', '')), r'A special case is $\log_a b = \frac{1}{\log_b a}$. If you turn the log around, you turn the answer upside down.',
  r'If $\log_2 3 = k$, what is $\log_3 2$?', r'$\frac{1}{k}$'),
 ('Using given logs', r'The question gives you $\log_{10} 2 = 0.3010$ and $\log_{10} 3 = 0.4771$. Build every other number from 2, 3 and 10.',
  eq((r'\log 12 = \log (2^2 \times 3) = 2(0.3010) + 0.4771 = 1.0791', ''), (r'\log 5 = \log \frac{10}{2} = 1 - 0.3010 = 0.6990', r'5 is 10 ÷ 2'), (r'\log 1.5 = \log \frac{3}{2} = 0.4771 - 0.3010 = 0.1761', '')),
  'The one that people forget is 5. You can\'t make 5 by multiplying 2s and 3s. You make it from $\\frac{10}{2}$.',
  r'Find $\log 6$ with the same values.', r'$0.3010 + 0.4771 = 0.7781$'),
 ('Equations with logs', 'Put everything into <b>one</b> log, then change it to a power. At the end, put your answers back and reject any one that gives the log of a negative number.',
  eq((r'\log_2 x + \log_2 (x - 2) = 3', ''), (r'\log_2 x(x - 2) = 3', 'plus becomes times'), (r'x(x - 2) = 2^3 = 8', 'change to a power'), (r'x^2 - 2x - 8 = 0', ''), (r'x = 4 \text{ or } x = -2', ''), (r'x = 4', r'reject −2')),
  '', r'Solve $\log_3 x = 4$.', r'$x = 3^4 = 81$')]),
('Surds', [
 ('What is a surd?', r'$\sqrt{9} = 3$. It is neat. But $\sqrt{2} = 1.41421356\dots$, and it never ends and never repeats. So we leave it as $\sqrt{2}$. A root like that is called a <b>surd</b>.',
  r'To simplify a surd, look for the biggest <b>perfect square</b> inside it: 4, 9, 16, 25, 36, 49 and so on.', eq((r'\sqrt{72} = \sqrt{36 \times 2} = 6\sqrt{2}', '')),
  r'Simplify $\sqrt{50}$.', r'$\sqrt{25 \times 2} = 5\sqrt{2}$'),
 ('Adding and multiplying surds', 'You can add only <b>like</b> surds, the same way you add only mangoes to mangoes.',
  table(['Correct', 'Wrong'], [(r'$3\sqrt{2} + 5\sqrt{2} = 8\sqrt{2}$', r'$\sqrt{2} + \sqrt{3} = \sqrt{5}$'), (r'$\sqrt{2} \times \sqrt{3} = \sqrt{6}$', r'$\sqrt{9 + 16} = 3 + 4$'), (r'$\sqrt{5} \times \sqrt{5} = 5$', r'$2\sqrt{5} = \sqrt{10}$')]),
  'Before you say "they are not like surds", simplify them first. They may be wearing a mask:', eq((r'\sqrt{12} + \sqrt{27} = 2\sqrt{3} + 3\sqrt{3} = 5\sqrt{3}', '')),
  r'Simplify $\sqrt{8} + \sqrt{18}$.', r'$2\sqrt{2} + 3\sqrt{2} = 5\sqrt{2}$'),
 ('Rationalising', r'We don\'t like to leave a surd at the bottom of a fraction. To remove it, multiply the top and the bottom by the same thing.',
  eq((r'\frac{6}{\sqrt{3}} = \frac{6}{\sqrt{3}} \times \frac{\sqrt{3}}{\sqrt{3}} = \frac{6\sqrt{3}}{3} = 2\sqrt{3}', '')),
  r'If the bottom has two parts, like $3 - \sqrt{2}$, multiply by its <b>conjugate</b>: $3 + \sqrt{2}$. Only the middle sign changes. Then the bottom becomes a difference of two squares.',
  eq((r'\frac{1}{3 - \sqrt{2}} = \frac{3 + \sqrt{2}}{(3 - \sqrt{2})(3 + \sqrt{2})} = \frac{3 + \sqrt{2}}{9 - 2} = \frac{3 + \sqrt{2}}{7}', '')),
  r'What is the conjugate of $\sqrt{5} + 2$?', r'$\sqrt{5} - 2$'),
 ('Square root of a surd', r'To find $\sqrt{7 + 4\sqrt{3}}$, we want it in the form $\sqrt{a} + \sqrt{b}$. Square that: $a + b + 2\sqrt{ab}$.',
  eq((r'7 + 4\sqrt{3} = 7 + 2\sqrt{12}', 'bring out a 2: 4√3 = 2√12'), (r'a + b = 7,\quad ab = 12', 'two numbers: 4 and 3'), (r'\sqrt{7 + 4\sqrt{3}} = \sqrt{4} + \sqrt{3} = 2 + \sqrt{3}', '')),
  r'Check it: $(2 + \sqrt{3})^2 = 4 + 4\sqrt{3} + 3$. Correct!',
  r'Find $\sqrt{5 + 2\sqrt{6}}$.', r'Two numbers that add to 5 and multiply to 6: 3 and 2. So it is $\sqrt{3} + \sqrt{2}$.')])]
WORK = [
 (r'Evaluate $(\frac{27}{8})^{-\frac{2}{3}}$.', ['The minus turns the fraction upside down.', eq((r'(\frac{8}{27})^{\frac{2}{3}}', 'the minus has gone'), (r'= (\frac{2}{3})^2', 'cube root first'), (r'= \frac{4}{9}', 'then square'))], r'$\frac{4}{9}$'),
 (r'Simplify $\frac{9^{\frac{1}{2}} \times 27^{\frac{1}{3}}}{3^{-1}}$.', [eq((r'9^{\frac{1}{2}} = 3,\quad 27^{\frac{1}{3}} = 3,\quad 3^{-1} = \frac{1}{3}', ''), (r'\frac{3 \times 3}{\frac{1}{3}} = 9 \times 3', 'to divide by one-third is to multiply by 3'))], '$27$'),
 (r'Solve $2^{x+3} = \frac{1}{16}$.', [eq((r'\frac{1}{16} = 2^{-4}', ''), (r'x + 3 = -4', 'the bases are equal'), (r'x = -7', ''))], r'$x = -7$'),
 (r'Solve $25^{x-1} = 125^{x-2}$.', ['Write both in base 5.', eq((r'5^{2(x-1)} = 5^{3(x-2)}', ''), (r'2x - 2 = 3x - 6', ''), (r'x = 4', r'check: 25³ = 125²'))], r'$x = 4$'),
 (r'Solve $9^x - 12(3^x) + 27 = 0$.', [r'Let $3^x = y$. Then $9^x = y^2$.', eq((r'y^2 - 12y + 27 = 0', ''), (r'(y - 3)(y - 9) = 0', ''), (r'3^x = 3 \text{ or } 3^x = 9', ''))], r'$x = 1$ or $x = 2$'),
 (r'Evaluate $\log_{10} 25 + \log_{10} 8 - \log_{10} 2$.', ['Plus is times. Minus is divide.', eq((r'\log_{10} \frac{25 \times 8}{2} = \log_{10} 100', ''), (r'= 2', r'because 10² = 100'))], '$2$'),
 (r'Simplify $\frac{\log 27}{\log 9}$.', [r'Be careful! This is <b>not</b> $\log \frac{27}{9}$. It is one log divided by another log.', eq((r'\frac{\log 3^3}{\log 3^2} = \frac{3 \log 3}{2 \log 3}', 'bring the powers down'), (r'= \frac{3}{2}', 'log 3 cancels'))], r'$\frac{3}{2}$'),
 (r'If $\log_{10} 2 = x$ and $\log_{10} 3 = y$, find $\log_{10} 45$ in terms of x and y.', [r'$45 = 9 \times 5$, and $5 = \frac{10}{2}$.', eq((r'\log 45 = 2\log 3 + \log 10 - \log 2', ''), (r'= 2y + 1 - x', ''))], r'$2y + 1 - x$'),
 (r'Solve $\log_2 (x + 1) + \log_2 (x - 1) = 3$.', [eq((r'\log_2 (x + 1)(x - 1) = 3', ''), (r'x^2 - 1 = 8', ''), (r'x^2 = 9,\quad x = 3 \text{ or } -3', '')), r'If $x = -3$, we get $\log_2 (-2)$, which doesn\'t exist. Reject it.'], r'$x = 3$'),
 (r'Simplify $\sqrt{75} - \sqrt{48} + \sqrt{27}$.', [eq((r'5\sqrt{3} - 4\sqrt{3} + 3\sqrt{3}', r'75 = 25×3, 48 = 16×3, 27 = 9×3'), (r'= 4\sqrt{3}', ''))], r'$4\sqrt{3}$'),
 (r'Rationalise $\frac{\sqrt{3} + 1}{\sqrt{3} - 1}$.', [r'The conjugate of the bottom is $\sqrt{3} + 1$.', eq((r'\frac{(\sqrt{3} + 1)^2}{(\sqrt{3})^2 - 1^2} = \frac{3 + 2\sqrt{3} + 1}{2}', ''), (r'= \frac{4 + 2\sqrt{3}}{2} = 2 + \sqrt{3}', ''))], r'$2 + \sqrt{3}$'),
 (r'If $\frac{2\sqrt{3} + 3\sqrt{2}}{\sqrt{6}} = \sqrt{a} + \sqrt{b}$, find $a + b$.', ['Divide each part by √6.', eq((r'\frac{2\sqrt{3}}{\sqrt{6}} = \frac{2}{\sqrt{2}} = \sqrt{2}', ''), (r'\frac{3\sqrt{2}}{\sqrt{6}} = \frac{3}{\sqrt{3}} = \sqrt{3}', '')), r'So it is $\sqrt{2} + \sqrt{3}$.'], '$5$')]
EX = len(WORK)
BODY = (
 sec('Why do we need powers?', 'A rumour starts with one person. Every hour, each person who has heard it tells <b>one</b> new person. After one hour, 2 people know. After two hours, 4. After three, 8. How many after 10 hours?',
  eq((r'2^{10} = 1024', 'more than a thousand people')), 'After 20 hours, more than one million people know. Powers grow very fast. That is why we need a short way to write them (<b>indices</b>), and a way to go back and ask "how many hours?" (<b>logarithms</b>).',
  turn('After how many hours will 64 people know the rumour?', r'$2^6 = 64$, so after {6} hours. You have just found a logarithm!'))
 + sec('Powers to know by heart', 'If you know this table, half of this topic becomes easy.', table(['Base', 'Powers'], [('2', '2, 4, 8, 16, 32, 64, 128, 256, 512, 1024'), ('3', '3, 9, 27, 81, 243, 729'), ('4', '4, 16, 64, 256'), ('5', '5, 25, 125, 625'), ('6', '6, 36, 216'), ('7', '7, 49, 343')]))
 + sec(f'{count(IDEAS)} lessons', 'Take a pen. Read one lesson, answer the question under it, then go to the next.', rules(IDEAS), id='ideas')
 + sec(f'{EX} worked examples', 'They begin gently and become harder. Cover the steps, try each one on paper, then compare.', work(WORK), id='examples')
 + sec('Mistakes that steal your marks', table(['Mistake', 'The truth'], [(r'$2^3 \times 2^4 = 4^7$', r'$2^7$. The base does not change.'), (r'$2^3 + 2^4 = 2^7$', r'$8 + 16 = 24$'), (r'$5^{-2} = -25$', r'$\frac{1}{25}$'), (r'$(3x)^2 = 3x^2$', r'$9x^2$'), (r'$\log 20 = \log 10 + \log 10$', r'$\log 10 + \log 2$'), (r'$\sqrt{16 + 9} = 7$', r'$\sqrt{25} = 5$'), (r'Keeping $x = -2$ in a log equation', 'Put it back and test it.')]))
 + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['If you see', 'Do this'], [('times, with the same base', 'add the powers'), ('divide, with the same base', 'subtract the powers'), ('a negative power', 'turn it upside down'), ('a fraction power', 'root first, then power'), ('an equation with powers', 'make the bases the same'), (r'$4^x$ and $2^x$ together', r'let $2^x = y$'), ('log + log', 'multiply'), ('log − log', 'divide'), ('log ÷ log', 'change of base. Don\'t subtract.'), ('log 5', r'$1 - \log 2$'), ('a big surd', 'look for a perfect square'), ('a surd at the bottom', 'multiply by the conjugate')], 'sum')))
_q = asker(302)
def q(s, right, others, why, ok): return _q(s, right, others, why, ok)
T = lambda *x: [f'${i}$' for i in x]
near = lambda a, b: abs(a - b) < 1e-9
L, S = math.log, math.sqrt
LEVELS = {
'Easy': [
 q(r'Evaluate $2^5$.', '$32$', T(10, 25, 16), r'$2 \times 2 \times 2 \times 2 \times 2 = 32$.', 2**5 == 32),
 q(r'Simplify $a^4 \times a^3$.', '$a^7$', T('a^{12}', 'a', '2a^7'), 'The base is the same, so add the powers.', True),
 q(r'Simplify $y^9 \div y^3$.', '$y^6$', T('y^3', 'y^{12}', '1'), 'Subtract the powers: 9 − 3 = 6.', True),
 q(r'Evaluate $7^0$.', '$1$', T(0, 7, 70), 'Any number (except 0) to the power 0 is 1.', True),
 q(r'Evaluate $4^{-2}$.', r'$\frac{1}{16}$', T('-16', '-8', '16'), r'$4^{-2} = \frac{1}{4^2} = \frac{1}{16}$.', 4**-2 == 1/16),
 q(r'Evaluate $49^{\frac{1}{2}}$.', '$7$', T('24.5', '98', '14'), 'The power one-half means square root.', near(49**.5, 7)),
 q(r'Simplify $(x^3)^4$.', '$x^{12}$', T('x^7', 'x^{81}', '4x^3'), 'For a power of a power, multiply.', True),
 q('Write 72 000 in standard form.', r'$7.2 \times 10^4$', T(r'72 \times 10^3', r'7.2 \times 10^3', r'0.72 \times 10^5'), 'The first part must be from 1 up to 10. The point moved 4 places.', 7.2e4 == 72000),
 q(r'Find $\log_2 16$.', '$4$', T(8, 2, 32), r'$2^4 = 16$.', near(L(16, 2), 4)),
 q(r'Find $\log_{10} 1000$.', '$3$', T(100, 10, 4), r'$10^3 = 1000$.', near(math.log10(1000), 3)),
 q(r'Find $\log_7 1$.', '$0$', T(1, 7, r'\frac{1}{7}'), r'$7^0 = 1$.', True),
 q(r'Simplify $\sqrt{18}$.', r'$3\sqrt{2}$', T(r'2\sqrt{3}', r'9\sqrt{2}', r'6\sqrt{3}'), r'$\sqrt{9 \times 2} = 3\sqrt{2}$.', near(S(18), 3*S(2))),
 q(r'Simplify $4\sqrt{5} + 3\sqrt{5}$.', r'$7\sqrt{5}$', T(r'7\sqrt{10}', r'12\sqrt{5}', '35'), 'They are like surds, so add the numbers in front.', True),
 q(r'Simplify $\sqrt{3} \times \sqrt{12}$.', '$6$', T(r'\sqrt{15}', r'3\sqrt{12}', '36'), r'$\sqrt{36} = 6$.', near(S(3)*S(12), 6)),
 q(r'If $3^x = 81$, find x.', '$4$', T(27, 3, 5), r'$81 = 3^4$.', 3**4 == 81),
],
'Medium': [
 q(r'Evaluate $(\frac{16}{81})^{-\frac{3}{4}}$.', r'$\frac{27}{8}$', T(r'\frac{8}{27}', r'-\frac{8}{27}', r'\frac{9}{4}'), [r'Turn it upside down: $(\frac{81}{16})^{\frac{3}{4}}$', r'Fourth root: $\frac{3}{2}$', r'Cube it: $\frac{27}{8}$'], near((16/81)**-.75, 27/8)),
 q(r'Simplify $\frac{2^{n+3} - 2^{n+1}}{2^n}$.', '$6$', T(4, 2, '2^n'), [r'$2^{n+3} = 8 \times 2^n$ and $2^{n+1} = 2 \times 2^n$', r'$\frac{(8 - 2)2^n}{2^n} = 6$'], (2**8 - 2**6)/2**5 == 6),
 q(r'Solve $4^{x+1} = 8^{x-1}$.', '$5$', T(3, 2, '-5'), [r'$2^{2x+2} = 2^{3x-3}$', r'$2x + 2 = 3x - 3$', r'$x = 5$'], 4**6 == 8**4),
 q(r'If $5^{x-2} = 0.04$, find x.', '$0$', T(4, 2, '-2'), [r'$0.04 = \frac{1}{25} = 5^{-2}$', r'$x - 2 = -2$, so $x = 0$'], near(5**-2, .04)),
 q(r'Evaluate $(0.0081)^{\frac{1}{4}}$.', '$0.3$', T('0.03', '0.9', '0.09'), r'$0.0081 = \frac{81}{10000}$. The fourth root is $\frac{3}{10}$.', near(.0081**.25, .3)),
 q(r'Simplify $\frac{(3 \times 10^5) \times (8 \times 10^{-2})}{6 \times 10^4}$ in standard form.', r'$4 \times 10^{-1}$', T(r'4 \times 10^1', r'4 \times 10^{-2}', r'40 \times 10^{-2}'), [r'$\frac{3 \times 8}{6} = 4$', r'$10^{5 - 2 - 4} = 10^{-1}$'], near(3e5*8e-2/6e4, .4)),
 q(r'Evaluate $\log_3 54 - \log_3 2$.', '$3$', T(52, 27, 9), r'$\log_3 \frac{54}{2} = \log_3 27 = 3$.', near(L(54, 3) - L(2, 3), 3)),
 q(r'Simplify $\frac{\log 32}{\log 8}$.', r'$\frac{5}{3}$', T(r'\log 4', '4', r'\log 24'), [r'$\log 32 = 5\log 2$ and $\log 8 = 3\log 2$', r'So it is $\frac{5}{3}$. Don\'t subtract. That law is for $\log \frac{32}{8}$.'], near(L(32)/L(8), 5/3)),
 q(r'If $\log_{10} 2 = 0.3010$, find $\log_{10} 5$.', '$0.6990$', T('0.1505', '1.3010', '0.8010'), r'$\log \frac{10}{2} = 1 - 0.3010 = 0.6990$.', near(1 - .3010, .6990)),
 q(r'Find x if $\log_x 27 = \frac{3}{2}$.', '$9$', T(18, 3, 81), [r'$x^{\frac{3}{2}} = 27$', r'Raise both sides to the power $\frac{2}{3}$: $x = 27^{\frac{2}{3}} = 9$'], near(9**1.5, 27)),
 q(r'Simplify $\sqrt{50} + \sqrt{32} - \sqrt{8}$.', r'$7\sqrt{2}$', T(r'\sqrt{74}', r'11\sqrt{2}', r'5\sqrt{2}'), r'$5\sqrt{2} + 4\sqrt{2} - 2\sqrt{2} = 7\sqrt{2}$.', near(S(50)+S(32)-S(8), 7*S(2))),
 q(r'Rationalise $\frac{10}{\sqrt{5}}$.', r'$2\sqrt{5}$', T(r'\sqrt{5}', r'5\sqrt{2}', r'10\sqrt{5}'), r'$\frac{10\sqrt{5}}{5} = 2\sqrt{5}$.', near(10/S(5), 2*S(5))),
 q(r'Expand $(2\sqrt{3} - 1)(\sqrt{3} + 2)$.', r'$4 + 3\sqrt{3}$', T(r'6 + 3\sqrt{3}', r'4 - 3\sqrt{3}', r'8 + 5\sqrt{3}'), [r'$6 + 4\sqrt{3} - \sqrt{3} - 2$', r'$= 4 + 3\sqrt{3}$'], near((2*S(3)-1)*(S(3)+2), 4+3*S(3))),
 q(r'Rationalise $\frac{4}{3 + \sqrt{5}}$.', r'$3 - \sqrt{5}$', T(r'3 + \sqrt{5}', r'\frac{3 - \sqrt{5}}{4}', r'12 - \sqrt{5}'), [r'$\frac{4(3 - \sqrt{5})}{9 - 5}$', r'$= 3 - \sqrt{5}$'], near(4/(3+S(5)), 3-S(5))),
 q(r'If $2^x = 5$, find $2^{2x+1}$.', '$50$', T(26, 11, 100), r'$2^{2x+1} = (2^x)^2 \times 2 = 25 \times 2 = 50$.', near(2**(2*L(5, 2)+1), 50)),
],
'Hard': [
 q(r'Solve $2^{2x+1} - 9(2^x) + 4 = 0$.', r'$x = 2$ or $x = -1$', T(r'x = 2 \text{ only}', r'x = 4 \text{ or } \frac{1}{2}', r'x = 1 \text{ or } -2'), [r'Let $2^x = y$. Then $2^{2x+1} = 2y^2$.', r'$2y^2 - 9y + 4 = 0$', r'$(2y - 1)(y - 4) = 0$, so $y = \frac{1}{2}$ or $y = 4$', r'$2^x = 2^{-1}$ or $2^x = 2^2$', 'The option with 4 and one-half gives y, not x. That is the trap.'], all(near(2**(2*x+1) - 9*2**x + 4, 0) for x in (2, -1))),
 q(r'If $3^x = 4^y = 12^z$, which one is true?', r'$\frac{1}{z} = \frac{1}{x} + \frac{1}{y}$', T(r'z = x + y', r'z = xy', r'\frac{1}{z} = \frac{1}{x} - \frac{1}{y}'), [r'Let each one be k. Then $3 = k^{\frac{1}{x}}$, $4 = k^{\frac{1}{y}}$ and $12 = k^{\frac{1}{z}}$.', r'But $12 = 3 \times 4$, so $k^{\frac{1}{z}} = k^{\frac{1}{x} + \frac{1}{y}}$', 'The powers are equal.'], near(L(12)/L(7), L(3)/L(7) + L(4)/L(7))),
 q(r'Solve $x^{\frac{2}{3}} = 16$ for the positive value of x.', '$64$', T(24, 32, r'\frac{32}{3}'), [r'Raise both sides to the power $\frac{3}{2}$.', r'$x = 16^{\frac{3}{2}} = (\sqrt{16})^3 = 4^3 = 64$'], near(64**(2/3), 16)),
 q(r'Which is the largest: $2^{40}$, $3^{30}$, $5^{20}$ or $7^{10}$?', '$3^{30}$', T('2^{40}', '5^{20}', '7^{10}'), ['Make the powers the same. All of them are powers of 10.', r'$2^{40} = 16^{10}$, $3^{30} = 27^{10}$, $5^{20} = 25^{10}$', 'So 27 wins, by a small distance.'], max(2**40, 3**30, 5**20, 7**10) == 3**30),
 q(r'Evaluate $\log_2 3 \times \log_3 4 \times \log_4 5 \times \log_5 8$.', '$3$', T(8, r'\log_2 60', 5), [r'Change each one: $\frac{\log 3}{\log 2} \times \frac{\log 4}{\log 3} \times \frac{\log 5}{\log 4} \times \frac{\log 8}{\log 5}$', 'Almost everything cancels.', r'$\frac{\log 8}{\log 2} = \log_2 8 = 3$'], near(L(3,2)*L(4,3)*L(5,4)*L(8,5), 3)),
 q(r'If $\log_{10} x + \log_{10} (x - 3) = 1$, find x.', r'$5$ only', [r'$5$ or $-2$', r'$-2$ only', r'$6.5$'], [r'$x(x - 3) = 10$', r'$x^2 - 3x - 10 = 0$', r'$x = 5$ or $x = -2$', r'But $\log(-2)$ does not exist. Reject it.'], near(math.log10(5) + math.log10(2), 1)),
 q(r'Solve $\log_2 x + \log_x 2 = \frac{5}{2}$.', r'$x = 4$ or $x = \sqrt{2}$', T(r'x = 4 \text{ only}', r'x = 2 \text{ or } \frac{1}{2}', r'x = 4 \text{ or } \frac{1}{4}'), [r'Let $\log_2 x = a$. Then $\log_x 2 = \frac{1}{a}$.', r'$a + \frac{1}{a} = \frac{5}{2}$, so $2a^2 - 5a + 2 = 0$', r'$(2a - 1)(a - 2) = 0$, so $a = \frac{1}{2}$ or $a = 2$', r'$x = 2^{\frac{1}{2}}$ or $x = 2^2$'], all(near(L(x, 2) + L(2, x), 2.5) for x in (4, S(2)))),
 q(r'If $\log_{10} 2 = a$ and $\log_{10} 3 = b$, find $\log_{6} 15$.'.replace('\\log_6 15', '\\log_{6} 15'), r'$\frac{1 - a + b}{a + b}$', T(r'\frac{1 + a + b}{a + b}', r'\frac{b - a}{a + b}', r'1 - a + b'), [r'$\log_6 15 = \frac{\log 15}{\log 6}$', r'$\log 15 = \log 3 + \log 5 = b + (1 - a)$', r'$\log 6 = a + b$'], near(L(15, 6), (1 - math.log10(2) + math.log10(3))/math.log10(6))),
 q(r'Find $\sqrt{11 - 6\sqrt{2}}$.', r'$3 - \sqrt{2}$', T(r'\sqrt{2} - 3', r'3 + \sqrt{2}', r'\sqrt{11} - \sqrt{6}'), [r'$6\sqrt{2} = 2\sqrt{18}$', 'Two numbers that add to 11 and multiply to 18: 9 and 2', r'$\sqrt{9} - \sqrt{2} = 3 - \sqrt{2}$', r'The bigger one comes first, because a square root is never negative. $\sqrt{2} - 3$ is the trap.'], near(S(11 - 6*S(2)), 3 - S(2))),
 q(r'If $x = 2 + \sqrt{3}$, find $x^2 + \frac{1}{x^2}$.', '$14$', T(16, r'8\sqrt{3}', r'7 + 4\sqrt{3}'), [r'$\frac{1}{x} = 2 - \sqrt{3}$, after you rationalise', r'$x + \frac{1}{x} = 4$', r'$(x + \frac{1}{x})^2 = x^2 + 2 + \frac{1}{x^2}$', r'So $x^2 + \frac{1}{x^2} = 16 - 2 = 14$. Many people forget to remove the 2.'], near((2+S(3))**2 + (2+S(3))**-2, 14)),
 q(r'Evaluate $\frac{1}{1 + \sqrt{2}} + \frac{1}{\sqrt{2} + \sqrt{3}} + \frac{1}{\sqrt{3} + \sqrt{4}}$.', '$1$', T(2, r'\sqrt{2} + \sqrt{3}', r'\frac{1}{3}'), [r'Rationalise each one: $(\sqrt{2} - 1) + (\sqrt{3} - \sqrt{2}) + (\sqrt{4} - \sqrt{3})$', r'Everything in the middle cancels: $\sqrt{4} - 1 = 1$'], near(1/(1+S(2)) + 1/(S(2)+S(3)) + 1/(S(3)+2), 1)),
 q(r'Solve $\sqrt{x + 7} = x - 5$.', r'$x = 9$', [r'$x = 9$ or $x = 2$', r'$x = 2$', r'$x = 18$'], [r'Square both sides: $x + 7 = x^2 - 10x + 25$', r'$x^2 - 11x + 18 = 0$, so $x = 9$ or $x = 2$', r'Test 2: $\sqrt{9} = 3$, but $2 - 5 = -3$. It fails!', 'When you square, you can create a false answer. Always test.'], S(16) == 9 - 5 and S(9) != 2 - 5),
 q(r'If $2^a = 3$ and $3^b = 16$, find $ab$.', '$4$', T(48, r'\frac{16}{3}', 8), [r'Put $3 = 2^a$ into the second one: $(2^a)^b = 16$', r'$2^{ab} = 2^4$', r'So $ab = 4$. You don\'t need a or b.'], near(L(3, 2)*L(16, 3), 4)),
 q(r'Simplify $\sqrt{2 + \sqrt{2 + \sqrt{2 + \dots}}}$, where the roots never end.', '$2$', T(r'\sqrt{2}', 4, r'2\sqrt{2}'), ['Let the whole thing be x.', r'Inside the first root, we see the same thing again. So $x = \sqrt{2 + x}$.', r'$x^2 - x - 2 = 0$, so $x = 2$ or $x = -1$', 'A square root can\'t be negative, so it is 2.'], S(2 + 2) == 2),
 q(r'If $4^x + 4^{-x} = 7$, find $2^x + 2^{-x}$ for real x.', '$3$', T(r'\sqrt{7}', 9, r'\sqrt{5}'), [r'Let $y = 2^x + 2^{-x}$.', r'$y^2 = 4^x + 2 + 4^{-x} = 7 + 2 = 9$', r'$y = 3$. It can\'t be −3, because both parts are positive.'], near(2**(y:=L((7+S(45))/2, 4)) + 2**-y, 3)),
]}
