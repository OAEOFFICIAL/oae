r"""Length, weight and capacity. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, eq, ex, sec, steps, table, turn
from kit import S, SL, bdesc, body, fr, svg
NAME, OLD = 'Length, weight and capacity', 'length-weight-and-capacity'
TITLE = 'Length, weight and capacity: metres, kilograms and litres, with 45 questions'
DESC = bdesc('Measuring: metres, kilograms and litres, choosing a unit, changing units, reading a scale, and word problems')
LEAD = 'How long? How heavy? How much can it hold? Three questions, and three families of units: <b>metres</b>, <b>grams</b> and <b>litres</b>.'
NEXT = '<a href="/quizzes/study-notes/mathematics/shapes-and-symmetry/">Next: Shapes and symmetry</a>'
STYLE = ' for beginners'
HERO = '''<div class="play"><p>Fill the jug, and read it in two units.</p><svg viewBox="0 0 240 220" id="jg" aria-hidden="true"></svg><label class="sl" for="jm">Pour the water</label><input type="range" id="jm" min="0" max="2000" step="50" value="750"><p class="big2" id="jt" aria-live="polite"></p><p class="say" id="jw"></p></div>''' + SL + '''.top h1{font-size:clamp(2.2rem,10vw,4.8rem)}#jg{width:100%;max-width:280px;display:block;margin:10px auto 0}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),f=v=>String(v).replace(/(\\d)(?=(\\d{3})+$)/g,'$1\\u00a0');
const go=()=>{const v=+$('jm').value,Y=x=>200-x*.085;let h='<rect x="62" y="'+Y(v)+'" width="106" height="'+(200-Y(v))+'" fill="#8cc9ea"/>';for(let i=0;i<=2000;i+=250)h+='<path d="M62 '+Y(i)+'h'+(i%500?12:24)+'" stroke="#121712" stroke-width="2"/>'+(i%500?'':'<text x="54" y="'+(Y(i)+5)+'" font-family="Archivo,sans-serif" font-weight="700" font-size="13" text-anchor="end">'+f(i)+'</text>');
$('jg').innerHTML=h+'<path d="M62 14V200H168V14M168 60c44 0 44 90 0 90" fill="none" stroke="#121712" stroke-width="4" stroke-linejoin="round"/>';$('jt').textContent=f(v)+' ml = '+v/1000+(v===1000?' litre':' litres');$('jw').textContent=v===0?'It is empty.':v===250?'This is a quarter of a litre.':v===500?'This is half of a litre.':v===750?'This is three quarters of a litre.':v===1000?'Exactly 1 litre. It is also 1 000 ml.':v===1500?'One and a half litres, like a big bottle of water.':v===2000?'The jug is full: 2 litres.':'Divide the millilitres by 1\\u00a0000, and you will get litres.'};$('jm').oninput=go;go();
}</script>'''
RUL = svg('A ruler with a pencil from 0 to 7.5 centimetres', '<path d="M20 28H230l14 10-14 10H20z" fill="#ffc62b" stroke="#121712" stroke-width="2"/><rect class="fp" x="12" y="62" width="316" height="46"/>' + ''.join(f'<line class="fl" x1="{20+i*3:.1f}" y1="62" x2="{20+i*3:.1f}" y2="{78 if i % 10 == 0 else 73 if i % 5 == 0 else 68}" style="stroke-width:{1.6 if i % 10 == 0 else .8}"/>' for i in range(101)) + ''.join(f'<text style="font-size:13px" x="{20+i*30}" y="98">{i}</text>' for i in range(11)), t=118)
IDEAS = [('Length', [
 ('The units of length', 'The mother of this family is the <b>metre</b> (m). A tall door is about 2 metres.', table(['Unit', 'Use it for', 'Change'], [('millimetre (mm)', 'the thickness of a coin', '10 mm = 1 cm'), ('centimetre (cm)', 'a pencil, a book', '100 cm = 1 m'), ('metre (m)', 'a room, a field', '1 000 m = 1 km'), ('kilometre (km)', 'the road between two towns', '')]), 'A small secret: "<b>kilo</b>" means 1 000, "<b>centi</b>" means one hundredth, and "<b>milli</b>" means one thousandth. When you know these three words, you know all the families.', 'Which unit will you use for the distance from Kano to Lagos?', 'Kilometres'),
 ('Reading a ruler', 'Put the <b>0</b> of the ruler at the beginning of the thing. Don\'t start from 1, and don\'t start from the edge of the wood.', RUL, 'The pencil ends halfway between 7 and 8. So it is 7.5 cm long, which is 75 mm.', 'If the thing starts at 2 cm and ends at 9 cm, its length is 9 − 2 = 7 cm.', 'A nail starts at 3 cm on the ruler and ends at 8.5 cm. How long is it?', '8.5 − 3 = 5.5 cm'),
 ('Changing from one unit to another', 'From a <b>big</b> unit to a <b>small</b> unit, multiply. You need many small ones. From a <b>small</b> unit to a <b>big</b> unit, divide.', eq((r'3.2\text{ m} = 3.2 \times 100 = 320\text{ cm}', 'big to small'), (r'450\text{ cm} = 450 \div 100 = 4.5\text{ m}', 'small to big')), ex([('w', '5 km = 0.005 m'), ('r', '5 km = 5 000 m')]), 'Ask yourself, "Does my answer make sense?" A road of 5 km can\'t be shorter than a grain of rice!', 'Change 2.75 km to metres.', '2.75 × 1 000 = 2 750 m')]),
('Weight', [
 ('Grams and kilograms', 'One sachet of water, the 50 cl one, weighs about 500 <b>grams</b>. Two of them weigh about 1 <b>kilogram</b>.', table(['Unit', 'Use it for', 'Change'], [('gram (g)', 'salt, a letter, gold', '1 000 g = 1 kg'), ('kilogram (kg)', 'rice, a child, a goat', '1 000 kg = 1 tonne'), ('tonne (t)', 'a lorry, a ship', '')]), 'Scientists call it <b>mass</b>. In the market, we say weight.', 'Change 3.4 kg to grams.', '3.4 × 1 000 = 3 400 g'),
 ('Reading a scale', 'Before you read any scale, find the value of <b>one small space</b>.', steps([('Take two numbers that are near each other.', 'For example, 2 kg and 3 kg.'), ('Count the small spaces between them.', 'For example, 5 spaces.'), ('Divide.', '1 kg ÷ 5 = 0.2 kg. So each small line is 200 g.')]), 'So if the needle is 3 small lines after 2 kg, the weight is 2.6 kg.', 'Between 0 and 100 g there are 4 small spaces. What does one space mean?', '100 ÷ 4 = 25 g')]),
('Capacity', [
 ('Litres and millilitres', '<b>Capacity</b> is how much a container can hold. A big bottle of water holds 1.5 <b>litres</b>. A teaspoon holds about 5 <b>millilitres</b>.', eq((r'1\text{ litre} = 1000\text{ ml} = 100\text{ cl}', '')), 'So a 50 cl bottle is 500 ml, which is half of a litre.', 'How many millilitres are there in 2.25 litres?', '2 250 ml'),
 ('A beautiful friendship', 'For pure water, these three are friends:', eq((r'1\text{ litre} = 1\text{ kg} = 1000\text{ cm}^3', 'for water')), 'So a 20-litre keg of water weighs about 20 kg, without the keg. Oil is lighter than water, and honey is heavier.', 'A box is 20 cm long, 10 cm wide and 10 cm high. How many litres can it hold?', '20 × 10 × 10 = 2 000 cm³, which is 2 litres')]),
('Working with them', [
 ('Adding and subtracting', 'You can\'t add 2 kg and 300 g as 302. First make them <b>one unit</b>.', eq((r'4\text{ m }60\text{ cm} + 2\text{ m }75\text{ cm}', ''), (r'= 6\text{ m }135\text{ cm}', '135 cm is 1 m and 35 cm'), (r'= 7\text{ m }35\text{ cm}', '')), 'In subtraction, if there isn\'t enough, open one big unit:', eq((r'10\text{ km} - 3\text{ km }450\text{ m}', ''), (r'= 9\text{ km }1000\text{ m} - 3\text{ km }450\text{ m}', ''), (r'= 6\text{ km }550\text{ m}', '')), 'Add 1 kg 800 g and 700 g.', '1 kg 1 500 g = 2 kg 500 g'),
 ('Multiplying and dividing', 'Change to the small unit first. Then you have only whole numbers.', eq((r'1.2\text{ l} \div 150\text{ ml}', 'how many cups of 150 ml?'), (r'= 1200 \div 150 = 8', '8 cups')), 'A bag of 50 kg is shared into small bags of 2.5 kg. How many bags are there?', '500 ÷ 25 = 20'),
 ('Guess before you measure', 'A good guess is called an <b>estimate</b>. It protects you from silly answers. Keep these in your head:', table(['Thing', 'About'], [('the width of your small finger', '1 cm'), ('one long step of an adult', '1 m'), ('a loaf of bread', '500 g to 1 kg'), ('a bag of cement', '50 kg'), ('a cup', '250 ml')]), 'Somebody says that a school bag weighs 300 kg. What do you think?', 'It is not possible. It may be 3 kg. 300 kg is about six bags of cement!')])]
WORK = [
 ('Change 4 km 60 m to metres.', [eq((r'4 \times 1000 + 60 = 4060', 'not 460'))], '4 060 m'),
 ('Which is the longest: 2.5 m, 205 cm, or 2 450 mm?', ['Change all of them to cm.', '250 cm, 205 cm and 245 cm.'], '2.5 m'),
 ('A tailor has 12 m of cloth. She uses 3 pieces of 2 m 40 cm. What is left?', [eq((r'3 \times 2.4 = 7.2', 'metres'), (r'12 - 7.2 = 4.8', ''))], '4.8 m, which is 4 m 80 cm'),
 ('A basket with 20 equal oranges weighs 4.5 kg. The empty basket weighs 500 g. What is the weight of one orange?', [eq((r'4500 - 500 = 4000', 'grams, for the oranges only'), (r'4000 \div 20 = 200', ''))], '200 g'),
 ('A bottle of medicine holds 120 ml. A child takes 5 ml, 3 times a day. How many days will it last?', [eq((r'5 \times 3 = 15', 'ml in one day'), (r'120 \div 15 = 8', ''))], '8 days'),
 ('On a scale, there are 10 small spaces between 40 kg and 50 kg. The needle is 7 small lines after 40. What is the weight?', ['One space is 10 ÷ 10 = 1 kg.'], '47 kg'),
 ('A water tank is 50 cm long, 40 cm wide and 60 cm high. How many litres can it hold?', [eq((r'50 \times 40 \times 60 = 120000', 'cubic centimetres'), (r'120000 \div 1000 = 120', ''))], '120 litres'),
 ('A man plants trees along a straight road of 100 m, with 10 m between them, and a tree at each end. How many trees are there?', ['There are 100 ÷ 10 = 10 spaces.', 'The first tree has no space before it. So add 1.'], '11 trees')]
EX = len(WORK)
BODY = body(sec('Whose arm is it?', 'A long time ago, people measured with their bodies. "This cloth is five arms long." But the buyer had long arms, and the seller had short arms. So they quarrelled.', 'Finally, people agreed: let everybody in the world use <b>one</b> metre, <b>one</b> kilogram and <b>one</b> litre. Today, a metre in Aba is the same as a metre in China. That is why we can buy a bottle from one country and its cover from another, and they will fit!', turn('Measure your table with your hand. Then ask a small child to measure it. Will you get the same number?', 'No. The child will get a bigger number, because a small hand must be used more times. A smaller unit gives a bigger number.')), IDEAS, WORK,
 [('4 km 60 m = 460 m', 'It is 4 000 + 60 = {4 060} m.'), ('Dividing when you go from big to small', 'Big to small: {multiply}.'), ('Adding kg and g as they are', 'Use {one unit} first.'), ('Starting from 1 on a ruler', 'Start from {0}.'), ('Counting trees as spaces', 'Trees = spaces {+ 1}, if there is one at each end.'), ('Thinking that every small line means 1', 'Find the value of {one space} first.')],
 [('1 cm', '10 mm'), ('1 m', '100 cm = 1 000 mm'), ('1 km', '1 000 m'), ('1 kg', '1 000 g'), ('1 tonne', '1 000 kg'), ('1 litre', '1 000 ml = 100 cl = 1 000 cm³'), ('big to small', 'multiply'), ('small to big', 'divide'), ('kilo, centi, milli', 'thousand, hundredth, thousandth'), ('1 litre of water', 'weighs 1 kg')])
_q = asker(331)
def q(s, right, others, why, ok): return _q(s, right, others, why, bool(ok))
def U(u, *x): return [f'{i} {u}' for i in x]
def snail(w, u, d):
    h = n = 0
    while True:
        n += 1; h += u
        if h >= w: return n
        h -= d
LEVELS = {
'Easy': [
 q('How many centimetres make 1 metre?', '100', S(10, 1000, 60), '"Centi" means one hundredth.', True),
 q('How many grams make 1 kilogram?', '1 000', ['100', '10', '500'], '"Kilo" means 1 000.', True),
 q('How many millilitres make 1 litre?', '1 000', ['100', '10', '60'], '"Milli" means one thousandth.', True),
 q('How many millimetres make 1 centimetre?', '10', S(100, 1000, 12), 'Look at a ruler: there are 10 small spaces in each centimetre.', True),
 q('How many metres make 1 kilometre?', '1 000', ['100', '10 000', '60'], '"Kilo" means 1 000.', True),
 q('3 m is the same as', '300 cm', U('cm', 30, 3000, 0.03), '3 × 100.', True),
 q('Which unit is best for the distance from Lagos to Abuja?', 'kilometre', ['centimetre', 'gram', 'litre'], 'It is a very long distance.', True),
 q('Which unit is best for the weight of a bag of rice?', 'kilogram', ['gram', 'metre', 'millilitre'], 'A big bag is 50 kg.', True),
 q('5 cm is the same as', '50 mm', U('mm', 0.5, 500, 15), '5 × 10.', True),
 q('2 kg is the same as', '2 000 g', U('g', 200, 20, 1002), '2 × 1 000.', True),
 q('What fraction of a litre is 500 ml?', fr(1, 2), [fr(1, 5), fr(5, 100), fr(1, 4)], '500 out of 1 000.', True),
 q('What do we use to measure weight?', 'a scale', ['a ruler', 'a clock', 'a jug'], 'A ruler is for length, and a jug is for capacity.', True),
 q('Which one is the longest?', '1 m', ['90 cm', '950 mm', '0.5 m'], 'In cm, they are 100, 90, 95 and 50.', True),
 q('4 000 m is the same as', '4 km', U('km', 40, 400, 0.4), '4 000 ÷ 1 000.', True),
 q('How many grams are there in half a kilogram?', '500', S(50, 250, 5000), 'Half of 1 000.', True),
],
'Medium': [
 q('Change 2.35 m to centimetres.', '235 cm', U('cm', 23.5, 2350, 0.0235), '2.35 × 100.', round(2.35*100) == 235),
 q('Change 3 kg 40 g to grams.', '3 040 g', U('g', 340, '3 400', '30 040'), '3 000 + 40.', 3000+40 == 3040),
 q('A bottle had 1.5 litres of water. Ben drank 350 ml. How much is left?', '1 150 ml', U('ml', 1250, 850, 1185), '1 500 − 350.', 1500-350 == 1150),
 q('One tin weighs 750 g. What is the weight of 4 tins?', '3 kg', U('kg', 30, 2.8, 0.3), '4 × 750 = 3 000 g.', 4*750 == 3000),
 q('4 m 60 cm + 2 m 75 cm =', '7 m 35 cm', ['6 m 35 cm', '7 m 25 cm', '6 m 75 cm'], '460 + 275 = 735 cm.', 460+275 == 735),
 q('Change 0.08 km to metres.', '80 m', U('m', 8, 800, 0.8), '0.08 × 1 000.', round(.08*1000) == 80),
 q('Change 125 mm to centimetres.', '12.5 cm', U('cm', 1250, 1.25, 25), '125 ÷ 10.', 125/10 == 12.5),
 q('How many cups of 250 ml can you fill from 2 litres?', '8', S(4, 80, 125), '2 000 ÷ 250.', 2000/250 == 8),
 q('Change 2.4 tonnes to kilograms.', '2 400 kg', U('kg', 240, '24 000', 24), '2.4 × 1 000.', round(2.4*1000) == 2400),
 q('A rope of 6 m is cut into pieces of 40 cm. How many pieces are there?', '15', S(24, 6.4, 150), '600 ÷ 40.', 600/40 == 15),
 q('10 km − 3 km 450 m =', '6 km 550 m', ['7 km 550 m', '6 km 450 m', '7 km 450 m'], '10 000 − 3 450 = 6 550 m.', 10000-3450 == 6550),
 q('A small bottle holds 1 litre 200 ml. How much do 3 of them hold?', '3 litres 600 ml', ['3 litres 200 ml', '4 litres 200 ml', '6 litres 300 ml'], '3 × 1 200 = 3 600 ml.', 3*1200 == 3600),
 q('A box with 12 equal tins weighs 3.8 kg. The empty box weighs 200 g. What is the weight of one tin?', '300 g', U('g', 317, 360, 30), '3 800 − 200 = 3 600, and 3 600 ÷ 12 = 300.', (3800-200)/12 == 300),
 q('Which one is the heaviest?', '1.2 kg', ['1 050 g', '0.9 kg', '1 kg 150 g'], 'In grams: 1 200, 1 050, 900 and 1 150.', max(1200, 1050, 900, 1150) == 1200),
 q('One step of a girl is 75 cm. How far does she walk in 400 steps?', '300 m', U('m', 3000, 30, 475), '400 × 75 = 30 000 cm.', 400*75/100 == 300),
],
'Hard': [
 q('You have a 5-litre jug and a 3-litre jug. Fill the 5, and pour from it to fill the 3. Empty the 3, and pour what is left in the 5 into it. Fill the 5 again, and pour from it until the 3 is full. How much is left in the 5-litre jug?', '4 litres', ['2 litres', '3 litres', '1 litre'], ['After the first pouring, 2 litres are left in the 5. They go into the 3-litre jug.', 'So the 3-litre jug has space for only 1 litre.', '5 − 1 = 4. You measured 4 litres without a 4-litre jug!'], 5-(3-(5-3)) == 4),
 q('A snail is at the bottom of a wall 10 m high. In the day it climbs 3 m, and in the night it slides down 2 m. On which day will it reach the top?', 'day 8', ['day 10', 'day 7', 'day 9'], ['Each full day and night, it gains 1 m. After 7 nights, it is at 7 m.', 'On day 8, it climbs 3 m and reaches 10 m.', 'It doesn\'t slide any more, because it is at the top.'], snail(10, 3, 2) == 8),
 q('You have 9 balls that look the same, but one is heavier. You have a balance with two sides. What is the smallest number of weighings that will <b>always</b> find it?', '2', S(3, 4, 8), ['Put 3 on each side, and leave 3 on the table.', 'If one side goes down, the heavy ball is there. If they balance, it is on the table.', 'Now you have 3 balls. Weigh 1 against 1. So 2 weighings.'], 3**2 == 9),
 q('A man cuts a 12 m pole into pieces of 2 m. Each cut takes 5 minutes. How long will the work take?', '25 minutes', ['30 minutes', '60 minutes', '20 minutes'], ['12 ÷ 2 = 6 pieces', '6 pieces need only 5 cuts.', '5 × 5 = 25'], (12//2-1)*5 == 25),
 q('Trees are planted along <b>one</b> side of a 60 m road, 5 m from one another, with a tree at each end. How many trees are there?', '13', S(12, 11, 24), ['60 ÷ 5 = 12 spaces', 'One more tree than spaces: 13'], 60//5+1 == 13),
 q('A jar full of honey weighs 950 g. When it is half full, it weighs 600 g. What is the weight of the empty jar?', '250 g', U('g', 350, 300, 475), ['Half of the honey weighs 950 − 600 = 350 g.', 'So the full honey weighs 700 g.', '950 − 700 = 250'], 250+700 == 950 and 250+350 == 600),
 q('500 sheets of paper make a pile 5 cm high. How thick is one sheet?', '0.1 mm', U('mm', 0.01, 1, 10), ['5 cm = 50 mm', '50 ÷ 500 = 0.1'], 50/500 == .1),
 q('On a map, 1 cm means 5 km. Two towns are 3.6 cm apart on the map. How far apart are they?', '18 km', U('km', 8.6, 1.8, 180), ['3.6 × 5 = 18'], 3.6*5 == 18),
 q('A brick weighs 1 kg plus half of a brick. What is the weight of the brick?', '2 kg', U('kg', 1.5, 1, 3), ['Remove half of a brick from the two sides.', 'Then half of a brick is 1 kg.', 'So a whole brick is 2 kg. 1.5 kg is the trap.'], 2 == 1+2/2),
 q('A bad tap drops 1 ml of water every 2 seconds. How many litres will be lost in one day?', '43.2 litres', ['86.4 litres', '4.32 litres', '21.6 litres'], ['One day has 24 × 60 × 60 = 86 400 seconds.', '86 400 ÷ 2 = 43 200 ml', '43 200 ÷ 1 000 = 43.2'], 24*3600/2/1000 == 43.2),
 q('A lift can carry 600 kg. 8 people of 65 kg each are inside. How many bags of 20 kg can enter with them?', '4', S(5, 3, 30), ['8 × 65 = 520', '600 − 520 = 80', '80 ÷ 20 = 4'], (600-8*65)//20 == 4),
 q('You have three weights: 1 kg, 3 kg and 9 kg. You may put them on <b>both</b> sides of a balance. How many different whole-number weights, from 1 kg, can you measure?', '13', S(7, 3, 12), ['For 2 kg: put the 3 on one side, and the 1 beside the thing. 3 − 1 = 2.', 'For 5 kg: 9 − 3 − 1. In this way, you can make every number from 1 to 13.', '1 + 3 + 9 = 13 is the highest.'], {abs(a+3*b+9*c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)}-{0} == set(range(1, 14))),
 q(f'A drum is {fr(1, 4)} full of oil. When 25 litres are added, it is {fr(2, 3)} full. How much can it hold?', '60 litres', ['75 litres', '100 litres', '50 litres'], [f'{fr(2, 3)} − {fr(1, 4)} = {fr(5, 12)}', f'{fr(5, 12)} of the drum is 25 litres. So {fr(1, 12)} is 5 litres.', '12 × 5 = 60'], 60*2/3-60/4 == 25),
 q('A train that is 200 m long crosses a bridge of 400 m. It moves at 20 m every second. How long does it take to cross <b>completely</b>?', '30 seconds', ['20 seconds', '10 seconds', '40 seconds'], ['It has finished only when its last part leaves the bridge.', 'So the front must travel 400 + 200 = 600 m.', '600 ÷ 20 = 30'], 600/20 == 30),
 q('A fish tank is 50 cm long, 40 cm wide and 30 cm high. It is filled to 5 cm from the top. How many litres of water are in it?', '50 litres', ['60 litres', '10 litres', '500 litres'], ['The water is 30 − 5 = 25 cm deep.', '50 × 40 × 25 = 50 000 cm³', '50 000 ÷ 1 000 = 50. If you forget the 5 cm, you get 60.'], 50*40*25/1000 == 50),
]}
