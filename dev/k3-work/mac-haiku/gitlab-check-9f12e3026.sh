#!/bin/sh
# dev/k3-work/mac-haiku/gitlab-check-9f12e3026.sh (mac-haiku, 25 December 2026): the GitLab check after the pipeline of 9f12e3026.
# (1) sizes of four files on the GitLab site (after redirects) against their sizes in 9dc9f361c; (2) the introduction page opens;
# (3) one source link of the catalogue opens on GitHub. Read only: no push, no sync, no remote is touched.
# Usage (from the checkout root): sh dev/k3-work/mac-haiku/gitlab-check-9f12e3026.sh
set -u
BASE=https://michael0xf.gitlab.io/lmx
REF=9dc9f361c
echo "== (1) sizes on the GitLab site against $REF"
for f in html/commander.ru.md html/commander-service.en.md html/LMX_grammar.en.md html/LMX_semantics.ru.md; do
  ref=$(git cat-file -s "$REF:$f" 2>/dev/null || echo missing)
  tmp=$(mktemp)
  code=$(curl -sL --max-time 60 -o "$tmp" -w '%{http_code}' "$BASE/$f" 2>/dev/null)
  got=$(wc -c < "$tmp" | tr -d ' ')
  rm -f "$tmp"
  echo "$f: site $code, bytes on site $got, bytes in $REF $ref, difference $((got - ${ref:-0}))"
done
echo "== (2) the introduction page"
code=$(curl -sL --max-time 60 -o /dev/null -w '%{http_code}' "$BASE/html/introduction.html" 2>/dev/null)
echo "introduction.html: $code"
code=$(curl -sL --max-time 60 -o /dev/null -w '%{http_code}' "$BASE/html/read.html?doc=search&q=OWNER&lang=en" 2>/dev/null)
echo "search page (the reader's search, query OWNER): $code (its results are drawn by the page; check them in the browser)"
echo "== (3) one source link opens on GitHub"
code=$(curl -sL --max-time 60 -o /dev/null -w '%{http_code}' "https://github.com/michael0xf/LMX/commit/e932bfc41ce56c39eb61dccf574f5188b140d9e3" 2>/dev/null)
echo "GitHub commit 886b99ea1: $code"
