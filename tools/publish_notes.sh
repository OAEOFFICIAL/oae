#!/bin/bash
# Builds every note, updates the counts on the library page, and pushes. Use: tools/publish_notes.sh "what is new"
cd "$(dirname "$0")/.." || exit 1
python3 tools/build_notes.py >/tmp/build.log 2>&1 || { tail -5 /tmp/build.log; exit 1; }
python3 - <<'P'
import re,glob
p='learn/index.html'; t=open(p,encoding='utf-8',newline='').read()
for s in ('chemistry','physics','biology'):
    n=len([f for f in glob.glob(f'tools/notes/{s}/*.py') if not f.endswith('kit.py')])
    t,k=re.subn(r'(href="/learn/'+s+r'/".*?</i> )\d+( topics ready)',lambda m:m[1]+str(n)+m[2],t,count=1,flags=re.S); print(s,n,'card' if k else 'NO CARD')
open(p,'w',encoding='utf-8',newline='').write(t)
P
python3 tools/build_sitemap.py | tail -1; python3 tools/check_links.py | tail -2
git add -A; git commit -qm "$1"; git pull --rebase -q && git push -q; s=$(git rev-parse HEAD); git status -sb | head -1
for i in $(seq 12); do sleep 15; r=$(gh api repos/OAEOFFICIAL/oae/commits/$s/status --jq .state); [ "$r" = success ] && break; done; echo "$s $r"
