#!/bin/sh
# path_probe.sh (helper, 29 December 2026; fifth's request): the names along the three paths with a different family and the two extra absent_size paths
# (paths-so2.txt), in the translation's graph at the entry of Tool\arena_root_made\compile, and in the product start of the so2g build. Read only: the tool
# is the so2g binary of graph_place.sh (/tmp/k3-helper-graphplace/tool/lmx), the product is its lmx.lmx. Output: /tmp/k3-helper-pathprobe/{translation,product}.out
set -u
SRCTREE=/tmp/k3-fifth-so2/lmx-dev/kernel-3
TOOL=/tmp/k3-helper-graphplace/tool/lmx
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
W=/tmp/k3-helper-pathprobe
[ -x "$TOOL" ] || { echo "no tool at $TOOL"; exit 1; }
rm -rf "$W"
mkdir -p "$W/translation" "$W/product" || exit 2
cd "$W/translation" || exit 2
gdb -batch -x "$GC/probe_compile.gdb" --args "$TOOL" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/translation.out" 2>&1
echo "translation probe exit $?"
cd "$W/product" || exit 2
ln -f "$TOOL" lmx && ln -f /tmp/k3-helper-graphplace/product/lmx.lmx lmx.lmx || exit 2
gdb -batch -x "$GC/probe_product.gdb" --args ./lmx > "$W/product.out" 2>&1
echo "product probe exit $?"
echo "== translation paths"
grep -a -A 30 "^PATH " "$W/translation.out" | grep -a -v "^\[\|Breakpoint\|libthread" | cut -c1-400 | head -n 120
echo "== product paths"
grep -a -A 30 "^PATH " "$W/product.out" | grep -a -v "^\[\|Breakpoint\|libthread" | cut -c1-400 | head -n 120
echo "== path_probe done $(date +%H:%M:%S)"
