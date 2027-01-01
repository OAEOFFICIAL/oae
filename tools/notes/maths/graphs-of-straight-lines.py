r"""Graphs of straight lines. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, N, S, U, big, body, graph, head, hero, maker, scr, sl
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Graphs of straight lines', 'graphs-of-straight-lines', 'Graphs of straight lines: plotting points, tables of values, gradient and real-life graphs', 'Plotting points, making a table of values, drawing a straight line, gradient, and graphs from real life', 'An equation speaks to your head. A graph speaks to your <b>eyes</b>. They are telling the same story.', 'Angles and plane shapes', 'angles-and-plane-shapes')
HERO = hero('You own a taxi. Choose your prices, and watch the line.', '<svg viewBox="0 0 330 230" id="tg" aria-hidden="true"></svg>' + sl('ts', 'Money to start (₦)', 0, 800, 400, 100) + sl('tk', 'Money for each km (₦)', 0, 300, 150, 50) + sl('td', 'Distance (km)', 0, 10, 6) + big('tt', 'tw'), '#tg{width:100%;max-width:450px;display:block;margin:10px auto 0}', 'clamp(2rem,9vw,4.3rem)')
SCRIPT = scr(r'''const X=x=>46+x*27,Y=y=>200-y*.048;
const go=()=>{const s=+$('ts').value,k=+$('tk').value,d=+$('td').value,c=s+k*d;let h='';for(let i=0;i<=10;i+=2)h+='<path d="M'+X(i)+' 14V200" stroke="#e0e8e0"/>'+T(X(i),218,i,12);for(let i=0;i<=3500;i+=1000)h+='<path d="M46 '+Y(i)+'H316" stroke="#e0e8e0"/>'+T(22,Y(i)+4,f(i),12);
$('tg').innerHTML=h+'<path d="M46 14V200H318" fill="none" stroke="#5f6b61" stroke-width="2"/><path d="M'+X(0)+' '+Y(s)+'L'+X(10)+' '+Y(s+10*k)+'" stroke="#008000" stroke-width="4"/><path d="M'+X(d)+' 200V'+Y(c)+'H46" fill="none" stroke="#b00020" stroke-width="2" stroke-dasharray="5 4"/><circle cx="'+X(d)+'" cy="'+Y(c)+'" r="7" fill="#ffc62b" stroke="#121712" stroke-width="2.5"/>';
$('tt').textContent=d+' km costs \u20a6'+f(c);$('tw').textContent='Cost = '+s+' + '+k+' × distance. '+(k===0?'The line is flat, because the distance doesn\u2019t matter.':'The line begins at '+s+', and it climbs '+k+' for each kilometre.')};['ts','tk','td'].forEach(i=>$(i).oninput=go);go();''')
IDEAS = [('The map of numbers', [
 ('The two axes', 'Draw a flat line, and call it the <b>x-axis</b>. Draw an upright line, and call it the <b>y-axis</b>. They meet at the <b>origin</b>, $(0, 0)$.', 'To find the point $(3, 2)$, start from the origin. Walk 3 to the right, and then climb 2. The first number is always for x.', graph(-4, 4, -4, 4, [], [(3, 2, 'A(3, 2)'), (-2, 3, 'B(−2, 3)'), (-3, -2, 'C(−3, −2)'), (2, -3, 'D(2, −3)')], label='Four points on a graph'), ex([('w', '$(3, 2)$ and $(2, 3)$ are the same point.'), ('r', 'They are two different houses on two different streets.')]), 'From the origin, you walk 4 to the left and 1 down. Where are you?', '$(-4, -1)$'),
 ('Points on the axes', 'If you don\'t walk right or left, x is 0, so you are on the <b>y-axis</b>. If you don\'t climb, y is 0, so you are on the <b>x-axis</b>.', table(['Point', 'Where?'], [('$(0, 5)$', 'on the y-axis'), ('$(5, 0)$', 'on the x-axis')]), 'On which axis is $(0, -3)$?', 'The y-axis')]),
('Drawing the line', [
 ('A table of values', r'To draw $y = 2x - 1$, choose some easy numbers for x. Find y for each one.', table(['x', '−1', '0', '1', '2', '3'], [('2x', '−2', '0', '2', '4', '6'), ('− 1', '−1', '−1', '−1', '−1', '−1'), ('{y}', '{−3}', '{−1}', '{1}', '{3}', '{5}')]), 'Now each column is a point: (−1, −3), (0, −1), and so on. Plot them, and join them with a ruler.', graph(-2, 4, -4, 6, [lambda x: 2*x-1], [(-1, -3, ''), (0, -1, ''), (1, 1, ''), (2, 3, ''), (3, 5, '')], label='The line y = 2x - 1 with five points on it'), 'Two points are enough for a line. But use <b>three</b>. If they don\'t stand in one line, you have made a mistake.', r'For $y = 3x + 2$, find y when x = −2.', '−6 + 2 = −4'),
 ('Flat and upright lines', r'$y = 3$ says: "y is always 3, whatever x is." So it is a <b>flat</b> line. $x = 2$ says: "x is always 2." So it is an <b>upright</b> line.', ex([('w', r'$y = 3$ is upright, because y is the upright axis.'), ('r', r'$y = 3$ is flat. The points (0, 3), (1, 3) and (5, 3) are on it.')]), 'What is the equation of the x-axis?', r'$y = 0$'),
 ('Gradient', 'The <b>gradient</b> tells you how steep the line is: how much do you climb for each 1 step to the right?', eq((r'm = \frac{\text{up}}{\text{across}} = \frac{y_2 - y_1}{x_2 - x_1}', '')), 'For (1, 2) and (3, 8): up 6 and across 2. So the gradient is 3.', table(['Gradient', 'The line'], [('positive', 'climbs'), ('negative', 'goes down'), ('0', 'is flat')]), 'Find the gradient of the line through (0, 5) and (2, 1).', '(1 − 5) ÷ (2 − 0) = −2'),
 ('y = mx + c', r'If the equation looks like $y = mx + c$, you can read two things immediately: m is the <b>gradient</b>, and c is the place where the line cuts the <b>y-axis</b>.', table(['Line', 'Gradient', 'Cuts the y-axis at'], [(r'$y = 2x + 5$', '2', '5'), (r'$y = -x + 3$', '−1', '3'), (r'$y = 4x$', '4', '0')]), 'Lines with the same gradient are <b>parallel</b>. They never meet.', r'Make y the subject of $2x + y = 7$, and find the gradient.', r'$y = -2x + 7$. The gradient is −2.'),
 ('Where does it cut the axes?', 'To find where it cuts the x-axis, put y = 0. To find where it cuts the y-axis, put x = 0. These two points are often the fastest way to draw the line.', eq((r'2x + 3y = 12', ''), (r'y = 0 \so x = 6', '(6, 0)'), (r'x = 0 \so y = 4', '(0, 4)')), r'Where does $y = 2x - 8$ cut the x-axis?', '(4, 0)')]),
('Using graphs', [
 ('Is the point on the line?', r'You don\'t have to draw. Put the point in the equation. Is $(3, 7)$ on $y = 2x + 1$? 2 × 3 + 1 = 7. Yes!'.replace("\\'", "'"), r'Is (−1, 2) on $y = 3x + 4$?', '−3 + 4 = 1, and not 2. No.'),
 ('Two lines that meet', 'The point where two lines cross obeys the <b>two</b> equations. So a graph can solve two equations together.', graph(-1, 6, -1, 6, [lambda x: x+1, lambda x: 5-x], [(2, 3, '(2, 3)')], label='The lines y = x + 1 and y = 5 - x cross at (2, 3)'), r'Here $y = x + 1$ and $y = 5 - x$ meet at $(2, 3)$. So x = 2 and y = 3.', r'Where do $y = 4$ and $x = 1$ meet?', '(1, 4)'),
 ('Graphs from real life', table(['In the story', 'On the graph'], [('the amount at the beginning', 'where the line starts on the y-axis'), ('the amount for each one', 'the gradient'), ('two offers cost the same', 'the lines cross'), ('a distance-time graph is flat', 'the person has stopped')]), 'In a distance-time graph, the gradient is the <b>speed</b>. A steeper line means a faster person.', 'A phone plan costs ₦500, plus ₦20 for each minute. What are the gradient and the starting point?', 'The gradient is 20, and it starts at 500.')])]
WORK = [
 (r'Make a table for $y = 5 - 2x$ from x = −1 to x = 3.', [table(['x', '−1', '0', '1', '2', '3'], [('y', '7', '5', '3', '1', '−1')]).replace('<table', '<div><table').replace('</table>', '</table></div>'), 'y goes down by 2 each time. So the gradient is −2.'], '7, 5, 3, 1, −1'),
 ('Find the gradient of the line through (−2, 1) and (4, 10).', [eq((r'\frac{10 - 1}{4 - (-2)} = \frac{9}{6} = \frac{3}{2}', ''))], r'$\frac{3}{2}$'),
 ('A line has gradient 3 and passes through (0, −2). What is its equation? Is (4, 10) on it?', [eq((r'y = 3x - 2', 'c is −2'), (r'3(4) - 2 = 10', ''))], r'$y = 3x - 2$, and yes'),
 (r'Find the gradient of $3x - 2y = 8$, and where it cuts the two axes.', [eq((r'2y = 3x - 8 \so y = \frac{3}{2}x - 4', '')), 'When x = 0, y = −4. When y = 0, 3x = 8.'], r'Gradient $\frac{3}{2}$. It cuts at $(0, -4)$ and $(2\frac{2}{3}, 0)$.'),
 ('Taxi A charges ₦300 plus ₦100 for each km. Taxi B charges ₦150 for each km, and nothing to start. When do they cost the same, and which one is better for 10 km?', [eq((r'300 + 100x = 150x \so x = 6', 'the lines cross at 6 km')), 'For 10 km: A is ₦1 300, and B is ₦1 500.'], 'At 6 km. For 10 km, taxi A is better.'),
 ('The line $y = 2x + k$ passes through (3, 10). Find k.', [eq((r'10 = 6 + k', ''))], '$k = 4$')]
EX = len(WORK)
BODY = body(sec('The seat in the cinema', 'You buy a ticket. It says "Row 5, seat 8". You walk straight to your chair, among five hundred chairs, and you don\'t ask anybody. How did <b>two</b> small numbers bring you there?', 'One number told you how far to go along, and the other one told you how far to go up. A graph is a big cinema, and every point is a chair with its own ticket. When many points obey the same law, they sit in a beautiful straight line.', turn('Your friend has "Row 8, seat 5". Will you sit on the same chair?', 'No. The order of the two numbers is important.')), IDEAS, WORK,
 [('Going up first, and then across', 'x is {first}: across, and then up.'), (r'$y = 3$ is an upright line', 'It is {flat}.'), ('Gradient = across ÷ up', 'It is {up} ÷ across.'), (r'The gradient of $3x + y = 5$ is 3', 'Make y the subject: {−3}.'), ('Using only two points', 'The {third} one catches mistakes.'), ('In a distance-time graph, a flat line means a flat road', 'It means {stopped}.')],
 [('a point', '(across, up)'), ('origin', '(0, 0)'), ('table', 'choose x, find y'), ('gradient', 'up ÷ across'), (r'$y = mx + c$', 'm is the gradient, and c is on the y-axis'), ('parallel', 'same gradient'), ('cuts the x-axis', 'put y = 0'), ('cuts the y-axis', 'put x = 0'), ('two lines cross', 'the answer of the two equations'), ('distance-time graph', 'the gradient is the speed')])
q = maker(343)
P = lambda *x: [f'$({a}, {b})$' for a, b in x]
LEVELS = {
'Easy': [
 q('Start from the origin. Go 3 to the right and 5 up. Where are you?', '$(3, 5)$', P((5, 3), (-3, 5), (3, -5)), 'Across first.', True),
 q('What are the coordinates of the origin?', '$(0, 0)$', P((1, 1), (0, 1), (1, 0)), 'It is where the two axes meet.', True),
 q('In $(4, 9)$, which number is y?', '9', S(4, 13, 36), 'The second one.', True),
 q('Which point is on the y-axis?', '$(0, 6)$', P((6, 0), (6, 6), (1, 6)), 'x must be 0.', True),
 q(r'If $y = x + 4$, find y when x = 3.', '7', S(12, 1, 34), '3 + 4.', True),
 q(r'If $y = 2x$, find y when x = −3.', '−6', S(6, '−1', '−5'), '2 × (−3).', True),
 q(r'What does $y = 5$ look like?', 'a flat line', ['an upright line', 'a line that climbs', 'a circle'], 'y is always 5.', True),
 q(r'What is the gradient of $y = 3x + 1$?', '3', S(1, 4, 'x'), 'It is the number in front of x.', True),
 q(r'Where does $y = 2x + 7$ cut the y-axis?', 'at 7', ['at 2', 'at −7', 'at 9'], 'c is 7.', True),
 q('A line goes up 6 when it goes across 2. What is its gradient?', '3', S(12, 8, 4), '6 ÷ 2.', True),
 q(r'Which point is on $y = x$?', '$(4, 4)$', P((4, 0), (0, 4), (4, -4)), 'y must be equal to x.', True),
 q('The gradient of a line is negative. What does the line do, from left to right?', 'It goes down.', ['It climbs.', 'It is flat.', 'It is upright.'], 'Minus means down.', True),
 q('Start from the origin. Go 2 to the left and 1 down. Where are you?', '$(-2, -1)$', P((2, 1), (-1, -2), (-2, 1)), 'Left is minus, and down is minus.', True),
 q('What is the smallest number of points that you need to draw a straight line?', '2', S(1, 3, 10), 'But a third one is a good check.', True),
 q(r'If $y = 10 - x$, find y when x = 4.', '6', S(14, '−6', 40), '10 − 4.', True),
],
'Medium': [
 q('Find the gradient of the line through (1, 2) and (3, 8).', '3', S(6, 2, r'$\frac{1}{3}$'), '6 ÷ 2.', (8-2)/(3-1) == 3),
 q('Find the gradient of the line through (0, 5) and (2, 1).', '−2', S(2, '−4', r'$-\frac{1}{2}$'), '−4 ÷ 2.', (1-5)/2 == -2),
 q(r'If $y = 5 - 2x$, find y when x = −1.', '7', S(3, '−7', 4), '5 + 2.', True),
 q(r'Which point is on $y = 2x + 1$?', '$(3, 7)$', P((7, 3), (2, 6), (1, 2)), '2 × 3 + 1 = 7.', True),
 q(r'Where does $y = 2x - 8$ cut the x-axis?', '$(4, 0)$', P((0, -8), (-4, 0), (8, 0)), 'Put y = 0.', True),
 q(r'What is the gradient of $2x + y = 7$?', '−2', S(2, 7, r'$\frac{7}{2}$'), r'$y = -2x + 7$', True),
 q(r'Which line is parallel to $y = 4x - 3$?', r'$y = 4x + 9$', T('y = -4x - 3', 'y = 3x - 4', 'y = x - 3'), 'The same gradient.', True),
 q(r'A line has gradient 2 and cuts the y-axis at −5. What is its equation?', r'$y = 2x - 5$', T('y = -5x + 2', 'y = 2x + 5', 'x = 2y - 5'), 'm = 2 and c = −5.', True),
 q('A plan costs ₦500, plus ₦20 for each minute. What is the cost for 30 minutes?', '₦1 100', N(600, 1500, 550), '500 + 600.', 500+20*30 == 1100),
 q(r'Where do $y = x + 1$ and $y = 5 - x$ meet?', '$(2, 3)$', P((3, 2), (4, 1), (1, 4)), 'x + 1 = 5 − x gives x = 2.', 2+1 == 5-2),
 q(r'The line $y = 2x + k$ passes through (3, 10). Find k.', '4', S(16, 10, '−17'), '10 = 6 + k.', True),
 q('In a distance-time graph, a man goes 12 km in 3 hours on a straight line. What is its gradient?', '4', S(36, 15, 0.25), '12 ÷ 3. It is his speed: 4 km/h.', True),
 q(r'Where does $2x + 3y = 12$ cut the y-axis?', '$(0, 4)$', P((6, 0), (0, 12), (4, 0)), 'Put x = 0: 3y = 12.', True),
 q('What is the equation of an upright line that passes through (4, 1)?', r'$x = 4$', T('y = 4', 'y = 1', 'x = 1'), 'x is always 4 on it.', True),
 q('In a table, x goes 0, 1, 2, 3 and y goes 3, 5, 7, 9. What is the rule?', r'$y = 2x + 3$', T('y = 3x + 2', 'y = x + 3', 'y = 2x + 1'), 'It climbs by 2, and it starts at 3.', [2*x+3 for x in range(4)] == [3, 5, 7, 9]),
],
'Hard': [
 q('Taxi A charges ₦300 plus ₦100 for each km. Taxi B charges ₦150 for each km only. For which distances is A cheaper?', 'more than 6 km', ['less than 6 km', 'more than 3 km', 'always'], ['300 + 100x = 150x gives x = 6.', 'Before 6 km, B is cheaper. After it, A is cheaper, because its line is not so steep.'], 300+600 == 900 and 300+1000 < 1500),
 q('The points (1, 3), (3, 7) and (6, k) are on one straight line. Find k.', '13', S(10, 12, 14), ['The gradient is 4 ÷ 2 = 2.', 'From x = 3 to x = 6 is 3 steps: 7 + 6 = 13'], 7+3*2 == 13),
 q(r'Find the area of the triangle that the line $3x + 4y = 24$ makes with the two axes.', '24 square units', ['12 square units', '48 square units', '14 square units'], ['It cuts at (8, 0) and (0, 6).', '½ × 8 × 6 = 24'], .5*8*6 == 24),
 q('A line passes through (2, 5) and (4, 11). Where does it cut the y-axis?', 'at −1', ['at 1', 'at 3', 'at 5'], ['The gradient is 6 ÷ 2 = 3.', '5 = 3 × 2 + c, so c = −1'], 3*2-1 == 5 and 3*4-1 == 11),
 q(r'For which value of k are $y = kx + 2$ and $6x - 2y = 5$ parallel?', '3', S(6, '−3', 2), [r'$2y = 6x - 5$, so $y = 3x - \frac{5}{2}$', 'The gradient is 3.'], True),
 q('Which point is <b>not</b> on the same line as the others?', '$(4, 12)$', P((0, 1), (2, 7), (3, 10)), ['(0, 1), (2, 7) and (3, 10) obey $y = 3x + 1$.', 'For x = 4, y must be 13.'], 3*4+1 == 13),
 q('A candle is 20 cm tall. After 2 hours, it is 15 cm. It burns at a steady speed. What is the equation of its height h after t hours?', r'$h = 20 - 2.5t$', T('h = 20 - 5t', 'h = 15 - 2.5t', 'h = 2.5t + 20'), ['It loses 5 cm in 2 hours, so 2.5 cm in an hour.', 'It starts at 20, and it goes down.'], 20-2.5*2 == 15),
 q('From the last question, after how many hours will the candle finish?', '8', S(4, 6, 50), ['20 − 2.5t = 0', 't = 20 ÷ 2.5 = 8'], 20/2.5 == 8),
 q(r'What is the gradient of a line that is the mirror image of $y = 2x$ in the y-axis?', '−2', S(2, r'$\frac{1}{2}$', r'$-\frac{1}{2}$'), ['(1, 2) becomes (−1, 2).', 'From (0, 0) to (−1, 2): 2 ÷ (−1) = −2'], True),
 q(r'The lines $y = 2x + 1$, $y = -x + 7$ and $y = kx + 3$ meet at one point. Find k.', '1', S(2, 5, '−1'), ['The first two meet at 3x = 6: (2, 5).', '5 = 2k + 3, so k = 1'], 2*2+1 == 5 == -2+7 == 1*2+3),
 q('In a distance-time graph, Ade\'s line goes from (0, 0) to (4, 20). Bayo\'s line goes from (1, 0) to (4, 24). Time is in hours and distance is in km. Who is faster, and by how much?', 'Bayo, by 3 km/h', ['Ade, by 3 km/h', 'Bayo, by 1 km/h', 'Bayo, by 4 km/h'], ['Ade: 20 ÷ 4 = 5', 'Bayo started 1 hour late: 24 ÷ 3 = 8'], 24/3-20/4 == 3),
 q(r'A line cuts the x-axis at 3 and the y-axis at −6. What is its equation?', r'$y = 2x - 6$', T('y = -2x - 6', 'y = 3x - 6', 'y = 2x + 3'), ['From (0, −6) to (3, 0): up 6, across 3. The gradient is 2.', 'c is −6.'], 2*3-6 == 0),
 q('The line from (0, 0) to (10, 4) passes through many points. How many of them, with the two ends, have whole-number coordinates?', '3', S(2, 5, 11), ['The gradient is 4 ÷ 10 = 2 ÷ 5.', 'So the whole points are (0, 0), (5, 2) and (10, 4).'], sum(x*4 % 10 == 0 for x in range(11)) == 3),
 q(r'If (a, 2a) is on the line $y = 3x - 4$, find a.', '4', S(2, 8, '−4'), ['2a = 3a − 4', 'a = 4. Check: (4, 8), and 3 × 4 − 4 = 8.'], 3*4-4 == 8),
 q('A tank has 30 litres at 8:00 and 54 litres at 8:06. Water enters at a steady speed. At what time will it have 90 litres?', '8:15', ['8:12', '8:21', '8:10'], ['24 litres in 6 minutes: 4 litres a minute', '90 − 30 = 60, and 60 ÷ 4 = 15 minutes'], 30+4*15 == 90),
]}
