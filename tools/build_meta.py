"""Keeps every public page ready for Google and WhatsApp. Safe to run again and again.
   1. Adds the link preview tags to any page that does not have them.
   2. Shows the true number of questions on each JAMB subject page."""
import glob, html, json, re, sys
from shell import SITE, preview
def counts():
    subjects = json.load(open('quizzes/bank/index.json', encoding='utf-8'))['subjects']
    for path in glob.glob('quizzes/jamb/*/index.html'):
        s = open(path, encoding='utf-8', newline='').read(); sid = path.split('/')[2]
        if sid not in subjects: continue
        new, n = re.subn(r'(<span class="stat-number">)[\d,]+(</span>\s*<span class="stat-label">Questions</span>)', lambda m: f'{m[1]}{subjects[sid]["count"]}{m[2]}', s, count=1)
        if n != 1: print('No question count found on', path)
        if new != s: open(path, 'w', encoding='utf-8', newline='').write(new); print(sid, 'now says', subjects[sid]['count'])
def previews():
    done = 0
    for path in glob.glob('**/*.html', recursive=True):
        s = open(path, encoding='utf-8', newline='').read(); head = s.split('</head>')[0]
        t = re.search(r'<title>(.*?)</title>', head, re.S); d = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', head); c = re.search(r'<link rel="canonical" href="([^"]*)"\s*/?>', head)
        if not (t and d and c) or 'noindex' in head or not c[1].startswith(SITE): continue
        tags = preview(html.unescape(t[1].strip()), d[1], c[1], head)
        if not tags: continue
        if '\r\n' in head: tags = tags.replace('\n', '\r\n')
        open(path, 'w', encoding='utf-8', newline='').write(s[:c.end()] + tags + s[c.end():]); done += 1
    print(done, 'pages given preview tags')
if __name__ == '__main__':
    counts()
    if 'counts' not in sys.argv: previews()  # the hourly question job only needs the counts
