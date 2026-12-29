#!/bin/sh
# refused_tcc.sh (helper, 29 December 2026; sonnet's question, on TinyCC -g): the 233 tool with the judge's patch, built by TinyCC -g (tcc_build.sh), stopped at the
# program's remainder append, where refused_probe.py appends the refused text "(" once. Output: /tmp/k3-helper-refused/out.txt. Done line: == refused done.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-copy
B=/tmp/k3-fifth-v233g/b/3
TREE=/tmp/k3-tree-sonnet-232
W=/tmp/k3-helper-refused
ulimit -s 524288
rm -rf "$W"; mkdir -p "$W/run" || exit 2
cp "$B/lmx.c" "$W/lmx.c" && cp "$B/lmx.lmx" "$W/lmx.lmx" && cp "$B/lmx.build" "$W/lmx.build" || exit 2
python3 -I "$J/patch_arena.py" "$W/lmx.c" > "$W/patch.out" 2>&1 || { echo "patch failed"; exit 1; }
sh "$GC/tcc_build.sh" "$TREE" "$W/lmx.build" "$W/lmx" "$W/lmx.c" > "$W/build.out" 2>&1 || { echo "build failed"; head -n 5 "$W/build.out"; exit 1; }
LINE=$(grep -nF 'bytes_count_refusal_c_64b144d32f173a20(arena, root, text + split' "$W/lmx.c" | tail -n 1 | cut -d: -f1)
[ -n "$LINE" ] || { echo "no program append line"; exit 1; }
echo "program append line: $LINE"
sed "s/@LINE@/$LINE/" "$GC/refused_probe.gdb" > "$W/run/refused.gdb" || exit 2
cp "$W/lmx" "$W/run/lmx" && cp "$B/lmx.lmx" "$W/run/lmx.lmx" || exit 2
cd "$W/run" && LM_GAPS=1 gdb -batch -x refused.gdb --args ./lmx > "$W/out.txt" 2>&1
echo "run exit $?"
grep -a "^MARK\|^REFUSED\|^GAPS unreached by kind\|^NAMES rows\|^OWNER sealed chunks\|^REST" "$W/out.txt" | cut -c1-200
echo "== refused done"
