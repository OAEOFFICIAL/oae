#!/bin/bash
# Builds every note, rebuilds the Learn page, and pushes. Use: tools/publish_notes.sh "what is new"
cd "$(dirname "$0")/.." || exit 1
python3 tools/build_notes.py >/tmp/build.log 2>&1 || { tail -5 /tmp/build.log; exit 1; }
python3 tools/build_learn.py
python3 tools/build_sitemap.py | tail -1; python3 tools/check_links.py | tail -2
git add -A; git commit -qm "$1"; git pull --rebase -q && git push -q; s=$(git rev-parse HEAD); git status -sb | head -1
for i in $(seq 12); do sleep 15; r=$(gh api repos/OAEOFFICIAL/oae/commits/$s/status --jq .state); [ "$r" = success ] && break; done; echo "$s $r"
