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
def mo(x, y, atoms, bonds='', s=27, z=14):
    """A structural formula on a grid. atoms: 'C0,0 C1,0 H0,-1'; bonds: '0-1 0=2 0#3' by the number of the atom. Grid y goes down."""
    import re
    A = []
    for w in atoms.split():
        k = re.match(r'(.+?)@(-?[\d.]+),(-?[\d.]+)$', w); A.append((k[1], x + float(k[2]) * s, y + float(k[3]) * s))
    h = ''
    for w in bonds.split():
        a, o, b = re.match(r'(\d+)([-=#])(\d+)', w).groups(); _, x1, y1 = A[int(a)]; _, x2, y2 = A[int(b)]
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5; u, v = (x2 - x1) / d, (y2 - y1) / d
        g1, g2 = (0 if t == '.' else min((sum(.5 if c.isdigit() else .74 for c in t) / 2 + .2) * z / max(abs(u), .01), .66 * z / max(abs(v), .01)) for t in (A[int(a)][0], A[int(b)][0]))
        for q in {'-': (0,), '=': (-2.6, 2.6), '#': (-4, 0, 4)}[o]:
            h += pa(f'M{x1+u*g1-v*q:.1f} {y1+v*g1+u*q:.1f}L{x2-u*g2-v*q:.1f} {y2-v*g2+u*q:.1f}', s=K, w=1.9)
    return h + ''.join(ft(a, b + z * .36, t, z, c=(R if t[0] in 'O' else '#1f6fa8' if t[0] == 'N' or t[:2] in ('Cl', 'Br') else K)) for t, a, b in A if t != '.')
def ch(n, x, y, s=27, z=14, ends=(1, 1), up=None, dn=None):
    """A straight chain of n carbon atoms with all its H atoms. up/dn: {number of the carbon: group instead of H}."""
    up, dn = up or {}, dn or {}; a, b = [], []
    for i in range(n): a.append(f'C@{i},0')
    for i in range(n - 1): b.append(f'{i}-{i+1}')
    for i in range(n):
        for d, y1 in ((up, -1), (dn, 1)):
            g = d.get(i, 'H')
            if g: a.append(f'{g}@{i},{y1}'); b.append(f'{i}-{len(a)-1}')
    for e, i, xx in ((ends[0], 0, -1), (ends[1], n - 1, n)):
        if e: a.append(f'{"H" if e == 1 else e}@{xx},0'); b.append(f'{i}-{len(a)-1}')
    return mo(x, y, ' '.join(a), ' '.join(b), s, z)
