"""The Mathematics notes home page: every topic from counting to PhD level, and the ones that are ready.
To open a topic, write its page name beside it: ('Time', 'time')."""
from shell import page, e
# (id, stage, who it is for, [(group, [topic or (topic, page name)])])
STAGES = [
 ('beginner', 'Beginner', 'For a child, or for anybody who wants to start again from zero.', [('', [('Counting and place value', 'counting-and-place-value'), ('The four operations', 'the-four-operations'), ('Factors, multiples and primes', 'factors-multiples-and-primes'), ('Fractions from zero', 'fractions-from-zero'), ('Decimals from zero', 'decimals-from-zero'), ('Money and change', 'money-and-change'), ('Telling the time', 'telling-the-time'), ('Length, weight and capacity', 'length-weight-and-capacity'), ('Shapes and symmetry', 'shapes-and-symmetry'), ('Perimeter and area from zero', 'perimeter-and-area-from-zero'), ('Pictures and simple charts', 'pictures-and-simple-charts'), ('Word problems', 'word-problems')])]),
 ('junior', 'Junior secondary', 'JSS 1 to JSS 3, and the Basic Education exam.', [('', [('Directed numbers', 'directed-numbers'), ('Estimating and rounding', 'estimating-and-rounding'), ('Ratio, rate and percentage from zero', 'ratio-rate-and-percentage-from-zero'), ('Simple interest, discount and bills', 'simple-interest-discount-and-bills'), ('Algebra from zero', 'algebra-from-zero'), ('Simple equations', 'simple-equations'), ('Word problems that become equations', 'word-problems-that-become-equations'), ('Graphs of straight lines', 'graphs-of-straight-lines'), ('Angles and plane shapes', 'angles-and-plane-shapes'), ('Construction with ruler and compasses', 'construction-with-ruler-and-compasses'), ('Solid shapes', 'solid-shapes'), ('Pythagoras from zero', 'pythagoras-from-zero'), ('Base two', 'base-two'), ('Collecting data', 'collecting-data'), ('Chance', 'chance')])]),
 ('jamb', 'JAMB, WAEC and NECO', 'The 23 topics in the 2027 JAMB syllabus.', [
  ('Number and numeration', [('Number bases', 'number-bases'), ('Fractions, percentages and business maths', 'fractions-and-percentages'), ('Indices, logarithms and surds', 'indices-logarithms-and-surds'), ('Sets', 'sets')]),
  ('Algebra', [('Polynomials', 'polynomials'), ('Variation', 'variation'), ('Inequalities', 'inequalities'), ('Progression: A.P. and G.P.', 'progression'), ('Binary operations', 'binary-operations'), ('Matrices and determinants', 'matrices-and-determinants')]),
  ('Geometry and trigonometry', [('Angles, polygons and circles', 'angles-polygons-and-circles'), ('Mensuration', 'mensuration'), ('Loci', 'loci'), ('Coordinate geometry', 'coordinate-geometry'), ('Trigonometry', 'trigonometry')]),
  ('Calculus', [('Differentiation', 'differentiation'), ('Uses of differentiation', 'uses-of-differentiation'), ('Integration', 'integration')]),
  ('Statistics', [('Charts and tables', 'charts-and-tables'), ('Mean, median and mode', 'mean-median-and-mode'), ('Range, variance and standard deviation', 'range-variance-and-standard-deviation'), ('Permutation and combination', 'permutation-and-combination'), ('Probability', 'probability')])]),
 ('further', 'Further Mathematics', 'For WAEC and NECO Further Mathematics, and a strong start for university.', [
  ('Pure mathematics', [('Logic and truth tables', 'logic-and-truth-tables'), ('Functions', 'functions'), ('Rational functions and partial fractions', 'rational-functions-and-partial-fractions'), ('The binomial theorem', 'the-binomial-theorem'), ('Sequences, series and recurrence', 'sequences-series-and-recurrence'), ('Linear transformations', 'linear-transformations'), ('Compound and multiple angles', 'compound-and-multiple-angles'), ('Trigonometric equations', 'trigonometric-equations'), ('Circles and parabolas', 'circles-and-parabolas'), ('More differentiation', 'more-differentiation'), ('More integration', 'more-integration')]),
  ('Statistics, vectors and mechanics', [('Correlation', 'correlation'), ('Binomial and Poisson distributions', 'binomial-and-poisson-distributions'), ('Vectors', 'vectors'), ('Forces and friction', 'forces-and-friction'), ('Motion, momentum and projectiles', 'motion-momentum-and-projectiles')])]),
 ('university', 'University: 100 and 200 level', 'For Mathematics, Statistics, Engineering, Computing and the sciences.', [
  ('100 level', ['Real numbers and mathematical induction', 'Complex numbers', 'Limits and continuity', 'Derivatives and curve sketching', 'Techniques of integration', 'Vectors, geometry and dynamics']),
  ('200 level', ['Sets, logic and proof', 'Linear algebra', 'Calculus with many variables', 'Ordinary differential equations', 'Real analysis I', 'Vector analysis', 'Numerical analysis', 'Probability and distributions'])]),
 ('degree', 'University: 300 and 400 level', 'For students who are completing a degree in Mathematics or Statistics.', [
  ('Pure mathematics', ['Groups and rings', 'Real analysis II', 'Complex analysis', 'Metric spaces', 'General topology', 'Measure and the Lebesgue integral', 'Functional analysis', 'Number theory', 'Discrete mathematics and graph theory', 'Differential geometry']),
  ('Applied mathematics and statistics', ['Partial differential equations', 'Mathematical methods', 'Tensor analysis', 'Mathematical modelling', 'Optimisation and operations research', 'Analytical dynamics', 'Fluid mechanics', 'Statistical inference', 'Stochastic processes'])]),
 ('phd', 'Masters and PhD', 'The big fields where mathematicians do research today.', [
  ('Algebra, numbers and logic', ['Commutative algebra', 'Galois theory', 'Representation theory', 'Homological algebra', 'Category theory', 'Algebraic number theory', 'Analytic number theory', 'Mathematical logic and set theory']),
  ('Analysis', ['Advanced measure theory', 'Operator theory', 'Banach and Hilbert spaces', 'Harmonic analysis', 'Distributions and Sobolev spaces', 'Fixed point theory', 'Several complex variables', 'Dynamical systems and ergodic theory']),
  ('Geometry and topology', ['Algebraic topology', 'Differential topology', 'Riemannian geometry', 'Lie groups and Lie algebras', 'Algebraic geometry']),
  ('Applied and computational', ['Theory of partial differential equations', 'Numerical methods for differential equations', 'Control and optimal transport', 'Measure-theoretic probability', 'Stochastic calculus and finance', 'Mathematical biology', 'Coding theory and cryptography', 'Mathematics of machine learning'])])]
TXT = {'sub': 'mathematics', 'name': 'Mathematics', 'log': 'maths', 'ex': 'worked examples',
 'lead': 'A ladder from counting 1, 2, 3 up to PhD level. {n} topics are ready, and we are writing the others step by step. Each note has worked examples and questions in three steps: <b>Easy, Medium and Hard</b>.',
 'how': '''<p>The school topics follow the Nigerian curriculum and the JAMB and WAEC syllabuses. The university topics follow the courses that Nigerian universities teach.</p><p>And is this all the mathematics in the world? No. The list that mathematicians use for research has <b>63 main fields</b> and more than <b>6 000</b> smaller ones, and it is still growing. So the last step of this ladder shows you the big doors. Behind each door, there is a whole life of work.</p>''',
 'use': '''<li><div><b class="q">Read with a pen.</b>Mathematics enters through the hand. Write every example on paper.</div></li><li><div><b class="q">Cover the answer.</b>Try each example before you read the steps.</div></li><li><div><b class="q">Climb the three levels.</b>Finish Easy before Medium, and Medium before Hard.</div></li><li><div><b class="q">Keep a mistake book.</b>Write down every question you missed, and do it again after three days.</div></li>''',
 'title': 'Mathematics notes from beginner to PhD level, with Easy, Medium and Hard questions',
 'desc': 'Free Mathematics notes in very simple English, from counting to JAMB, WAEC and university level. Worked examples, drawings and questions in three levels.'}
def make(build, live, write, STAGES=STAGES, X=TXT):
    SUB = X['sub']
    n = tot = q = 0; h = nav = ''; seen = set()
    for id, name, who, groups in STAGES:
        g = ''; k = r = 0
        for t, l in groups:
            g += (f'<h3>{t}</h3>' if t else '') + '<ul class="tp">'
            for x in l:
                k += 1; title, slug = x if isinstance(x, tuple) else (x, '')
                if slug:
                    assert slug in live, slug; seen.add(slug)
                    N, out = build(slug, SUB); write(f'quizzes/study-notes/{SUB}/{slug}/index.html', out); print(X['log'], slug); c = sum(len(v) for v in N.LEVELS.values()); q += c; r += 1
                    g += f'<li><a href="/quizzes/study-notes/{SUB}/{slug}/"><b>{k}</b><span>{title}<small>{N.EX} {X['ex']} and {c} questions</small></span></a></li>'
                else: g += f'<li class="wait"><b>{k}</b><span>{title}</span></li>'
            g += '</ul>'
        tot += k; n += r; s = f'{r} of {k} ready' if r else f'{k} topics, coming'
        nav += f'<a href="#{id}"><b>{name}</b><small>{s}</small></a>'
        h += f'<section id="{id}"><details{" open" if r else ""}><summary><h2>{name}</h2><small>{s}</small></summary><p>{who}</p>{g}</details></section>'
    assert seen == set(live), set(live) - seen
    body = f'''<main id="main"><div class="top"><div class="w"><p class="from"><a href="/quizzes/study-notes/">Study notes</a></p><h1>{X['name']}</h1><p class="lead">{X['lead'].replace('{n}', str(n))}</p></div></div>
<div class="w"><section><h2>Where are you now?</h2><nav class="lad" aria-label="Stages">{nav}</nav></section>{h}<section><h2>How we chose these topics</h2>{X['how']}</section>
<section><h2>How to use these notes</h2><ol class="steps">{X['use']}</ol></section></div>
<div class="w end"><a href="/jamb/syllabus/{SUB}/">See the full syllabus</a><a href="/quizzes/practice/?subject={SUB}">Practise {X['name']}</a></div></main>
<script>{{const o=()=>{{const s=document.getElementById(location.hash.slice(1)),d=s&&s.querySelector('details');if(d){{d.open=true;s.scrollIntoView()}}}};addEventListener('hashchange',o);o()}}</script>
<style>.top h1{{font-size:clamp(2.4rem,11.6vw,5.4rem)}}.lad{{display:grid;gap:8px;margin:18px 0 34px}}.lad a{{display:flex;flex-wrap:wrap;gap:2px 14px;justify-content:space-between;align-items:center;padding:14px 16px;border-radius:10px;background:var(--soft);color:var(--ink);text-decoration:none;border-left:6px solid var(--g)}}.lad b{{font-size:1.1rem}}.lad small{{font-size:15px;color:var(--mute)}}.lad a:hover{{background:#dfefdf}}@media(min-width:720px){{.lad a:nth-child(2){{margin-left:20px}}.lad a:nth-child(3){{margin-left:40px}}.lad a:nth-child(4){{margin-left:60px}}.lad a:nth-child(5){{margin-left:80px}}.lad a:nth-child(6){{margin-left:100px}}.lad a:nth-child(7){{margin-left:120px}}}}
section[id]{{scroll-margin-top:84px;border-top:1px solid var(--line);padding-top:10px}}section[id] summary{{cursor:pointer;list-style:none;padding:14px 40px 14px 0;position:relative}}section[id] summary::-webkit-details-marker{{display:none}}section[id] summary::after{{content:"";position:absolute;right:8px;top:50%;width:11px;height:11px;border:solid var(--g);border-width:0 3px 3px 0;transform:translateY(-70%) rotate(45deg)}}section[id] details[open] summary::after{{transform:translateY(-20%) rotate(225deg)}}section[id] summary h2{{margin:0}}section[id] summary small{{font-size:16px;color:var(--mute)}}section[id] h3{{margin:26px 0 8px;font-size:1.15rem}}
.tp{{list-style:none;margin:10px 0 0;padding:0}}.tp li{{border-top:1px solid var(--line)}}.tp a,.tp .wait{{display:grid;grid-template-columns:44px 1fr;gap:10px;align-items:center;padding:14px 0;color:var(--ink);text-decoration:none}}.tp li.wait{{padding:9px 0}}.tp b{{font:800 1.6rem/1 Archivo;color:var(--g)}}.tp span{{font-weight:700;font-size:1.1rem;line-height:1.3}}.tp a span{{text-decoration:underline;text-decoration-color:#9cc79c;text-underline-offset:4px}}.tp small{{display:block;font-weight:400;font-size:15px;color:var(--mute);margin-top:2px}}.tp .wait b{{font-size:1.15rem}}.tp .wait b,.tp .wait span{{color:#5f6b61;font-weight:500}}.tp a:hover span{{color:var(--g)}}</style>'''
    write(f'quizzes/study-notes/{SUB}/index.html', page(X['title'], X['desc'], f'/quizzes/study-notes/{SUB}/', body, ['note'], []))
    print(X['log'], 'index', n, 'of', tot, 'topics,', q, 'questions')
