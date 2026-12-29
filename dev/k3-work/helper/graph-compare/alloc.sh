#!/bin/sh
# alloc.sh (helper, 29 December 2026; fifth's request): the sealed allocations of the arena (owner_behind) from the start of the translation of the xsealed sources
# (until the entry of the compile) and from the start of the product start of the same build (until lm0_graph is set), in the same tool (xsealed, -g -O0 rebuild).
# Then the first difference of the two sequences (cmp). Read only apart from /tmp/k3-helper-alloc. Output: /tmp/k3-helper-alloc/{tr,pr}.alloc
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
X=/tmp/k3-helper-xsealed
SRCTREE=/tmp/k3-fifth-xsealed/lmx-dev/kernel-3
W=/tmp/k3-helper-alloc
[ -x "$X/tool/lmx" ] && [ -f "$X/product/lmx.lmx" ] || { echo "no xsealed tool or product in $X"; exit 1; }
rm -rf "$W"
mkdir -p "$W/walk" "$W/product" || exit 2
cd "$W/walk" || exit 2
ALLOC_OUT="$W/tr.alloc" gdb -batch -x "$GC/alloc_translation.gdb" --args "$X/tool/lmx" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/tr.gdb.out" 2>&1
echo "translation allocations exit $?"
cd "$W/product" || exit 2
ln -f "$X/tool/lmx" lmx && ln -f "$X/product/lmx.lmx" lmx.lmx || exit 2
ALLOC_OUT="$W/pr.alloc" gdb -batch -x "$GC/alloc_product.gdb" --args ./lmx > "$W/pr.gdb.out" 2>&1
echo "product allocations exit $?"
echo "translation: $(grep -c '^[0-9]' "$W/tr.alloc") sealed calls; product: $(grep -c '^[0-9]' "$W/pr.alloc") sealed calls"
grep -a "^# " "$W/tr.alloc" | cut -c1-300
grep -a "^# " "$W/pr.alloc" | cut -c1-300
echo "== first difference of the two sequences:"
cmp "$W/tr.alloc" "$W/pr.alloc" && echo "identical" || cmp -l "$W/tr.alloc" "$W/pr.alloc" 2>/dev/null | head -n 1
L=$(diff "$W/tr.alloc" "$W/pr.alloc" | head -n 1 | sed 's/[acd,].*//')
echo "diff first hunk at: $(diff "$W/tr.alloc" "$W/pr.alloc" | head -n 1)"
diff "$W/tr.alloc" "$W/pr.alloc" | head -n 12 | cut -c1-200
echo "== alloc done $(date +%H:%M:%S)"
