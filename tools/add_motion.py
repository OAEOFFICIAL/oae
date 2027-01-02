"""Puts the site's motion on every page that does not have it yet. Run after adding pages: python3 tools/add_motion.py
The homepage, volunteer pages and the sign-in pages have their own movement or must stay plain, so they are left out."""
import os, re, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIP = re.compile(r'^(index\.html|volunteer/|login/|signup/|dashboard\.html|test-backend\.html|Assets/|tools/|media/quiz)')
CSS, JS = '<link rel="stylesheet" href="/Assets/css/motion.css">', '<script src="/Assets/js/motion.js"></script>'
files = subprocess.run(['git', 'ls-files', '-o', '-c', '--exclude-standard', '*.html'], capture_output=True, text=True).stdout.split('\n'); n = 0; odd = []
for f in files:
    if not f or SKIP.match(f) or not os.path.exists(f): continue
    t = old = open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
    if '</head>' not in t or '</body>' not in t: odd.append(f); continue
    if CSS not in t:
        links = [m for m in re.finditer(r'<link[^>]+stylesheet[^>]*>', t[:t.index('</head>')])]
        at = links[-1].end() if links else t.index('</head>'); t = t[:at] + nl + CSS + ('' if links else nl) + t[at:]
    if JS not in t:
        at = t.rindex('</body>'); gap = '' if t[:at].endswith('\n') else nl; t = t[:at] + gap + JS + nl + t[at:]
    if t != old: open(f, 'w', encoding='utf-8', newline='').write(t); n += 1
print(n, 'pages changed.', 'Left alone, not full pages:' if odd else '', *odd)
