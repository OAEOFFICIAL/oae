"""Builds the legal pages. The wording is in tools/legal/. Change it there, then run: python3 tools/build_legal.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import e, icon, page, write

KEEP = {'oae': 'OAE'}
POLICIES = [('terms-and-conditions', 'Terms & Conditions'), ('privacy-policy', 'Privacy Policy'), ('community-guidelines', 'Community Guidelines'),
            ('copyright-policy', 'Copyright Policy'), ('disclaimer', 'Disclaimer'), ('advertising-policy', 'Advertising Policy'),
            ('cookie-policy', 'Cookie Policy'), ('refund-policy', 'Refund Policy'), ('faqs', 'Questions people ask')]
# slug: (intro, last updated, {first section of each group: group name}, {section number: short note})
PAGES = {
    'terms-and-conditions': ('The rules for using OAE, and what you can expect from us.', 'January 2, 2027',
        {1: 'The basics', 6: 'Using OAE', 13: 'Content, links and adverts', 17: 'Payments and closed accounts', 20: 'Privacy and security', 23: 'Legal protection', 31: 'Volunteers and contact'},
        {31: 'volunteer'}),
}

def sentence(text):
    """ABOUT OAE becomes About OAE. Only the capitals change."""
    words = text.lower().split()
    return ' '.join(KEEP.get(w, w.capitalize() if i == 0 else w) for i, w in enumerate(words))

def polish(block):
    def ul(m):
        items = [re.sub('<[^>]+>', '', x).strip() for x in re.findall(r'<li>(.*?)</li>', m[0], re.S)]
        return m[0].replace('<ul>', '<ul class="short">', 1) if len(items) > 5 and max(map(len, items)) < 46 else m[0]
    block = re.sub(r'<ul>.*?</ul>', ul, block, flags=re.S)
    block = re.sub(r'<p>([^<]{2,24}:)</p>(?=\s*<ul)', r'<h3>\1</h3>', block)  # Short lead-ins such as "You must not:"
    return re.sub(r'<p>([^<]*:)</p>(?=\s*<ul)', r'<p class="in">\1</p>', block).replace('class="placeholder-text"', 'class="reach"')

def build(slug):
    intro, date, groups, special = PAGES[slug]; title = dict(POLICIES)[slug]
    parts = re.split(r'<h2(?: id="[^"]*")?>(\d+)\.\s*(.*?)</h2>', open(f'tools/legal/{slug}.html', encoding='utf-8').read())
    toc = body = ''
    for n, name, block in zip(map(int, parts[1::3]), parts[2::3], parts[3::3]):
        key, name = special.get(n, f's{n}'), sentence(name)
        if n in groups: toc += ('</ul>' if toc else '') + f'<h3>{e(groups[n])}</h3><ul>'
        toc += f'<li><a href="#{key}">{n}. {name}</a></li>'
        body += f'<section id="{key}"{" class=mark" if n in special else ""}><h2><span>{n}.</span> {name}</h2>{polish(block)}</section>\n'
    go = '<p class="go"><a class="btn" href="#volunteer">Go to the Volunteer Terms</a></p>' if 'volunteer' in special.values() else ''
    other = ''.join(f'<li><a href="/legal/{s}/">{e(t)}</a></li>' for s, t in POLICIES if s != slug)
    write(f'legal/{slug}.html', page(title, f'{title}. {intro}', f'/legal/{slug}/', f'''<main id="main"><div class="wide head"><h1>{e(title)}</h1><p>{e(intro)}</p><p class="date">Last updated: {date}</p>{go}</div>
<div class="wide law"><nav class="toc" aria-label="Sections"><details id="toc"><summary>Find a section</summary>{toc}</ul></details></nav>
<script>if(matchMedia('(min-width:900px)').matches)document.getElementById('toc').open=true</script>
<article>{parts[0]}{body}</article></div>
<div class="wide other"><h2>Other policies</h2><ul>{other}</ul></div></main>''', css=('tools', 'legal-page'), js=('legal-page',)))

if __name__ == '__main__':
    for s in PAGES: build(s); print('built', s)
