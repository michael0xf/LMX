#!/bin/sh
# path_words.sh (helper, 29 December 2026; fifth's request): for the paths 1-3 (paths-words.txt), at each level the children of the cell's structure with their words
# (name children) and the values of the neighbouring leaves of the same parent, in the translation at the entry of Tool\arena_root_made\compile and in the product
# start of the so2g build. Read only. Output: /tmp/k3-helper-pathwords/{translation,product}.out
set -u
SRCTREE=/tmp/k3-fifth-so2/lmx-dev/kernel-3
TOOL=/tmp/k3-helper-graphplace/tool/lmx
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
W=/tmp/k3-helper-pathwords
[ -x "$TOOL" ] || { echo "no tool at $TOOL"; exit 1; }
rm -rf "$W"
mkdir -p "$W/translation" "$W/product" || exit 2
cd "$W/translation" || exit 2
gdb -batch -x "$GC/words_compile.gdb" --args "$TOOL" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/translation.out" 2>&1
echo "translation words exit $?"
cd "$W/product" || exit 2
ln -f "$TOOL" lmx && ln -f /tmp/k3-helper-graphplace/product/lmx.lmx lmx.lmx || exit 2
gdb -batch -x "$GC/words_product.gdb" --args ./lmx > "$W/product.out" 2>&1
echo "product words exit $?"
echo "== translation"
grep -a -v "^\[\|Breakpoint\|libthread\|^Using\|^$" "$W/translation.out" | cut -c1-300 | head -n 260
echo "== product"
grep -a -v "^\[\|Breakpoint\|libthread\|^Using\|^$" "$W/product.out" | cut -c1-300 | head -n 260
echo "== path_words done $(date +%H:%M:%S)"
