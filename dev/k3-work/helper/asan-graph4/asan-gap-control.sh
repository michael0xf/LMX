#!/bin/sh
# asan-gap-control.sh (helper, 29 December 2026; opus's control for the gap pass): the names product of the first pass, transformed by asan-gap.py
# with LMX_GAP_CONTROL=1 (one byte is written one past the first record of the allocate caller). ASan MUST report it, plain and poisoned: only then does
# a clean gap pass prove something. Verdict and first report line go to $OUT/control/verdict.txt. TOOL is the graph4 tool binary. Through room_wsl.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
GAP=$REPO/dev/k3-work/helper/asan-graph4/asan-gap.py
OUT=/tmp/k3-coder-helper-asan-gaps
T=/tmp/k3-helper-asan-gaps/tree
: "${TOOL:?set TOOL to the graph4 tool binary}"
d=$OUT/control
rm -rf "$d"
mkdir -p "$d" || exit 2
cp "$OUT/acc/names/product/lmx.c" "$d/lmx.c" || exit 2
cp "$OUT/acc/names/product/lmx.lmx" "$d/lmx.lmx" || exit 2
cd "$T" || exit 2
HERE=$T/tools/lmx_dev
CHECKOUT=$T
TAB=$(printf '\t')
export HERE CHECKOUT TAB
. tools/lmx_dev/target_row.sh
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export ATOMIC
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC" || exit 2
LMX_GAP_CONTROL=1 python3 -I "$GAP" "$d/lmx.c" "$d/lmx-gap.c" || { echo "gap transform failed"; exit 2; }
timeout 900 gcc -std=gnu11 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer $CFLAGS \
    -o "$d/lmx-gap" "$d/lmx-gap.c" $LMX_CSOURCES $LIBS > "$d/compile.out" 2>&1 || { echo "compile failed"; tail -n 5 "$d/compile.out"; exit 2; }
cp "$d/lmx.lmx" "$d/lmx-gap.lmx" || exit 2
export ASAN_OPTIONS=detect_leaks=0:allocator_may_return_null=1
( cd "$T" && exec timeout 120 "$d/lmx-gap" > "$d/run.out" 2> "$d/run.err" )
rc=$?
( cd "$T" && LMX_POISON_FREED=1 exec timeout 120 "$d/lmx-gap" > "$d/poison.out" 2> "$d/poison.err" )
rp=$?
{
    echo "plain exit $rc: $(grep -c 'ERROR: AddressSanitizer' "$d/run.err") ASan report(s)"
    grep -m1 'ERROR: AddressSanitizer' "$d/run.err"
    echo "poisoned exit $rp: $(grep -c 'ERROR: AddressSanitizer' "$d/poison.err") ASan report(s)"
    grep -m1 'ERROR: AddressSanitizer' "$d/poison.err"
} > "$d/verdict.txt" 2>&1
cat "$d/verdict.txt"
echo "== control done"
