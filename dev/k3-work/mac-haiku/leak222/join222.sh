#!/bin/sh
# The join of 222 (dev/k3-work/opus/join221/kernel.patch as it is on origin/main) laid over a clean copy of kernel-3 of 700447ced0,
# made from git (never in the shared checkout). With the mode `leaks`, the leak edits of the map (edits.json) are laid over it too.
# The seed of origin/main, built at -O1, translates the joined kernel; generations_mac.py makes the products (cc_o1.sh); the run goes
# through the memory window. The verdict is OUT/gen/verdict.txt; OUT/root holds the joined kernel that was translated.
#   sh dev/k3-work/mac-haiku/leak222/join222.sh <OUT, not there yet> <plain|leaks>
# Run from the root of the checkout. Exit: the verdict of generations_mac.py (0 generations equal).
set -u
[ "$#" = 2 ] || { echo "usage: sh $0 OUT (not there yet) plain|leaks" >&2; exit 2; }
OUT=$1
MODE=$2
case "$MODE" in plain|leaks) ;; *) echo "the mode is plain or leaks" >&2; exit 2 ;; esac
[ ! -e "$OUT" ] || { echo "exists: $OUT" >&2; exit 2; }
D=dev/k3-work/mac-haiku
mkdir -p "$OUT/root" "$OUT/seed" "$OUT/tool" || exit 2
ABS=$(cd "$OUT" && pwd)
git archive 700447ced0 lmx-dev/kernel-3 | tar -x -C "$ABS/root" || { echo "archive of 700447ced0 failed"; exit 2; }
git show origin/main:dev/k3-work/opus/join221/kernel.patch | (cd "$ABS/root" && git apply -) || { echo "the join patch does not apply"; exit 2; }
echo "join patch applied"
KR="$ABS/root/lmx-dev/kernel-3"
if [ "$MODE" = leaks ]; then
    python3 -B "$D/leak222/apply_222.py" "$KR/kernel" > "$ABS/apply.log" 2>&1 || { echo "leak set refused, see $ABS/apply.log"; exit 2; }
    echo "leak edits applied: $(grep -c '^applied' "$ABS/apply.log")"
fi
git archive origin/main seed/linux | tar -x -C "$ABS/seed" || { echo "archive of the seed failed"; exit 2; }
SEED="$ABS/seed/seed/linux"
FL=$(sh -ec '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\n%s\n" "$CFLAGS" "$LIBS"' sh "$SEED/lmx.build") || { echo "no flags of the seed"; exit 2; }
CF=$(printf '%s\n' "$FL" | sed -n 1p)
LB=$(printf '%s\n' "$FL" | sed -n 2p)
cp "$SEED/lmx.lmx" "$ABS/tool/lmx.lmx" || exit 2
(cd "$SEED" && clang $CF -O1 -o "$ABS/tool/lmx" lmx.c $LB) || { echo "the seed tool does not build at -O1"; exit 2; }
echo "seed tool built at -O1"
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 800 "mac-haiku: join 222 ($MODE) over 700447ced0: generations at -O1" -- env CC="$PWD/$D/block-l2/cc_o1.sh" python3 -B "$D/array-count/generations_mac.py" "$ABS/tool/lmx" "$KR" "$ABS/gen" > "$ABS/gen.log" 2>&1
code=$?
echo "generations exit: $code"
cat "$ABS/gen/verdict.txt" 2>/dev/null
exit $code
