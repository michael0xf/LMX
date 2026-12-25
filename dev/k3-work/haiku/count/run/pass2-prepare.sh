#!/bin/bash
# pass2-prepare.sh (haiku, 24 December 2026, pass 2 of the interpreted count of f15eab394): the harness of pass 2 as Opus ordered it: what the product's
# main does and nothing more: LMX_LIBRARIES (case_one.sh), the platforms of the arena, the loop of turns by Stub\again\turn, and the exit of a turn that
# ended with success (wrapper version 3). 1. the wrapper of version 3, built with the shared translator (room). 2. the base of pass 2 in a folder of its
# own (links: the generation, the population, the wrapper's product). 3. the twenty check rows (the nine ended rows, platforms_asked, ten controls that
# were value same) run in that base, to see the change before the full pass. Everything runs in one room job; nothing of the base f15eab394 changes.
set -u
BASE=/tmp/k3-haiku-count-f15eab394
TREE=/tmp/k3-haiku-tree-f15eab394
CO=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/count
P2=/tmp/k3-haiku-count-f15-p2
if [ ! -e "$BASE/wrapper3" ]; then
  sh "$CO/wrapper/build_wrapper_v3_wsl.sh" "$BASE/gen" "$BASE/wrapper3" "$TREE" > "$BASE/wrapper3-build.out" 2>&1 || { echo "v3 build failed"; tail -n 6 "$BASE/wrapper3-build.out"; exit 2; }
fi
tail -n 1 "$BASE/wrapper3-build.out"
test ! -e "$P2" || { echo "exists $P2"; exit 2; }
mkdir -p "$P2/wrapper" || exit 2
ln -s "$BASE/wrapper3/product" "$P2/wrapper/product" || exit 2
ln -s "$BASE/gen" "$P2/gen" || exit 2
cp "$BASE/population.tsv" "$BASE/kernel-id" "$P2/" || exit 2
touch "$P2/pop-all"
mkdir -p "$P2/full/tables" || exit 2
for i in $(cat "$S/v2-indices.txt"); do bash "$CO/run/case_one.sh" "$P2" "$TREE" "$i"; done > "$P2/check.log" 2>&1
echo "check rows done $(date +%H:%M:%S)"
for i in $(cat "$S/v2-indices.txt"); do
  echo "$i: $(cat "$P2/full/runs/r$i/"process-*.out 2>/dev/null | tr -d '\r' | grep -E '^(RESULT|NOT-RUN|THREAD-LEFT)' | tr '\n' ' ' | cut -c1-200)"
done
