r"""Functions. Edit the words here, then run: python3 tools/build_notes.py"""
from math import sqrt
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, S, big, body, fhead, fig, graph, hero, maker, near, scr, sl
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = fhead('Functions', 'functions', 'Functions: domain, range, one-to-one, onto, composite and inverse functions', 'Domain, range, one-to-one and onto functions, composite functions and inverse functions', 'Put beans in a grinder, and paste comes out. Put a number in a <b>function</b>, and another number comes out. Learn to read the machine, to join two machines, and to run one <b>backwards</b>.', 'Rational functions and partial fractions', 'rational-functions-and-partial-fractions')
HERO = hero('Two machines. f doubles and adds 1. g squares. Send x through them, and change their order.', '<svg viewBox="0 0 340 120" id="fm" aria-hidden="true"></svg>' + sl('fx', 'The number x', -5, 5, 3) + '<div class="sw"><button type="button" id="fa" class="go1">Change the order</button></div>' + big('ft', 'fw'), '#fm{width:100%;max-width:480px;display:block;margin:12px auto 0}', 'clamp(2.7rem,13.4vw,6rem)')
SCRIPT = scr(r'''let o=0;const F=[['f','2x + 1',x=>2*x+1],['g','x\u00b2',x=>x*x]];const go=()=>{const x=+$('fx').value,[a,b]=o?[F[1],F[0]]:[F[0],F[1]],u=a[2](x),v=b[2](u),box=(X,m,c)=>'<rect x="'+X+'" y="34" width="76" height="56" rx="10" fill="'+c+'" stroke="#121712" stroke-width="2.5"/>'+T(X+38,58,m[0],17)+T(X+38,79,m[1],14),ar=(p,q)=>'<path d="M'+p+' 62H'+(q-7)+'" stroke="#121712" stroke-width="3"/><path d="M'+q+' 62l-10-6v12z" fill="#121712"/>';$('fm').innerHTML=T(17,68,M(x),18)+ar(33,56)+box(58,a,'#ffc62b')+ar(136,151)+T(171,68,M(u),18)+ar(190,206)+box(208,b,'#9ccf9c')+ar(286,301)+T(321,68,M(v),18,'#008000');$('ft').textContent=b[0]+'('+a[0]+'('+M(x)+')) = '+M(v);const w=a[2](b[2](x));$('fw').textContent='In the other order, '+a[0]+'('+b[0]+'('+M(x)+')) = '+M(w)+'. '+(w===v?'They agree here. But try another number!':'So the order matters.')};$('fx').oninput=go;$('fa').onclick=()=>{o^=1;go()};go();''')
def mp(label, A, B_, links):
    a = {k: (90, 46 + i * 34) for i, k in enumerate(A)}; b = {k: (250, 46 + i * 34) for i, k in enumerate(B_)}; h = 60 + 34 * max(len(A), len(B_))
    return fig(label, ('E', (90, h/2+2), 46, h/2-10, 'fp'), ('E', (250, h/2+2), 46, h/2-10, 'fs'), *[('V', (a[p][0]+14, a[p][1]), (b[r][0]-16, b[r][1]), '#5f6b61') for p, r in links], *[('T', v, k) for k, v in (*a.items(), *b.items())], h=h)
M1 = mp('A one-to-one and onto mapping', ['1', '2', '3'], ['a', 'b', 'c'], [('1', 'b'), ('2', 'a'), ('3', 'c')])
M2 = mp('A many-to-one mapping: two inputs share one output, and 8 is not used', ['−2', '2', '3'], ['4', '8', '9'], [('−2', '4'), ('2', '4'), ('3', '9')])
GI = graph(-5, 9, -5, 6, [lambda x: 2*x+1, lambda x: (x-1)/2], [(1, 3, ''), (3, 1, '')], label='The graphs of f(x) = 2x + 1 and its inverse are mirror images in the line y = x', dash=((-5, -5, 6, 6),))
IDEAS = [('The machine', [
 ('What is a function?', r'A function f takes an input x, and it gives <b>exactly one</b> output, $f(x)$. We write $f: x \to 2x + 1$, or $f(x) = 2x + 1$. To find $f(3)$, put 3 in the place of x:', eq((r'f(3) = 2(3) + 1 = 7', ''), (r'f(a + 1) = 2(a + 1) + 1 = 2a + 3', 'put in the whole bracket')), r'The output is also called the <b>image</b> of x.', r'If $f(x) = x^2 - 3x$, find $f(-2)$.', r'$4 + 6 = 10$'),
 ('Domain, codomain and range', 'The <b>domain</b> is the set of inputs. The <b>codomain</b> is the set where the outputs are allowed to be. The <b>range</b> is the set of outputs that really come out.', M2, 'Here, the domain is {−2, 2, 3}, the codomain is {4, 8, 9}, and the range is only {4, 9}.'.replace('{', '&#123;').replace('}', '&#125;'), r'The domain of $f(x) = 3x - 1$ is {0, 1, 2}. Find its range.'.replace('{', '&#123;').replace('}', '&#125;'), '−1, 2 and 5'),
 ('Which inputs are not allowed?', 'Two things break the machine: <b>dividing by 0</b>, and the <b>square root of a negative</b> number.', table(['Function', 'Not allowed', 'Domain'], [(r'$\frac{5}{x - 3}$', 'x = 3', 'all real x, x ≠ 3'), (r'$\sqrt{x - 4}$', 'x < 4', 'x ≥ 4'), (r'$\frac{1}{\sqrt{x - 4}}$', 'x ≤ 4', 'x > 4')]), r'Find the domain of $\frac{x}{x^2 - 9}$.', 'All real numbers, without 3 and −3')]),
('Types', [
 ('One-to-one', 'A function is <b>one-to-one</b> (injective) if two different inputs <b>never</b> share an output. To test it, begin with $f(a) = f(b)$. If this forces $a = b$, it is one-to-one.', eq((r'f(x) = 3x + 2: \quad 3a + 2 = 3b + 2 \so a = b', 'yes'), (r'f(x) = x^2: \quad f(2) = f(-2) = 4', 'no')), 'On a graph: if a flat line can cut it two times, then it is not one-to-one.', r'Is $f(x) = x^3$ one-to-one on the real numbers?', 'Yes. Two different numbers never have the same cube.'),
 ('Onto', 'A function is <b>onto</b> (surjective) if every member of the codomain is used. So range = codomain. If it is one-to-one <b>and</b> onto, it is a <b>bijection</b>.', M1, r'$f(x) = x^2$ from ℝ to ℝ is not onto, because no real number gives −1.', r'Is $f(x) = 2x$ onto, from the whole numbers to the whole numbers?', 'No. The odd numbers are never used.')]),
('Two machines', [
 ('Composite functions', r'$fg(x)$ means $f(g(x))$. The function <b>near x works first</b>. Some books write it $f \circ g$.', eq((r'f(x) = 2x + 1, \quad g(x) = x^2', ''), (r'fg(x) = f(x^2) = 2x^2 + 1', 'square, then double and add 1'), (r'gf(x) = g(2x + 1) = (2x + 1)^2', 'double and add 1, then square')), ex([('w', r'$fg(x)$ means $f(x) \times g(x)$.'), ('r', r'$fg(x)$ means: g first, and then f.')]), r'With the same f and g, find $fg(3)$ and $gf(3)$.', '19 and 49'),
 ('The function f²', r'$f^2(x)$ means $ff(x)$: the same machine, two times. It is <b>not</b> the square of $f(x)$.', eq((r'f(x) = 2x + 1', ''), (r'f^2(x) = 2(2x + 1) + 1 = 4x + 3', '')), r'If $f(x) = x + 5$, what is $f^2(x)$?', r'$x + 10$'),
 ('Finding the one that is missing', r'$f(x) = x + 2$ and $gf(x) = x^2 + 4x + 7$. Find $g(x)$. Call the inside u:', eq((r'u = x + 2 \so x = u - 2', ''), (r'g(u) = (u - 2)^2 + 4(u - 2) + 7 = u^2 + 3', ''), (r'g(x) = x^2 + 3', '')), r'If $g(x + 1) = 2x + 5$, find $g(x)$.', r'Let $u = x + 1$. $g(u) = 2(u - 1) + 5$, so $g(x) = 2x + 3$.')]),
('Going back', [
 ('The inverse function', r'The <b>inverse</b>, $f^{-1}$, brings you back. f makes 3 into 7, so $f^{-1}$ makes 7 into 3.', steps([('Write', '$y = f(x)$.'), ('Make x the subject.', ''), ('Change y to x', 'in the answer.')]), eq((r'y = \frac{2x + 3}{x - 1}', ''), (r'xy - y = 2x + 3', 'cross multiply'), (r'x(y - 2) = y + 3', 'bring the x terms together'), (r'f^{-1}(x) = \frac{x + 3}{x - 2}, \quad x \ne 2', '')), ex([('w', r'$f^{-1}(x) = \frac{1}{f(x)}$'), ('r', r'$f^{-1}$ is the machine that works backwards. It is not "1 over".')]), r'Find the inverse of $f(x) = 3x - 4$.', r'$f^{-1}(x) = \frac{x + 4}{3}$'),
 ('Does it have an inverse?', 'Only a function that is <b>one-to-one and onto</b> has an inverse. $x^2$ has no inverse on all the real numbers: does 9 go back to 3, or to −3? But if we allow only x ≥ 0, then the inverse is √x.', 'On a graph, f and its inverse are <b>mirror images</b> in the line y = x.', GI, r'The point (1, 3) is on the graph of f. Which point is on the graph of $f^{-1}$?', '(3, 1)'),
 ('Two facts about inverses', eq((r'f^{-1}f(x) = ff^{-1}(x) = x', 'go and come back'), (r'(fg)^{-1} = g^{-1}f^{-1}', 'the order turns round')), 'In the morning, you wear your socks, and then your shoes. At night, you remove the <b>shoes</b> first!', r'$f(x) = 2x$ and $g(x) = x + 3$. Find $(fg)^{-1}(x)$.', r'$fg(x) = 2x + 6$, so the inverse is $\frac{x - 6}{2}$.')])]
WORK = [
 (r'$f(x) = x^2 - 2x$. Solve $f(x) = 15$.', [eq((r'x^2 - 2x - 15 = 0', ''), (r'(x - 5)(x + 3) = 0', ''))], 'x = 5 or x = −3'),
 (r'$f(x) = 3x - 2$ and $g(x) = \frac{x}{x + 1}$. Find $gf(x)$, and say which x is not allowed.', [eq((r'gf(x) = \frac{3x - 2}{3x - 2 + 1} = \frac{3x - 2}{3x - 1}', ''))], r'$\frac{3x - 2}{3x - 1}$, and $x \ne \frac{1}{3}$'),
 (r'$f(x) = \frac{x + 1}{x - 2}$. Find $f^{-1}(4)$.', ['You don\'t need the whole inverse. Ask: which x gives 4?', eq((r'x + 1 = 4(x - 2)', ''), (r'3x = 9 \so x = 3', ''))], '3'),
 (r'$f(x) = ax + b$, $f(1) = 5$ and $f(3) = 11$. Find $f(x)$.', [eq((r'a + b = 5, \quad 3a + b = 11', ''), (r'2a = 6 \so a = 3, b = 2', ''))], r'$3x + 2$'),
 (r'Find the range of $f(x) = x^2 - 4x + 7$, for all real x.', ['Complete the square.', eq((r'(x - 2)^2 + 3', 'a square is never below 0'))], r'$f(x) \ge 3$'),
 (r'$f(x) = 2x + 3$ and $fg(x) = 6x - 1$. Find $g(x)$.', ['f is applied to g:', eq((r'2g(x) + 3 = 6x - 1', ''), (r'g(x) = 3x - 2', ''))], r'$3x - 2$'),
 (r'Show that $f(x) = \frac{x}{x - 1}$ is its own inverse.', [eq((r'y(x - 1) = x', ''), (r'x(y - 1) = y', ''), (r'x = \frac{y}{y - 1}', 'the same rule'))], r'$f^{-1}(x) = \frac{x}{x - 1}$, so f = f⁻¹')]
EX = len(WORK)
BODY = body(sec('The birthday machine', 'Every person has exactly one birthday. So "the birthday of" is a function: you put in a person, and one date comes out. Two people can share one date. That is allowed.', 'But turn it round: put in a date, and ask for "the person". On 1 October, millions of people will answer! One input gives many outputs, so this one is <b>not</b> a function. That simple picture explains everything on this page: what a function is, and why some functions can\'t be reversed.', turn('Is "the phone number of" a function?', 'Not always. A person with two SIM cards has two outputs.')), IDEAS, WORK,
 [('fg means f first', 'The one near x works first: {g}.'), ('f⁻¹ is 1 over f', 'It is the machine that works {backwards}.'), ('f² is the square of f(x)', 'It is f{(f(x))}.'), ('Range = codomain, always', 'Only if f is {onto}.'), ('(fg)⁻¹ = f⁻¹g⁻¹', 'The order {turns round}.'), ('f(a + 1) = f(a) + 1', 'Put the whole {bracket} in.')],
 [('function', 'one output for each input'), ('domain', 'the inputs'), ('range', 'the outputs that come out'), ('one-to-one', 'f(a) = f(b) forces a = b'), ('onto', 'range = codomain'), ('bijection', 'one-to-one and onto: it has an inverse'), ('fg(x)', 'f(g(x)): g first'), ('inverse', 'y = f(x), make x the subject'), ('graph of f⁻¹', 'mirror image in y = x'), ('(fg)⁻¹', 'g⁻¹f⁻¹')])
q = maker(402)
LEVELS = {
'Easy': [
 q(r'If $f(x) = 2x + 5$, find $f(3)$.', '11', S(10, 16, 28), '6 + 5.', True),
 q(r'If $f(x) = x^2 - 1$, find $f(-3)$.', '8', S(-10, 10, 5), '9 − 1.', (-3)**2-1 == 8),
 q('What do we call the set of all the inputs?', 'the domain', ['the range', 'the codomain', 'the image'], 'The numbers that enter.', True),
 q('What do we call the set of the outputs that really come out?', 'the range', ['the domain', 'the inverse', 'the composite'], 'The numbers that come out.', True),
 q(r'For $f(x) = \frac{1}{x - 5}$, which x is not allowed?', '5', S(0, -5, 1), 'It makes the bottom 0.', True),
 q(r'$fg(x)$ means', r'$f(g(x))$', T('g(f(x))', r'f(x) \times g(x)', 'f(x) + g(x)'), 'g works first.', True),
 q(r'$f(x) = x + 4$. Find $f^{-1}(x)$.', r'$x - 4$', T('x + 4', '4 - x', r'\frac{1}{x + 4}'), 'The opposite of adding 4.', True),
 q(r'$f(x) = 5x$. Find $f^{-1}(x)$.', r'$\frac{x}{5}$', T('5x', r'\frac{5}{x}', 'x - 5'), 'The opposite of multiplying by 5.', True),
 q(r'$f(x) = 3x$ and $g(x) = x + 1$. Find $fg(2)$.', '9', S(7, 6, 18), 'g(2) = 3, then f(3) = 9.', 3*(2+1) == 9),
 q(r'With the same f and g, $f(x) = 3x$ and $g(x) = x + 1$, find $gf(2)$.', '7', S(9, 8, 6), 'f(2) = 6, then g(6) = 7.', True),
 q('A function that is one-to-one and onto is called a', 'bijection', ['relation', 'constant', 'composite'], 'It has an inverse.', True),
 q(r'$f^{-1}f(7) =$', '7', [r'$\frac{1}{7}$', '49', '0'], 'Go and come back.', True),
 q('The point (2, 9) is on the graph of f. Which point is on the graph of its inverse?', '(9, 2)', ['(−2, −9)', '(2, −9)', '(−9, 2)'], 'Change the two places.', True),
 q('The graphs of f and its inverse are mirror images in', 'the line y = x', ['the x-axis', 'the y-axis', 'the line y = −x'], 'The places of x and y change.', True),
 q(r'For $f(x) = \sqrt{x - 2}$, what is the domain?', 'x ≥ 2', ['x ≤ 2', 'x ≥ 0', 'all real x'], 'The number under the root can\'t be negative.', True),
],
'Medium': [
 q(r'Find the inverse of $f(x) = 3x - 4$.', r'$\frac{x + 4}{3}$', T(r'\frac{x - 4}{3}', r'\frac{x}{3} + 4', r'\frac{1}{3x - 4}'), 'y + 4 = 3x.', 3*((5+4)/3)-4 == 5),
 q(r'$f(x) = 2x + 1$ and $g(x) = x^2$. Find $gf(x)$.', r'$4x^2 + 4x + 1$', T(r'2x^2 + 1', r'4x^2 + 1', r'2x^3 + x^2'), 'f first: (2x + 1)².', True),
 q(r'$f(x) = 2x + 1$. Find $f^2(x)$.', r'$4x + 3$', T(r'4x^2 + 4x + 1', r'4x + 2', r'4x + 1'), '2(2x + 1) + 1.', all(2*(2*x+1)+1 == 4*x+3 for x in range(9))),
 q(r'Find the inverse of $f(x) = \frac{x + 1}{x - 2}$.', r'$\frac{2x + 1}{x - 1}$', T(r'\frac{x - 2}{x + 1}', r'\frac{2x - 1}{x + 1}', r'\frac{x + 2}{x - 1}'), 'y(x − 2) = x + 1, so x(y − 1) = 2y + 1.', all(near((x+1)/(x-2), y) for y in (3, 5, 7) for x in [(2*y+1)/(y-1)])),
 q(r'Find the domain of $\frac{x}{x^2 - 9}$.', 'all real x, without 3 and −3', ['all real x, without 9', 'all real x, without 0', 'x > 3'], 'The bottom is 0 at 3 and at −3.', True),
 q(r'Which one is one-to-one on the real numbers?', r'$x^3$', T('x^2', 'x^4', r'x^2 + x'), '0 and −1 give the same value in x² + x.', True),
 q(r'$f(x) = ax + b$, $f(1) = 5$ and $f(3) = 11$. Find a and b.', 'a = 3, b = 2', ['a = 2, b = 3', 'a = 6, b = −1', 'a = 3, b = −2'], '2a = 6.', 3+2 == 5 and 9+2 == 11),
 q(r'$f(x) = \frac{x + 1}{x - 2}$. Find $f^{-1}(4)$.', '3', [r'$\frac{5}{2}$', '−3', '9'], 'x + 1 = 4x − 8.', (3+1)/(3-2) == 4),
 q(r'The range of $f(x) = x^2 + 2$, for all real x, is', r'$f(x) \ge 2$', T(r'f(x) \ge 0', r'f(x) > 2', r'f(x) \le 2'), 'x² is never below 0, and it can be 0.', True),
 q(r'$g(x + 1) = 2x + 5$. Find $g(x)$.', r'$2x + 3$', T('2x + 4', '2x + 7', '2x + 6'), 'Put x − 1 in the place of x.', 2*3+5 == 2*4+3),
 q(r'$f(x) = 2x + 3$ and $fg(x) = 6x - 1$. Find $g(x)$.', r'$3x - 2$', T('3x - 1', '12x + 1', '4x - 4'), '2g + 3 = 6x − 1.', 2*(3*5-2)+3 == 6*5-1),
 q('The domain of f is &#123;1, 2, 3&#125;, and $f(x) = 7 - 2x$. Find the range.', '&#123;5, 3, 1&#125;', ['&#123;5, 4, 3&#125;', '&#123;9, 11, 13&#125;', '&#123;1, 2, 3&#125;'], 'Put in each one.', [7-2*x for x in (1, 2, 3)] == [5, 3, 1]),
 q(r'$f(x) = x^2 - 2x$. Solve $f(x) = 15$.', '5 or −3', ['−5 or 3', '5 or 3', '15 or 0'], '(x − 5)(x + 3) = 0.', all(x*x-2*x == 15 for x in (5, -3))),
 q(r'$f(x) = 2x$ and $g(x) = x + 3$. Find $(fg)^{-1}(x)$.', r'$\frac{x - 6}{2}$', T(r'\frac{x - 3}{2}', r'\frac{x}{2} + 3', r'2x + 6'), 'fg(x) = 2x + 6.', 2*((10-6)/2+3) == 10),
 q(r'$f: \text{whole numbers} \to \text{whole numbers}$, $f(x) = 2x$. f is', 'one-to-one but not onto', ['onto but not one-to-one', 'one-to-one and onto', 'neither of them'], 'The odd numbers are never used.', True),
],
'Hard': [
 q(r'$f(x) = \frac{x}{x - 1}$. Find $f^{2027}(x)$, which is f applied 2 027 times.', r'$\frac{x}{x - 1}$', ['x', r'$\left(\frac{x}{x - 1}\right)^{2027}$'.replace(r'\left', '').replace(r'\right', ''), r'$\frac{x}{x - 2027}$'], ['ff(x) = x. So two machines cancel each other.', '2 027 is odd. 2 026 of them cancel, and one remains.'], near((3/2)/(3/2-1), 3)),
 q(r'Find the range of $f(x) = \frac{2x + 3}{x - 1}$.', 'all real numbers, without 2', ['all real numbers, without 1', 'all real numbers, without −3/2', 'all real numbers'], [r'Find the inverse: $\frac{x + 3}{x - 2}$', 'Its domain is the range of f. So 2 is never reached.'], True),
 q(r'$f(x) = x + 2$ and $gf(x) = x^2 + 4x + 7$. Find $g(5)$.', '28', S(52, 32, 25), ['We need f(x) = 5, so x = 3.', 'gf(3) = 9 + 12 + 7 = 28'], 9+12+7 == 28),
 q(r'$f(x) = ax + b$ and $f^2(x) = 9x + 8$, with a > 0. Find $f(x)$.', r'$3x + 2$', T('3x + 8', '9x + 2', '3x + 4'), ['a(ax + b) + b = a²x + ab + b', 'a = 3, and 4b = 8.'], 3*2+2 == 8),
 q(r'The domain of $\sqrt{9 - x^2}$ is', '−3 ≤ x ≤ 3', ['x ≤ 3', 'x ≥ 3', 'x ≤ −3 or x ≥ 3'], ['9 − x² ≥ 0, so x² ≤ 9', 'x is between −3 and 3.'], True),
 q(r'Find the range of $f(x) = 5 - 2(x - 1)^2$, for 0 ≤ x ≤ 4.', '−13 ≤ f(x) ≤ 5', ['3 ≤ f(x) ≤ 5', '−13 ≤ f(x) ≤ 3', 'f(x) ≤ 5'], ['The top is at x = 1: it is 5.', 'At the ends: f(0) = 3 and f(4) = 5 − 18 = −13'], 5-2*9 == -13),
 q(r'$f(x) = x^2 - 6x + 11$ for $x \ge 3$. Find $f^{-1}(x)$.', r'$3 + \sqrt{x - 2}$', T(r'3 - \sqrt{x - 2}', r'\sqrt{x - 11} + 6', r'3 + \sqrt{x + 2}'), ['y = (x − 3)² + 2', 'x − 3 = ±√(y − 2), and x ≥ 3, so take the plus.'], near(7*7-42+11, 18) and near(3+sqrt(16), 7)),
 q(r'$f(x) = \frac{ax + 1}{x - 2}$ is its own inverse. Find a.', '2', S(-2, 1, 4), [r'The inverse of $\frac{ax + 1}{x - 2}$ is $\frac{2x + 1}{x - a}$.', 'So a = 2.'], all(near(((2*((2*x+1)/(x-2))+1)/((2*x+1)/(x-2)-2)), x) for x in (3, 5, 9))),
 q(r'$2f(x) + f(-x) = 3x + 6$ for all x. Find $f(x)$.', r'$3x + 2$', T('x + 2', 'x + 6', '3x + 6'), ['Put −x in: 2f(−x) + f(x) = −3x + 6', 'Double the first: 4f(x) + 2f(−x) = 6x + 12. Subtract.', '3f(x) = 9x + 6'], all(2*(3*x+2)+(-3*x+2) == 3*x+6 for x in range(9))),
 q('How many functions are there from &#123;1, 2, 3&#125; to &#123;a, b&#125;?', '8', S(6, 9, 5), ['1 can go to a or b: 2 ways. And so can 2 and 3.', '2 × 2 × 2 = 8'], 2**3 == 8),
 q('How many of the functions from &#123;1, 2, 3&#125; to &#123;a, b&#125; are <b>onto</b>?', '6', S(8, 2, 3), ['There are 8 altogether.', 'Two of them are not onto: all go to a, or all go to b.'], 8-2 == 6),
 q(r'$f(x) = 2x - 1$ and $g(x) = \frac{x + k}{2}$. Find k, if $fg = gf$ for all x.', '1', S(-1, 2, 0), [r'$fg = x + k - 1$', r'$gf = \frac{2x - 1 + k}{2} = x + \frac{k - 1}{2}$', r'$k - 1 = \frac{k - 1}{2}$, so k = 1. Then g is the inverse of f!'], True),
 q(r'$f(x + 2) = f(x) + 3$ for all x, and $f(1) = 4$. Find $f(21)$.', '34', S(64, 67, 31), ['From 1 to 21, there are 10 steps of 2.', '4 + 10 × 3 = 34'], 4+30 == 34),
 q(r'$f(x) = \frac{1}{1 - x}$. Find $f^3(x)$.', 'x', [r'$\frac{1}{1 - x}$', r'$\frac{x - 1}{x}$', r'$\frac{1}{(1 - x)^3}$'], [r'$f^2(x) = \frac{x - 1}{x}$', r'$f^3(x) = \frac{1}{1 - \frac{x - 1}{x}} = x$'], near(1/(1-1/(1-1/(1-5))), 5)),
 q(r'$f(x) = x^2$ and $g(x) = x + c$. For which c is $fg(x) = gf(x)$ for <b>all</b> x?', 'c = 0 only', ['c = 1 only', 'every c', 'c = 0 and c = 1'], ['(x + c)² = x² + c', '2cx + c² − c = 0 for all x, so 2c = 0.'], True),
]}
