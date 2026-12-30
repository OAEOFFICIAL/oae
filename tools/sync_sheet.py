#!/usr/bin/env python3
"""Copy the approved questions from the OAE Questions Google Sheet into the website.

  python3 tools/sync_sheet.py          (the address is in tools/sheet-url.txt)

If the Sheet cannot be read, nothing changes on the website.
"""
import base64, hashlib, io, json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT, PICS = os.path.join(ROOT, 'quizzes/data/sheet/questions.json'), os.path.join(ROOT, 'Assets/img/questions')

def get(url, tries=3):
    for n in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=180) as r: d = json.loads(r.read().decode('utf-8'))
            if not d.get('ok'): raise RuntimeError(d.get('error', 'the Sheet gave no answer'))
            return d
        except Exception:
            if n == tries - 1: raise
            time.sleep(10)

def picture(url, tab, file_id):
    """Save the picture as a small file and return its address on the website."""
    if not re.fullmatch(r'[\w-]{20,}', file_id): raise RuntimeError('bad picture link')
    name = hashlib.sha256(file_id.encode()).hexdigest()[:16] + '.webp'; path = os.path.join(PICS, name)
    if not os.path.exists(path):
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(base64.b64decode(get(f'{url}?tab={urllib.parse.quote(tab)}&picture={file_id}')['data']))))
        im.thumbnail((1200, 1200)); os.makedirs(PICS, exist_ok=True)
        im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB').save(path, 'WEBP', quality=85)
    return '/Assets/img/questions/' + name

def main():
    url = open(os.path.join(ROOT, 'tools/sheet-url.txt')).read().strip()
    if not re.fullmatch(r'https://script\.google\.com/macros/s/[\w-]+/exec', url): sys.exit('tools/sheet-url.txt does not hold a web app address')
    top = get(url)
    if top.get('version') != 2 or not top.get('ready'): print('The Sheet does not have its subject tabs yet. Nothing to do.'); return
    tabs = {}
    for tab in top['tabs']:
        rows = []
        for q in get(f'{url}?tab={urllib.parse.quote(tab)}')['rows']:
            if q.get('picture') and not q['picture'].startswith('/Assets/'):
                try: q['picture'] = picture(url, tab, q['picture'])
                except Exception as e: print(f'Left out {tab} {q["id"]}: its picture could not be used ({e})'); continue
            rows.append(q)
        tabs[tab] = rows
    count = lambda t: sum(len(v) for k, v in t.items() if k != 'Passages')
    old = json.load(open(OUT, encoding='utf-8')).get('tabs', {}) if os.path.exists(OUT) else {}
    if count(old) > 100 and count(tabs) < count(old) * .7: sys.exit(f'The Sheet went from {count(old)} to {count(tabs)} questions, so the website was left as it is.')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f: json.dump({'tabs': tabs}, f, ensure_ascii=False, indent=0)
    print(count(tabs), 'approved questions from the Sheet')

if __name__ == '__main__': main()
