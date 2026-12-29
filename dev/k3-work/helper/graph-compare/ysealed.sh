#!/bin/sh
# ysealed.sh (helper, 29 December 2026; fifth's main measurement). The tool is /tmp/k3-fifth-ysealedg/b/3 (its lmx.c rebuilt here with -g -O0; read only), the sources
# /tmp/k3-fifth-ysealed/lmx-dev/kernel-3. Two graphs, both made by the same tool: (1) the graph of the translation of these sources, walked at the entry of
# Tool\arena_root_made\compile (tool_walk_compile.gdb); (2) the product start of b/3 (product_walk_ysealed.gdb, the stop after lm0_graph is set). The places
# (chunk number from the first chunk of the graph in each chain, offset = address - bytes) are compared for the same structure paths, names left out
# (compare_place.py). Output in /tmp/k3-helper-ysealed. Nothing outside it is written.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
B=/tmp/k3-fifth-ysealedg/b/3
SRCTREE=/tmp/k3-fifth-ysealed/lmx-dev/kernel-3
W=/tmp/k3-helper-ysealed
[ -f "$B/lmx.c" ] && [ -f "$B/lmx.lmx" ] || { echo "no b/3 at $B"; exit 1; }
[ -f "$SRCTREE/recipe.lm2" ] || { echo "no recipe at $SRCTREE"; exit 1; }
rm -rf "$W"
mkdir -p "$W/tool" "$W/walk" "$W/product" || exit 2
ln -f "$B/lmx.c" "$W/tool/lmx.c" && ln -f "$B/lmx.lmx" "$W/tool/lmx.lmx" || exit 2
cd "$W/tool" || exit 2
gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
cd "$W/walk" || exit 2
WALK_OUT="$W/tr.tsv" gdb -batch -x "$GC/tool_walk_compile.gdb" --args "$W/tool/lmx" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/tr.gdb.out" 2>&1
echo "translation walk at compile exit $?"
grep -a "COMPILE\|WALK written\|rror" "$W/tr.gdb.out" | head -n 4 | cut -c1-240
[ -f "$W/tr.tsv" ] || { echo "no translation walk"; exit 3; }
cd "$W/product" || exit 2
ln -f "$W/tool/lmx" lmx && ln -f "$B/lmx.lmx" lmx.lmx || exit 2
WALK_OUT="$W/pr.tsv" gdb -batch -x "$GC/product_walk_ysealed.gdb" --args ./lmx > "$W/pr.gdb.out" 2>&1
echo "product walk exit $?"
grep -a "WALK written\|rror" "$W/pr.gdb.out" | head -n 3 | cut -c1-240
[ -f "$W/pr.tsv" ] || { echo "no product walk"; exit 4; }
SHIFT=$(grep -a -o 'root children skipped [0-9]*' "$W/tr.tsv" | awk '{print $4}')
echo "shift for the comparison: ${SHIFT:-0}"
python3 -B "$GC/compare_place.py" "$W/tr.tsv" "$W/pr.tsv" "${SHIFT:-0}"
echo "== ysealed done $(date +%H:%M:%S)"
