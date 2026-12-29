#!/bin/sh
# graph_compile.sh (helper, 29 December 2026; fifth's point for the so2 build): the graph of the sources at the entry of the translation's compile
# (Tool\arena_root_made\compile, tool_walk_compile.gdb), compared with the product start walk of the same build, /tmp/k3-helper-graphplace/product.tsv
# (made by graph_place.sh with the so2g binary and lmx.lmx: the walk is the same walk_place.py with the characters texts). The tool is the so2g binary of
# graph_place.sh (its C rebuilt there with -g -O0). The shift for the comparison is the number of root children that the walk skipped (0 or 758).
# Nothing outside /tmp/k3-helper-graphcompile is written.
set -u
SRCTREE=/tmp/k3-fifth-so2/lmx-dev/kernel-3
TOOL=/tmp/k3-helper-graphplace/tool/lmx
PRODUCT=/tmp/k3-helper-graphplace/product.tsv
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
W=/tmp/k3-helper-graphcompile
[ -x "$TOOL" ] || { echo "no tool at $TOOL"; exit 1; }
[ -f "$PRODUCT" ] || { echo "no product walk at $PRODUCT"; exit 1; }
rm -rf "$W"
mkdir -p "$W/walk" || exit 2
cd "$W/walk" || exit 2
WALK_OUT="$W/tool.tsv" gdb -batch -x "$GC/tool_walk_compile.gdb" --args "$TOOL" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/tool.gdb.out" 2>&1
echo "translation walk at compile exit $?"
grep -a "COMPILE\|WALK written\|rror" "$W/tool.gdb.out" | head -n 5 | cut -c1-240
[ -f "$W/tool.tsv" ] || { echo "no walk written"; exit 3; }
SHIFT=$(grep -a -o 'root children skipped [0-9]*' "$W/tool.tsv" | awk '{print $4}')
echo "shift for the comparison: ${SHIFT:-0}"
python3 -B "$GC/compare_place.py" "$W/tool.tsv" "$PRODUCT" "${SHIFT:-0}"
echo "== graph_compile done $(date +%H:%M:%S)"
