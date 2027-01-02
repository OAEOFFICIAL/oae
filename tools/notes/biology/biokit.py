"""Small helpers that the biology notes share: page details, drawings with labels, and the standard sections."""
import os
from __main__ import asker, count, game, rules, sec, table, work
from kit import SL, S, big, hero, scr, sl, svg
def heading(sub, Name, ex='theory answers'):
    """Makes head() for one subject."""
    def head(name, slug, title, what, lead, nx):
        ns = nx.lower().replace(',', '').replace(' ', '-'); ok = os.path.exists(f'tools/notes/{sub}/{ns}.py')
        return (name, slug, title + ', with 45 questions', f'{what}, in very simple English for JAMB, WAEC and NECO {Name}. With labelled drawings, {ex} and 45 Easy, Medium and Hard questions with explanations.', lead, f'<a href="/quizzes/study-notes/{sub}/{ns + "/" if ok else ""}">Next: {nx if ok else "choose another topic"}</a>', ' in the style of JAMB and WAEC')
    return head
head = heading('biology', 'Biology', 'theory answers')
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
# ---- a drawing that the reader can tap. Used at the top of a page.
def gp(key, *parts): return (key, ''.join(parts))
def tapper(ask, pics, facts, first, box='0 0 320 200', size='clamp(2.2rem,10.2vw,4.9rem)', wide=440):
    """pics: [(button name, [gp(key, drawing), ...])]. facts: {key: (name, what it does)}. It gives the opening box and its script."""
    import json
    use = {k for _, l in pics for k, _ in l if k}; assert use <= set(facts), use - set(facts)
    names = [[k for k in dict.fromkeys(k for k, _ in l if k)] for _, l in pics]
    h = '<div class="sw" id="tb">' + ''.join(f'<button type="button">{n}</button>' for n, _ in pics) + '</div>' if len(pics) > 1 else ''
    for i, (n, l) in enumerate(pics):
        h += f'<svg viewBox="{box}" class="tp" role="group" aria-label="{n}"{" hidden" if i else ""}>' + ''.join(f'<g class="b" data-g="{k}" role="button" tabindex="0" aria-label="{facts[k][0]}">{d}</g>' if k else f'<g>{d}</g>' for k, d in l) + '</svg>'
    h += big('at', 'aw') + '<div class="sw"><button type="button" id="tm">Test me</button></div>'
    css = f'.tp{{width:100%;max-width:{wide}px;display:block;margin:12px auto 0;touch-action:manipulation}}.tp[hidden]{{display:none}}.tp .b{{cursor:pointer;outline:none}}.tp .b:focus-visible{{outline:2px dashed #a3201a}}'
    js = 'const F=' + json.dumps({k: facts[k] for k in sorted(use)}, ensure_ascii=False) + ',N=' + json.dumps(names) + ',FI=' + json.dumps(first) + r''';let c=0,want=null,pool=[],good=0,done=0,miss=0;const V=[...document.querySelectorAll('.tp')],on=k=>V.forEach(v=>{v.querySelectorAll('.hl').forEach(e=>e.remove());v.querySelectorAll('.b').forEach(e=>{if(e.dataset.g!==k)return;const h=document.createElementNS('http://www.w3.org/2000/svg','g');h.setAttribute('class','hl');[...e.children].forEach(c=>{const q=c.cloneNode(true);q.setAttribute('stroke','#a3201a');q.setAttribute('stroke-width',(+c.getAttribute('stroke-width')||0)+6.5);h.append(q)});e.prepend(h)})}),say=(a,b)=>{$('at').textContent=a;$('aw').textContent=b},show=k=>{on(k);say(F[k][0],F[k][1])},ask=()=>{on('');miss=0;if(!pool.length){want=null;say('You found '+good+' of '+done+' at the first tap',good===done?'Perfect! Now draw it from your head.':'Tap the parts again, and then test yourself once more.');$('tm').textContent='Test me again';return}want=pool.pop();say('Find: '+F[want][0].toLowerCase(),'Tap it in the drawing. '+(done+1)+' of '+(done+1+pool.length));$('tm').textContent='Stop the test'};
const open=i=>{c=i;V.forEach((v,j)=>v.toggleAttribute('hidden',j!==i));if($('tb'))[...$('tb').children].forEach((e,j)=>e.setAttribute('aria-pressed',j===i));want=null;$('tm').textContent='Test me';show(FI[i])};const tap=e=>{const k=e.dataset.g;if(!want)return show(k);if(k===want){done++;if(!miss)good++;on(k);say('Yes!',F[k][1]);want='-';setTimeout(()=>{if(want==='-')ask()},1900)}else if(want!=='-'){miss++;$('aw').textContent='That is '+F[k][0].toLowerCase()+'. Try again.'}};
V.forEach(v=>v.querySelectorAll('.b').forEach(e=>{e.onclick=()=>tap(e);e.onkeydown=x=>{if(x.key==='Enter'||x.key===' '){x.preventDefault();tap(e)}}}));$('tm').onclick=()=>{if(want)return open(c);good=done=0;pool=N[c].slice().sort(()=>Math.random()-.5);ask()};if($('tb'))[...$('tb').children].forEach((e,i)=>e.onclick=()=>open(i));open(0);'''
    return hero(ask, h, css, size), scr(js)
