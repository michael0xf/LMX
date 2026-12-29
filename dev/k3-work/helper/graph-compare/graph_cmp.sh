#!/bin/sh
# graph_cmp.sh (helper, 29 December 2026; fifth's request): the whole graph at translation (tool_walk.gdb: Splice held) and at the product start
# (product_walk.gdb: after lm0_graph =) of the same text, of the 233 build (fifth's b/3: lmx.c, lmx.lmx; only read, hard-linked into $W).
# The -g -O0 build is made with the flags of job_233g.sh. The two walks are compared by path (compare_graphs.py).
set -u
SRC=/tmp/k3-fifth-v233g/b/3
W=/tmp/k3-helper-graphcmp
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
rm -rf "$W"
mkdir -p "$W/tool" "$W/src" || exit 2
ln -f "$SRC/lmx.c" "$W/tool/lmx.c" && ln -f "$SRC/lmx.lmx" "$W/tool/lmx.lmx" || exit 2
cd "$W/tool" || exit 2
gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
echo "stop symbols: splice $(nm lmx | grep -c l_Splice_arena_root_text_size_table_count__c1c539008e07afdf) stub $(nm lmx | grep -c l_Stub_load_graph_6d17a2e7c92190b7)"
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$W/src/recipe.lm2"
cp "$W/tool/lmx.lmx" "$W/src/program.lm2"
WALK_OUT="$W/tool.tsv" gdb -batch -x "$GC/tool_walk.gdb" --args ./lmx "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" . > "$W/tool.gdb.out" 2>&1
echo "translation walk exit $?"
WALK_OUT="$W/product.tsv" gdb -batch -x "$GC/product_walk.gdb" --args ./lmx > "$W/product.gdb.out" 2>&1
echo "product walk exit $?"
grep -a "WALK written\|Error\|error" "$W/tool.gdb.out" "$W/product.gdb.out" | head -n 6 | cut -c1-200
python3 "$GC/compare_graphs.py" "$W/tool.tsv" "$W/product.tsv"
echo "== graph_cmp done $(date +%H:%M:%S)"
