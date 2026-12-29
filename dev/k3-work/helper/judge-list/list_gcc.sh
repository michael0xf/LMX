#!/bin/sh
# list_gcc.sh (helper, 29 December 2026; sonnet's question): the listing of the unreached records (judge-list/patch_arena.py) on the 233 tool built by gcc -g -O0,
# because the TinyCC binary has no symbols and the allocation sites cannot be named. Start: no arguments. After the text: the translation of the 7-line program
# (/tmp/k3-helper-size/prog-7.lm2). Then unreached_map.py names the allocation sites from nm of this same binary. Done line: == gcc list done.
set -u
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-list
B=/tmp/k3-fifth-v233g/b/3
P=/tmp/k3-helper-listgcc
ulimit -s 524288
rm -rf "$P"; mkdir -p "$P/tr/src" "$P/tr/out" || exit 2
cp "$B/lmx.c" "$P/lmx.c" && cp "$B/lmx.lmx" "$P/lmx.lmx" || exit 2
python3 -I "$J/patch_arena.py" "$P/lmx.c" > "$P/patch.out" 2>&1 || { echo "patch failed"; exit 1; }
cd "$P" && gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx-walk lmx.c -latomic -lm || { echo "build failed"; exit 1; }
cp "$P/lmx.lmx" "$P/lmx-walk.lmx" || exit 2
LM_GAPS=1 ./lmx-walk > "$P/start.txt" 2>&1
echo "start exit $?"
cp /tmp/k3-helper-size/prog-7.lm2 "$P/tr/src/program.lm2" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$P/tr/src/recipe.lm2"
cd "$P/tr/out" && LM_GAPS=1 ../../lmx-walk ../src/recipe.lm2 ../src ../src/program.lm2 . > run.txt 2>&1
echo "translation exit $?"
python3 -B "$J/unreached_map.py" "$P/lmx-walk" "$P/start.txt" "$P/start.tsv"
python3 -B "$J/unreached_map.py" "$P/lmx-walk" "$P/tr/out/run.txt" "$P/tr.tsv"
echo "== gcc list done"
