"""The top bar, footer and icons shared by the homepage, the JAMB page and the syllabus pages."""
import html, os, re
SITE = 'https://official-oae.vercel.app'  # change this one line when the new domain is ready, then rebuild
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); e = html.escape
def icon(name, cls='ic'):
    s = open(f'tools/syllabus/icons/{name}.svg', encoding='utf-8').read()
    return f'<svg class="{cls}" viewBox="{re.search("viewBox=.(.*?)\"", s)[1]}" aria-hidden="true">{re.search("<path.*?/>", s)[0]}</svg>'
LENS = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" style="fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round"><circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5.5 5.5"/></svg>'
SOCIAL = [('linkedin-in', 'LinkedIn', 'https://linkedin.com/in/oaeofficial123'), ('x-twitter', 'X', 'https://x.com/oaeofficial123'), ('youtube', 'YouTube', 'https://youtube.com/@oaeofficial123'), ('facebook-f', 'Facebook', 'https://facebook.com/oaeofficial123'), ('instagram', 'Instagram', 'https://instagram.com/oaeofficial123'), ('tiktok', 'TikTok', 'https://tiktok.com/@oaeofficial123'), ('telegram', 'Telegram', 'https://t.me/OAECONNECT')]
LEGAL = [('Terms & Conditions', 'terms-and-conditions'), ('Privacy Policy', 'privacy-policy'), ('Community', 'community-guidelines'), ('Disclaimer', 'disclaimer'), ('Copyright', 'copyright-policy'), ('Advertising', 'advertising-policy'), ('Cookie Policy', 'cookie-policy')]
COLS = [('About OAE', [('Who We Are', '/about/#who-we-are'), ('Our Mission', '/about/#mission'), ('Our Team', '/about/#team'), ('Our Story', '/about/#story'), ('Volunteer', '/volunteer/')]),
        ('Navigation', [('News & Updates', '/admission/updates/'), ('Past Questions', '/quizzes/practice/'), ('Study Notes', '/learn/'), ('University', '/university/'), ('Tutorials', ''), ('Coding Lessons', '')]),
        ('Exam Categories', [('JAMB Resources', '/jamb/'), ('WAEC Materials', '/waec/'), ('NECO Guides', '/neco/'), ('Post-UTME', '/quizzes/post-utme/'), ('Mock Exams', '/quizzes/practice/?exam=jamb')])]
def footer():
    link = lambda n, u: f'<a href="{u}">{e(n)}</a>' if u else f'<span class="soon">{e(n)} <i>Coming soon</i></span>'
    cols = ''.join(f'<div class="footer-col"><h3>{t}</h3>{"".join(link(*x) for x in l)}</div>' for t, l in COLS)
    return f'''<footer class="oae-footer">
<div class="footer-connect"><h3>Connect With Us</h3><hr><div class="socials-bar">{''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="OAE on {n}">{icon("brands/" + i)}</a>' for i, n, u in SOCIAL)}<a href="mailto:oaeofficial123@gmail.com" aria-label="Email OAE">{icon("envelope")}</a></div></div>
<div class="footer-top"><div class="mission-container"><img src="/oaepic2.png" alt="OAE" class="mission-img" width="150" height="150" loading="lazy"><div class="mission-text"><p class="footer-mission-summary">OAE is committed to delivering high-quality digital education from Nigeria to learners across Africa and the world. We help students pass their exams, gain admission, do well in university and build practical skills for the future.</p>
<p class="footer-updates"><a href="https://t.me/OAECONNECT" target="_blank" rel="noopener">Get updates on Telegram</a></p></div></div></div>
<div class="footer-grid">{cols}<div class="footer-col"><h3>Contact</h3><div class="contact-item">{icon("location-dot")} Lagos, Nigeria</div><a class="contact-item" href="mailto:oaeofficial123@gmail.com">{icon("envelope")} oaeofficial123@gmail.com</a><a class="contact-item" href="tel:+2347051763835">{icon("phone")} +234 705 176 3835</a><a class="contact-item" href="https://wa.me/2347051763835" target="_blank" rel="noopener">{icon("brands/whatsapp")} WhatsApp Available</a></div></div>
<div class="footer-bottom"><p>Trusted by <strong>15,000+ learners</strong> since 2023.</p><p>© 2023 to 2027 OAE, Oluwatosin Academy of Excellence. All rights reserved.</p><div class="legal-links">{''.join(f'<a href="/legal/{u}.html">{e(n)}</a>' for n, u in LEGAL)}</div></div></footer>'''
# The menu follows a student's journey. A new page goes under the stage it belongs to, and every page gets it.
# (stage, its own page, [(name, address)]). An empty address shows "Coming soon".
STAGES = [('Secondary school', '/#school', [('WAEC', '/waec/'), ('NECO', '/neco/'), ('GCE', '/gce/'), ('Study notes', '/learn/'), ('All subjects', '/notes/'), ('Practise a subject', '/quizzes/')]),
          ('Admission', '/#admission', [('JAMB', '/jamb/'), ('Post-UTME', '/quizzes/post-utme/'), ('After JAMB', '/admission/after-jamb/'), ('Schools', '/admission/schools/'), ('Cut-off marks', '/admission/cut-off-marks/'), ('Aggregate calculator', '/admission/aggregate-calculator/'), ('Subject checker', '/admission/subject-combinations/'), ('Admission chances', '/admission/chance-predictor/'), ('Career advisor', '/admission/career-advisor/'), ('Exam novels', '/learn/novels/'), ('News and updates', '/admission/updates/')]),
          ('University', '/university/', [('University home', '/university/'), ('CGPA calculator', '/university/cgpa-calculator/'), ('University English', '/learn/english/#university-english'), ('University Maths', ''), ('GST courses', ''), ('SIWES and projects', '')]),
          ('Skills', '/skills/', [('Skills home', '/skills/'), ('Learn tech', '/skills/tech/'), ('CVs and internships', '')]),
          ('Community', '/#community', [('Groups and channels', '/community/'), ('Volunteer', '/volunteer/'), ('About OAE', '/about/'), ('Contact', '/contact/')])]
def bar():
    item = lambda n, u: f'<li><a href="{u}">{e(n)}</a></li>' if u else f'<li><span>{e(n)} <i>Coming soon</i></span></li>'
    return f'''<header class="oae-bar"><link rel="stylesheet" href="/Assets/css/site-nav.css"><div class="ob-in"><a class="ob-home" href="/" aria-label="OAE home"><img src="/Assets/img/oae-logo-small.webp" width="99" height="50" alt="OAE home"></a><nav class="ob-top" aria-label="Main">{"".join(f'<a href="{u}">{e(n)}</a>' for n, u, _ in STAGES)}</nav>
<details class="ob-menu"><summary><span class="ob-x" aria-hidden="true"></span>Menu</summary><div class="ob-panel"><div class="ob-find"><input type="search" placeholder="Search OAE, or type a school" aria-label="Search OAE" autocomplete="off"><ul class="ob-hits" aria-live="polite"></ul></div><div class="ob-cols">{"".join(f'<section><h2><a href="{u}">{e(n)}</a></h2><ul>{"".join(item(*x) for x in l)}</ul></section>' for n, u, l in STAGES)}</div><p class="ob-me"><a href="/signup/">Join OAE</a><a href="/login/">Log in</a></p></div></details></div><script src="/Assets/js/site-nav.js" defer></script></header>'''
BAR = bar()
SHARE = f'{SITE}/Assets/img/oae-share.jpg'
def preview(title, desc, url, has=''):
    """The tags that make a link look right on WhatsApp, Telegram, Facebook and X. Anything already in `has` is left alone."""
    q = lambda t: html.escape(html.unescape(t), quote=True)
    own = 'property="og:image"' in has
    tags = [('property', 'og:title', q(title)), ('property', 'og:description', q(desc)), ('property', 'og:type', 'website'), ('property', 'og:url', url), ('property', 'og:site_name', 'OAE')]
    if not own: tags += [('property', 'og:image', SHARE), ('property', 'og:image:width', '1200'), ('property', 'og:image:height', '630'), ('property', 'og:image:alt', 'OAE. Learn. Grow. Succeed.')]
    tags += [('name', 'twitter:card', 'summary_large_image')]
    return ''.join(f'\n<meta {k}="{n}" content="{v}">' for k, n, v in tags if f'"{n}"' not in has)
def page(title, desc, url, body, css=('syllabus',), js=('syllabus',), head='', bar=BAR, motion=True):
    links = ''.join(f'\n<link rel="stylesheet" href="/Assets/css/{c}.css">' for c in (*css, 'footer', *(['motion'] if motion else [])))
    full = title if title.startswith('OAE: ') else f'{title} | OAE'; address = SITE + re.sub(r'index[.]html$', '', url)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#008000">
<link rel="canonical" href="{address}">{preview(full, desc, address, head)}
<link rel="icon" href="/oae.png">{head}
<link rel="preload" href="/Assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>{links}
<script>document.documentElement.className='js'</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{bar}
{body}
{footer()}
{''.join(f'<script src="/Assets/js/{j}.js"></script>' for j in (*js, *(['motion'] if motion else [])))}
</body>
</html>
'''
def write(path, text):
    if os.path.dirname(path): os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)
