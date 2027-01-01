"""The Mathematics notes home page: every JAMB topic, and the ones that are ready."""
from shell import page, e
SEC = [
 ('Number and numeration', [('Number bases', 'number-bases'), ('Fractions, percentages and business maths', 'fractions-and-percentages'), ('Indices, logarithms and surds', 'indices-logarithms-and-surds'), ('Sets', 'sets')]),
 ('Algebra', [('Polynomials', 'polynomials'), ('Variation', 'variation'), ('Inequalities', 'inequalities'), ('Progression: A.P. and G.P.', 'progression'), ('Binary operations', 'binary-operations'), ('Matrices and determinants', 'matrices-and-determinants')]),
 ('Geometry and trigonometry', [('Angles, polygons and circles', ''), ('Mensuration', ''), ('Loci', ''), ('Coordinate geometry', ''), ('Trigonometry', '')]),
 ('Calculus', [('Differentiation', ''), ('Uses of differentiation', ''), ('Integration', '')]),
 ('Statistics', [('Charts and tables', ''), ('Mean, median and mode', ''), ('Range, variance and standard deviation', ''), ('Permutation and combination', ''), ('Probability', '')])]
def make(build, live, write):
    n = tot = 0; h = ''; i = 0; q = 0
    for t, l in SEC:
        h += f'<section><h2>{t}</h2><ul class="tp">'
        for name, slug in l:
            i += 1; tot += 1
            if slug in live and slug:
                N, out = build(slug, 'mathematics'); write(f'quizzes/study-notes/mathematics/{slug}/index.html', out); print('maths', slug); c = sum(len(x) for x in N.LEVELS.values()); q += c; n += 1
                h += f'<li><a href="/quizzes/study-notes/mathematics/{slug}/"><b>{i}</b><span>{name}<small>{N.EX} worked examples and {c} questions</small></span></a></li>'
            else: h += f'<li class="wait"><b>{i}</b><span>{name}<small>We are writing this one</small></span></li>'
        h += '</ul></section>'
    body = f'''<main id="main"><div class="top"><div class="w"><p class="from"><a href="/quizzes/study-notes/">Study notes</a></p><h1>Mathematics</h1><p class="lead">The 23 topics in the 2027 JAMB syllabus, explained from the beginning. Each note has worked examples, then questions in three steps: <b>Easy, Medium and Hard</b>.</p></div></div>
<div class="w">{h}<section><h2>How to use these notes</h2><ol class="steps"><li><div><b class="q">Read with a pen.</b>Mathematics enters through the hand. Write every example on paper.</div></li><li><div><b class="q">Cover the answer.</b>Try each example before you read the steps.</div></li><li><div><b class="q">Climb the three levels.</b>Finish Easy before Medium, and Medium before Hard.</div></li><li><div><b class="q">Keep a mistake book.</b>Write down every question you missed, and do it again after three days.</div></li></ol></section></div>
<div class="w end"><a href="/jamb/syllabus/mathematics/">See the full syllabus</a><a href="/quizzes/practice/?subject=mathematics">Practise Mathematics</a></div></main>
<style>.top h1{{font-size:clamp(2.4rem,11.6vw,5.4rem)}}.tp{{list-style:none;margin:0;padding:0}}.tp li{{border-top:1px solid var(--line)}}.tp a,.tp .wait{{display:grid;grid-template-columns:44px 1fr;gap:10px;align-items:center;padding:14px 0;color:var(--ink);text-decoration:none}}.tp b{{font:800 1.6rem/1 Archivo;color:var(--g)}}.tp span{{font-weight:700;font-size:1.1rem;line-height:1.3}}.tp a span{{text-decoration:underline;text-decoration-color:#9cc79c;text-underline-offset:4px}}.tp small{{display:block;font-weight:400;font-size:15px;color:var(--mute);margin-top:2px}}.tp .wait b,.tp .wait span{{color:#5f6b61;font-weight:600}}.tp a:hover span{{color:var(--g)}}</style>'''
    write('quizzes/study-notes/mathematics/index.html', page('Mathematics notes for JAMB: worked examples with Easy, Medium and Hard questions', 'Free Mathematics notes for JAMB, WAEC and NECO students in very simple English. Every JAMB topic with worked examples and questions in three levels.', '/quizzes/study-notes/mathematics/', body, ['note'], []))
    print('maths index', n, 'of', tot, 'topics,', q, 'questions')
