"""Draws fractions the way JAMB prints them: 6/7 and (x-1)/(x+2) become a top, a line and a bottom.

It is careful. Units (m/s), powers, years and unclear ones (1/2x) stay as they were typed.
The brackets and the / stay inside <i>, hidden from the eye, so copying and screen readers still give (x-1)/(x+2).
"""
import re

SUBJECTS = ('mathematics', 'further-mathematics', 'physics', 'chemistry')
UNITS = set('m cm mm km s h hr min g kg mg N J W V A C K T F H Pa Hz mol dm L rad eV Wb Ω m² m³ cm² cm³ dm³ mm² s² kg°C kgK'.split())
TERM = re.compile(r"[\w.°√πθαβγλμρωΔ²³⁴⁵⁶⁷⁸⁹⁰¹ⁿˣ⁻⁺₀₁₂₃₄₅₆₇₈₉ₙₓ½¼¾⅓⅔⅕']")
TAG = re.compile(r'<(su[bp])>[^<]*</\1>')

OPEN, CLOSE = '([', ')]'
comma = lambda s, k: re.match(r',\d{3}(?!\d)', s[k:]) and s[k - 1:k].isdigit()      # 100,000

def _left(s, i):
    """Where the top starts, when it ends just before i. None when there is no clear top."""
    start = i
    while start > 0:
        c = s[start - 1]
        if c in CLOSE:
            depth, j = 1, start - 2
            while j >= 0 and depth: depth += (s[j] in CLOSE) - (s[j] in OPEN); j -= 1
            if depth: return None
            start = j + 1
        elif c == '>':
            m = next((m for m in TAG.finditer(s[:start]) if m.end() == start), None)
            if not m: return None
            start = m.start()
        elif TERM.match(c) or comma(s, start - 1): start -= 1
        else: break
    return start if start < i else None

def _right(s, i):
    end = i
    while end < len(s):
        c = s[end]
        if c in OPEN:
            depth, j = 1, end + 1
            while j < len(s) and depth: depth += (s[j] in OPEN) - (s[j] in CLOSE); j += 1
            if depth: return None
            end = j
        elif c == '<':
            m = TAG.match(s, end)
            if not m: break
            end = m.end()
        elif TERM.match(c) or (end > i and comma(s, end)): end += 1
        else: break
    while end > i and s[end - 1] in ".'": end -= 1        # the full stop of the sentence
    return end if end > i else None

def _bare(t):
    """Without its own outside brackets"""
    if t[:1] not in OPEN or t[-1:] not in CLOSE or not t: return None
    depth = 0
    for k, c in enumerate(t):
        depth += (c in OPEN) - (c in CLOSE)
        if depth == 0 and k < len(t) - 1: return None
    return t[1:-1]

LETTER = r'[A-Za-zα-ωΑ-Ω]'
def _clear(top, bottom, before):
    a, b = (re.sub(r'<[^>]+>', '', x) for x in (top, bottom))
    unit = lambda x: re.sub(r'[²³⁻¹]', '', x) in UNITS
    if (unit(a) and unit(b)) or (unit(b) and re.search(r'\d ?$', before)): return False
    if b.startswith('°'): return False
    if re.fullmatch(r'(19|20)\d\d', a) and re.fullmatch(r'\d{2}|\d{4}', b): return False
    # 1/2x can be read in two ways, so it stays as it was typed
    if re.match(rf'[\d.]+({LETTER}|[π√(])', b) or re.search(r'[)\]][^)\]]', re.sub(r'\([^()]*\)|\[[^\[\]]*\]$', '', b)) or re.search(r'\)[^)\]]', b) and _bare(b) is None: return False
    word = LETTER + '{2,}'
    if re.match(word, b) or (re.fullmatch(word, a) and _bare(b) is None and not re.fullmatch(r'[\d.,]+', b)): return False
    return bool(re.search(r'\w', a) and re.search(r'\w', b))

def draw(s):
    if not s or '/' not in s: return s
    found = []
    for m in re.finditer(r'\s*(?<!<)/\s*', s):
        i, j = m.span()
        if s[:i].count('<su') > s[:i].count('</su'): continue        # inside a power
        if j - i > 1 and not (s[i - 1:i] in tuple(CLOSE) and s[j:j + 1] in tuple(OPEN)): continue   # " / " is a fraction only between brackets
        a, b = _left(s, i), _right(s, j)
        if a is None or b is None or s[b:b + 1] == '/' and s[b - 1:b] != '<' or s[a - 1:a] == '/' and a: continue
        if _clear(s[a:i], s[j:b], s[:a]): found.append((a, i, j, b))
    out, at = '', 0
    for a, i, j, b in sorted(found, key=lambda f: (f[0], -f[3])):
        if a < at: continue                                            # it is inside a bigger fraction, which draws it
        side = lambda t: f'<i>{t[0]}</i>{draw(_bare(t))}<i>{t[-1]}</i>' if _bare(t) is not None else draw(t)
        out += s[at:a] + f'<span class="fr"><span>{side(s[a:i])}</span><i>/</i><span>{side(s[j:b])}</span></span>'; at = b
    return out + s[at:]

def draw_all(sid, questions):
    if sid not in SUBJECTS: return
    for q in questions:
        for k in ('q', 'e'): q[k] = draw(q.get(k))
        q['o'] = [draw(o) for o in q['o']]

if __name__ == '__main__':
    F = lambda a, b: f'<span class="fr"><span>{a}</span><i>/</i><span>{b}</span></span>'; B = lambda x: f'<i>(</i>{x}<i>)</i>'
    for typed, want in {
        'Arrange 6/7, 13/15, 0.865': f'Arrange {F(6, 7)}, {F(13, 15)}, 0.865', '12/(35x+35)': F(12, B('35x+35')), '-3/5': '-' + F(3, 5), '(x-1)/(x²-1)': F(B('x-1'), B('x²-1')),
        'at 340 m/s and 4 m/s²': 'at 340 m/s and 4 m/s²', 'in km/h': 'in km/h', '8<sup>1/3</sup>': '8<sup>1/3</sup>', '1/2x': '1/2x', '1984/85': '1984/85', 'and/or': 'and/or', 'x/2 + x/3 &lt; 1.': f'{F("x", 2)} + {F("x", 3)} &lt; 1.',
        '(1 + 1/(x-1)) / (x+2)': F(B(f'1 + {F(1, B("x-1"))}'), B('x+2')), 'b/√(b²-a²)': F('b', '√(b²-a²)'), 'a</sub>': 'a</sub>', 'N<sub>1</sub>/N<sub>2</sub>': F('N<sub>1</sub>', 'N<sub>2</sub>'), 'is 1/4.': f'is {F(1, 4)}.', '2/3/4': '2/3/4', '5 J/kg': '5 J/kg', '2.0×10⁻⁵/°C': '2.0×10⁻⁵/°C', '100,000/10 W': F('100,000', 10) + ' W', '1/y³ = 8/V³.': f'{F(1, "y³")} = {F(8, "V³")}.', 'T₂/T₁': F('T₂', 'T₁'), '5500/750': F(5500, 750), 'V²/Ω': 'V²/Ω',
        'x/[(x-1)(x+2)]': F('x', '<i>[</i>(x-1)(x+2)<i>]</i>'), 'F/(x+1)(x+2)': 'F/(x+1)(x+2)', '1/tan q': '1/tan q', '1/4, 3/5': f'{F(1, 4)}, {F(3, 5)}'}.items():
        got = draw(typed); assert got == want, (typed, got, want)
    print('Fractions are right')
