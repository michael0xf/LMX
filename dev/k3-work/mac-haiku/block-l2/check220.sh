#!/bin/sh
# The checks of the L2 patch over kernel 220, with the product-2 tool of its generations:
#  1. the rows (r1-r6) and the negative programs on both roads (the translator and the letter road)
#  2. the root include (r6): the case's C must carry the header <math.h>
#  3. the author's example in its direct-call form (no field call: mathExample\sqrtContext\sqrt), verbatim otherwise, with its self-check,
#     at -O0 and -O2
# Usage from the repository root:  sh dev/k3-work/mac-haiku/block-l2/check220.sh TOOL KERNEL OUTPREFIX
#   TOOL       the product-2 tool (absolute path); KERNEL the kernel-3 folder of the copy (absolute path)
#   OUTPREFIX  a prefix of NEW case folders under build/mac-haiku/ (for example build/mac-haiku/block-l2/c220)
set -u
[ "$#" = 3 ] || { echo "usage: sh $0 TOOL KERNEL OUTPREFIX" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
R="$here/rows"
N="$here/neg"
T="$1"
K="$2"
O="$3"
echo "== 1. rows and negatives, both roads"
TOOL="$T" CC=clang python3 -B dev/k3-work/mac-haiku/o-types/run_roads.py \
    "$R/r1_only_return.lm2" "$R/r2_declare_return.lm2" "$R/r3_return_under_if.lm2" \
    "$R/r4_throw_inside.lm2" "$R/r5_code_after.lm2" "$R/r6_root_include.lm2" \
    "$N/neg_l1.lm2" "$N/neg_l3.lm2" "$N/neg_else_fall.lm2" "$N/else_after_l2.lm2"
echo "== 2. root include: the header of the case"
python3 -B dev/k3-work/mac-haiku/interp-check-220/run_case.py "$K" "$T" "$R/r6_root_include.lm2" "Probe\\run" "$O-r6"
grep -n "math.h" "$O-r6/o/lmx.c" 2>/dev/null | head -n 3 || echo "no math.h in the case's C"
status=0
for opt in -O0 -O2; do
    echo "== 3. author example, direct call, $opt"
    LMX_OPT="$opt" python3 -B dev/k3-work/mac-haiku/interp-check-220/run_case.py "$K" "$T" "$here/example_direct_probe.lm2" "ProbeExample\\run" "$O-direct$opt" > "$O-direct$opt.log" 2>&1 || status=1
    cat "$O-direct$opt.log" | grep -v '^window:' | cut -c1-400
    grep -q '^program exit: 0$' "$O-direct$opt.log" || status=1
done
echo "== done: example status $status (0 = both levels print program exit 0)"
exit $status
