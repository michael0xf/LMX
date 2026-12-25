#!/bin/bash
# v2-experiment.sh (haiku, 24 December 2026, pass 3): the wrapper of version 2 (acceptance_run_v2.lm2: the platforms of the program, and the next
# turns after a turn that sys.endturn() ended) on 20 rows: the nine ended rows of pass 1, platforms_asked, and ten rows that were value same
# (controls: they must not change). The kernel is the one of the base (f15eab394, its generated sources); the translator is the shared one.
# The base is BASE2, a folder of its own that links the generation and the product of the wrapper version 2; the base f15eab394 is not changed.
set -u
BASE=/tmp/k3-haiku-count-f15eab394
TREE=/tmp/k3-haiku-tree-f15eab394
CO=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/count
B2=/tmp/k3-haiku-count-f15-w2
if [ ! -e "$BASE/wrapper2" ]; then
  sh "$CO/wrapper/build_wrapper_v2_wsl.sh" "$BASE/gen" "$BASE/wrapper2" "$TREE" > "$BASE/wrapper2-build.out" 2>&1 || { echo "v2 build failed"; tail -n 6 "$BASE/wrapper2-build.out"; exit 2; }
fi
tail -n 2 "$BASE/wrapper2-build.out"
test ! -e "$B2" || { echo "exists $B2"; exit 2; }
mkdir -p "$B2/wrapper" || exit 2
ln -s "$BASE/wrapper2/product" "$B2/wrapper/product" || exit 2
ln -s "$BASE/gen" "$B2/gen" || exit 2
cp "$BASE/population.tsv" "$BASE/kernel-id" "$B2/" || exit 2
touch "$B2/pop-all"
mkdir -p "$B2/full/tables" || exit 2
for i in $(cat "$S/v2-indices.txt"); do COUNT_TIMEOUT=20 bash "$CO/run/case_one.sh" "$B2" "$TREE" "$i"; done > "$B2/exp.log" 2>&1
echo "experiment done $(date +%H:%M:%S)"
for i in $(cat "$S/v2-indices.txt"); do
  echo "$i: $(cat "$B2/full/runs/r$i/"process-*.out 2>/dev/null | tr -d '\r' | grep -E '^(RESULT|NOT-RUN|THREAD-LEFT)' | tr '\n' ' ' | cut -c1-220)"
done
