#!/bin/bash
# dbg-turns.sh (haiku, 24 December 2026): the diagnostic of the three rows that hang with the version 3 wrapper (post_main 544, post_main_fails 545,
# post_bare_number 570): the debug wrapper prints each turn (DBG lines) in the rows' own process outputs; 60 s per row; a base of its own.
set -u
BASE=/tmp/k3-haiku-count-f15eab394
TREE=/tmp/k3-haiku-tree-f15eab394
CO=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count
D=/tmp/k3-haiku-count-f15-dbg
if [ ! -e "$BASE/wrapper3dbg" ]; then
  sh "$CO/wrapper/build_wrapper_v3dbg_wsl.sh" "$BASE/gen" "$BASE/wrapper3dbg" "$TREE" > "$BASE/wrapper3dbg-build.out" 2>&1 || { echo "debug build failed"; tail -n 6 "$BASE/wrapper3dbg-build.out"; exit 2; }
fi
tail -n 1 "$BASE/wrapper3dbg-build.out"
test ! -e "$D" || { echo "exists $D"; exit 2; }
mkdir -p "$D/wrapper" "$D/full/tables" || exit 2
ln -s "$BASE/wrapper3dbg/product" "$D/wrapper/product" && ln -s "$BASE/gen" "$D/gen" && cp "$BASE/population.tsv" "$BASE/kernel-id" "$D/" && touch "$D/pop-all" || exit 2
for i in 570 544 545; do COUNT_TIMEOUT=60 bash "$CO/run/case_one.sh" "$D" "$TREE" "$i"; done > "$D/dbg.log" 2>&1
for i in 570 544 545; do echo "== I=$i"; cat "$D/full/runs/r$i/"process-*.out 2>/dev/null | tr -d '\r' | head -n 30 | cut -c1-160; done
