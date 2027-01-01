"""The top bar, footer and icons shared by the homepage, the JAMB page and the syllabus pages."""
import html, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); e = html.escape
def icon(name, cls='ic'):
    s = open(f'tools/syllabus/icons/{name}.svg', encoding='utf-8').read()
    return f'<svg class="{cls}" viewBox="{re.search("viewBox=.(.*?)\"", s)[1]}" aria-hidden="true">{re.search("<path.*?/>", s)[0]}</svg>'
LENS = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" style="fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round"><circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5.5 5.5"/></svg>'
COLS = [('Exams', [('JAMB', '/jamb/'), ('Post-UTME', '/quizzes/post-utme/'), ('WAEC', '/waec/'), ('NECO', '/neco/'), ('GCE', '/gce/')]),
        ('Study', [('Practice', '/quizzes/practice/'), ('JAMB syllabus', '/jamb/syllabus/'), ('English notes', '/quizzes/study-notes/english/'), ('All notes', '/notes/index.htm')]),
        ('Admission', [('Find a school', '/admission/schools/index.html'), ('Aggregate calculator', '/admission/aggregate-calculator/index.html'), ('Subject combinations', '/admission/subject-combinations/index.html'), ('Cut-off marks', '/admission/cut-off-marks/index.html'), ('After JAMB', '/admission/post-jamb/index.html')]),
        ('OAE', [('About us', '/about/'), ('Volunteer', '/volunteer/'), ('Contact', '/contact/'), ('Telegram', 'https://t.me/OAECONNECT')])]
SOCIAL = [('linkedin-in', 'LinkedIn', 'https://linkedin.com/in/oaeofficial123'), ('x-twitter', 'X', 'https://x.com/oaeofficial123'), ('youtube', 'YouTube', 'https://youtube.com/@oaeofficial123'), ('facebook-f', 'Facebook', 'https://facebook.com/oaeofficial123'), ('instagram', 'Instagram', 'https://instagram.com/oaeofficial123'), ('tiktok', 'TikTok', 'https://tiktok.com/@oaeofficial123'), ('telegram', 'Telegram', 'https://t.me/OAECONNECT')]
LEGAL = [('Terms', 'terms-and-conditions'), ('Privacy', 'privacy-policy'), ('Cookies', 'cookie-policy'), ('Copyright', 'copyright-policy'), ('Disclaimer', 'disclaimer'), ('Community rules', 'community-guidelines'), ('Advertising', 'advertising-policy')]
def footer():
    cols = ''.join(f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in l) + '</ul></div>' for t, l in COLS)
    return f'''<footer><div class="wide"><div class="cols">{cols}</div>
<p class="since"><b>15,000+ learners</b> since 2023</p>
<p>Oluwatosin Academy of Excellence, Lagos, Nigeria. <a href="mailto:oaeofficial123@gmail.com">oaeofficial123@gmail.com</a> <a href="tel:+2347051763835">+234 705 176 3835</a></p>
<div class="soc">{''.join(f'<a href="{u}" aria-label="OAE on {n}">{icon("brands/" + i)}</a>' for i, n, u in SOCIAL)}</div>
<div class="legal">{''.join(f'<a href="/legal/{u}.html">{n}</a>' for n, u in LEGAL)}</div></div></footer>'''
def page(title, desc, url, body, css=(), js=('syllabus',), head=''):
    links = ''.join(f'\n<link rel="stylesheet" href="/Assets/css/{c}.css">' for c in ('syllabus', *css))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | OAE</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0b4a2d">
<link rel="icon" href="/oae.png">{head}
<link rel="preload" href="/Assets/fonts/young-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>{links}
<script>document.documentElement.className='js'</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="wide"><a href="/" aria-label="OAE home"><img src="/Assets/img/oae-logo-small.webp" width="99" height="50" alt="OAE home"></a><nav aria-label="Main"><a href="/jamb/">JAMB</a><a class="w" href="/quizzes/post-utme/">Post-UTME</a><a href="/quizzes/study-notes/">Notes</a><a class="w" href="/admission/schools/index.html">Schools</a><a href="/quizzes/">Practice</a></nav></div></header>
{body}
{footer()}
{''.join(f'<script src="/Assets/js/{j}.js"></script>' for j in js)}
</body>
</html>
'''
def write(path, text):
    if os.path.dirname(path): os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)
