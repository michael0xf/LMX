#!/bin/sh
# The final checks of the L2 patch over kernel 220 in the full chain (nested-rows, field-call of commit 537f4dfe81, then the L2 patch),
# with the product-2 tool of its generations:
#  1. the rows (r1-r6) and the negative programs on both roads (the translator and the letter road)
#  2. the root include (r6): <math.h> must reach the C of the case
#  3. the author's example, verbatim, with its self-check (example_probe.lm2: the call through the field of sqrt, as written),
#     at -O0 and -O2: both must end with "program exit: 0" (SqrtExampleClient\run gave 3.0, NegativeClient\run gave -1.0)
# Usage from the repository root:  sh dev/k3-work/mac-haiku/block-l2/check_full.sh TOOL KERNEL OUTPREFIX
#   TOOL       the product-2 tool of the full chain (absolute path); KERNEL the full-chain kernel-3 folder (absolute path)
#   OUTPREFIX  a prefix of NEW case folders under build/mac-haiku/ (for example build/mac-haiku/block-l2/full)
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
    "$N/neg_l1.lm2" "$N/neg_l3.lm2" "$N/neg_else_fall.lm2" "$N/else_after_l2.lm2" \
    "$N/neg_until_after_l2.lm2" "$N/neg_prototype_l2.lm2"
echo "== 2. root include: <math.h> in the case's C"
python3 -B dev/k3-work/mac-haiku/interp-check-220/run_case.py "$K" "$T" "$R/r6_root_include.lm2" "Probe\\run" "$O-r6" > "$O-r6.log" 2>&1
grep -v '^window:' "$O-r6.log" | cut -c1-200 | tail -n 3
if grep -q 'math.h' "$O-r6/o/lmx.c" 2>/dev/null; then echo "math.h: present"; else echo "math.h: MISSING"; fi
status=0
for opt in -O0 -O2; do
    echo "== 3. author example, verbatim, $opt"
    LMX_OPT="$opt" python3 -B dev/k3-work/mac-haiku/interp-check-220/run_case.py "$K" "$T" "$here/example_probe.lm2" "ProbeExample\\run" "$O-example$opt" > "$O-example$opt.log" 2>&1 || status=1
    grep -v '^window:' "$O-example$opt.log" | cut -c1-400 | tail -n 6
    grep -q '^program exit: 0$' "$O-example$opt.log" || status=1
done
echo "== done: example status $status (0 = both levels print program exit 0)"
exit $status
