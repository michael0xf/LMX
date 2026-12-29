#!/bin/sh
# list_tcc.sh (helper, 29 December 2026; sonnet's question, on TinyCC -g as sonnet asked): the listing of the unreached records (judge-list/patch_arena.py) on the
# 233 tool built by TinyCC with -g. Start: no arguments. After the 7-line program (/tmp/k3-helper-size/prog-7.lm2). The allocation callers are named by gdb
# (unreached_map_gdb.py). Done line: == tcc list234 done.
set -u
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-list
G=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost
B=/tmp/k3-coder-fast-bm234/generations/tool-gcc
TREE=/tmp/k3-tree-opus-bm234
P=/tmp/k3-helper-list234
ulimit -s 524288
rm -rf "$P"; mkdir -p "$P/tr/src" "$P/tr/out" || exit 2
cp "$B/lmx.c" "$B/lmx.lmx" "$B/lmx.build" "$P/" || exit 2
python3 -I "$J/patch_arena.py" "$P/lmx.c" > "$P/patch.out" 2>&1 || { echo "patch failed"; exit 1; }
sh "$G/tcc_build.sh" "$TREE" "$P/lmx.build" "$P/lmx-walk" "$P/lmx.c" > "$P/build.out" 2>&1 || { echo "build failed"; head -n 5 "$P/build.out"; exit 1; }
cp "$P/lmx.lmx" "$P/lmx-walk.lmx" || exit 2
cd "$P" && LM_GAPS=1 ./lmx-walk > start.txt 2>&1
echo "start exit $?"
cp /tmp/k3-helper-size/prog-7.lm2 "$P/tr/src/program.lm2" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$P/tr/src/recipe.lm2"
cd "$P/tr/out" && LM_GAPS=1 ../../lmx-walk ../src/recipe.lm2 ../src ../src/program.lm2 . > run.txt 2>&1
echo "translation exit $?"
python3 -B "$J/unreached_map_gdb.py" "$P/lmx-walk" "$P/start.txt" "$P/start.tsv"
python3 -B "$J/unreached_map_gdb.py" "$P/lmx-walk" "$P/tr/out/run.txt" "$P/tr.tsv"
echo "== tcc list234 done"
