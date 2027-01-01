r"""Angles and plane shapes. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import eq, ex, sec, steps, table, turn
from kit import D as T, S, at, big, body, fig, head, hero, maker, scr, sl
NAME, OLD, TITLE, DESC, LEAD, NEXT, STYLE = head('Angles and plane shapes', 'angles-and-plane-shapes', 'Angles and plane shapes: straight lines, parallel lines, triangles and polygons', 'Types of angles, angles on a straight line, parallel lines, triangles, quadrilaterals and polygons', 'Open a door a little. Open it wide. The door didn\'t become longer, but something became <b>bigger</b>. That thing is the angle.', 'Construction with ruler and compasses', 'construction-with-ruler-and-compasses')
HERO = hero('Open the two arms, and watch the name of the angle change.', '<svg viewBox="0 0 320 210" id="ao" aria-hidden="true"></svg>' + sl('aa', 'The angle', 0, 360, 60, 5) + big('at', 'aw'), '#ao{width:100%;max-width:400px;display:block;margin:10px auto 0}')
SCRIPT = scr(r'''const P=(r,d)=>[160+r*Math.cos(d*Math.PI/180),112-r*Math.sin(d*Math.PI/180)].map(v=>v.toFixed(1)).join(' ');
const go=()=>{const a=+$('aa').value,w=a===0?'zero angle':a<90?'acute angle':a===90?'right angle':a<180?'obtuse angle':a===180?'straight line':a<360?'reflex angle':'full turn';$('ao').innerHTML=(a===90?'<path d="M178 112v-18h-18" fill="none" stroke="#b06f00" stroke-width="3"/>':a===360?'<circle cx="160" cy="112" r="34" fill="#ffc62b66" stroke="#b06f00" stroke-width="3"/>':a?'<path d="M160 112L'+P(34,0)+'A34 34 0 '+(a>180?1:0)+' 0 '+P(34,a)+'z" fill="#ffc62b66" stroke="#b06f00" stroke-width="3"/>':'')+'<path d="M160 112L'+P(96,0)+'" stroke="#121712" stroke-width="5" stroke-linecap="round"/><path d="M160 112L'+P(96,a)+'" stroke="#008000" stroke-width="5" stroke-linecap="round"/><circle cx="160" cy="112" r="6" fill="#121712"/>';
$('at').textContent=a+'\u00b0: '+w;$('aw').textContent=a===0?'The two arms are together.':a<90?'It is smaller than the corner of a book. '+(90-a)+'\u00b0 more will make a right angle.':a===90?'It is the corner of a book.':a<180?'It is more than 90\u00b0, and less than 180\u00b0. '+(180-a)+'\u00b0 more will make a straight line.':a===180?'Two right angles make a straight line.':a<360?'It is more than 180\u00b0. The other side of it is '+(360-a)+'\u00b0.':'You have returned to the beginning.'};$('aa').oninput=go;go();''')
O = (170, 120)
F1 = fig('Two angles on a straight line, 130 degrees and x', ('L', (30, 120), (310, 120)), ('L', O, at(O, 105, 50)), ('A', O, at(O, 9, 50), at(O, 9, 180), '130°', 30), ('A', O, at(O, 9, 0), at(O, 9, 50), 'x', 42), h=140)
c = (170, 80)
F2 = fig('Two lines that cross, with angles of 40 and 140 degrees', ('L', at(c, 130, 0), at(c, 130, 180)), ('L', at(c, 100, 40), at(c, 100, 220)), ('A', c, at(c, 9, 0), at(c, 9, 40), '40°', 42), ('A', c, at(c, 9, 180), at(c, 9, 220), '40°', 42), ('A', c, at(c, 9, 40), at(c, 9, 180), '140°', 24), ('A', c, at(c, 9, 220), at(c, 9, 360), '140°', 24), h=160)
p1, p2 = (200, 50), (200-90/1.732, 140)
F3 = fig('Two parallel lines cut by a third line', ('L', (30, 50), (310, 50)), ('L', (30, 140), (310, 140)), ('L', at(p1, 48, 60), at(p2, 48, 240)), ('A', p1, (310, 50), at(p1, 9, 60), 'a', 22), ('A', p2, (310, 140), at(p2, 9, 60), 'b', 22), ('A', p1, at(p1, 9, 180), at(p1, 9, 240), 'c', 22), ('A', p1, at(p1, 9, 240), at(p1, 9, 360), 'd', 20), ('N', (22, 36), 'line 1'), ('N', (22, 126), 'line 2'), h=190)
A, B, C = (50, 130), (230, 130), (120, 30)
F4 = fig('A triangle with angles a, b and c, and the outside angle at B', ('P', A, B, C), ('L', B, (318, 130)), ('A', A, B, C, 'a', 24), ('A', B, C, A, 'b', 24), ('A', C, A, B, 'c', 18), ('A', B, (318, 130), C, 'x', 22), h=150)
F5 = fig('A hexagon cut into 4 triangles from one corner', ('P', *[at((170, 92), 78, i*60) for i in range(6)]), *[('D', at((170, 92), 78, 0), at((170, 92), 78, k)) for k in (120, 180, 240)], h=180)
IDEAS = [('Angles', [
 ('Names of angles', 'We measure angles in <b>degrees</b>. One full turn is 360°.', table(['Name', 'Size'], [('acute', 'less than 90°'), ('right angle', '90°'), ('obtuse', 'between 90° and 180°'), ('straight line', '180°'), ('reflex', 'between 180° and 360°')]), 'To measure one, use a <b>protractor</b>. Put its centre on the corner, and its zero line on one arm. Read the numbers that begin from <b>0</b> on that arm.', 'What type of angle is 200°?', 'Reflex'),
 ('On a straight line, and round a point', 'Angles that share a straight line add up to <b>180°</b>. Angles round a point add up to <b>360°</b>.', F1, eq((r'x = 180 - 130 = 50\deg', '')), table(['Word', 'They add up to'], [('complementary', '90°'), ('supplementary', '180°')]), 'Three angles round a point are 110°, 90° and y. Find y.', '360 − 200 = 160°'),
 ('When two lines cross', 'The angles that look at each other across the point are <b>equal</b>. They are called <b>vertically opposite</b> angles.', F2, 'So if you know one of the four, you know all of them.', 'One of the four angles is 75°. Find the other three.', '75°, 105° and 105°'),
 ('Parallel lines', '<b>Parallel</b> lines never meet, like the two rails of a train. When another line cuts them, look for these three friends:', F3, table(['Name', 'In the picture', 'Law'], [('corresponding (F)', 'a and b', '{equal}'), ('alternate (Z)', 'b and c', '{equal}'), ('inside, same side (C)', 'b and d', '{add up to 180°}')]), 'To see them, draw the letters F, Z and C with your finger on the picture.', 'In the picture, b = 60°. Find a, c and d.', '60°, 60° and 120°')]),
('Triangles', [
 ('The three angles', 'Cut a paper triangle. Tear off its three corners, and put them side by side. They make a straight line! So:', eq((r'a + b + c = 180\deg', 'in every triangle')), 'Two angles of a triangle are 50° and 65°. Find the third.', '180 − 115 = 65°'),
 ('The angle outside', 'Make one side longer. The angle <b>outside</b> is equal to the two far angles inside, added together.', F4, eq((r'x = a + c', '')), 'Why? Because x + b = 180°, and a + b + c = 180° too.', 'In the picture, a = 45° and c = 80°. Find x and b.', 'x = 125°, and b = 55°'),
 ('Isosceles and equilateral', 'If two sides are equal, the two angles at the <b>base</b> are equal too. If the three sides are equal, each angle is 60°.', eq((r'\text{top angle } 40\deg: \quad (180 - 40) \div 2 = 70\deg', 'each base angle')), ex([('w', 'A base angle is 40°, so the top one is 70°.'), ('r', 'If a base angle is 40°, the other base angle is 40° too. So the top one is 100°.')]), 'The top angle of an isosceles triangle is 90°. Find the others.', '45° each')]),
('Bigger shapes', [
 ('Quadrilaterals', 'Draw a line from one corner to the opposite corner. You get two triangles: 2 × 180 = 360. So the four angles add up to <b>360°</b>.', table(['Shape', 'Law of angles'], [('rectangle, square', 'each one is 90°'), ('parallelogram, rhombus', 'opposite ones are equal; neighbours make 180°'), ('trapezium', 'the two between the parallel sides, on one leg, make 180°'), ('kite', 'one pair of opposite angles is equal')]), 'One angle of a parallelogram is 70°. Find the others.', '70°, 110° and 110°'),
 ('Polygons', 'From one corner, cut the shape into triangles. A shape with n sides gives <b>n − 2</b> triangles.', F5, eq((r'\text{sum of the inside angles} = (n - 2) \times 180\deg', ''), (r'\text{hexagon}: 4 \times 180 = 720\deg', ''), (r'\text{regular hexagon}: 720 \div 6 = 120\deg', 'each one')), 'Find the sum of the inside angles of a pentagon.', '3 × 180 = 540°'),
 ('The outside angles of a polygon', 'Walk round any polygon. At each corner, you turn a little. When you return, you have made <b>one full turn</b>. So the outside angles always add up to 360°.', eq((r'\text{regular, each outside angle} = \frac{360\deg}{n}', ''), (r'\text{inside} + \text{outside} = 180\deg', 'at each corner')), 'Each outside angle of a regular polygon is 45°. How many sides does it have?', '360 ÷ 45 = 8')])]
WORK = [
 ('The angles $2x$, $3x$ and 80° are on a straight line. Find x.', [eq((r'5x + 80 = 180 \so x = 20', ''))], '20°'),
 ('The angles of a triangle are in the ratio 2 : 3 : 4. Find them.', ['9 parts are 180°, so one part is 20°.'], '40°, 60° and 80°'),
 ('The angles of a quadrilateral are x, 2x, 100° and 80°. Find the biggest angle.', [eq((r'3x + 180 = 360 \so x = 60', '')), 'They are 60°, 120°, 100° and 80°.'], '120°'),
 ('Each inside angle of a regular polygon is 150°. How many sides does it have?', ['Use the outside angle: 180 − 150 = 30°.', eq((r'360 \div 30 = 12', ''))], '12 sides'),
 ('The inside angles of a polygon add up to 1 260°. How many sides does it have?', [eq((r'(n - 2) \times 180 = 1260', ''), (r'n - 2 = 7', ''))], '9 sides'),
 ('In triangle ABC, AB = AC, and angle A is 20° more than each base angle. Find angle A.', ['Let each base angle be x.', eq((r'3x + 20 = 180', ''), (r'x = 53\frac{1}{3}', ''))], r'$73\frac{1}{3}\deg$'),
 ('AB is parallel to CD. Between them is a point E. Angle BAE = 35° and angle DCE = 50°, and the two angles open towards E. Find angle AEC.', ['Draw a line through E that is parallel to AB and CD.', 'It cuts the angle at E into two parts. By alternate angles, they are 35° and 50°.'], '85°')]
EX = len(WORK)
BODY = body(sec('The crooked wall', 'A builder finished a wall. It looked straight, but when they put the roof on, nothing fitted. The engineer brought a small tool, and he said, "Your corner is 87°, and not 90°." The builder said, "It is only 3 degrees!"', 'But 3 degrees at the bottom of a 10 m wall moves the top by more than <b>half a metre</b>. Small angles become big mistakes when the lines are long. That is why engineers and pilots respect one degree.', turn('What can you find in your house with an angle of 90°?', 'The corner of a door, a book, a window, a phone, a table.')), IDEAS, WORK,
 [('Reading the wrong numbers on a protractor', 'Start from the {0} on your arm.'), ('Saying that the angles in a C are equal', 'They add up to {180°}.'), ('Using 360° for a triangle', 'A triangle has {180°}.'), ('Thinking that a given angle is always the top angle', 'Read if it is the {base} angle.'), ('n × 180 for a polygon', 'It is {(n − 2)} × 180.'), ('Using n for the sum of outside angles', 'It is always {360°}.')],
 [('straight line', '180°'), ('round a point', '360°'), ('vertically opposite', 'equal'), ('F and Z', 'equal'), ('C', 'add up to 180°'), ('triangle', '180°'), ('outside angle of a triangle', 'the two far ones, added'), ('quadrilateral', '360°'), ('polygon, inside', '(n − 2) × 180°'), ('polygon, outside', 'always 360°')])
q = maker(344)
d = lambda *x: [f'{i}°' for i in x]
LEVELS = {
'Easy': [
 q('What type of angle is 35°?', 'acute', ['obtuse', 'reflex', 'right'], 'Less than 90°.', True),
 q('What type of angle is 120°?', 'obtuse', ['acute', 'reflex', 'right'], 'Between 90° and 180°.', True),
 q('Two angles are on a straight line. One is 70°. Find the other.', '110°', d(20, 290, 70), '180 − 70.', True),
 q('The angles round a point add up to', '360°', d(180, 90, 270), 'One full turn.', True),
 q('Two angles of a triangle are 60° and 50°. Find the third.', '70°', d(110, 250, 90), '180 − 110.', 180-110 == 70),
 q('Two lines cross. One angle is 48°. What is the angle that is opposite to it?', '48°', d(132, 42, 90), 'Vertically opposite angles are equal.', True),
 q('How big is each angle of an equilateral triangle?', '60°', d(90, 45, 180), '180 ÷ 3.', True),
 q('The four angles of a quadrilateral add up to', '360°', d(180, 540, 400), 'Two triangles.', True),
 q('What is the complement of 30°?', '60°', d(150, 330, 30), 'They add up to 90°.', True),
 q('Which lines never meet?', 'parallel lines', ['perpendicular lines', 'crossing lines', 'curved lines'], 'Like the rails of a train.', True),
 q('Each corner of a rectangle is', '90°', d(60, 180, 45), 'A right angle.', True),
 q('Which tool measures angles?', 'a protractor', ['a ruler', 'compasses', 'a scale'], 'It has numbers from 0° to 180°.', True),
 q('What type of angle is 270°?', 'reflex', ['obtuse', 'acute', 'right'], 'More than 180°.', True),
 q('The top angle of an isosceles triangle is 80°. Find each base angle.', '50°', d(80, 100, 20), '(180 − 80) ÷ 2.', True),
 q('Three angles round a point are 100°, 120° and x. Find x.', '140°', d(40, 220, 130), '360 − 220.', True),
],
'Medium': [
 q('The angles 2x, 3x and 80° are on a straight line. Find x.', '20°', d(36, 56, 50), '5x = 100.', 5*20+80 == 180),
 q('The angles of a triangle are in the ratio 2 : 3 : 4. Find the biggest.', '80°', d(60, 40, 90), '180 ÷ 9 = 20, and 4 × 20.', 180/9*4 == 80),
 q('A base angle of an isosceles triangle is 35°. Find the top angle.', '110°', d(72.5, 35, 145), '180 − 70.', True),
 q('The outside angle of a triangle is 130°, and one of the two far angles is 75°. Find the other far angle.', '55°', d(50, 105, 205), '130 − 75.', True),
 q('One angle of a parallelogram is 65°. Find the one beside it.', '115°', d(65, 25, 295), 'Neighbours add up to 180°.', True),
 q('Find the sum of the inside angles of an octagon.', '1 080°', d('1 440', 720, 360), '6 × 180.', 6*180 == 1080),
 q('How big is each inside angle of a regular pentagon?', '108°', d(72, 120, 540), '540 ÷ 5.', 540/5 == 108),
 q('Each outside angle of a regular polygon is 30°. How many sides does it have?', '12', S(6, 10, 30), '360 ÷ 30.', True),
 q('Two parallel lines are cut by a third line. Two <b>alternate</b> angles are (2x + 10)° and 70°. Find x.', '30', S(50, 40, 60), 'They are equal: 2x = 60.', 2*30+10 == 70),
 q('Two parallel lines are cut by a third line. Two angles inside, on the same side, are x and 2x. Find x.', '60°', d(90, 45, 120), '3x = 180.', True),
 q('The angles of a quadrilateral are x, 2x, 100° and 80°. Find x.', '60°', d(120, 45, 90), '3x = 180.', 60+120+180 == 360),
 q('An angle is 4 times its supplement. Find the angle.', '144°', d(36, 72, 135), '5 parts are 180°, so one part is 36°.', 144 == 4*36),
 q('The inside angles of a polygon add up to 900°. How many sides does it have?', '7', S(5, 6, 9), '900 ÷ 180 = 5, and 5 + 2.', 5*180 == 900),
 q('In a right-angled triangle, one acute angle is twice the other. Find the bigger one.', '60°', d(30, 45, 90), '3x = 90.', True),
 q('A clock shows 5:00. What is the smaller angle between its hands?', '150°', d(120, 125, 210), '5 spaces of 30°.', True),
],
'Hard': [
 q('Each inside angle of a regular polygon is 5 times its outside angle. How many sides does it have?', '12', S(10, 6, 5), ['Inside + outside = 180, so 6 parts are 180 and the outside angle is 30°.', '360 ÷ 30 = 12'], 150 == 5*30 and 360/30 == 12),
 q('In triangle ABC, AB = AC. D is on AC, and BD = BC = AD. Find angle A.', '36°', d(45, 30, 40), ['Let A = x. AD = BD, so angle ABD = x, and angle BDC = 2x (outside angle).', 'BD = BC, so angle C = 2x. AB = AC, so angle B = 2x too.', 'x + 2x + 2x = 180, so x = 36'], 5*36 == 180),
 q('Five angles of a hexagon are 100°, 110°, 120°, 130° and 140°. Find the sixth.', '120°', d(60, 100, 150), ['The sum for a hexagon is 720°.', '720 − 600 = 120'], 720-sum((100, 110, 120, 130, 140)) == 120),
 q('AB is parallel to CD. E is a point between them. Angle BAE = 40° and angle DCE = 65°, and they open towards E. Find angle AEC.', '105°', d(25, 75, 115), ['Draw a line through E, parallel to the two lines.', 'Alternate angles give 40° and 65°.', '40 + 65 = 105'], True),
 q('Can the inside angle of a regular polygon be 100°?', 'No, because 360 ÷ 80 is not a whole number.', ['Yes, it has 4.5 sides.', 'Yes, it is a pentagon.', 'No, because 100 is more than 90.'], ['The outside angle would be 80°.', '360 ÷ 80 = 4.5, and a polygon can\'t have half of a side.'], 360 % 80 != 0),
 q('The angles of a triangle are (x + 10)°, (2x − 30)° and (x + 20)°. What type of triangle is it?', 'scalene', ['equilateral', 'isosceles', 'right-angled'], ['4x = 180, so x = 45', 'The angles are 55°, 60° and 65°.', 'No two are equal, and none is 90°.'], 55+60+65 == 180),
 q('A regular pentagon and a square have a common side, and they are on <b>different</b> sides of it. They meet at a corner P. What is the angle outside them at P?', '162°', d(198, 18, 108), ['Inside the pentagon: 108°. Inside the square: 90°.', 'Round the point: 360 − 198 = 162'], 360-108-90 == 162),
 q('In an isosceles triangle, one angle is 40°. What can the biggest angle be?', '100° or 70°', ['100° only', '70° only', '140° or 40°'], ['If 40° is a base angle: 40, 40, 100.', 'If 40° is the top angle: 40, 70, 70.', 'The question didn\'t tell us which one. So give the two.'], True),
 q('The sum of all the inside angles and all the outside angles of a polygon is 1 800°. How many sides does it have?', '10', S(12, 8, 9), ['At each corner, inside + outside = 180°.', '1 800 ÷ 180 = 10'], 1800/180 == 10),
 q('What is the sum of the angles at the 5 points of a star (☆) that is drawn without lifting the pen?', '180°', d(360, 540, 108), ['In a regular star, each point is 36°.', '5 × 36 = 180. And it is true for every 5-pointed star of this type.'], 5*36 == 180),
 q('Two angles of a triangle are 47° and 86°. What is the angle between the <b>longest</b> side and the <b>shortest</b> side?', '47°', d(86, 133, 94), ['The third angle is 47°. So it is isosceles: the angles are 47°, 47° and 86°.', 'The longest side faces 86°. The other two are equal, and both are the shortest.', 'So the angle between the longest side and a shortest one is 47°.'], 180-47-86 == 47),
 q('How many right angles are equal to the sum of the inside angles of a polygon with n sides?', '2n − 4', ['n − 2', '2n', '4n − 2'], ['(n − 2) × 180° = (n − 2) × 2 × 90°', '2(n − 2) = 2n − 4. Check a square: 4.'], all((n-2)*180/90 == 2*n-4 for n in range(3, 20))),
 q('In a quadrilateral, each angle after the first is 20° more than the one before it. Find the smallest angle.', '60°', d(70, 90, 50), ['x + (x + 20) + (x + 40) + (x + 60) = 360', '4x = 240'], 60+80+100+120 == 360),
 q('Ben walks 10 m, turns 40° to the left, walks 10 m, turns 40° to the left, and continues. How far has he walked when he first returns to the beginning?', '90 m', ['40 m', '360 m', '100 m'], ['The turns must add up to 360°.', '360 ÷ 40 = 9 sides', '9 × 10 = 90 m'], 360/40*10 == 90),
 q('Two sides of a triangle are 5 cm and 9 cm. The third side is a whole number of cm. How many lengths can it have?', '9', S(13, 10, 4), ['It must be less than 5 + 9 = 14, and more than 9 − 5 = 4.', 'So from 5 to 13: 9 values.'], sum(4 < x < 14 for x in range(50)) == 9),
]}
