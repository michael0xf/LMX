#!/bin/sh
# The base of the 222 measures (26 December 2026, as mac-opus asked): the join of 221 (dev/k3-work/opus/join221/kernel.patch at PATCH) over a
# clean kernel-3 of 700447ced0, and then the aimed-last part of texts (dev/k3-work/texts/aimed-last at AIMED: its apply.py and its tests), made
# from git and never in the shared checkout. With the mode `after`, the one script of 222 (apply_222.py) is laid over that base.
#   plain : join221 + aimed-last
#   after : join221 + aimed-last + the 222 script
# The seed of PATCH builds the tool at -O1; generations_mac.py makes the products (cc_o1.sh); the run goes through the memory window.
# The verdict is OUT/gen/verdict.txt; OUT/root holds the kernel that was translated. With NOGEN=1 the base is made and checked, nothing is run.
#   sh dev/k3-work/mac-haiku/leak222/join_full.sh <OUT, not there yet> <PATCH> <AIMED> <plain|after>
# Run from the root of the checkout. Exit: 0 when the base (and the 222 script) applied, else the verdict of generations_mac.py.
set -u
[ "$#" = 4 ] || { echo "usage: sh $0 OUT (not there yet) PATCH AIMED plain|after" >&2; exit 2; }
OUT=$1
PATCH=$2
AIMED=$3
MODE=$4
case "$MODE" in plain|after) ;; *) echo "the mode is plain or after" >&2; exit 2 ;; esac
[ ! -e "$OUT" ] || { echo "exists: $OUT" >&2; exit 2; }
git cat-file -e "$PATCH^{commit}" 2>/dev/null || { echo "no commit $PATCH" >&2; exit 2; }
git cat-file -e "$AIMED^{commit}" 2>/dev/null || { echo "no commit $AIMED" >&2; exit 2; }
git cat-file -e "$AIMED:dev/k3-work/texts/aimed-last/apply.py" 2>/dev/null || { echo "no apply.py at $AIMED" >&2; exit 2; }
D=dev/k3-work/mac-haiku
mkdir -p "$OUT/root" "$OUT/seed" "$OUT/tool" "$OUT/aimed" || exit 2
ABS=$(cd "$OUT" && pwd)
KR="$ABS/root/lmx-dev/kernel-3"
git archive 700447ced0 lmx-dev/kernel-3 | tar -x -C "$ABS/root" || { echo "archive of 700447ced0 failed"; exit 2; }
# git apply inside a folder of the repository takes the paths from the repository's root and skips the files outside the folder, and still
# exits 0: so the patch is applied with --directory, which prepends the copy's folder, and checked after (the join's own line must be there)
git show "$PATCH:dev/k3-work/opus/join221/kernel.patch" > "$OUT/join221.patch" || exit 2
git apply --directory="$OUT/root" "$OUT/join221.patch" || { echo "the join patch of $PATCH does not apply"; exit 2; }
grep -q 'aimed_methods :@' "$KR/kernel/layout.lm2" || { echo "the join patch did not land: no aimed_methods in layout.lm2"; exit 2; }
echo "join221 of $PATCH applied (checked)"
git show "$AIMED:dev/k3-work/texts/aimed-last/apply.py" > "$ABS/aimed/apply.py" || exit 2
python3 -B "$ABS/aimed/apply.py" "$KR/kernel" > "$ABS/aimed.log" 2>&1 || { echo "aimed-last does not apply, see $ABS/aimed.log"; exit 2; }
echo "aimed-last of $AIMED applied: $(tail -n 1 "$ABS/aimed.log" | cut -c1-120)"
git archive "$AIMED" dev/k3-work/texts/aimed-last/kernel-3/tests | tar -x -C "$ABS/aimed" || { echo "archive of the aimed-last tests failed"; exit 2; }
cp "$ABS"/aimed/dev/k3-work/texts/aimed-last/kernel-3/tests/* "$KR/tests/" || { echo "the aimed-last tests did not copy"; exit 2; }
if [ "$MODE" = after ]; then
    python3 -B "$D/leak222/apply_222.py" "$KR/kernel" > "$ABS/apply222.log" 2>&1 || { echo "the 222 script refused, see $ABS/apply222.log"; exit 2; }
    echo "222 edits applied: $(grep -c '^applied' "$ABS/apply222.log")"
fi
if [ "${NOGEN:-0}" = 1 ]; then echo "base made (NOGEN=1): $KR"; exit 0; fi
git archive "$PATCH" seed/linux | tar -x -C "$ABS/seed" || { echo "archive of the seed failed"; exit 2; }
SEED="$ABS/seed/seed/linux"
FL=$(sh -ec '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\n%s\n" "$CFLAGS" "$LIBS"' sh "$SEED/lmx.build") || { echo "no flags of the seed"; exit 2; }
CF=$(printf '%s\n' "$FL" | sed -n 1p)
LB=$(printf '%s\n' "$FL" | sed -n 2p)
cp "$SEED/lmx.lmx" "$ABS/tool/lmx.lmx" || exit 2
(cd "$SEED" && clang $CF -O1 -o "$ABS/tool/lmx" lmx.c $LB) || { echo "the seed tool does not build at -O1"; exit 2; }
echo "seed tool built at -O1"
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 800 "mac-haiku: join $MODE of $PATCH + aimed-last $AIMED: generations at -O1" -- env CC="$PWD/$D/block-l2/cc_o1.sh" python3 -B "$D/array-count/generations_mac.py" "$ABS/tool/lmx" "$KR" "$ABS/gen" > "$ABS/gen.log" 2>&1
code=$?
echo "generations exit: $code"
cat "$ABS/gen/verdict.txt" 2>/dev/null
exit $code
