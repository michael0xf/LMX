#!/bin/sh
# wait-cost.sh (helper, 29 December 2026; fifth's request for 72.3: the price of the waiting cells on the start of the kernel, on fifth's 233D tool).
# 1) a copy of fifth's 233D files (lmx.c, lmx.lmx, lmx.build, lmx) in /tmp/k3-helper-wait; the tool is built again with -g and the switches of lmx.build;
#    the text size is compared with fifth's binary (equal text means the same code);
# 2) callgrind of the start (no arguments): the total Ir, the inclusive Ir of the owing function, of the function that holds the write of a waiting cell
#    (l_Builder_arena_root_from_graph_da0d642ffe7aed65), and of Emit's waited; the self Ir of lmx.c lines 36955-36970 (the write of a waiting cell:
#    C lines, the C source has no #line directives, so builder.lm2 lines are not in the debug info);
# 3) gdb with wait.py: every call of the owing function (chain length before, after, the cells closed) and every write of a waiting cell.
set -u
SRC=/tmp/k3-fifth-v233g/b/3
W=/tmp/k3-helper-wait
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/wait-cost
if [ -e "$W" ]; then echo "work folder exists, not run: $W"; exit 2; fi
mkdir -p "$W" || exit 2
for f in lmx.c lmx.lmx lmx.build lmx; do cp "$SRC/$f" "$W/" || { echo "cannot copy $f from fifth's folder"; exit 2; }; done
cd "$W" || exit 2
SW=$(grep '^default.switches=' lmx.build | cut -d= -f2-)
LB=$(grep '^default.libraries=' lmx.build | cut -d= -f2-)
LF=""
for l in $LB; do LF="$LF -l$l"; done
echo "switches: $SW"
echo "libraries:$LF"
gcc -g $SW -o lmx_g lmx.c $LF > build.out 2>&1
echo "build exit $?"
echo "-- sizes (text must equal fifth's tool):"
size lmx lmx_g
echo "-- callgrind of the start (no arguments)"
valgrind --tool=callgrind --callgrind-out-file=cg.out --compress-pos=no --compress-strings=no ./lmx_g > start.out 2> start.err
echo "callgrind exit $?"
grep '^summary:\|^totals:' cg.out
callgrind_annotate --inclusive=yes cg.out > annot-incl.txt 2>&1
echo "-- inclusive Ir (callgrind_annotate):"
grep -E "l_Builder_arena_root_from_owing|l_Builder_arena_root_from_graph|l_Emit_emit_to_int_waited" annot-incl.txt | head -n 12 | cut -c1-220
echo "-- self Ir of lmx.c lines 36955-36970 (the write of a waiting cell):"
awk '
/^fl=|^fi=|^fe=/ { f = $0; sub(/^f[lie]=/, "", f); cur = (f ~ /(^|\/)lmx\.c$/) ? 1 : 0; next }
/^calls=/ { skip = 1; next }
/^[0-9]+ [0-9]+$/ {
  if (skip) { skip = 0; next }
  if (cur && $1 >= 36955 && $1 <= 36970) { sum += $2; printf "  line %d: %d\n", $1, $2 }
  next
}
END { printf "  total self Ir of lines 36955-36970: %d\n", sum }
' cg.out
echo "-- gdb walk (wait.py)"
printf 'set pagination off\nset confirm off\nsource %s/wait.py\nrun\n' "$D" > wait.gdb
gdb -batch -x wait.gdb ./lmx_g > gdb.out 2>&1
echo "gdb exit $?"
awk '
/^OWING call=/ { calls++; b = 0; a = 0; c = 0
  for (i = 2; i <= NF; i++) { split($i, kv, "="); if (kv[1] == "before") b = kv[2]; if (kv[1] == "after") a = kv[2]; if (kv[1] == "closed") c = kv[2] }
  sb += b; sa += a; sc += c; if (b + 0 > mb + 0) mb = b; if (b + 0 > 0) nz++ }
/^WRITE hit=/ { w++; split($3, kv, "="); if (kv[2] + 0 > mw + 0) mw = kv[2] }
END { printf "owing calls %d; sum of chain before %d; sum after %d; closed %d; calls with a non-empty chain %d; max chain before an owing call %d\nwrites of a waiting cell %d; max chain before a write %d\n", calls, sb, sa, sc, nz, mb, w, mw }
' gdb.out | tee "$D/summary.txt"
echo "== wait-cost done $(date +%H:%M:%S)"
