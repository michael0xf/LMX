#!/bin/sh
# The L2 block over ce7193f8bf, the base of the Mac checks: kernel-3 of that commit (unchanged since 537f4dfe81) with the nested-rows
# and the field-call of ce7193f8bf (the field-call there is fixed: its script differs from the one of 537f4dfe81), then apply_l2_220.py.
# The tool of generation 1 is the seed of ce7193f8bf built with its own flags and -O1; the products are built by cc_o1.sh (clang -O1).
#   sh dev/k3-work/mac-haiku/block-l2/chain92.sh <OUT, not there yet>
# Run from the root of the checkout. Exit: the verdict of generations_mac.py (0 generations equal).
set -u
[ "$#" = 1 ] || { echo "usage: sh $0 OUT (not there yet)" >&2; exit 2; }
OUT=$1
[ ! -e "$OUT" ] || { echo "exists: $OUT" >&2; exit 2; }
D=dev/k3-work/mac-haiku/block-l2
mkdir -p "$OUT/kern" "$OUT/seed" "$OUT/tool" || exit 2
ABS=$(cd "$OUT" && pwd)
git archive ce7193f8bf lmx-dev/kernel-3 | tar -x -C "$ABS/kern" --strip-components=2 || { echo "archive of kernel-3 failed"; exit 2; }
git archive ce7193f8bf seed/linux | tar -x -C "$ABS/seed" || { echo "archive of seed failed"; exit 2; }
git show ce7193f8bf:dev/k3-work/texts/nested-rows/apply.py > "$D/nested-rows-ce7193.py" || exit 2
git show ce7193f8bf:dev/k3-work/texts/field-call/apply.py > "$D/field-call-ce7193.py" || exit 2
python3 -B "$D/nested-rows-ce7193.py" "$ABS/kern/kernel" > "$ABS/nested.log" 2>&1 || { echo "nested-rows failed, see $ABS/nested.log"; exit 2; }
python3 -B "$D/field-call-ce7193.py" "$ABS/kern/kernel" > "$ABS/field.log" 2>&1 || { echo "field-call failed, see $ABS/field.log"; exit 2; }
python3 -B "$D/apply_l2_220.py" "$ABS/kern/kernel" > "$ABS/l2.log" 2>&1 || { echo "L2 patch failed, see $ABS/l2.log"; exit 2; }
echo "nested-rows, field-call and the L2 patch applied"
SEED="$ABS/seed/seed/linux"
FL=$(sh -ec '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\n%s\n" "$CFLAGS" "$LIBS"' sh "$SEED/lmx.build") || { echo "no flags of the seed"; exit 2; }
CF=$(printf '%s\n' "$FL" | sed -n 1p)
LB=$(printf '%s\n' "$FL" | sed -n 2p)
cp "$SEED/lmx.lmx" "$ABS/tool/lmx.lmx" || exit 2
(cd "$SEED" && clang $CF -O1 -o "$ABS/tool/lmx" lmx.c $LB) || { echo "the seed tool does not build at -O1"; exit 2; }
echo "seed tool built at -O1"
CC="$PWD/$D/cc_o1.sh" python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py "$ABS/tool/lmx" "$ABS/kern" "$ABS/gen" > "$ABS/gen.log" 2>&1
code=$?
echo "generations exit: $code"
cat "$ABS/gen/verdict.txt" 2>/dev/null
exit $code
