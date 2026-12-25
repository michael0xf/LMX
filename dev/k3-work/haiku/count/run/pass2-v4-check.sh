#!/bin/bash
# pass2-v4-check.sh (haiku, 24 December 2026, pass 2 of the count of f15eab394, as Opus ordered it): the harness of the product's main and nothing
# more: LMX_LIBRARIES (case_one.sh), the platforms of the arena (v3 on), the loop of turns by Stub\again\turn (v3), the exit of a turn that ended with
# success (v3), the marks of the tool's read cleared (v4), and the pages of the doc examples in the tree (html/ of the commit). First the check set of
# 25 rows (the ten controls, the nine ended rows, platforms_asked, the four rows with a wrong value and start_by_path); then, if it is as expected, the full pass.
set -u
BASE=/tmp/k3-haiku-count-f15eab394
TREE=/tmp/k3-haiku-tree-f15eab394
CO=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/count
if [ ! -d "$TREE/html" ]; then (cd /mnt/c/Nyasha_Planet/LMX && git archive f15eab394 html) | tar -x -C "$TREE" || { echo "html not added"; exit 2; }; fi
echo "tree html: $(ls "$TREE/html" | tr '\n' ' ')"
if [ ! -e "$BASE/wrapper4" ]; then
  sh "$CO/wrapper/build_wrapper_v4_wsl.sh" "$BASE/gen" "$BASE/wrapper4" "$TREE" > "$BASE/wrapper4-build.out" 2>&1 || { echo "v4 build failed"; tail -n 6 "$BASE/wrapper4-build.out"; exit 2; }
fi
tail -n 1 "$BASE/wrapper4-build.out"
P4=/tmp/k3-haiku-count-f15-p4
test ! -e "$P4" || { echo "exists $P4"; exit 2; }
mkdir -p "$P4/wrapper" "$P4/full/tables" || exit 2
ln -s "$BASE/wrapper4/product" "$P4/wrapper/product" || exit 2
ln -s "$BASE/gen" "$P4/gen" || exit 2
cp "$BASE/population.tsv" "$BASE/kernel-id" "$P4/" || exit 2
touch "$P4/pop-all"
for i in $(cat "$S/check-v4.txt"); do COUNT_TIMEOUT=20 bash "$CO/run/case_one.sh" "$P4" "$TREE" "$i"; done > "$P4/check.log" 2>&1
echo "check set done $(date +%H:%M:%S)"
for i in $(cat "$S/check-v4.txt"); do
  echo "$i: $(cat "$P4/full/runs/r$i/"process-*.out 2>/dev/null | tr -d '\r' | grep -E '^(RESULT|NOT-RUN|THREAD-LEFT)' | tr '\n' ' ' | cut -c1-200)"
done
