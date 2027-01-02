"""Small helpers for the chemistry notes. ‹H2SO4› in any text becomes a formula. rx() shows equations."""
from biokit import *
from __main__ import fo, m
head = heading('chemistry', 'Chemistry', 'theory answers')
def rx(*l):
    """Equations on their own lines: '2H2 + O2 -> 2H2O', or (equation, a short note)."""
    return '<div class="eq rx">' + ''.join(f'<p>{fo(x if isinstance(x, str) else x[0])}{"" if isinstance(x, str) else "<small>" + m(x[1]) + "</small>"}</p>' for x in l) + '</div>'
def ft(x, y, t, size=14, a='middle', c=K):
    """A formula inside a drawing."""
    import re
    t = re.sub(r'(?<=[A-Za-z)])(\d+)', r'<tspan dy="3.5" font-size="72%">\1</tspan><tspan dy="-3.5">​</tspan>', t); return tx(x, y, t, size, a, c)
