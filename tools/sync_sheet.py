#!/usr/bin/env python3
"""Copy the approved questions from the OAE Questions Google Sheet into the website.

  python3 tools/sync_sheet.py          (the address is in tools/sheet-url.txt)

If the Sheet cannot be read, nothing changes on the website.
"""
import base64, hashlib, io, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT, PICS = os.path.join(ROOT, 'quizzes/data/sheet/questions.json'), os.path.join(ROOT, 'Assets/img/questions')

def get(url):
    with urllib.request.urlopen(url, timeout=120) as r: d = json.loads(r.read().decode('utf-8'))
    if not d.get('ok'): raise RuntimeError(d.get('error', 'the Sheet gave no answer'))
    return d

def picture(url, file_id):
    """Save the picture as a small file and return its address on the website."""
    if not re.fullmatch(r'[\w-]{20,}', file_id): raise RuntimeError('bad picture link')
    name = hashlib.sha256(file_id.encode()).hexdigest()[:16] + '.webp'; path = os.path.join(PICS, name)
    if not os.path.exists(path):
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(base64.b64decode(get(f'{url}?picture={file_id}')['data']))))
        im.thumbnail((1200, 1200)); os.makedirs(PICS, exist_ok=True)
        im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB').save(path, 'WEBP', quality=85)
    return '/Assets/img/questions/' + name

def main():
    url = open(os.path.join(ROOT, 'tools/sheet-url.txt')).read().strip()
    if not re.fullmatch(r'https://script\.google\.com/macros/s/[\w-]+/exec', url): sys.exit('tools/sheet-url.txt does not hold a web app address')
    d = get(url); objective = []
    for q in d['objective']:
        if q.get('picture'):
            try: q['picture'] = picture(url, q['picture'])
            except Exception as e: print(f'Left out {q["id"]}: its picture could not be used ({e})'); continue
        objective.append(q)
    old = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {'objective': [], 'theory': []}
    if not objective and not d['theory'] and len(old['objective']) + len(old['theory']) > 5: sys.exit('The Sheet looks empty, so the website was left as it is.')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f: json.dump({'objective': objective, 'theory': d['theory']}, f, ensure_ascii=False, indent=1)
    print(len(objective), 'objective and', len(d['theory']), 'theory questions from the Sheet')

if __name__ == '__main__': main()
