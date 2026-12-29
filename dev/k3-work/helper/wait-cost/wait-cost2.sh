#!/bin/sh
# wait-cost2.sh (helper, 29 December 2026; the second try of fifth's 72.3, after the first one exited 70: the -g build was called lmx_g and had no text beside it
# under its name, lmx_g.lmx, so the program did not start (its start.out says so)). Two parts:
# 1) the exact binary of fifth's 233D (the copy lmx in /tmp/k3-helper-wait, size 3212840 like fifth's): callgrind of the start with no arguments; the totals and the
#    inclusive Ir of the owing function (l_Builder_arena_root_from_owing_31c8f1a3d87e73b3), of the function that holds the write of a waiting cell
#    (l_Builder_arena_root_from_graph_da0d642ffe7aed65) and of Emit's waited (l_Emit_emit_to_int_waited_ea3773ba8e375f2b).
# 2) the -g build lmx_g (its text copied as lmx_g.lmx beside it): callgrind for the self Ir of lmx.c lines 36955-36970 (C lines: the source has no #line directives,
#    so the lm2 lines are not in the debug info), and gdb with wait.py: every call of the owing function (chain length before and after; the cells it closed)
#    and every write of a waiting cell (lmx.c:36970). The -g build is not byte-equal to fifth's binary (the text sizes differ), so only its line shares and its gdb
#    counts are used; the Ir totals and the inclusive numbers come from the exact copy.
set -u
W=/tmp/k3-helper-wait
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/wait-cost
cd "$W" || exit 2
echo "exact copy size: $(stat -c %s lmx) bytes (fifth's 233D tool: 3212840)"
valgrind --tool=callgrind --callgrind-out-file=cg-exact.out ./lmx > start-exact.out 2> start-exact.err
echo "exact callgrind exit $?"
grep '^summary:' cg-exact.out
callgrind_annotate --inclusive=yes cg-exact.out > annot-exact-incl.txt 2>&1
echo "-- inclusive Ir, exact copy:"
grep -E "l_Builder_arena_root_from_owing|l_Builder_arena_root_from_graph|l_Emit_emit_to_int_waited" annot-exact-incl.txt | head -n 12 | cut -c1-220
cp lmx.lmx lmx_g.lmx
valgrind --tool=callgrind --callgrind-out-file=cg-g.out --compress-pos=no --compress-strings=no ./lmx_g > start-g.out 2> start-g.err
echo "-g callgrind exit $?"
grep '^summary:' cg-g.out
echo "-- self Ir of lmx.c lines 36955-36970 (the write of a waiting cell), -g build:"
awk '
/^fl=|^fi=|^fe=/ { f = $0; sub(/^f[lie]=/, "", f); cur = (f ~ /(^|\/)lmx\.c$/) ? 1 : 0; next }
/^calls=/ { skip = 1; next }
/^[0-9]+ [0-9]+$/ {
  if (skip) { skip = 0; next }
  if (cur && $1 >= 36955 && $1 <= 36970) { sum += $2; printf "  line %d: %d\n", $1, $2 }
  next
}
END { printf "  total self Ir of lines 36955-36970: %d\n", sum }
' cg-g.out
printf 'set pagination off\nset confirm off\nsource %s/wait.py\nrun\n' "$D" > wait.gdb
gdb -batch -x wait.gdb ./lmx_g > gdb.out 2>&1
echo "gdb exit $?"
awk '
/^OWING call=/ { calls++; b = 0; a = 0; c = 0
  for (i = 2; i <= NF; i++) { split($i, kv, "="); if (kv[1] == "before") b = kv[2]; if (kv[1] == "after") a = kv[2]; if (kv[1] == "closed") c = kv[2] }
  sb += b; sa += a; sc += c; if (b + 0 > mb + 0) mb = b; if (b + 0 > 0) nz++ }
/^WRITE hit=/ { w++; split($3, kv, "="); if (kv[2] + 0 > mw + 0) mw = kv[2] + 0 }
END { printf "owing calls %d; sum of chain before %d; sum after %d; closed %d; calls with a non-empty chain %d; max chain before an owing call %d\nwrites of a waiting cell %d; max chain before a write %d\n", calls, sb, sa, sc, nz, mb, w, mw }
' gdb.out | tee "$D/summary2.txt"
echo "== wait-cost2 done $(date +%H:%M:%S)"
