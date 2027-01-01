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
def graph(x0, x1, y0, y1, curves, pts=(), shade=(), label='', sx=1, sy=1):
    """A graph. curves = functions of x. pts = (x, y, text). shade = corners of a coloured region."""
    X = lambda v: 20 + (v - x0) * 360 / (x1 - x0); Y = lambda v: 300 - (v - y0) * 280 / (y1 - y0); h = ''
    for v in range(x0, x1 + 1, sx): h += f'<line class="gd" x1="{X(v):.1f}" y1="20" x2="{X(v):.1f}" y2="300"/>' + (f'<text x="{X(v):.1f}" y="{Y(0) + 17:.1f}">{str(v).replace("-", "−")}</text>' if v else '')
    for v in range(y0, y1 + 1, sy): h += f'<line class="gd" x1="20" y1="{Y(v):.1f}" x2="380" y2="{Y(v):.1f}"/>' + (f'<text x="{X(0) - 13:.1f}" y="{Y(v) + 4:.1f}">{str(v).replace("-", "−")}</text>' if v else '')
    h = h.replace('<text', '<!--t--><text'); tx = ''.join(x.split('/text>')[0] + '/text>' for x in h.split('<!--t-->')[1:]); import re; h = re.sub(r'<!--t--><text.*?</text>', '', h)
    if shade: h += '<path class="sh" d="M' + 'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in shade) + 'z"/>'
    h += f'<line class="ax" x1="20" y1="{Y(0):.1f}" x2="380" y2="{Y(0):.1f}"/><line class="ax" x1="{X(0):.1f}" y1="20" x2="{X(0):.1f}" y2="300"/>'
    for i, f in enumerate(curves):
        P = []
        for k in range(241):
            x = x0 + (x1 - x0) * k / 240; y = f(x)
            if y0 <= y <= y1: P.append(f'{X(x):.1f} {Y(y):.1f}')
        h += f'<path class="cv{" c2" if i else ""}" d="M{"L".join(P)}"/>'
    h += tx
    for a, b, t in pts: h += f'<circle class="pt" cx="{X(a):.1f}" cy="{Y(b):.1f}" r="6"/>' + (f'<text x="{X(a):.1f}" y="{Y(b) - 13:.1f}">{t}</text>' if t else '')
    return f'<div class="gf"><svg viewBox="0 0 400 320" role="img" aria-label="{label}">{h}</svg></div>'
SL = '<style>.sl{display:block;font-weight:700;font-size:15px;margin-top:10px}.play input[type=range]{width:100%;height:44px;accent-color:var(--g)}.big2{font:800 clamp(1.4rem,6.6vw,2.2rem)/1.3 Archivo,sans-serif;letter-spacing:-.02em;margin-top:10px}.play .say{min-height:3.4em}.sw{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}.sw button{min-height:50px;padding:0 18px;border:2px solid var(--g);border-radius:8px;background:#fff;color:var(--deep);font-weight:700}.sw [aria-pressed=true],.sw .go1{background:var(--g);color:#fff}'
