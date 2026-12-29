#!/bin/sh
# waits_count.sh TAG SRC (helper, 29 December 2026; fifth's request, the same count before and after apply_waits).
# SRC is a folder of the instrument (lmx, lmx.c, lmx.lmx, lmx.build). It is only READ: the four files are hard-linked into $W = /tmp/k3-helper-waits-TAG
# (no copy of the tree; the instrument folder is not written). The exact binary runs under its own name lmx with lmx.lmx beside it, as in SRC.
# 1) the exact binary, start without arguments: callgrind total Ir;
# 2) a -O0 -g build of its lmx.c with the switches of lmx.build (for lines and inclusive numbers): callgrind total Ir and the inclusive Ir of owing;
# 3) gdb with count_waits.py on that build: the owing calls, the walk cells, the cells in the four steps, the closed cells, the root cells (base only).
# The lines are found by their text inside the owing function (from its header to the first line that is a lone closing brace).
set -u
TAG=$1
SRC=$2
W=/tmp/k3-helper-waits-$TAG
rm -rf "$W"
mkdir -p "$W" || exit 2
ln -f "$SRC/lmx.c" "$W/lmx.c" && ln -f "$SRC/lmx.lmx" "$W/lmx.lmx" && ln -f "$SRC/lmx.build" "$W/lmx.build" && ln -f "$SRC/lmx" "$W/lmx" || exit 2
cd "$W" || exit 2

FN='^static int l_Builder_arena_root_from_owing_31c8f1a3d87e73b3(KernelArena \* arena, KernelLmx \* root, size_t from, size_t \* settled_out)$'
S=$(grep -n "$FN" lmx.c | head -n 1 | cut -d: -f1)
E=$(awk -v s="$S" 'NR>s && /^}/ {print NR; exit}' lmx.c)
echo "owing: $S to $E"
pick() { awk -v s="$S" -v e="$E" -v pat="$1" 'NR>=s && NR<=e && index($0, pat) {print NR; exit}' lmx.c; }
pickn() { awk -v s="$S" -v e="$E" -v pat="$1" -v want="$2" 'NR>=s && NR<=e && index($0, pat) {n++; if (n==want) {print NR; exit}}' lmx.c; }
export LN_WALK=$(pick 'KernelLmx * holder = (((KernelLmx *)kept[0]));')
export LN_FOUR_W=$(pick 'void * was = (((((void **)(holder->storage)))) + index)[0];')
export LN_SET1=$(pickn 'settled_out[0] = (settled_out[0] + 1U);' 1)
export LN_SET2=$(pickn 'settled_out[0] = (settled_out[0] + 1U);' 2)
export LN_SHORT=$(pick 'if (((named != 0) && (holder == root)) && (index < from)) {')
if [ -n "$LN_SHORT" ]; then export LN_SHORT_T=$((LN_SHORT + 2)); else export LN_SHORT_T=; fi
export LN_R_HEAD=$(pick 'if (l_Builder_arena_structure_at_to_int_waits_a8af1eab16c24ef9(arena, root, r) != 0) {')
export LN_FOUR_R=$(pick 'void * root_was = (((((void **)(root->storage)))) + r)[0];')
echo "lines: walk=$LN_WALK four_walk=$LN_FOUR_W settle1=$LN_SET1 settle2=$LN_SET2 shortcut=$LN_SHORT shortcut_true=$LN_SHORT_T root_head=$LN_R_HEAD four_root=$LN_FOUR_R"

# 1) the exact binary, total instructions of the start
valgrind --tool=callgrind --callgrind-out-file=exact.cg ./lmx > exact.out 2> exact.err
echo "exact total Ir: $(awk '/^summary:/ {print $2}' exact.cg)"

# 2) the -O0 -g build with the lmx.build switches, its total and the inclusive Ir of owing
SW=$(sed -n 's/^default\.switches=//p' lmx.build)
LIBS=$(sed -n 's/^default\.libraries=//p' lmx.build | sed 's/\([^ ]*\)/-l\1/g')
ln -f lmx.lmx lmx_g0.lmx || exit 2
gcc -O0 -g $SW -o lmx_g0 lmx.c $LIBS || { echo "build of lmx_g0 failed"; exit 3; }
valgrind --tool=callgrind --callgrind-out-file=g0.cg ./lmx_g0 > g0.out 2> g0.err
G0TOT=$(awk '/^summary:/ {print $2}' g0.cg)
echo "g0 total Ir: $G0TOT"
callgrind_annotate --inclusive=yes --threshold=100 g0.cg > g0-incl.txt 2>&1
OWING_INCL=$(grep "l_Builder_arena_root_from_owing_31c8f1a3d87e73b3" g0-incl.txt | head -n 1 | awk '{print $1}')
echo "owing inclusive Ir (g0): $OWING_INCL"
echo "owing share of g0 total: $(awk -v a="$OWING_INCL" -v t="$G0TOT" 'BEGIN { gsub(",", "", a); gsub(",", "", t); if (t > 0) printf "%.2f %%", 100 * a / t }')"

# 3) gdb with the counts
cat > count.gdb <<'GDBEOF'
set pagination off
set confirm off
source /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/waits-count/count_waits.py
run
GDBEOF
gdb -batch -x count.gdb ./lmx_g0 > count-gdb.out 2>&1
echo "gdb exit $?"
grep "^COUNTS\|^COUNT-WAITS" count-gdb.out
echo "== waits_count done $TAG $(date +%H:%M:%S)"
