"""Writes sitemap.xml and robots.txt for Google. Run after adding pages: python3 tools/build_sitemap.py
Blank notes, private pages and pages marked noindex are left out on purpose."""
import datetime, os, re, subprocess
from shell import SITE, e, write
SKIP = re.compile(r'^(Assets/|brain/|template|test-backend|dashboard|404|login/|signup/|novel/render|admission/updates/|media/|resources/|quizzes/post-utme/arena/)')
def words(h): return len(re.sub(r'<[^>]+>|\s+', ' ', re.sub(r'<(script|style|nav|header|footer|title)\b.*?</\1>', '', h, flags=re.S)).split())
def address(f): return '/' + re.sub(r'(^|/)index\.html$', r'\1', f) if f.endswith('index.html') else '/' + f[:-5] + '/'
def pages():
    linked = set(re.findall(r'/admission/schools/([^"/]+)\.html', open('admission/schools/index.html', encoding='utf-8').read())); out = []
    for d, dirs, files in os.walk('.'):
        dirs[:] = [x for x in dirs if not x.startswith('.') and x != 'node_modules']
        for f in files:
            p = os.path.join(d, f)[2:].replace(os.sep, '/')
            if not p.endswith('.html') or SKIP.match(p): continue
            h = open(p, encoding='utf-8', errors='ignore').read()
            if re.search(r'<meta[^>]*content="[^"]*noindex', h): continue
            m = re.match(r'admission/schools/(.+)\.html$', p)
            if m and m[1] != 'index' and m[1] not in linked: continue
            if words(h) < 25 and 'noscript' not in h: continue
            out.append((p, h))
    return sorted(out)
if __name__ == '__main__':
    when, day = {}, None
    for l in subprocess.run(['git', 'log', '--format=@%cs', '--name-only'], capture_output=True, text=True).stdout.split('\n'):
        if l.startswith('@'): day = l[1:]
        elif l: when.setdefault(l, day)
    changed = {l[3:].strip('"') for l in subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout.split('\n')}; today = datetime.date.today().isoformat(); P = pages()
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{e(SITE + address(p))}</loc><lastmod>{today if p in changed or p not in when else when[p]}</lastmod></url>\n' for p, _ in P) + '</urlset>\n')
    write('robots.txt', f'User-agent: *\nDisallow: /dashboard/\nDisallow: /login/\nDisallow: /signup/\nDisallow: /test-backend/\n\nSitemap: {SITE}/sitemap.xml\n')
    print(len(P), 'pages in the sitemap')
