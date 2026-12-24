#!/bin/bash
# room_w4.sh (haiku, 24 December 2026): (1) the acceptance of walk_check, physical, parser_set and pair by the tool of the second-batch variant (the out
# folder under /tmp/k3-coder-*, as the driver asks); (2) the count's wrapper with the current-thread fix (acceptance_run.lm2), built over f9373e0f9's
# generation into W4, and run on the parser rows 14, 42, 126 and on the root row 434 in the folder /tmp/k3-haiku-pk-probe5. Nothing is removed.
set -u
V=/tmp/k3-haiku-var195b
TOOL=/tmp/k3-haiku-gen-var195b/b/3/lmx
OUT=/tmp/k3-coder-haiku-var2-acc
if [ ! -d "$OUT" ]; then
  bash "$V/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$V" "$TOOL" "$OUT" walk_check physical parser_set pair > /tmp/k3-haiku-var2-acc.log 2>&1
  rc=$?
  echo "VAR2-ACC-END $(date +%H:%M:%S) exit $rc"
fi
GEN=/tmp/k3-haiku-count-j192/gen
TREE=/tmp/k3-haiku-tree-f9373e0f9
W4=/tmp/k3-haiku-count-j192-w4
C=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run
mkdir -p "$W4" || exit 2
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/wrapper/build_wrapper_wsl.sh "$GEN" "$W4/wrapper" "$TREE" > "$W4/wrapper-build.out" 2>&1
rc=$?
echo "W4 build exit $rc: $(tail -n 1 "$W4/wrapper-build.out" | cut -c1-140)"
P=/tmp/k3-haiku-pk-probe5
mkdir -p "$P/full" || exit 2
ln -sfn "$W4/wrapper" "$P/wrapper"
ln -sfn "$GEN" "$P/gen"
cp /tmp/k3-haiku-count-j192/population.tsv "$P/population.tsv"
cp /tmp/k3-haiku-count-j192/kernel-id "$P/kernel-id"
for i in 14 42 126 434; do
  bash "$C/case_one.sh" "$P" "$TREE" "$i"
  echo "case $i done $(date +%H:%M:%S)"
done
for i in 14 42 126 434; do
  grep "^| " "$P/full/tables/table-$i.md" 2>/dev/null | tail -n 1 | cut -c1-200
done
echo "W4-END $(date +%H:%M:%S)"
