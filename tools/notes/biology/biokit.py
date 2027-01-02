"""Small helpers that the biology notes share: page details, drawings with labels, and the standard sections."""
import os
from __main__ import asker, count, game, rules, sec, table, work
from kit import SL, S, big, hero, scr, sl, svg
def head(name, slug, title, what, lead, nx):
    ns = nx.lower().replace(',', '').replace(' ', '-'); ok = os.path.exists(f'tools/notes/biology/{ns}.py')
    return (name, slug, title + ', with 45 questions', f'{what}, in very simple English for JAMB, WAEC and NECO Biology. With labelled drawings, theory answers and 45 Easy, Medium and Hard questions with explanations.', lead, f'<a href="/quizzes/study-notes/biology/{ns + "/" if ok else ""}">Next: {nx if ok else "choose another topic"}</a>', ' in the style of JAMB and WAEC')
def body(start, IDEAS, WORK, wrong, short):
    return (start + sec(f'{count(IDEAS)} lessons', 'Take a pen. Read one lesson, answer the question under it, then go to the next.', rules(IDEAS), id='ideas')
     + sec(f'{len(WORK)} theory answers', 'These are like WAEC and NECO theory questions. Write your own answer first. Then compare: each line here can earn a mark.', work(WORK).replace('<span class="no">Example ', '<span class="no">Question ').replace('<b>Answer</b>', '<b>In short</b>'), id='examples')
     + sec('Mistakes that steal your marks', table(['Mistake', 'Correct it'], wrong))
     + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['You need', 'Remember'], short, 'sum')))
def quiz(seed):
    a = asker(seed); return lambda s, right, others, why: a(s, right, others, why, True)
K, G, GL, Y, YL, R, B, BL, GR = '#121712', '#008000', '#d9efd9', '#ffc62b', '#fff0c2', '#a3201a', '#b06f00', '#cfe6f5', '#5f6b61'
# ---- drawing. Every function returns a piece of a picture; join them and give them to pic()
def el(x, y, rx, ry, f='none', s=K, w=2, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}"' + (f' transform="rotate({rot} {x} {y})"' if rot else '') + '/>'
def rc(x, y, w, h, f='none', s=K, sw=2, r=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def pa(d, f='none', s=K, w=2, dash=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def tx(x, y, t, size=13, a='middle', c=K): return f'<text x="{x}" y="{y}" style="text-anchor:{a};font-size:{size}px;fill:{c}">{t}</text>'
def lb(t, x, y, px, py, size=13):
    """A label at (x, y) with a line to the point (px, py). It writes away from the picture."""
    right = px > x; o = ''.join(tx(x, y + 4 + i * (size + 2), l, size, 'end' if right else 'start') for i, l in enumerate(t.split('|')))
    return f'<path d="M{x + (4 if right else -4)} {y}L{px} {py}" stroke="{GR}" stroke-width="1.4" fill="none"/><circle cx="{px}" cy="{py}" r="2.2" fill="{GR}"/>' + o
def ar(x1, y1, x2, y2, c=R, w=3):
    import math; l = math.hypot(x2 - x1, y2 - y1); u, v = (x2 - x1) / l, (y2 - y1) / l; a, b = x2 - 9 * u, y2 - 9 * v
    return f'<path d="M{x1} {y1}L{a:.1f} {b:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><path d="M{x2} {y2}L{a - 5.5 * v:.1f} {b + 5.5 * u:.1f}L{a + 5.5 * v:.1f} {b - 5.5 * u:.1f}z" fill="{c}"/>'
def pic(label, *p, w=340, h=220): return svg(label, ''.join(p), w, h)
