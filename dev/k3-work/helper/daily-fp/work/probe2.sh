#!/bin/sh
# probe 2: read the daily's page and the two products (reads only; nothing is written in the daily folder)
R=/home/mtk/lmx-daily/20261224-111001
W=/tmp/k3-coder-daily.OAcKIA
echo "== page.md of the run"
cat "$R/page.md" 2>&1 | cut -c1-400
echo "== run folder"
ls -la "$R" 2>&1
echo "== laid1 and laid2"
ls -la "$W/laid1" "$W/laid2" 2>&1
echo "== laid2 build file"
cat "$W/laid2/lmx.build" 2>&1 | cut -c1-300
echo "== laid1 build file"
cat "$W/laid1/lmx.build" 2>&1 | cut -c1-300
echo "== line 1-3 of laid1/lmx.c and laid2/lmx.c"
head -n 3 "$W/laid1/lmx.c" | cut -c1-200
echo "--"
head -n 3 "$W/laid2/lmx.c" | cut -c1-200
echo "== laid1.log and laid2.log"
head -n 20 "$R/laid1.log" 2>&1 | cut -c1-200
echo "--"
head -n 20 "$R/laid2.log" 2>&1 | cut -c1-200
echo "== generations.log measures"
grep -a '^---' "$R/generations.log" 2>&1 | cut -c1-200
echo "== layout.log"
head -n 5 "$R/layout.log" 2>&1 | cut -c1-200
echo "== src size"
du -sh "$W/src" 2>&1
ls -la "$W/src" "$W/src/tool" 2>&1
