r"""Money and change. Edit the words here, then run: python3 tools/build_notes.py"""
from __main__ import asker, eq, ex, sec, steps, table, turn
from kit import S, SL, bdesc, body, svg
NAME, OLD = 'Money and change', 'money-and-change'
TITLE = 'Money and change: naira and kobo, bills, profit and best buys, with 45 questions'
DESC = bdesc('Money: naira and kobo, adding prices, giving change, bills, unit price, profit and loss, and saving')
LEAD = 'If you can count money well, nobody can cheat you in the market. And if you sell, you will not cheat yourself. This is mathematics that will <b>pay you back</b> every day.'
NEXT = '<a href="/quizzes/study-notes/mathematics/telling-the-time/">Next: Telling the time</a>'
STYLE = ' for beginners'
HERO = '''<div class="play"><p>You are the seller. Give your customer the correct change. Tap the notes.</p><p class="big2" id="cq"></p><div class="sw" id="cn"></div><p class="big2" id="cv" aria-live="polite"></p><p class="say" id="cs"></p><div class="sw"><button type="button" id="cu">Take back the last note</button><button type="button" class="go1" id="cx">Next customer</button></div></div>''' + SL + '''.top h1{font-size:clamp(2.3rem,10.6vw,5rem)}#cn button{border-color:#b88608;background:#fff7dd;color:var(--ink);min-width:78px}</style>'''
SCRIPT = '''<script>{
const $=i=>document.getElementById(i),f=v=>'\\u20a6'+String(v).replace(/(\\d)(?=(\\d{3})+$)/g,'$1\\u00a0'),N=[500,200,100,50,20,10],L=[[1000,650],[500,320],[1000,780],[2000,1430],[1000,490],[500,160],[2000,1610]];let k=0,g=[];
const show=()=>{const[p,c]=L[k],d=p-c,t=g.reduce((a,b)=>a+b,0);$('cq').textContent='Price '+f(c)+'. He pays '+f(p)+'.';$('cv').textContent='Your change: '+f(t);$('cs').textContent=!g.length?'How much must you give back?':t===d?'Correct! '+f(c)+' + '+f(t)+' = '+f(p)+'. You used '+g.length+(g.length===1?' note.':' notes.'):t<d?'Not yet. Count up from the price: you are now at '+f(c+t)+'.':'That is too much! You are losing money. Take back a note.'};
N.forEach(n=>{const b=document.createElement('button');b.type='button';b.textContent=f(n);b.onclick=()=>{g.push(n);show()};$('cn').append(b)});$('cu').onclick=()=>{g.pop();show()};$('cx').onclick=()=>{k=(k+1)%L.length;g=[];show()};show();
}</script>'''
IDEAS = [('Knowing your money', [
 ('Naira and kobo', 'In Nigeria, we use <b>naira</b> (₦) and <b>kobo</b> (k).', eq((r'\N1 = 100 \text{ kobo}', '')), 'So ₦3.50 means 3 naira and 50 kobo. The two places after the point are for kobo. 5 kobo is ₦0.05, and not ₦0.5.', table(['Kobo', 'Naira'], [('50k', '₦0.50'), ('100k', '₦1.00'), ('275k', '₦2.75')]), 'Write 640 kobo in naira.', '640 ÷ 100 = ₦6.40'),
 ('The notes', 'These are the naira notes: ₦5, ₦10, ₦20, ₦50, ₦100, ₦200, ₦500 and ₦1 000.', 'To count a bundle quickly, put the <b>same notes together</b>, and begin from the biggest.', table(['Notes', 'Value'], [('3 notes of ₦1 000', '₦3 000'), ('2 notes of ₦500', '₦1 000'), ('4 notes of ₦200', '₦800'), ('{Total}', '{₦4 800}')]), 'You have 2 notes of ₦500, 3 notes of ₦100 and 1 note of ₦50. How much do you have?', '1 000 + 300 + 50 = ₦1 350'),
 ('The fewest notes', 'How can you pay ₦780 with the smallest number of notes? Always use the <b>biggest</b> note that can enter.', eq((r'780 - 500 = 280', ''), (r'280 - 200 = 80', ''), (r'80 = 50 + 20 + 10', 'so 5 notes: 500, 200, 50, 20 and 10')), 'What are the fewest notes for ₦1 300?', '1 000 + 200 + 100: 3 notes')]),
('Buying', [
 ('The bill', 'A bill is a table. For each item, multiply the price by how many you want. Then add.', table(['Item', 'Price', 'How many', 'Cost'], [('Exercise book', '₦250', '4', '₦1 000'), ('Pen', '₦150', '3', '₦450'), ('Ruler', '₦200', '1', '₦200'), ('{Total}', '', '', '{₦1 650}')]), 'Write the kobo and the naira in straight lines, so that you don\'t add wrongly.', 'Find the cost of 2 loaves at ₦1 200 each, and 6 eggs at ₦200 each.', '2 400 + 1 200 = ₦3 600'),
 ('Giving change', 'The change is <b>money paid − price</b>. But good sellers don\'t subtract. They <b>count up</b> from the price.', 'The price is ₦730, and the customer pays ₦1 000:', eq((r'730 + 20 = 750', 'give ₦20'), (r'750 + 50 = 800', 'give ₦50'), (r'800 + 200 = 1000', 'give ₦200')), 'The change is 20 + 50 + 200 = ₦270. And the customer sees that it is correct.', 'The price is ₦365, and you pay ₦500. What is your change?', '365 + 5 + 30 + 100 = 500. So {₦135}.'),
 ('The price of one', 'If 5 oranges cost ₦750, how much will 8 cost? First find the price of <b>one</b>. Then multiply.', eq((r'750 \div 5 = 150', 'one orange'), (r'150 \times 8 = 1200', '')), 'This simple method is called the <b>unitary</b> method. You will use it even in the university.', '3 pens cost ₦450. How much will 7 pens cost?', '₦150 × 7 = ₦1 050'),
 ('Which one is the better buy?', 'A small bag of sugar is 500 g for ₦900. A big bag is 1 kg for ₦1 700. Which one is cheaper? Don\'t look at the price only. Compare the <b>same size</b>.', eq((r'500\text{ g}: \N900 \so 1\text{ kg} = \N1800', ''), (r'\text{the big bag}: 1\text{ kg} = \N1700', 'so it is cheaper for each kilogram')), 'But buy the big one only if you will really use it!', '6 eggs cost ₦1 260, and 10 eggs cost ₦2 000. Which one is the better buy?', '₦210 and ₦200 for each egg. So the 10 eggs.')]),
('Selling and keeping', [
 ('Profit and loss', 'The <b>cost price</b> is what you paid. The <b>selling price</b> is what you sold it for.', table(['If', 'You have'], [('selling price is bigger', 'a {profit} = selling price − cost price'), ('cost price is bigger', 'a {loss} = cost price − selling price')]), 'Be careful: add the transport and the nylon bags to your cost. Many traders forget them, and they think that they are making a profit.', 'A woman buys a basket of tomatoes for ₦18 000 and pays ₦1 500 for transport. She sells everything for ₦24 000. What is her profit?', '24 000 − 19 500 = ₦4 500'),
 ('Buying many, selling one by one', 'A trader buys a crate of 30 eggs for ₦5 100. She sells each egg for ₦200. What is her profit?', eq((r'30 \times 200 = 6000', 'she sells all'), (r'6000 - 5100 = 900', '')), 'You can also find it for one egg: 5 100 ÷ 30 = ₦170. So ₦30 on each egg, and 30 × 30 = ₦900. The two ways agree.', 'If 4 eggs break, how much profit will she make?', '26 × 200 = 5 200. So only ₦100.'),
 ('Sharing money', 'Sharing equally is easy: divide. But sometimes one person must get more.', 'Share ₦900 between Ada and Bola. Ada must get twice as much as Bola.', svg('Ada has two boxes and Bola has one box', '<rect class="fs" x="70" y="12" width="110" height="34"/><rect class="fs" x="180" y="12" width="110" height="34"/><rect class="fs" x="70" y="60" width="110" height="34"/><text x="36" y="35">Ada</text><text x="36" y="83">Bola</text><text x="125" y="34">₦300</text><text x="235" y="34">₦300</text><text x="125" y="82">₦300</text>', t=106), 'Draw boxes. Ada has 2 boxes, and Bola has 1. So 3 boxes are ₦900, and one box is ₦300. Ada gets ₦600, and Bola gets ₦300.', 'Share ₦2 000 so that Chi gets three times as much as Dan.', '4 boxes, ₦500 each. Chi: ₦1 500. Dan: ₦500.'),
 ('A budget', 'A <b>budget</b> is a plan for your money <b>before</b> you spend it. Write what will come in. Write what will go out. What is left is your saving.', table(['Plan for one week', ''], [('Money that comes in', '₦5 000'), ('Transport', '− ₦2 000'), ('Food', '− ₦1 800'), ('Data', '− ₦500'), ('{Left to save}', '{₦700}')]), 'If you save ₦700 every week, in 52 weeks you will have ₦36 400. Small money grows when you don\'t touch it.', 'You save ₦250 every day. How many days will it take to buy shoes for ₦6 000?', '6 000 ÷ 250 = 24 days')])]
WORK = [
 ('Write ₦7 and 5 kobo with a point.', ['5 kobo is 5 hundredths of a naira.', 'So there is a 0 before the 5.'], '₦7.05'),
 ('Tola buys 3 notebooks at ₦350 each and 2 pens at ₦120 each. She pays with two ₦1 000 notes. Find her change.', [eq((r'3 \times 350 + 2 \times 120 = 1050 + 240 = 1290', ''), (r'2000 - 1290 = 710', ''))], '₦710'),
 ('What are the fewest notes that can make ₦2 680?', ['1 000 + 1 000 + 500 = 2 500', 'The remaining 180 = 100 + 50 + 20 + 10'], '7 notes'),
 ('A dozen cups (12) cost ₦5 400. How much will 5 cups cost?', [eq((r'5400 \div 12 = 450', 'one cup'), (r'5 \times 450 = 2250', ''))], '₦2 250'),
 ('A man buys 20 shirts for ₦60 000. He sells 15 of them at ₦4 000 each, and the rest at ₦2 500 each. Find his profit.', [eq((r'15 \times 4000 = 60000', ''), (r'5 \times 2500 = 12500', ''), (r'72500 - 60000 = 12500', ''))], '₦12 500'),
 ('A phone costs ₦85 000. Amaka pays ₦25 000 now, and the rest in 5 equal months. How much will she pay each month?', [eq((r'85000 - 25000 = 60000', ''), (r'60000 \div 5 = 12000', ''))], '₦12 000'),
 ('Ike has ₦400 more than Joy. Together, they have ₦3 000. How much does each one have?', ['Remove the extra ₦400. Then the two are equal.', eq((r'3000 - 400 = 2600', ''), (r'2600 \div 2 = 1300', 'this is Joy'), (r'1300 + 400 = 1700', 'this is Ike'))], 'Ike has ₦1 700, and Joy has ₦1 300'),
 ('Milk A is 400 g for ₦2 400. Milk B is 900 g for ₦5 040. Which one is the better buy?', ['Find the price of 100 g.', eq((r'A: 2400 \div 4 = 600', ''), (r'B: 5040 \div 9 = 560', ''))], 'Milk B')]
EX = len(WORK)
NT = [1000, 500, 200, 100, 50, 20, 10, 5]
def few(v):
    n = 0
    for x in NT: n += v//x; v %= x
    return n
assert few(2680) == 7 and few(780) == 5 and few(1300) == 3
BODY = body(sec('The change that was not complete', 'Mama Nkechi sent her son to buy bread for ₦1 200. She gave him ₦2 000. He came back with bread and ₦700. "Did you count your change?" she asked. He said, "No, the seller was in a hurry."', 'He lost ₦100. It is not much. But if it happens every day for one year, it is ₦36 500. Counting takes five seconds. So stand there, and <b>count</b>.', turn('How much change should he have brought home?', '2 000 − 1 200 = ₦800')), IDEAS, WORK,
 [('₦5 and 5 kobo = ₦5.5', 'It is {₦5.05}.'), ('Choosing the better buy by looking at the price only', 'Compare the same {size}.'), ('Forgetting the transport in the cost', 'Add {every} cost before you find the profit.'), ('Dividing the total by 2 when one person has more', 'Remove the {extra} first.'), ('Adding naira and kobo together', 'Change them to {one unit} first.'), ('Not checking your change', '{Count up} from the price.')],
 [('₦1', '100 kobo'), ('change', 'money paid − price'), ('easy way to give change', 'count up from the price'), ('fewest notes', 'biggest note first'), ('price of many', 'price of one × how many'), ('price of one', 'total ÷ how many'), ('profit', 'selling price − cost price'), ('loss', 'cost price − selling price'), ('better buy', 'compare 1 kg, or 100 g, or 1 piece'), ('saving', 'money in − money out')])
_q = asker(329)
def q(s, right, others, why, ok): return _q(s, right, others, why, bool(ok))
def N(*x): return ['₦' + (f'{i:,}'.replace(',', ' ') if isinstance(i, int) else i) for i in x]
LEVELS = {
'Easy': [
 q('How many kobo make ₦1?', '100', S(10, 50, 1000), '₦1 = 100k.', True),
 q('You have two ₦200 notes and one ₦50 note. How much do you have?', '₦450', N(250, 400, 500), '200 + 200 + 50.', 2*200+50 == 450),
 q('You buy a drink for ₦320 and pay ₦500. What is your change?', '₦180', N(220, 820, 280), '500 − 320.', 500-320 == 180),
 q('How many ₦50 notes make ₦500?', '10', S(5, 50, 100), '500 ÷ 50.', 500/50 == 10),
 q('A pencil costs ₦80. How much do 3 pencils cost?', '₦240', N(83, 160, 380), '3 × 80.', 3*80 == 240),
 q('₦150 + ₦275 =', '₦425', N(325, 415, 525), '150 + 275.', 150+275 == 425),
 q('Write 250 kobo in naira.', '₦2.50', N('25', '0.25', '250'), '250 ÷ 100.', True),
 q('Four children share ₦1 000 equally. How much does each one get?', '₦250', N(200, 400, 996), '1 000 ÷ 4.', 1000/4 == 250),
 q('You buy a toy for ₦300 and sell it for ₦350. What happened?', 'a profit of ₦50', ['a loss of ₦50', 'a profit of ₦650', 'no profit and no loss'], 'You sold it for more than you paid.', True),
 q('What is the smallest number of notes that can make ₦700?', '2', S(3, 7, 1), '₦500 and ₦200.', few(700) == 2),
 q('A man bought a bag for ₦900 and sold it for ₦750. How much did he lose?', '₦150', N(250, 1650, 100), '900 − 750.', 900-750 == 150),
 q('You save ₦200 every day. How much will you have after 7 days?', '₦1 400', N(207, 1200, 2700), '7 × 200.', 7*200 == 1400),
 q('5 oranges cost ₦250. How much is one orange?', '₦50', N(245, 1250, 25), '250 ÷ 5.', 250/5 == 50),
 q('A loaf costs ₦1 200, and you have ₦950. How much more do you need?', '₦250', N(350, 2150, 150), '1 200 − 950.', 1200-950 == 250),
 q('Which one is <b>not</b> a naira note?', '₦300', N(20, 200, 500), 'The notes are ₦5, ₦10, ₦20, ₦50, ₦100, ₦200, ₦500 and ₦1 000.', 300 not in NT),
],
'Medium': [
 q('Find the cost of 3 pens at ₦150 each and 2 books at ₦220 each.', '₦890', N(370, 960, 740), '450 + 440.', 3*150+2*220 == 890),
 q('Kemi buys 3 cakes at ₦450 each. She pays with ₦2 000. What is her change?', '₦650', N(1550, 1350, 750), '2 000 − 1 350.', 2000-1350 == 650),
 q('6 pens cost ₦720. How much will 10 pens cost?', '₦1 200', N(1120, 7200, 1440), 'One pen costs ₦120.', 720/6*10 == 1200),
 q('Which bag of beans is the best buy?', '1 kg for ₦1 500', ['500 g for ₦800', '2 kg for ₦3 100', '250 g for ₦420'], 'For 1 kg, they cost ₦1 500, ₦1 600, ₦1 550 and ₦1 680.', min(1500, 1600, 1550, 1680) == 1500),
 q('A trader buys a crate of 30 eggs for ₦5 400. She sells each egg for ₦200. What is her profit?', '₦600', N(6000, 5200, 20), '6 000 − 5 400.', 30*200-5400 == 600),
 q('What is the smallest number of notes that can make ₦1 870?', '6', S(5, 7, 8), '1 000, 500, 200, 100, 50 and 20.', few(1870) == 6),
 q('Bola has ₦350 more than Ada. Together, they have ₦1 650. How much does Ada have?', '₦650', N(1300, 1000, 825), '(1 650 − 350) ÷ 2.', 650+1000 == 1650),
 q('A worker earns ₦12 000. She spends ₦4 500 on food and ₦2 800 on transport. How much is left?', '₦4 700', N(7300, 5700, 4300), '12 000 − 7 300.', 12000-4500-2800 == 4700),
 q('Musa saves one quarter of ₦6 000. How much does he <b>spend</b>?', '₦4 500', N(1500, 2000, 5975), 'He saves ₦1 500, and spends the rest.', 6000-1500 == 4500),
 q('A student pays ₦300 to go to school and ₦300 to come back. How much does she spend in 5 days?', '₦3 000', N(1500, 600, 3500), '5 × 600.', 5*600 == 3000),
 q('12 biscuits cost ₦1 500. They are sold at ₦150 each. What is the total profit?', '₦300', N(1800, 25, 1350), '12 × 150 = 1 800, and 1 800 − 1 500 = 300.', 12*150-1500 == 300),
 q('₦4 500 is shared between two sisters. The elder one gets twice as much as the younger one. How much does the elder one get?', '₦3 000', N(1500, 2250, 9000), '3 boxes, ₦1 500 each.', 4500/3*2 == 3000),
 q('A dozen exercise books cost ₦1 800. How much do 5 of them cost?', '₦750', N(900, 360, 9000), '1 800 ÷ 12 = 150.', 1800/12*5 == 750),
 q('A sweet costs 45 kobo. How much will 20 sweets cost?', '₦9', N(90, 900, '0.90'), '20 × 45 = 900 kobo.', 20*45 == 900),
 q('A phone costs ₦48 000. Uche pays ₦15 000 now, and the rest in 6 equal months. How much will he pay each month?', '₦5 500', N(8000, 33000, 5000), '33 000 ÷ 6.', 33000/6 == 5500),
],
'Hard': [
 q('A bag and a book cost ₦1 100 together. The bag costs ₦1 000 <b>more than</b> the book. How much is the book?', '₦50', N(100, 1000, 550), ['If the book is ₦100, the bag is ₦1 100, and together they are ₦1 200. Wrong!', 'Remove the extra ₦1 000. What is left, ₦100, is two books.', 'So one book is ₦50, and the bag is ₦1 050.'], 50+1050 == 1100),
 q('A man has 20 notes. Some are ₦100 and the others are ₦200. Altogether, he has ₦3 200. How many ₦200 notes does he have?', '12', S(8, 16, 10), ['Imagine that all the 20 are ₦100. He would have ₦2 000.', 'But he has ₦1 200 more, and each ₦200 note brings ₦100 more.', '1 200 ÷ 100 = 12'], 12*200+8*100 == 3200),
 q('A shop says, "Buy 3 and pay for only 2." One soap costs ₦400. How much will 10 soaps cost?', '₦2 800', N(4000, 2667, 2400), ['10 soaps are 3 groups of three, and 1 more.', 'You pay for 3 × 2 + 1 = 7.', '7 × 400 = 2 800'], (10//3*2+10 % 3)*400 == 2800),
 q('A man buys a goat for ₦30 000 and sells it for ₦40 000. He buys it back for ₦50 000, and sells it again for ₦60 000. How much profit did he make?', '₦20 000', N(10000, 30000, 0), ['Look at them as two different deals.', '40 000 − 30 000 = 10 000, and 60 000 − 50 000 = 10 000', 'Or: 100 000 came in, and 80 000 went out.'], 40+60-30-50 == 20),
 q('In how many ways can you make ₦200 with ₦50 and ₦100 notes only?', '3', S(2, 4, 5), ['Two ₦100 notes', 'One ₦100 note and two ₦50 notes', 'Four ₦50 notes'], sum((200-100*a) % 50 == 0 for a in range(3)) == 3),
 q('3 pens and 2 books cost ₦900. 2 pens and 3 books cost ₦1 100. How much do <b>one pen and one book</b> cost together?', '₦400', N(200, 500, 2000), ['Add the two: 5 pens and 5 books cost ₦2 000.', 'So 1 pen and 1 book cost ₦400.', 'You don\'t need the price of each one.'], 2000/5 == 400),
 q('A trader buys 30 eggs for ₦4 800, and 6 of them break. At what price must she sell each of the others to make a profit of ₦1 200?', '₦250', N(200, 160, 300), ['She needs 4 800 + 1 200 = ₦6 000.', 'She has only 24 eggs.', '6 000 ÷ 24 = 250'], 6000/24 == 250),
 q('A seller gets ₦600 for a cup, and his profit is one fifth of the cost price. What was the cost price?', '₦500', N(480, 720, 400), ['The cost is 5 boxes, and the profit is 1 box. So ₦600 is 6 boxes.', 'One box is ₦100, and 5 boxes are ₦500.', '₦480 is for a person who took one fifth of the selling price.'], 500+100 == 600),
 q('A taxi charges ₦500 to start, and then ₦150 for each kilometre. A man paid ₦2 000. How far did he go?', '10 km', ['13 km', '4 km', '12 km'], ['Remove the ₦500 first: ₦1 500 remains.', '1 500 ÷ 150 = 10'], 500+150*10 == 2000),
 q('If Ali gives ₦200 to Ben, they will have the same amount. How much more than Ben does Ali have now?', '₦400', N(200, 100, 600), ['Ali goes down by 200, and Ben goes up by 200.', 'So the gap between them was 400.', 'Try it: 1 000 and 600. After the gift, 800 and 800.'], 1000-200 == 600+200),
 q('The price of a ₦1 000 cap goes up by one tenth. Later, the new price comes down by one tenth. What is the price now?', '₦990', N(1000, 1010, 900), ['Up: 1 000 + 100 = 1 100', 'One tenth of 1 100 is 110, and not 100.', '1 100 − 110 = 990'], 1100-110 == 990),
 q('You save ₦1 on day 1, ₦2 on day 2, ₦4 on day 3, and you double it every day. How much will you have altogether after 10 days?', '₦1 023', N(512, 1024, 55), ['On day 10 you save ₦512.', 'The total is always 1 less than the next one: 1 024 − 1', 'Check with 3 days: 1 + 2 + 4 = 7, and the next one is 8.'], sum(2**i for i in range(10)) == 1023),
 q('You have many ₦50 notes and many ₦20 notes, and no others. What is the smallest number of notes that can make ₦170?', '4', S(5, 7, 3), ['Use as many ₦50 notes as you can: 3 make 150, and one ₦20 completes it.', 'With 3 notes, the highest is ₦150.'], min(a+b for a in range(4) for b in range(9) if 50*a+20*b == 170) == 4),
 q('A boy buys oranges at 5 for ₦300, and sells them at 4 for ₦300. How many must he sell to make a profit of ₦900?', '60', S(15, 12, 45), ['He buys one for ₦60 and sells it for ₦75.', 'So he makes ₦15 on each one.', '900 ÷ 15 = 60'], 900/(300/4-300/5) == 60),
 q('You have only ₦200 notes and ₦500 notes. Which of these amounts can you <b>not</b> pay exactly?', '₦300', N(700, 900, 1100), ['700 = 500 + 200', '900 = 500 + 200 + 200, and 1 100 = 500 + 200 + 200 + 200', 'For ₦300, one ₦200 leaves ₦100, and a ₦500 is too much.'], not any(200*a+500*b == 300 for a in range(3) for b in range(2)) and all(any(200*a+500*b == v for a in range(9) for b in range(3)) for v in (700, 900, 1100))),
]}
