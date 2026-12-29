#!/bin/sh
# graph_place.sh (helper, 29 December 2026; fifth's request for the so2 build). The tool is /tmp/k3-fifth-so2g/b/3 (its lmx.c rebuilt here with -g -O0; read only,
# hard-linked into $W). The sources are the checkout of that run, /tmp/k3-fifth-so2/lmx-dev/kernel-3.
#  1. Step 1, the translation walk: the tool translates the sources as generations do, stopped at Splice (walk_place.py, WALK_ROOT_SKIP=system: the program part).
#  2. A plain translation run (no gdb) writes its lmx.lmx and lmx.c; compared byte for byte with the so2g product.
#  3. The product start walk: the product (the same build) runs on so2g's lmx.lmx in a fresh arena; the walk holds it after lm0_graph (lmx.c:197846).
#  4. compare_place.py: structure by path, names as a set of strings, and the place of the records in the sealed and the ordinary chain.
# Nothing outside $W is written.
set -u
SRCTREE=/tmp/k3-fifth-so2/lmx-dev/kernel-3
BUILD=/tmp/k3-fifth-so2g/b/3
W=/tmp/k3-helper-graphplace
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
rm -rf "$W"
mkdir -p "$W/tool" "$W/walk" "$W/plain" "$W/product" || exit 2
ln -f "$BUILD/lmx.c" "$W/tool/lmx.c" && ln -f "$BUILD/lmx.lmx" "$W/tool/lmx.lmx" || exit 2
cd "$W/tool" || exit 2
gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
echo "stop symbols: splice $(nm lmx | grep -c l_Splice_arena_root_text_size_table_count__c1c539008e07afdf) stub $(nm lmx | grep -c l_Stub_load_graph_6d17a2e7c92190b7)"
cd "$W/walk" || exit 2
WALK_ROOT_SKIP=system WALK_OUT="$W/tool.tsv" gdb -batch -x "$GC/tool_walk_exit.gdb" --args "$W/tool/lmx" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/tool.gdb.out" 2>&1
echo "translation walk from sources exit $?"
cd "$W/plain" || exit 2
"$W/tool/lmx" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > run.out 2> run.err
echo "plain translation from sources exit $?"
cmp lmx.lmx "$BUILD/lmx.lmx" && echo "plain lmx.lmx: same as so2g" || echo "plain lmx.lmx: differs from so2g"
cmp lmx.c "$BUILD/lmx.c" && echo "plain lmx.c: same as so2g" || echo "plain lmx.c: differs from so2g"
cd "$W/product" || exit 2
ln -f "$W/tool/lmx" lmx && ln -f "$BUILD/lmx.lmx" lmx.lmx || exit 2
WALK_OUT="$W/product.tsv" gdb -batch -x "$GC/product_walk_place.gdb" --args ./lmx > "$W/product.gdb.out" 2>&1
echo "product walk exit $?"
grep -a "WALK written\|SPLICE hits\|Error\|error" "$W/tool.gdb.out" "$W/product.gdb.out" | head -n 8 | cut -c1-240
python3 -B "$GC/compare_place.py" "$W/tool.tsv" "$W/product.tsv"
echo "== graph_place done $(date +%H:%M:%S)"
