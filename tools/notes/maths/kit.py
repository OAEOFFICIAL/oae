"""Small helpers that the maths notes share: the standard sections, number lines and graphs."""
from __main__ import asker, count, rules, sec, table, work
def body(start, IDEAS, WORK, wrong, short):
    return (start + sec(f'{count(IDEAS)} lessons', 'Take a pen. Read one lesson, answer the question under it, then go to the next.', rules(IDEAS), id='ideas')
     + sec(f'{len(WORK)} worked examples', 'They begin gently and become harder. Cover the steps, try each one on paper, then compare.', work(WORK), id='examples')
     + sec('Mistakes that steal your marks', table(['Mistake', 'Correct it'], wrong))
     + sec('The whole note in one table', 'Take a screenshot and read it again before your exam.', table(['You need', 'Remember'], short, 'sum')))
def D(*x): return [f'${i}$' for i in x]
def desc(name, what): return f'{name} explained in very simple English for JAMB and WAEC students: {what}. With worked examples and 45 Easy, Medium and Hard questions with full solutions.'
def nline(lo, hi, parts, label):
    """A number line. parts = (from, to, closed at from, closed at to); None means it goes on for ever."""
    X = lambda v: 30 + (v - lo) * 340 / (hi - lo); h = ''
    for v in range(lo, hi + 1): h += f'<line class="ax" x1="{X(v):.1f}" y1="35" x2="{X(v):.1f}" y2="45"/><text x="{X(v):.1f}" y="66">{str(v).replace("-", "−")}</text>'
    for a, b, ca, cb in parts:
        x, y = (12 if a is None else X(a)), (388 if b is None else X(b)); h += f'<line class="sp" x1="{x:.1f}" y1="40" x2="{y:.1f}" y2="40"/>'
        if a is None: h += '<path d="M4 40l12-9v18z" fill="#008000"/>'
        if b is None: h += '<path d="M396 40l-12-9v18z" fill="#008000"/>'
        for v, c in ((a, ca), (b, cb)):
            if v is not None: h += f'<circle class="pt{"" if c else " op"}" cx="{X(v):.1f}" cy="40" r="8"/>'
    return f'<div class="gf"><svg viewBox="0 0 400 74" role="img" aria-label="{label}"><line class="ax" x1="6" y1="40" x2="394" y2="40"/>{h}</svg></div>'
def graph(x0, x1, y0, y1, curves, pts=(), shade=(), label='', sx=1, sy=1, dash=(), main=1):
    """A graph. curves = functions of x. pts = (x, y, text). shade = corners of a coloured region."""
    X = lambda v: 20 + (v - x0) * 360 / (x1 - x0); Y = lambda v: 300 - (v - y0) * 280 / (y1 - y0); h = ''
    for v in range(x0, x1 + 1, sx): h += f'<line class="gd" x1="{X(v):.1f}" y1="20" x2="{X(v):.1f}" y2="300"/>' + (f'<text x="{X(v):.1f}" y="{Y(0) + 17:.1f}">{str(v).replace("-", "−")}</text>' if v else '')
    for v in range(y0, y1 + 1, sy): h += f'<line class="gd" x1="20" y1="{Y(v):.1f}" x2="380" y2="{Y(v):.1f}"/>' + (f'<text x="{max(X(0) - 13, 9):.1f}" y="{Y(v) + 4:.1f}">{str(v).replace("-", "−")}</text>' if v else '')
    h = h.replace('<text', '<!--t--><text'); tx = ''.join(x.split('/text>')[0] + '/text>' for x in h.split('<!--t-->')[1:]); import re; h = re.sub(r'<!--t--><text.*?</text>', '', h)
    if shade: h += '<path class="sh" d="M' + 'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in shade) + 'z"/>'
    h += f'<line class="ax" x1="20" y1="{Y(0):.1f}" x2="380" y2="{Y(0):.1f}"/><line class="ax" x1="{X(0):.1f}" y1="20" x2="{X(0):.1f}" y2="300"/>'
    for i, f in enumerate(curves):
        P = []
        if isinstance(f, tuple):
            u, v, a, b = f; h += f'<path class="cv{" c2" if i >= main else ""}" d="M' + 'L'.join(f'{X(u(t)):.1f} {Y(v(t)):.1f}' for t in (a + (b - a) * j / 120 for j in range(121))) + '"/>'; continue
        for k in range(241):
            x = x0 + (x1 - x0) * k / 240; y = f(x)
            if y0 <= y <= y1: P.append(f'{X(x):.1f} {Y(y):.1f}')
        h += f'<path class="cv{" c2" if i >= main else ""}" d="M{"L".join(P)}"/>'
    for a, b, c, d in dash: h += f'<line x1="{X(a):.1f}" y1="{Y(b):.1f}" x2="{X(c):.1f}" y2="{Y(d):.1f}" stroke="#a3201a" stroke-width="2" stroke-dasharray="7 6"/>'
    h += tx
    for a, b, t in pts: h += f'<circle class="pt" cx="{X(a):.1f}" cy="{Y(b):.1f}" r="6"/>' + (f'<text x="{X(a):.1f}" y="{Y(b) - 13:.1f}">{t}</text>' if t else '')
    return f'<div class="gf"><svg viewBox="0 0 400 320" role="img" aria-label="{label}">{h}</svg></div>'
SL = '<style>.sl{display:block;font-weight:700;font-size:15px;margin-top:10px}.play input[type=range]{width:100%;height:44px;accent-color:var(--g)}.big2{font:800 clamp(1.4rem,6.6vw,2.2rem)/1.3 Archivo,sans-serif;letter-spacing:-.02em;margin-top:10px}.play .say{min-height:3.4em}.sw{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}.sw button{min-height:50px;padding:0 18px;border:2px solid var(--g);border-radius:8px;background:#fff;color:var(--deep);font-weight:700}.sw [aria-pressed=true],.sw .go1{background:var(--g);color:#fff}'

import math
def at(c, r, d): return (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
def mid(p, q, k=.5): return (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)
def fig(label, *parts, w=340, h=220):
    """A drawing. Every part is a tuple:
    L = line through points, P = closed shape, D = dashed line, C = circle, T = text, A = angle with a label, R = right angle, O = dot with a name."""
    o = ''; n = lambda v: f'{v:.1f}'; s = lambda l: ' '.join(f'{n(x)},{n(y)}' for x, y in l); top = ''
    for k, *a in parts:
        if k == 'L': o += f'<polyline class="fl" points="{s(a)}"/>'
        elif k == 'P': o += f'<polygon class="fp" points="{s(a)}"/>'
        elif k == 'V':
            p, q, *c = a; c = c[0] if c else '#008000'; l = math.hypot(q[0] - p[0], q[1] - p[1]); u = ((q[0] - p[0]) / l, (q[1] - p[1]) / l); b = (q[0] - 11 * u[0], q[1] - 11 * u[1])
            o += f'<path d="M{n(p[0])} {n(p[1])}L{n(b[0])} {n(b[1])}" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/><path d="M{n(q[0])} {n(q[1])}L{n(b[0] - 6 * u[1])} {n(b[1] + 6 * u[0])}L{n(b[0] + 6 * u[1])} {n(b[1] - 6 * u[0])}z" fill="{c}"/>'
        elif k == 'D': o += f'<polyline class="fd" points="{s(a)}"/>'
        elif k == 'C': o += f'<circle class="fc" cx="{n(a[0][0])}" cy="{n(a[0][1])}" r="{a[1]}"/>'
        elif k == 'S':
            (c, r, d1, d2) = a; p, q = at(c, r, d1), at(c, r, d2); o += f'<path class="fs" d="M{n(c[0])} {n(c[1])}L{n(p[0])} {n(p[1])}A{r} {r} 0 {int(d2 - d1 > 180)} 0 {n(q[0])} {n(q[1])}z"/>'
        elif k == 'E': (c, rx, ry, c2) = a; o += f'<ellipse class="{c2 or "fp"}" cx="{n(c[0])}" cy="{n(c[1])}" rx="{rx}" ry="{ry}"/>'
        elif k == 'T': top += f'<text x="{n(a[0][0])}" y="{n(a[0][1] + 5)}">{a[1]}</text>'
        elif k == 'O': top += f'<circle class="fo" cx="{n(a[0][0])}" cy="{n(a[0][1])}" r="4"/>' + (f'<text class="nm" x="{n(a[2][0] if len(a) > 2 else a[0][0])}" y="{n((a[2][1] if len(a) > 2 else a[0][1] - 12) + 5)}">{a[1]}</text>' if a[1] else '')
        elif k == 'N': top += f'<text class="nm" x="{n(a[0][0])}" y="{n(a[0][1] + 5)}">{a[1]}</text>'
        elif k in 'AR':
            v, p, q = a[:3]; d = [math.degrees(math.atan2(v[1] - z[1], z[0] - v[0])) % 360 for z in (p, q)]
            if (d[1] - d[0]) % 360 > 180 and not (len(a) > 5): d = d[::-1]
            g = (d[1] - d[0]) % 360
            if k == 'R': e1, e2 = at(v, 13, d[0]), at(v, 13, d[1]); o += f'<polyline class="fa" points="{s([e1, (e1[0] + e2[0] - v[0], e1[1] + e2[1] - v[1]), e2])}"/>'
            else:
                r = a[4] if len(a) > 4 else 24; b, c = at(v, r, d[0]), at(v, r, d[1]); o += f'<path class="fa" d="M{n(b[0])} {n(b[1])}A{r} {r} 0 {int(g > 180)} 0 {n(c[0])} {n(c[1])}"/>'; z = at(v, r + (19 if g > 28 else 30), d[0] + g / 2); top += f'<text x="{n(z[0])}" y="{n(z[1] + 5)}">{a[3]}</text>'
    return f'<div class="fg"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{o}{top}</svg></div>'

def bars(label, names, vals, step=5, hist=False, polygon=False, xt='', yt='', ymax=None):
    """A bar chart. hist=True: a histogram, and names are the class boundaries (one more than vals)."""
    top = ymax or -(-max(vals) // step) * step; Y = lambda v: 250 - v * 215 / top; h = ''
    if polygon: vals = [0, *vals, 0]; names = ['', *names, '']
    n = len(vals); w = 340 / n
    for v in range(0, top + 1, step): h += f'<line class="gd" x1="42" y1="{Y(v):.1f}" x2="390" y2="{Y(v):.1f}"/><text x="26" y="{Y(v) + 4:.1f}">{v}</text>'
    for i, v in enumerate(vals):
        g = 0 if hist else w * .14; x = 46 + i * w + g; h += '' if polygon and not v else f'<rect class="hb" x="{x:.1f}" y="{Y(v):.1f}" width="{w - 2 * g:.1f}" height="{250 - Y(v):.1f}"/>'
        if not hist: h += f'<text x="{46 + (i + .5) * w:.1f}" y="268">{names[i]}</text>'
    if hist: h += ''.join(f'<text x="{46 + i * w:.1f}" y="268">{t}</text>' for i, t in enumerate(names))
    if polygon: h += '<path class="cv c2" d="M' + 'L'.join(f'{46 + (i + .5) * w:.1f} {Y(v):.1f}' for i, v in enumerate(vals)) + '"/>'
    h += '<line class="ax" x1="42" y1="250" x2="392" y2="250"/><line class="ax" x1="42" y1="28" x2="42" y2="250"/>'
    if yt: h += f'<text class="lb" x="8" y="16">{yt}</text>'
    if xt: h += f'<text x="216" y="290">{xt}</text>'
    return f'<div class="gf"><svg viewBox="0 0 400 300" role="img" aria-label="{label}">{h}</svg></div>'
def pie(label, parts):
    """A pie chart. parts = (name, angle in degrees, text inside); the angles add up to 360."""
    assert sum(x[1] for x in parts) == 360, label; h = ''; d = 90; c = (130, 130)
    for i, (n, a, t) in enumerate(parts):
        p, q = at(c, 115, d), at(c, 115, d - a); z = at(c, 74, d - a / 2); h += f'<path class="p{i % 5}" stroke="#fff" stroke-width="2.5" d="M130 130L{p[0]:.1f} {p[1]:.1f}A115 115 0 {int(a > 180)} 1 {q[0]:.1f} {q[1]:.1f}z"/><text class="{"pw" if i % 5 in (0, 2) else ""}" x="{z[0]:.1f}" y="{z[1] + 5:.1f}">{t}</text><rect class="p{i % 5}" x="264" y="{40 + i * 34}" width="18" height="18" rx="3"/><text class="lb" x="290" y="{54 + i * 34}">{n}</text>'; d -= a
    return f'<div class="gf"><svg viewBox="0 0 400 262" role="img" aria-label="{label}">{h}</svg></div>'
def dv(f, x, h=1e-4): return (f(x + h) - f(x - h)) / (2 * h)
def ig(f, a, b, n=3000): h = (b - a) / n; return h * sum(f(a + (k + .5) * h) for k in range(n))
def near(a, b, t=1e-3): return abs(a - b) < t
# ---- for the beginner pages ----
def S(*x): return [str(i) for i in x]
def fr(a, b, w=''): return f'${w}\\frac{{{a}}}{{{b}}}$'
def bdesc(what): return f'{what} in very simple English, for children and for beginners of any age. With drawings, worked examples and 45 Easy, Medium and Hard questions with full solutions.'
def svg(label, h, w=340, t=200): return f'<div class="fg"><svg viewBox="0 0 {w} {t}" role="img" aria-label="{label}">{h}</svg></div>'
def strips(label, rows):
    """Rows of boxes: (how many boxes, how many are coloured, text beside them)."""
    o = ''
    for i, (n, k, t) in enumerate(rows):
        y = 10 + i * 48; w = 264 / n
        for j in range(n): o += f'<rect class="{"fs" if j < k else "fp"}" x="{8 + j * w:.1f}" y="{y}" width="{w:.1f}" height="34"/>'
        o += f'<text x="306" y="{y + 23}">{t}</text>'
    return svg(label, o, t=14 + len(rows) * 48)
def clock(label, *times):
    """One or more clocks. times = (hour, minute, text under it)."""
    o = ''; n = len(times); W = 340 / n; r = min(70, W / 2 - 8)
    for i, (hh, mm, t) in enumerate(times):
        c = (W * (i + .5), r + 8); o += f'<circle class="fc" cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}"/>'
        for k in range(1, 13): z = at(c, r - 13, 90 - k * 30); o += f'<text style="font-size:{13 if r > 60 else 11}px" x="{z[0]:.1f}" y="{z[1] + 4.5:.1f}">{k}</text>'
        for d, l, s in ((90 - (hh % 12) * 30 - mm / 2, .45, 5), (90 - mm * 6, .68, 3)): z = at(c, r * l, d); o += f'<line x1="{c[0]:.1f}" y1="{c[1]:.1f}" x2="{z[0]:.1f}" y2="{z[1]:.1f}" stroke="{"#008000" if s == 5 else "#b88608"}" stroke-width="{s}" stroke-linecap="round"/>'
        o += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="4" fill="#121712"/><text x="{c[0]:.1f}" y="{2 * r + 34:.1f}">{t}</text>'
    return svg(label, o, t=round(2 * r + 44))
# ---- for the junior secondary pages ----
def head(name, slug, title, what, lead, nx, nslug):
    import os
    if nslug and not os.path.exists(f'tools/notes/maths/{nslug}.py'): nx, nslug = 'choose another topic', ''
    return (name, slug, title + ', with 45 questions', f'{what} in very simple English for JSS 1 to JSS 3 students. With drawings, worked examples and 45 Easy, Medium and Hard questions with full solutions.', __import__('re').sub(r'(\d) (?=\d{3})', '\\1\u00a0', lead), f'<a href="/quizzes/study-notes/mathematics/{nslug + '/' if nslug else ''}">Next: {nx}</a>', ' for junior secondary students')
def sl(id, label, lo, hi, val, step=1): return f'<label class="sl" for="{id}">{label}</label><input type="range" id="{id}" min="{lo}" max="{hi}" step="{step}" value="{val}">'
def hero(p, inner, css, h1='clamp(2.1rem,9.8vw,4.6rem)'): return f'<div class="play"><p>{p}</p>{inner}</div>' + SL + f'.top h1{{font-size:{h1}}}{css}</style>'
def big(a, b): return f'<p class="big2" id="{a}" aria-live="polite"></p><p class="say" id="{b}"></p>'
def scr(js): return "<script>{\nconst $=i=>document.getElementById(i),M=v=>String(v).replace('-','\\u2212'),f=v=>M(String(v).replace(/(\\d)(?=(\\d{3})+$)/g,'$1\\u00a0')),T=(x,y,t,s=14,c='#121712')=>'<text x=\"'+x+'\" y=\"'+y+'\" font-family=\"Archivo,sans-serif\" font-weight=\"700\" font-size=\"'+s+'\" fill=\"'+c+'\" text-anchor=\"middle\">'+t+'</text>';\n" + js + "\n}</script>"
def maker(seed):
    a = asker(seed); return lambda s, right, others, why, ok: a(s, right, others, why, bool(ok))
def N(*x): return ['₦' + (f'{i:,}'.replace(',', ' ') if isinstance(i, int) else str(i)) for i in x]
def U(u, *x): return [f'{i} {u}' for i in x]
# ---- for the further mathematics pages ----
def fhead(name, slug, title, what, lead, nx, nslug):
    import os
    if nslug and not os.path.exists(f'tools/notes/maths/{nslug}.py'): nx, nslug = 'choose another topic', ''
    return (name, slug, title + ', with 45 questions', f'{what}, explained in very simple English for WAEC and NECO Further Mathematics. With drawings, worked examples and 45 Easy, Medium and Hard questions with full solutions.', lead, f'<a href="/quizzes/study-notes/mathematics/{nslug + '/' if nslug else ''}">Next: {nx}</a>', ' in the style of WAEC and NECO Further Mathematics')
G, B, R_ = '#008000', '#b06f00', '#a3201a'
