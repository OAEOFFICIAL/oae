"""Puts the same menu and footer on every page. The links are in tools/shell.py. Run after changing them: python3 tools/same_shell.py
Login, sign-up, the dashboard and the test page are left alone."""
import re, subprocess, collections
from shell import BAR, footer
SKIP = re.compile(r'^(login/|signup/|dashboard\.html|test-backend\.html|Assets/|tools/|media/quiz)')
NAV = r'<nav\b[^>]*class="(?:oae-navbar|quiz-navbar|navbar|navbar-desktop|navbar-mobile|mobile-bottom-nav|site)"[^>]*>.*?</nav>'
OLDJS = re.compile(r'[ \t]*<script[^>]*src="[^"]*/(?:post-jamb-navbar|quiz-navbar|navbar|navbar-old|notes-nav-bar)\.js"[^>]*>\s*</script>\r?\n?')
FOOT = footer(); n = collections.Counter()
for f in subprocess.run(['git', 'ls-files', '-o', '-c', '--exclude-standard', '*.html'], capture_output=True, text=True).stdout.split('\n'):
    if not f or SKIP.match(f): continue
    try: old = t = open(f, encoding='utf-8', newline='').read()
    except FileNotFoundError: continue
    if '<body' not in t: continue
    crlf = '\r\n' in t; bar, foot = (x.replace('\n', '\r\n') if crlf else x for x in (BAR, FOOT))
    t, k = re.subn(r'<header class="(?:oae-bar|bar)">.*?</header>', lambda m: bar, t, count=1, flags=re.S)
    if not k:
        t, k = re.subn(NAV, '', t, flags=re.S); t = re.sub(r'(<body[^>]*>(?:\s*<a class="skip".*?</a>)?)', lambda m: m[1] + ('\r\n' if crlf else '\n') + bar, t, count=1, flags=re.S); n['old or missing menu'] += 1
        t = OLDJS.sub('', t)
    t, k = re.subn(r'<footer\b[^>]*class="(?:oae-footer|footer)"[^>]*>.*?</footer>', lambda m: foot, t, count=1, flags=re.S)
    if not k: t = t[:(i := min(x for x in (t.rfind('</body>'), t.find('<script', max(t.rfind('</main>'), 0))) if x > 0))] + foot + '\n' + t[i:]; n['no footer before'] += 1; print('  footer added:', f)
    if 'css/footer.css' not in t: t = t.replace('</head>', '<link rel="stylesheet" href="/Assets/css/footer.css">\n</head>', 1)
    if t != old: open(f, 'w', encoding='utf-8', newline='').write(t); n['changed'] += 1
print(dict(n))
