r"""Algebra from zero. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, S, big, body, head, hero, maker, scr, sl, svg
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Algebra from zero', 'algebra-from-zero', 'Algebra from zero: letters, like terms, brackets and factorising', 'Algebra from the very beginning: what a letter means, substitution, like terms, expanding brackets and factorising', 'People fear algebra because there are letters in it. But a letter is only a <b>box</b> that hides a number. That is the whole secret.', 'Simple equations', 'simple-equations')
HERO = hero('Put a number into the machine. It will follow the rule.', '<svg viewBox="0 0 340 130" id="mc" aria-hidden="true"></svg>' + sl('mx', 'The number x', -5, 12, 4) + '<div class="sw" id="mb"></div>' + big('mt', 'mw'), '#mc{width:100%;max-width:470px;display:block;margin:10px auto 0}', 'clamp(2.2rem,10.4vw,4.8rem)')
SCRIPT = scr(r'''const R=[['3x + 2',x=>3*x+2,x=>'3 × '+p(x)+' + 2'],['x\u00b2',x=>x*x,x=>p(x)+' × '+p(x)],['2(x + 5)',x=>2*(x+5),x=>'2 × ('+M(x)+' + 5) = 2 × '+p(x+5)],['10 \u2212 x',x=>10-x,x=>'10 \u2212 '+p(x)]],p=x=>x<0?'('+M(x)+')':''+x;let k=0;
R.forEach((r,i)=>{const b=document.createElement('button');b.type='button';b.textContent=r[0];b.onclick=()=>{k=i;go()};$('mb').append(b)});
const go=()=>{const x=+$('mx').value,r=R[k],y=r[1](x);[...$('mb').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===k));$('mc').innerHTML='<path d="M14 65H92M248 65H326" stroke="#121712" stroke-width="3"/><path d="M92 65l-10-7v14zM326 65l-10-7v14z" fill="#121712"/><rect x="96" y="26" width="152" height="78" rx="12" fill="#008000"/>'+T(172,73,r[0],24,'#fff')+'<circle cx="40" cy="65" r="24" fill="#ffc62b" stroke="#121712" stroke-width="2.5"/>'+T(40,72,M(x),19)+'<circle cx="282" cy="65" r="26" fill="#fff" stroke="#121712" stroke-width="2.5"/>'+T(282,72,M(y),18);
$('mt').textContent='x = '+M(x)+' gives '+M(y);$('mw').textContent=r[2](x)+' = '+M(y)+'.'};$('mx').oninput=go;go();''')
AR = svg('A rectangle with width 3 and length x plus 4, cut into 3x and 12', '<rect class="fs" x="60" y="20" width="140" height="70"/><rect class="fp" x="200" y="20" width="90" height="70"/><text x="130" y="60">3x</text><text x="245" y="60">12</text><text x="130" y="110">x</text><text x="245" y="110">4</text><text x="42" y="60">3</text>', t=122)
IDEAS = [('What letters mean', [
 ('A letter is a box for a number', 'You have some mangoes in a bag. You don\'t know how many, so call it <b>x</b>. Your friend gives you 3 more. Now you have $x + 3$.', 'If the bag has 5, then $x + 3$ is 8. If it has 20, then it is 23. So the letter stands for a <b>number</b>, and not for the mangoes.', ex([('w', '3m means "3 mangoes".'), ('r', '3m means "3 times the <b>number</b> m".')]), 'You have y pens, and you lose 2. How many do you have now?', '$y - 2$'),
 ('How to write in algebra', 'Mathematicians are lazy, in a good way. They don\'t like to write too much.', table(['We write', 'It means'], [('$5x$', '5 × x'), ('$ab$', 'a × b'), ('$x$', '1 × x. We don\'t write the 1.'), ('$x^2$', 'x × x'), (r'$\frac{x}{4}$', 'x ÷ 4'), ('$3(x + 2)$', '3 × (x + 2)')]), ex([('w', '$x^2$ is $2x$.'), ('r', r'If x = 5, $x^2 = 25$, but $2x = 10$.')]), r'Write "7 times a number n, and then subtract 1" in algebra.', '$7n - 1$'),
 ('Substitution', 'To <b>substitute</b> is to open the box and put the number in. Use brackets, above all when the number is negative.', r'If $x = 4$ and $y = -2$:', eq((r'3x + 5y = 3(4) + 5(-2) = 12 - 10 = 2', ''), (r'2x^2 = 2 \times 4^2 = 2 \times 16 = 32', 'square first, and then multiply by 2')), r'If $a = 3$, find $10 - 2a$.', '10 − 6 = 4')]),
('Putting together', [
 ('Like terms', '3 mangoes and 2 mangoes make 5 mangoes. But 3 mangoes and 2 yams are not 5 of anything! In algebra, only <b>like terms</b> can be added. They must have exactly the same letters, with the same powers.', eq((r'3x + 2x = 5x', ''), (r'4a + 3b + 2a - b = 6a + 2b', 'a with a, b with b')), table(['Like', 'Not like'], [('$5x$ and $-2x$', '$5x$ and $5y$'), ('$3ab$ and $7ba$', '$3x$ and $3x^2$')]), ex([('w', '$3x + 2y = 5xy$'), ('r', '$3x + 2y$ can\'t be made shorter.')]), 'Simplify $7m - 3 + 2m + 8$.', '$9m + 5$'),
 ('Multiplying and dividing', 'Here the letters don\'t have to be the same. Multiply the numbers, and then the letters.', eq((r'3a \times 4b = 12ab', ''), (r'5x \times 2x = 10x^2', ''), (r'\frac{12xy}{4x} = 3y', 'x cancels x')), r'Simplify $2p \times 3p \times q$.', r'$6p^2q$')]),
('Brackets', [
 ('Opening brackets', 'The number outside must multiply <b>everybody</b> inside. Look at this rectangle. Its width is 3, and its length is x + 4.', AR, eq((r'3(x + 4) = 3x + 12', '')), ex([('w', '$3(x + 4) = 3x + 4$'), ('r', '$3(x + 4) = 3x + 12$')]), 'If the number outside is negative, all the signs inside change:', eq((r'-2(x - 5) = -2x + 10', '')), 'Expand $5(2a - 3)$.', '$10a - 15$'),
 ('Expand and then collect', eq((r'2(3x + 1) - 4(x - 2)', ''), (r'= 6x + 2 - 4x + 8', '−4 × −2 = +8'), (r'= 2x + 10', '')), 'The second bracket is where most people lose marks. Take the minus sign <b>with</b> the 4.', 'Simplify $3(x + 2) - (x - 1)$.', '$3x + 6 - x + 1 = 2x + 7$'),
 ('Two brackets', 'Each one in the first bracket must greet each one in the second bracket. So there are 4 greetings.', eq((r'(x + 3)(x + 5)', ''), (r'= x^2 + 5x + 3x + 15', ''), (r'= x^2 + 8x + 15', '')), ex([('w', r'$(x + 3)^2 = x^2 + 9$'), ('r', r'$(x + 3)^2 = (x + 3)(x + 3) = x^2 + 6x + 9$')]), 'Expand $(x + 2)(x - 6)$.', '$x^2 - 4x - 12$'),
 ('Factorising', 'It is the opposite of opening brackets. Ask: "What is common to all of them?" Bring it out.', eq((r'6x + 15 = 3(2x + 5)', '3 is common'), (r'4ab - 10a = 2a(2b - 5)', '2a is common')), 'Bring out the <b>biggest</b> common factor. And check by opening the bracket again.', 'If the four terms have nothing common, put them in pairs:', eq((r'ax + ay + 3x + 3y = a(x + y) + 3(x + y) = (x + y)(a + 3)', '')), 'Factorise $12y - 8$.', '$4(3y - 2)$')]),
('Using algebra', [
 ('Fractions with letters', 'Do what you do with ordinary fractions. Use the L.C.M. of the bottoms.', eq((r'\frac{x}{2} + \frac{x}{3} = \frac{3x + 2x}{6} = \frac{5x}{6}', ''), (r'\frac{x + 1}{2} - \frac{x}{4} = \frac{2(x + 1) - x}{4} = \frac{x + 2}{4}', 'keep the bracket')), r'Simplify $\frac{a}{5} + \frac{a}{10}$.', r'$\frac{3a}{10}$'),
 ('A rule for a pattern', 'Look at 5, 8, 11, 14. It goes up by 3 each time. So the rule begins with $3n$. For the first one, $n = 1$ and $3n = 3$, but we need 5. So add 2.', eq((r'n\text{th term} = 3n + 2', 'the 100th one is 302')), 'Algebra lets you jump to number 100 without writing the other 99!', 'Find the rule for 4, 9, 14, 19.', '$5n - 1$')])]
WORK = [
 (r'If $p = 3$, $q = -4$ and $r = 2$, find $p^2 - 2qr$.', [eq((r'3^2 - 2(-4)(2)', ''), (r'= 9 + 16', ''))], '25'),
 ('Simplify $5x^2 - 3x + 2x^2 + 7x - 4$.', [r'$x^2$ with $x^2$, and $x$ with $x$.'], r'$7x^2 + 4x - 4$'),
 ('Expand and simplify $4(2a - b) - 3(a - 2b)$.', [eq((r'8a - 4b - 3a + 6b', ''))], '$5a + 2b$'),
 (r'Expand $(2x - 3)(x + 4)$.', [eq((r'2x^2 + 8x - 3x - 12', ''))], r'$2x^2 + 5x - 12$'),
 (r'Factorise $6x^2y - 9xy^2$.', ['Common: 3, x and y.', eq((r'3xy(2x - 3y)', ''))], r'$3xy(2x - 3y)$'),
 (r'Simplify $\frac{2x - 1}{3} - \frac{x + 2}{6}$.', [eq((r'\frac{2(2x - 1) - (x + 2)}{6}', ''), (r'= \frac{4x - 2 - x - 2}{6}', ''))], r'$\frac{3x - 4}{6}$'),
 ('Sticks are used to make squares in a row: 4 sticks for 1 square, 7 for 2, and 10 for 3. How many sticks are needed for n squares, and for 50 squares?', ['It goes up by 3, so $3n$. And 3 × 1 + 1 = 4.'], '$3n + 1$, and 151')]
EX = len(WORK)
same = lambda f, g: all(abs(f(x, y)-g(x, y)) < 1e-9 for x in (-3, 1.5, 7) for y in (-2, 4, 5))
assert same(lambda a, b: 4*(2*a-b)-3*(a-2*b), lambda a, b: 5*a+2*b) and same(lambda x, y: (2*x-3)*(x+4), lambda x, y: 2*x*x+5*x-12) and same(lambda x, y: (2*x-1)/3-(x+2)/6, lambda x, y: (3*x-4)/6)
BODY = body(sec('The magic trick', 'Think of a number. Add 5. Multiply by 2. Subtract 4. Divide by 2. Now take away the number that you first thought of. Your answer is <b>3</b>!', 'It is not magic. It is algebra. Call your number x. Follow the steps: $x$, then $x + 5$, then $2x + 10$, then $2x + 6$, then $x + 3$. Take away x, and 3 is left, whatever your number was. The person who knows algebra can read your mind.', turn('Make the trick end with 4. Which step can you change?', 'For example, subtract 2 in the place of 4. You will get $2x + 8$, then $x + 4$, and then 4.')), IDEAS, WORK,
 [('$3x + 2y = 5xy$', 'They are {not} like terms. Leave them.'), ('$x^2 = 2x$', '$x^2$ is x {times} x.'), ('$3(x + 4) = 3x + 4$', 'Multiply {everybody}: 3x + 12.'), ('$-2(x - 5) = -2x - 10$', 'Minus times minus is plus: {+10}.'), ('$(x + 3)^2 = x^2 + 9$', 'There is a {middle} part: 6x.'), ('$2x^2 = (2x)^2$', 'Only the {x} is squared.')],
 [('a letter', 'stands for a number'), ('$5x$', '5 × x'), ('substitute', 'put the number in a bracket'), ('like terms', 'same letters, same powers'), ('open a bracket', 'multiply everybody inside'), ('two brackets', '4 greetings'), ('$(a + b)^2$', r'$a^2 + 2ab + b^2$'), ('factorise', 'bring out what is common'), ('pattern', 'the step × n, and then correct it')])
q = maker(340)
LEVELS = {
'Easy': [
 q('You have x oranges, and you buy 4 more. How many do you have?', '$x + 4$', T('4x', 'x - 4', 'x^4'), 'Buying more means adding.', True),
 q(r'If $x = 5$, find $3x$.', '$15$', T(35, 8, 53), '3 × 5. It is not 35!', True),
 q('Simplify $4a + 3a$.', '$7a$', T('12a', '7a^2', 'a'), 'They are like terms.', True),
 q('Simplify $9y - 2y$.', '$7y$', T(7, '11y', '18y'), '9 − 2, and keep the y.', True),
 q('Expand $2(x + 3)$.', '$2x + 6$', T('2x + 3', 'x + 6', '2x + 5'), 'The 2 multiplies x and 3.', True),
 q(r'If $a = 2$ and $b = 7$, find $a + b$.', '$9$', T(27, 14, 5), '2 + 7.', True),
 q(r'What does $x^2$ mean?', 'x × x', ['x × 2', 'x + x', 'x + 2'], 'A power tells you how many times x multiplies.', True),
 q(r'Simplify $5 \times 3m$.', '$15m$', T('8m', '53m', '15'), '5 × 3 × m.', True),
 q('Which one is a like term of $6x$?', '$-x$', T('6y', '6x^2', '6'), 'It has the same letter with the same power.', True),
 q('What is common to $5x$ and $10$?', '$5$', T('x', 10, '5x'), '5 divides the two of them. But x is not in 10.', True),
 q(r'If $n = 10$, find $\frac{n}{2} - 1$.', '$4$', T(5, 9, 19), '5 − 1.', True),
 q('Simplify $x + x + x$.', '$3x$', T('x^3', '3 + x', 'x'), 'Three of them.', True),
 q('"A number y is divided by 3." Which one is it?', r'$\frac{y}{3}$', T('3y', 'y - 3', r'\frac{3}{y}'), 'y goes on top.', True),
 q('Factorise $3x + 6$.', '$3(x + 2)$', T('3(x + 6)', '9x', 'x(3 + 6)'), 'Open it to check: 3x + 6.', True),
 q(r'Simplify $a \times b \times 2$.', '$2ab$', T('a + b + 2', 'ab^2', '2a + b'), 'We write the number first.', True),
],
'Medium': [
 q('Simplify $5x + 3y - 2x + y$.', '$3x + 4y$', T('7xy', '3x + 3y', '7x + 4y'), 'x with x, and y with y.', True),
 q(r'If $x = -3$, find $x^2 - 2x$.', '$15$', T(3, -3, -15), '9 − (−6) = 15.', 9+6 == 15),
 q('Expand $-3(2x - 5)$.', '$-6x + 15$', T('-6x - 15', '-6x - 5', '6x - 15'), '−3 × −5 = +15.', True),
 q('Simplify $2(x + 4) + 3(x - 1)$.', '$5x + 5$', T('5x + 3', '5x + 11', '5x + 7'), '2x + 8 + 3x − 3.', same(lambda x, y: 2*(x+4)+3*(x-1), lambda x, y: 5*x+5)),
 q(r'Simplify $3a \times 2a$.', '$6a^2$', T('6a', '5a^2', '5a'), 'Numbers: 6. Letters: a × a.', True),
 q(r'Simplify $\frac{15xy}{5y}$.', '$3x$', T('3xy', '10x', '3y'), 'y cancels y.', True),
 q('Expand $(x + 2)(x + 7)$.', r'$x^2 + 9x + 14$', T(r'x^2 + 14', r'x^2 + 14x + 9', r'x^2 + 9x + 9'), r'$x^2 + 7x + 2x + 14$', same(lambda x, y: (x+2)*(x+7), lambda x, y: x*x+9*x+14)),
 q('Factorise $8ab - 12a$.', '$4a(2b - 3)$', T('4(2ab - 3a)', '4ab(2 - 3)', '8a(b - 12)'), '4a is the biggest common factor.', same(lambda a, b: 8*a*b-12*a, lambda a, b: 4*a*(2*b-3))),
 q(r'Simplify $\frac{x}{2} + \frac{x}{4}$.', r'$\frac{3x}{4}$', T(r'\frac{2x}{6}', r'\frac{x}{3}', r'\frac{x^2}{8}'), r'$\frac{2x + x}{4}$', same(lambda x, y: x/2+x/4, lambda x, y: 3*x/4)),
 q('Find the rule (the nth term) for 7, 11, 15, 19.', '$4n + 3$', T('n + 4', '7n', '4n + 7'), 'It goes up by 4, and 4 × 1 + 3 = 7.', [4*n+3 for n in (1, 2, 3, 4)] == [7, 11, 15, 19]),
 q('Simplify $4x - (x - 6)$.', '$3x + 6$', T('3x - 6', '5x - 6', '3x'), 'The minus changes the two signs in the bracket.', True),
 q('A pen costs ₦p, and a book costs ₦b. What is the cost of 3 pens and 2 books?', '$3p + 2b$', T('5pb', '6pb', '3 + p + 2 + b'), '3 × p and 2 × b.', True),
 q(r'If $a = 2$, find $3a^2$.', '$12$', T(36, 18, 64), 'Square first: 3 × 4.', 3*4 == 12),
 q('The sides of a rectangle are $x$ and $x + 3$. What is its perimeter?', '$4x + 6$', T('2x + 3', 'x^2 + 3x', '4x + 3'), '2 × (2x + 3).', True),
 q('Expand $(x - 4)(x + 4)$.', '$x^2 - 16$', T('x^2 + 16', 'x^2 - 8x - 16', 'x^2 - 8'), '4x and −4x cancel each other.', True),
],
'Hard': [
 q('Expand $(x - 5)^2$.', r'$x^2 - 10x + 25$', T(r'x^2 - 25', r'x^2 + 25', r'x^2 - 10x - 25'), [r'$(x - 5)(x - 5) = x^2 - 5x - 5x + 25$'], same(lambda x, y: (x-5)**2, lambda x, y: x*x-10*x+25)),
 q('Factorise $ax - bx + 2a - 2b$.', '$(a - b)(x + 2)$', T('(a + b)(x - 2)', '(a - b)(x - 2)', 'x(a - b) + 2'), ['$x(a - b) + 2(a - b)$', '$(a - b)$ is common.'], True),
 q(r'If $a = -2$ and $b = 3$, find $(a - b)^2 - (a^2 - b^2)$.', '$30$', T(20, -30, 0), ['(−5)² = 25', '4 − 9 = −5', '25 − (−5) = 30'], 25-(4-9) == 30),
 q(r'Simplify $\frac{x + 3}{2} - \frac{x - 1}{3}$.', r'$\frac{x + 11}{6}$', T(r'\frac{x + 7}{6}', r'\frac{4}{6}', r'\frac{x + 2}{6}'), [r'$\frac{3(x + 3) - 2(x - 1)}{6}$', r'$\frac{3x + 9 - 2x + 2}{6}$', 'If you got 7, you wrote −2 and not +2.'], same(lambda x, y: (x+3)/2-(x-1)/3, lambda x, y: (x+11)/6)),
 q(r'$x + y = 7$ and $xy = 10$. Find $x^2 + y^2$.', '$29$', T(49, 39, 69), [r'$(x + y)^2 = x^2 + 2xy + y^2$', '49 = ? + 20', '49 − 20 = 29. Check: x and y are 2 and 5, and 4 + 25 = 29.'], 4+25 == 29),
 q('Without a calculator, find $101 \\times 99$.', '$9999$', T(9900, 10001, 9989), ['(100 + 1)(100 − 1) = 100² − 1²', '10 000 − 1'], 101*99 == 9999),
 q('Think of a number. Add 6, multiply by 3, subtract 12, divide by 3, and take away your number. What is the answer?', 'always 2', ['always 6', 'always 3', 'It depends on the number.'], ['$x$ → $x + 6$ → $3x + 18$ → $3x + 6$ → $x + 2$ → 2'], all(((x+6)*3-12)/3-x == 2 for x in range(9))),
 q(r'For what value of k is $3(x + k) = 3x + 21$ true for every x?', '$7$', T(21, 18, 3), ['$3x + 3k = 3x + 21$', '$3k = 21$'], True),
 q('A rectangle has an area of $6x^2 + 9x$ and a width of $3x$. What is its length?', '$2x + 3$', T('2x + 9', '3x + 3', '2x^2 + 3x'), ['Factorise: $3x(2x + 3)$', 'So the other side is $2x + 3$.'], True),
 q('Squares are made in a row with matchsticks: 4 for one square, 7 for two, and 10 for three. How many squares can you make with 100 sticks?', '33', ['25', '34', '32'], ['The rule is $3n + 1$.', '$3n + 1 = 100$, so $n = 33$', '25 is for squares that don\'t share a side.'], 3*33+1 == 100),
 q(r'Simplify $(x + y)^2 - (x - y)^2$.', '$4xy$', T('0', '2y^2', '2x^2 + 2y^2'), [r'$x^2 + 2xy + y^2 - x^2 + 2xy - y^2$', '$4xy$'], same(lambda x, y: (x+y)**2-(x-y)**2, lambda x, y: 4*x*y)),
 q('The sum of three consecutive whole numbers is always a multiple of', '3', S(2, 6, 4), ['$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$', '2 + 3 + 4 = 9 is not a multiple of 2 or 6.'], True),
 q(r'If $2a + 3b = 11$, what is $6a + 9b - 5$?', '$28$', T(33, 6, 17), ['$6a + 9b$ is 3 times $2a + 3b$: 33', '33 − 5 = 28', 'You don\'t need to know a or b.'], 3*11-5 == 28),
 q('A number has two digits: a is the tens and b is the units. What is its value?', '$10a + b$', T('ab', 'a + b', '10ab'), ['47 is 4 × 10 + 7.', 'ab would be 4 × 7 = 28.'], True),
 q('From the last idea: a two-digit number minus the same number with its digits exchanged is always a multiple of', '9', S(11, 10, 2), ['$(10a + b) - (10b + a) = 9a - 9b = 9(a - b)$', '72 − 27 = 45 = 9 × 5'], all((10*a+b-10*b-a) % 9 == 0 for a in range(10) for b in range(10))),
]}
