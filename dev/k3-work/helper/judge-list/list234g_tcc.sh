#!/bin/sh
# list234g_tcc.sh (helper, 2 January 2027; sonnet's question, plan 78, point 1): the listing of the unreached records (judge-list/patch_arena.py) on the tool of the
# rebuilt 234 tree (its generation 3, b/3, equal since 15:09), built by TinyCC -g with the tree's flags (tcc_build.sh). Start: no arguments. After a 7-line program
# (generated here: seven declarations and the root line), translated with the kernel's own recipe and sources. The allocation callers are named by gdb
# (unreached_map_gdb.py). Done line: == tcc list234g done.
set -u
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-list
G=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost
B3=/tmp/k3-coder-fast-gn234/generations/b/3
TREE=/tmp/k3-tree-opus-gn234
P=/tmp/k3-helper-list234g
ulimit -s 524288
rm -rf "$P"; mkdir -p "$P/tr/out" "$P/prog" || exit 2
cp "$B3/lmx.c" "$B3/lmx.lmx" "$B3/lmx.build" "$P/" || exit 2
python3 -I "$J/patch_arena.py" "$P/lmx.c" > "$P/patch.out" 2>&1 || { echo "patch failed"; exit 1; }
sh "$G/tcc_build.sh" "$TREE" "$P/lmx.build" "$P/lmx-walk" "$P/lmx.c" > "$P/build.out" 2>&1 || { echo "build failed"; head -n 5 "$P/build.out"; exit 1; }
cp "$P/lmx.lmx" "$P/lmx-walk.lmx" || exit 2
cd "$P" && LM_GAPS=1 ./lmx-walk > start.txt 2>&1
echo "start exit $?"
{ echo 'Main:'; echo '    return: int'; echo '    run:'; i=1
  while [ "$i" -le 7 ]; do echo "        n$i :int $i"; i=$((i + 1)); done
  echo '        return: 0'; echo 'Main\run()'; } > "$P/prog/prog7.lm2" || exit 2
cd "$P/tr/out" && LM_GAPS=1 ../../lmx-walk "$TREE/lmx-dev/kernel-3/recipe.lm2" "$TREE/lmx-dev/kernel-3" "$P/prog/prog7.lm2" . > run.txt 2>&1
echo "translation exit $?"
python3 -B "$J/unreached_map_gdb.py" "$P/lmx-walk" "$P/start.txt" "$P/start.tsv"
python3 -B "$J/unreached_map_gdb.py" "$P/lmx-walk" "$P/tr/out/run.txt" "$P/tr.tsv"
echo "== tcc list234g done"
