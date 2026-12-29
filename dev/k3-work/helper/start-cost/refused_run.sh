#!/bin/sh
# refused_run.sh (helper, 29 December 2026; sonnet's question): the 233 tool (fifth's b/3) with the judge's patch (judge-copy/patch_arena.py), built -g -O0 in
# /tmp/k3-helper-refused, stopped at the program's remainder append, where refused_probe.py appends the refused text "(" once. Output: /tmp/k3-helper-refused/out.txt.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-copy
B=/tmp/k3-fifth-v233g/b/3
W=/tmp/k3-helper-refused
ulimit -s 524288
rm -rf "$W"; mkdir -p "$W/run" || exit 2
cp "$B/lmx.c" "$W/lmx.c" && cp "$B/lmx.lmx" "$W/lmx.lmx" || exit 2
python3 -I "$J/patch_arena.py" "$W/lmx.c" > "$W/patch.out" 2>&1 || { echo "patch failed"; exit 1; }
cd "$W" && gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
LINE=$(grep -nF 'bytes_count_refusal_c_64b144d32f173a20(arena, root, text + split' lmx.c | tail -n 1 | cut -d: -f1)
[ -n "$LINE" ] || { echo "no program append line"; exit 1; }
echo "program append line: $LINE"
sed "s/@LINE@/$LINE/" "$GC/refused_probe.gdb" > "$W/run/refused.gdb" || exit 2
cp "$W/lmx" "$W/run/lmx" && cp "$B/lmx.lmx" "$W/run/lmx.lmx" || exit 2
cd "$W/run" && LM_GAPS=1 gdb -batch -x refused.gdb --args ./lmx > "$W/out.txt" 2>&1
echo "run exit $?"
grep -a "^MARK\|^REFUSED\|^GAPS unreached by kind\|^NAMES rows\|^OWNER sealed chunks\|^REST" "$W/out.txt" | cut -c1-200
echo "== refused done"
