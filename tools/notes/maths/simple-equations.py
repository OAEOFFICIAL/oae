r"""Simple equations. Edit the words here, then run: python3 tools/build_notes.py"""
from fractions import Fraction as F
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, N, S, big, body, head, hero, maker, nline, scr, svg
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Simple equations', 'simple-equations', 'Simple equations: solving for x, brackets, fractions and two unknowns', 'Solving equations: the balance method, brackets, fractions, inequalities, changing the subject and two equations together', 'An equation is a <b>balance</b>. The left side and the right side weigh the same. If you take something from one side, be fair: take it from the other side too.', 'Word problems that become equations', 'word-problems-that-become-equations')
HERO = hero('Each bag hides the same number of balls. Find x, but keep the balance level.', '<svg viewBox="0 0 340 190" id="qb" aria-hidden="true"></svg><div class="sw" id="qc"></div>' + big('qa', 'qs'), '#qb{width:100%;max-width:470px;display:block;margin:10px auto 0}', 'clamp(2.2rem,10.4vw,4.8rem)')
SCRIPT = scr(r'''const E=[[3,2,14],[2,5,13],[4,3,15]];let e=0,a,b,c,n;
const draw=()=>{const bag=(x,y)=>'<path d="M'+(x-13)+' '+y+'c-9-26 2-28 8-32h10c6 4 17 6 8 32z" fill="#008000" stroke="#121712" stroke-width="2"/>'+T(x,y-8,'x',15,'#fff'),ball=(x,y)=>'<circle cx="'+x+'" cy="'+y+'" r="6.5" fill="#ffc62b" stroke="#121712" stroke-width="1.8"/>';let h='';for(let i=0;i<a;i++)h+=bag(30+i*30,112);for(let i=0;i<b;i++)h+=ball(20+(i%9)*15,70-(i/9|0)*15);for(let i=0;i<c;i++)h+=ball(206+(i%8)*16,105-(i/8|0)*15);
$('qb').innerHTML=h+'<path d="M10 114H152M190 114H334" stroke="#121712" stroke-width="5" stroke-linecap="round"/><path d="M81 114v24H262V114M170 138v36M130 176h80" fill="none" stroke="#121712" stroke-width="4"/>'+T(171,100,'=',26);
$('qa').textContent=(a===1?'':a)+'x'+(b?' + '+b:'')+' = '+c;$('qs').textContent=a===1&&!b?'Solved! x = '+c+'. Check: '+E[e][0]+' × '+c+' + '+E[e][1]+' = '+E[e][2]+'.':n||'What can you remove from the two sides?';$('q1').disabled=!b;$('q2').disabled=a===1;$('q1').textContent='Take '+(b||E[e][1])+' from each side';$('q2').textContent='Divide each side by '+(a>1?a:E[e][0])};
const mk=(i,t,fn,k)=>{const x=document.createElement('button');x.type='button';x.id=i;x.textContent=t;x.onclick=fn;if(k)x.className=k;$('qc').append(x)};
mk('q1','',()=>{c-=b;b=0;n='The single balls are gone from the left side. Now share equally.';draw()},'go1');mk('q2','',()=>{if(b){n='Not yet. Remove the single balls first, and it will be easier.'}else{c/=a;a=1}draw()},'go1');mk('q3','Another one',()=>{e=(e+1)%E.length;st()});const st=()=>{[a,b,c]=E[e];n='';draw()};st();''')
IDEAS = [('The balance', [
 ('What does "solve" mean?', r'In $x + 5 = 12$, something is hiding in x. To <b>solve</b> is to find the number that makes the sentence true. Here it is 7, because 7 + 5 = 12.', 'The law of the balance: <b>do the same thing to the two sides</b>.', eq((r'x + 5 = 12', ''), (r'x = 12 - 5', 'take 5 from each side'), (r'x = 7', '')), r'Solve $x + 9 = 15$.', 'x = 6'),
 ('Use the opposite', 'To remove something, do the opposite.', table(['The equation', 'The opposite', 'Answer'], [('$x + 4 = 10$', '− 4', '$x = 6$'), ('$x - 4 = 10$', '+ 4', '$x = 14$'), ('$4x = 20$', '÷ 4', '$x = 5$'), (r'$\frac{x}{4} = 3$', '× 4', '$x = 12$')]), ex([('w', '$4x = 20$, so $x = 20 - 4 = 16$'), ('r', '$4x$ means 4 <b>times</b> x. So divide: $x = 5$')]), r'Solve $\frac{x}{6} = 7$.', 'x = 42'),
 ('Two steps', r'In $3x + 2 = 14$, x was first multiplied by 3, and then 2 was added. Undress it in the opposite order: remove the 2 first, and then the 3.', eq((r'3x + 2 = 14', ''), (r'3x = 12', 'subtract 2'), (r'x = 4', 'divide by 3')), 'It is like shoes and socks. You put on the socks first, but you remove the shoes first.', r'Solve $5x - 3 = 22$.', r'$5x = 25$, so x = 5'),
 ('Always check', 'This is the beautiful thing about equations: you can <b>know</b> that you are right. Put your answer back into the first line.', eq((r'5(5) - 3 = 22', 'correct!')), 'If you check, no examiner can surprise you.', r'Somebody says that the solution of $2x + 1 = 11$ is 6. Is it true?', '2 × 6 + 1 = 13. No. It is 5.')]),
('Longer ones', [
 ('x on the two sides', 'Bring all the x to one side, and all the numbers to the other side.', eq((r'7x - 4 = 3x + 12', ''), (r'4x - 4 = 12', 'subtract 3x'), (r'4x = 16', 'add 4'), (r'x = 4', '')), 'When a term crosses the equals sign, its sign changes. But remember why: you did the same thing to the two sides.', r'Solve $5x = 2x + 9$.', r'$3x = 9$, so x = 3'),
 ('Brackets', 'Open the brackets first.', eq((r'3(x - 2) = 2(x + 5)', ''), (r'3x - 6 = 2x + 10', ''), (r'x = 16', '')), r'Solve $4(x + 1) = 20$.', r'$x + 1 = 5$, so x = 4'),
 ('Fractions', 'Fractions are like stones in rice. Remove them first: multiply <b>every term</b> by the L.C.M. of the bottoms.', eq((r'\frac{x}{2} + \frac{x}{3} = 10', 'the L.C.M. is 6'), (r'3x + 2x = 60', 'multiply everything by 6'), (r'x = 12', '')), ex([('w', '$3x + 2x = 10$'), ('r', '$3x + 2x = 60$. Multiply the right side too!')]), r'Solve $\frac{x - 1}{4} = 3$.', r'$x - 1 = 12$, so x = 13'),
 ('When x is negative', r'If you reach $-x = 5$, you have not finished. Multiply the two sides by −1: $x = -5$.', eq((r'8 - 3x = 20', ''), (r'-3x = 12', 'subtract 8'), (r'x = -4', 'divide by −3')), r'Solve $10 - x = 3$.', 'x = 7')]),
('Brothers of equations', [
 ('Inequalities', r'$x > 3$ means that x is bigger than 3. Solve it like an equation, with one special law: if you multiply or divide by a <b>negative</b> number, <b>turn the sign round</b>.', eq((r'2x + 1 < 9 \so 2x < 8 \so x < 4', ''), (r'-2x < 8 \so x > -4', 'the sign turned')), nline(-2, 6, [(None, 4, False, False)], 'x is less than 4'), 'An empty circle means that 4 is not included.', r'Solve $3x - 2 \ge 10$.', r'$x \ge 4$'),
 ('Changing the subject', 'A formula is an equation with many letters. Treat the other letters like numbers.', eq((r'P = 2l + 2w', 'make l the subject'), (r'P - 2w = 2l', ''), (r'l = \frac{P - 2w}{2}', '')), r'Make t the subject of $v = u + at$.', r'$t = \frac{v - u}{a}$'),
 ('Two unknowns', 'With two hidden numbers, you need <b>two</b> equations. Add or subtract them to remove one letter.', eq((r'x + y = 10', ''), (r'x - y = 4', ''), (r'2x = 14 \so x = 7', 'add them: y disappears'), (r'y = 3', 'put 7 in the first one')), 'If no letter disappears, multiply one of them first:', eq((r'2x + 3y = 13', ''), (r'x + y = 5 \so 2x + 2y = 10', 'multiply by 2'), (r'y = 3,\quad x = 2', 'subtract')), r'Solve $x + y = 9$ and $x - y = 1$.', 'x = 5 and y = 4')])]
WORK = [
 (r'Solve $6x + 5 = 2x - 11$.', [eq((r'4x = -16', ''), (r'x = -4', ''))], '$x = -4$. Check: −19 and −19.'),
 (r'Solve $5(2x - 1) - 3(x + 4) = 4$.', [eq((r'10x - 5 - 3x - 12 = 4', ''), (r'7x = 21', ''))], '$x = 3$'),
 (r'Solve $\frac{x + 1}{2} - \frac{x - 2}{5} = 3$.', ['Multiply everything by 10.', eq((r'5(x + 1) - 2(x - 2) = 30', ''), (r'3x + 9 = 30', '5x + 5 − 2x + 4'), (r'x = 7', ''))], '$x = 7$'),
 (r'Solve $\frac{12}{x} = 4$.', ['Multiply the two sides by x: 12 = 4x.'], '$x = 3$'),
 (r'Solve $3x + 2y = 16$ and $5x - 2y = 8$.', ['Add them: y disappears.', eq((r'8x = 24 \so x = 3', ''), (r'9 + 2y = 16 \so y = 3.5', ''))], '$x = 3$, $y = 3.5$'),
 (r'For which whole numbers x is $5 < 2x + 1 \le 13$?', [eq((r'4 < 2x \le 12', 'subtract 1 from all the three parts'), (r'2 < x \le 6', ''))], '3, 4, 5 and 6'),
 (r'If $x = 2$ is the solution of $kx + 7 = 3k$, find k.', ['Put 2 in the place of x.', eq((r'2k + 7 = 3k \so k = 7', ''))], '$k = 7$')]
EX = len(WORK)
BODY = body(sec('The book of al-Jabr', 'About 1 200 years ago, in the city of Baghdad, a man called al-Khwarizmi wrote a book. He showed how to solve problems by <b>putting back</b> what was missing on the two sides. In Arabic, the word is <b>al-jabr</b>. From it, we got the word <b>algebra</b>.', 'He had no x, and no equals sign. He wrote everything in words. You have a better pen than he had, and his idea is still the same: whatever you do to one side, do it to the other side.', turn('Two bags of rice are on one side of a scale, and 10 kg is on the other side. The scale is level. What is the weight of one bag?', '5 kg')), IDEAS, WORK,
 [('$4x = 20$, so $x = 16$', '{Divide} by 4: x = 5.'), ('Doing something to one side only', 'Do it to the {two} sides.'), ('Multiplying only the fractions by the L.C.M.', 'Multiply {every} term.'), ('Stopping at $-x = 5$', 'x = {−5}'), ('Not turning the inequality sign', 'Turn it when you divide by a {negative} number.'), ('Forgetting to check', 'Put the answer back in the {first} line.')],
 [('add', 'its opposite is subtract'), ('multiply', 'its opposite is divide'), ('two steps', 'remove the + or − first'), ('x on two sides', 'bring the x together'), ('brackets', 'open them first'), ('fractions', 'multiply every term by the L.C.M.'), ('÷ by a negative in an inequality', 'turn the sign'), ('two unknowns', 'add or subtract to remove one letter'), ('last step', 'check')])
q = maker(341)
LEVELS = {
'Easy': [
 q('Solve $x + 7 = 12$.', '$5$', T(19, 84, 7), 'Take 7 from each side.', True),
 q('Solve $x - 3 = 8$.', '$11$', T(5, 24, 8), 'Add 3 to each side.', True),
 q('Solve $5x = 30$.', '$6$', T(25, 35, 150), 'Divide by 5.', True),
 q(r'Solve $\frac{x}{4} = 3$.', '$12$', T(7, 0.75, 1), 'Multiply by 4.', True),
 q('Solve $2x + 1 = 9$.', '$4$', T(5, 8, 3.5), '2x = 8.', True),
 q('Solve $3x - 2 = 13$.', '$5$', T(3, 15, 4), '3x = 15.', True),
 q('Which number makes $20 - x = 6$ true?', '$14$', T(26, 6, -14), '20 − 14 = 6.', True),
 q('To solve $4x + 5 = 21$, what should you do first?', 'subtract 5 from the two sides', ['divide the two sides by 4', 'add 5 to the two sides', 'multiply the two sides by 4'], 'Undress it in the opposite order.', True),
 q('Solve $10 = x + 4$.', '$6$', T(14, 40, -6), 'x can be on the right side too.', True),
 q('Is $x = 3$ a solution of $2x + 5 = 11$?', 'Yes', ['No, because 2 × 3 + 5 = 12', 'No, because x must be 8', 'Nobody can know.'], '6 + 5 = 11.', True),
 q('Solve $7x = 0$.', '$0$', T(7, -7, 1), 'Only 0 can do it.', True),
 q('Solve $2(x + 1) = 10$.', '$4$', T(5, 4.5, 6), 'x + 1 = 5.', True),
 q('If $x + y = 10$ and $x = 4$, find y.', '$6$', T(14, 4, 40), '10 − 4.', True),
 q(r'Which number satisfies $x > 5$?', '$6$', T(5, 4, 0), '5 is not bigger than 5.', True),
 q('Solve $9x = 3$.', r'$\frac{1}{3}$', T(3, 6, 27), '3 ÷ 9. The answer can be a fraction.', True),
],
'Medium': [
 q('Solve $7x - 4 = 3x + 12$.', '$4$', T(2, 1.6, 8), '4x = 16.', 28-4 == 12+12),
 q('Solve $3(x - 2) = 2(x + 5)$.', '$16$', T(7, 4, 3.2), '3x − 6 = 2x + 10.', 3*14 == 2*21),
 q(r'Solve $\frac{x}{2} + \frac{x}{3} = 10$.', '$12$', T(2, 25, 60), '3x + 2x = 60.', 6+4 == 10),
 q('Solve $8 - 3x = 20$.', '$-4$', T(4, -12, r'\frac{28}{3}'), '−3x = 12.', 8+12 == 20),
 q(r'Solve $\frac{2x + 1}{3} = 5$.', '$7$', T(2, 8, 4), '2x + 1 = 15.', 15/3 == 5),
 q('Solve $x + y = 9$ and $x - y = 1$.', 'x = 5, y = 4', ['x = 4, y = 5', 'x = 10, y = −1', 'x = 8, y = 1'], 'Add them: 2x = 10.', 5+4 == 9 and 5-4 == 1),
 q(r'Solve $-2x < 8$.', '$x > -4$', T('x < -4', 'x < 4', 'x > 4'), 'Dividing by −2 turns the sign.', True),
 q(r'Make t the subject of $v = u + at$.', r'$t = \frac{v - u}{a}$', T(r't = \frac{v}{a} - u', r't = v - u - a', r't = \frac{u - v}{a}'), 'First subtract u, and then divide by a.', True),
 q('Solve $5(x + 2) - 3x = 4$.', '$-3$', T(3, 7, 1), '2x + 10 = 4.', 5*-1+9 == 4),
 q(r'Solve $\frac{15}{x} = 3$.', '$5$', T(45, 12, 0.2), '15 = 3x.', True),
 q('Solve $0.5x + 1.5 = 4$.', '$5$', T(1.25, 11, 2), '0.5x = 2.5. Multiply by 2.', .5*5+1.5 == 4),
 q('Solve $4x - 7 = 2x + 7$.', '$7$', T(0, 14, 3.5), '2x = 14.', 28-7 == 14+7),
 q(r'How many whole numbers x satisfy $2 < x \le 6$?', '$4$', T(5, 3, 6), '3, 4, 5 and 6.', True),
 q('Solve $2x + 3y = 13$ and $x + y = 5$.', 'x = 2, y = 3', ['x = 3, y = 2', 'x = 5, y = 1', 'x = 1, y = 4'], 'Double the second one, and subtract.', 2*2+9 == 13),
 q(r'If $x = 3$ is the solution of $ax - 4 = 11$, find a.', '$5$', T(15, 7, r'\frac{7}{3}'), '3a = 15.', True),
],
'Hard': [
 q(r'Solve $\frac{x + 3}{4} - \frac{x - 1}{6} = 2$.', '$13$', T(7, 9, 17), ['Multiply by 12: $3(x + 3) - 2(x - 1) = 24$', '$3x + 9 - 2x + 2 = 24$', '$x = 13$. If you got 17, you wrote −2 and not +2.'], F(16, 4)-F(12, 6) == 2),
 q('Solve $3(x + 2) = 3x + 6$.', 'Every number is a solution.', ['There is no solution.', 'x = 0 only', 'x = 2 only'], ['Open it: $3x + 6 = 3x + 6$', 'The two sides are always equal.'], True),
 q('Solve $2(x + 3) = 2x + 5$.', 'There is no solution.', ['Every number is a solution.', 'x = 0', 'x = −1'], ['$2x + 6 = 2x + 5$', '6 can never be equal to 5. So no number works.'], True),
 q(r'Solve $\frac{3}{x - 1} = \frac{2}{x - 3}$.', '$7$', T(5, 2, -7), ['Cross multiply: $3(x - 3) = 2(x - 1)$', '$3x - 9 = 2x - 2$'], F(3, 6) == F(2, 4)),
 q('$3x + 2y = 12$ and $2x + 3y = 13$. Without finding x and y, find $x + y$.', '$5$', T(25, 1, 6), ['Add the two equations: $5x + 5y = 25$', 'Divide by 5.'], 3*2+2*3 == 12 and 2*2+9 == 13),
 q(r'Solve $x^2 = 49$.', 'x = 7 or x = −7', ['x = 7 only', 'x = 24.5', 'x = 7 or x = 0'], ['7 × 7 = 49, and (−7) × (−7) = 49 too.'], True),
 q(r'Solve $5 - 2(x - 3) \ge 3x + 1$.', r'$x \le 2$', T(r'x \ge 2', r'x \le 10', r'x \ge -2'), ['$5 - 2x + 6 \\ge 3x + 1$'.replace('\\\\', '\\'), r'$11 - 1 \ge 5x$', r'$2 \ge x$, which is the same as $x \le 2$'], 5-2*(2-3) == 3*2+1 and 5-2*(0-3) >= 1),
 q('For what value of k do $2x + 3 = 11$ and $5x - k = 13$ have the same solution?', '$7$', T(4, 33, -7), ['The first one gives x = 4.', '20 − k = 13'], 20-7 == 13),
 q(r'Make r the subject of $A = \pi r^2$, where r is positive.', r'$r = \sqrt{\frac{A}{\pi}}$', T(r'r = \frac{A}{2\pi}', r'r = \frac{\sqrt{A}}{\pi}', r'r = A - \pi'), [r'$r^2 = \frac{A}{\pi}$', 'Then take the square root of everything.'], True),
 q(r'Solve $\frac{1}{x} + \frac{1}{2x} = 3$.', r'$\frac{1}{2}$', T(2, 1, r'\frac{2}{3}'), ['Multiply by 2x: $2 + 1 = 6x$', r'$x = \frac{3}{6}$'], 1/F(1, 2)+1/F(1) == 3),
 q('x is a whole number, and $3x + 1 > 10$ and $2x - 1 < 11$. How many values can x take?', '$2$', T(3, 4, 1), ['$x > 3$ and $x < 6$', 'So 4 and 5.'], sum(3*x+1 > 10 and 2*x-1 < 11 for x in range(50)) == 2),
 q(r'$\frac{x}{y} = 3$ and $x - y = 10$. Find $x + y$.', '$20$', T(30, 13, 15), ['$x = 3y$, so $3y - y = 10$ and $y = 5$', '$x = 15$, and 15 + 5 = 20'], 15/5 == 3 and 15-5 == 10),
 q(r'Solve $2^x = 32$.', '$5$', T(16, 30, 6), ['2, 4, 8, 16, 32', 'It is the fifth one.'], 2**5 == 32),
 q(r'Solve $|x - 3| = 5$.', 'x = 8 or x = −2', ['x = 8 only', 'x = 2 or x = −8', 'x = 8 or x = −8'], ['The distance between x and 3 is 5.', 'Go 5 to the right: 8. Go 5 to the left: −2.'], abs(8-3) == abs(-2-3) == 5),
 q('$a + b = 8$, $b + c = 11$ and $a + c = 9$. Find a.', '$3$', T(5, 6, 14), ['Add all: 2(a + b + c) = 28, so a + b + c = 14', 'a = 14 − (b + c) = 14 − 11'], 3+5 == 8 and 5+6 == 11 and 3+6 == 9),
]}
