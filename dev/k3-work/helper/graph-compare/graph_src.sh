#!/bin/sh
# graph_src.sh (helper, 29 December 2026; fifth's request: the translation FROM SOURCES against the product start, for the question whether toLmx
# builds the same structure as the sources). Steps:
#  1. The translator is fifth's 233 build (b/3: lmx.c, lmx.lmx), built here with the -g -O0 flags of graph_cmp.sh; read only, hard-linked into $W.
#  2. The translation walk: the translator runs on the sources as generations do (recipe, sources folder, tool-program, output folder), and tool_walk.gdb
#     holds it at Splice; the graph of the sources is walked there.
#  3. A plain run of the same translator (no gdb) writes its own lmx.lmx and lmx.c; they are compared byte for byte with b/3.
#  4. The product walk: the same build runs in a folder with b/3's lmx.lmx, and product_walk.gdb holds it after lm0_graph = (the graph loaded from lmx.lmx).
# Nothing outside $W is written. Each walk line: path, family, length, and the name text where walk_all.py reads it.
set -u
SRCTREE=/tmp/k3-fifth-v233/lmx-dev/kernel-3
BUILD=/tmp/k3-fifth-v233g/b/3
W=/tmp/k3-helper-graphsrc
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
rm -rf "$W"
mkdir -p "$W/tool" "$W/walk" "$W/plain" "$W/product" || exit 2
ln -f "$BUILD/lmx.c" "$W/tool/lmx.c" && ln -f "$BUILD/lmx.lmx" "$W/tool/lmx.lmx" || exit 2
cd "$W/tool" || exit 2
gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
echo "stop symbols: splice $(nm lmx | grep -c l_Splice_arena_root_text_size_table_count__c1c539008e07afdf) stub $(nm lmx | grep -c l_Stub_load_graph_6d17a2e7c92190b7)"
cd "$W/walk" || exit 2
WALK_ROOT_SKIP=system WALK_OUT="$W/tool.tsv" gdb -batch -x "$GC/tool_walk.gdb" --args "$W/tool/lmx" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/tool.gdb.out" 2>&1
echo "translation walk from sources exit $?"
cd "$W/plain" || exit 2
"$W/tool/lmx" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > run.out 2> run.err
echo "plain translation from sources exit $?"
cmp lmx.lmx "$BUILD/lmx.lmx" && echo "plain lmx.lmx: same as b/3" || echo "plain lmx.lmx: differs from b/3"
cmp lmx.c "$BUILD/lmx.c" && echo "plain lmx.c: same as b/3" || echo "plain lmx.c: differs from b/3"
cd "$W/product" || exit 2
ln -f "$W/tool/lmx" lmx && ln -f "$BUILD/lmx.lmx" lmx.lmx || exit 2
WALK_OUT="$W/product.tsv" gdb -batch -x "$GC/product_walk.gdb" --args ./lmx > "$W/product.gdb.out" 2>&1
echo "product walk exit $?"
grep -a "WALK written\|Error\|error" "$W/tool.gdb.out" "$W/product.gdb.out" | head -n 6 | cut -c1-220
python3 "$GC/compare_src.py" "$W/tool.tsv" "$W/product.tsv"
echo "== graph_src done $(date +%H:%M:%S)"
