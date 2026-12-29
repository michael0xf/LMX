#!/bin/sh
# tiny.sh (helper, 29 December 2026; fifth's request): a tiny program with the suspicious literal forms ('0' as a char, 0U, 0 and 5; tiny/program.lm2),
# translated by the so2g binary as a program. The pair: the translation graph (the walk at the entry of Tool\arena_root_made\compile, WALK_ROOT_SKIP_FORCE=0)
# against the product graph after toLmx (the product start loads the program's own lmx.lmx: product_walk_place.gdb). Nothing outside /tmp/k3-helper-tiny is written.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
TOOL=/tmp/k3-helper-graphplace/tool/lmx
W=/tmp/k3-helper-tiny
[ -x "$TOOL" ] || { echo "no tool at $TOOL"; exit 1; }
rm -rf "$W"
mkdir -p "$W/src" "$W/walk" "$W/plain" "$W/product" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$W/src/recipe.lm2"
cp "$GC/tiny/program.lm2" "$W/src/program.lm2" || exit 2
cd "$W/walk" || exit 2
WALK_ROOT_SKIP_FORCE=system WALK_OUT="$W/tr.tsv" gdb -batch -x "$GC/tool_walk_compile.gdb" --args "$TOOL" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" . > "$W/tr.gdb.out" 2>&1
echo "translation walk exit $?"
grep -a "COMPILE\|WALK written\|rror" "$W/tr.gdb.out" | head -n 4 | cut -c1-220
cd "$W/plain" || exit 2
"$TOOL" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" . > run.out 2> run.err
echo "plain translation exit $? (lmx.lmx: $(wc -c < lmx.lmx 2>/dev/null) bytes)"
head -n 3 run.err | cut -c1-220
cd "$W/product" || exit 2
ln -f "$TOOL" lmx && ln -f "$W/plain/lmx.lmx" lmx.lmx || { echo "no lmx.lmx from the translation"; exit 3; }
WALK_OUT="$W/pr.tsv" gdb -batch -x "$GC/product_walk_place.gdb" --args ./lmx > "$W/pr.gdb.out" 2>&1
echo "product walk exit $?"
grep -a "WALK written\|rror" "$W/pr.gdb.out" | head -n 3 | cut -c1-220
[ -f "$W/tr.tsv" ] && [ -f "$W/pr.tsv" ] || { echo "a walk is missing"; exit 4; }
SHIFT=$(grep -a -o 'root children skipped [0-9]*' "$W/tr.tsv" | awk '{print $4}')
echo "shift for the comparison: ${SHIFT:-0}"
python3 -B "$GC/compare_place.py" "$W/tr.tsv" "$W/pr.tsv" "${SHIFT:-0}"
echo "== tiny done $(date +%H:%M:%S)"
