#!/bin/sh
# run-product2-long.sh (haiku, 28 Dec 2026; the marks check of the new builder (no copy of the value cells) timed out on product 2 at 300 s, under a load
# of 20 to 30 on 16 cores, with other translations running). The same translation as generations_wsl.sh translate() does for product 2 (the product 1
# binary, TinyCC-built, translates the tree's kernel sources), with a bound of 1500 s, to tell a load from a hang: a time of a few hundred seconds means
# the load; the bound reached means the translator does not finish. Runs through the WSL room (room_wsl.sh) only.
A=/tmp/k3-coder-fast-haiku-marks/generations/a/2
T=/tmp/k3-haiku-marks-check/tree
SRC=$T/lmx-dev/kernel-3
O=/tmp/k3-coder-marks-p2
test -x "$A/lmx" || { echo "no product 1 binary: $A/lmx"; exit 2; }
test -f "$SRC/recipe.lm2" && test -f "$SRC/tool-program.lm2" || { echo "no recipe or tool-program under $SRC"; exit 2; }
rm -rf "$O"
mkdir -p "$O" || { echo "mkdir failed"; exit 2; }
cd "$O" || { echo "no cd"; exit 2; }
start=$(date +%s)
( ulimit -v $((1212 * 1024)) && exec /usr/bin/time -f "%M %e" -o "$O/run.time" timeout 1500 "$A/lmx" "$SRC/recipe.lm2" "$SRC" "$SRC/tool-program.lm2" "$O" > "$O/run.out" 2> "$O/run.err" )
code=$?
echo "product 2 by product 1, bound 1500 s: exit $code in $(( $(date +%s) - start )) s; run.time: $(cat "$O/run.time" 2>/dev/null)"
echo "written: $(ls -l "$O/lmx.c" "$O/lmx.lmx" 2>/dev/null | cut -c1-90 | tr '\n' ' ')"
echo "load: $(cut -d' ' -f1-3 /proc/loadavg) at $(date '+%H:%M:%S')"
echo "product 2 long done $(date '+%H:%M:%S')"
