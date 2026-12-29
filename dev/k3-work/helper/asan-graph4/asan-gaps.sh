#!/bin/sh
# asan-gaps.sh (helper, 28 December 2026; opus's second pass of the graph4 ASan check: the poisoned gaps between records for memory, ownership, arrays,
# names, conversions and thread). STAGE=1: the acceptance by the tool with LMX_KEEP=1 for the rows of rows-gap-g4.tsv (ARCHIVE = git archive refs/opus/graph4
# lmx-dev/kernel-3 tools seed lmx-dev/libraries/sljit lmx-dev/libraries/number; TOOL = the graph4 tool binary). STAGE=2 BATCH=k: rows k*6+1 .. k*6+6: the
# product's C goes through asan-gap.py (16-byte poisoned gap after each arena record, unpoison before a chunk is released or rewound), then gcc with the
# sanitizers and the switches of lmx.build and the package flags of the row (packages_apply); each row runs plain and with LMX_POISON_FREED=1; verdicts
# go to $OUT/asan-gaps.tsv. allocator_may_return_null=1 as in the first pass; no ulimit -v. Through room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
HERE_HELPER=$REPO/dev/k3-work/helper/asan-graph4
GAP=$HERE_HELPER/asan-gap.py
T=/tmp/k3-helper-asan-gaps/tree
OUT=/tmp/k3-coder-helper-asan-gaps
STAGE=${STAGE:-1}
if [ "$STAGE" != 1 ] && [ -f "$OUT/STOP" ] && [ -z "${CHECK:-}" ]; then echo "stopped: $OUT/STOP exists"; exit 3; fi
if [ "$STAGE" = 1 ]; then
    : "${ARCHIVE:?set ARCHIVE to the tar of git archive refs/opus/graph4 lmx-dev/kernel-3 tools seed lmx-dev/libraries/sljit lmx-dev/libraries/number}"
    : "${TOOL:?set TOOL to the graph4 tool binary}"
    rm -rf /tmp/k3-helper-asan-gaps "$OUT"
    mkdir -p "$T" "$OUT" || exit 2
    tar -x -f "$ARCHIVE" -C "$T" || exit 2
    ln -s "$REPO/third_party" "$T/third_party" || exit 2
    cp "$HERE_HELPER/rows-gap-g4.tsv" "$T/rows.tsv" || exit 2
    cd "$T" || exit 2
    LMX_KEEP=1 LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT/acc" --jobs 1 --table "$T/rows.tsv"
    echo "stage 1 exit $?"
    cat "$OUT/acc/results.tsv" 2>/dev/null
    echo "== done"
    exit 0
fi
: "${TOOL:?set TOOL to the graph4 tool binary}"
: "${BATCH:?set BATCH to the batch number, from 0}"
cd "$T" || exit 2
HERE=$T/tools/lmx_dev
CHECKOUT=$T
TAB=$(printf '\t')
export HERE CHECKOUT TAB
. tools/lmx_dev/target_row.sh
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export ATOMIC
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC" || exit 2
BASE_CFLAGS=$CFLAGS
BASE_LIBS=$LIBS
BASE_CSOURCES=$LMX_CSOURCES
. tools/lmx_dev/packages.sh
first=$(( BATCH * 6 + 1 ))
last=$(( BATCH * 6 + 6 ))
export ASAN_OPTIONS=detect_leaks=0:allocator_may_return_null=1
verdict() {
    if grep -q 'ERROR: AddressSanitizer' "$1"; then echo ASAN
    elif grep -q 'runtime error:' "$1"; then echo UBSAN
    elif [ "$2" = 124 ]; then echo TIMEOUT
    elif [ "$2" = "$3" ]; then echo CLEAN
    else echo EXIT
    fi
}
echo "== gap pass, batch $BATCH: rows $first to $last"
sed -n "${first},${last}p" "${ROWS_FILE:-rows.tsv}" | while IFS=$TAB read -r name file entry expected note; do
    [ -n "$name" ] || continue
    if [ -f "$OUT/STOP" ] && [ -z "${CHECK:-}" ]; then echo "stopped mid-batch: $OUT/STOP exists"; break; fi
    d="$OUT/acc/$name"
    CFLAGS=$BASE_CFLAGS
    LIBS=$BASE_LIBS
    LMX_CSOURCES=$BASE_CSOURCES
    if [ ! -f "$d/product/lmx.c" ] || [ ! -f "$d/product/lmx.lmx" ]; then
        printf '%s\tNO-C\n' "$name" >> "$OUT/asan-gaps.tsv"
        continue
    fi
    if ! packages_apply "$d/sources.packages" "$d/product/lmx.c" > "$d/packages-apply.out" 2>&1; then
        printf '%s\tPACKAGE-FAIL\n' "$name" >> "$OUT/asan-gaps.tsv"
        continue
    fi
    if ! python3 -I "$GAP" "$d/product/lmx.c" "$d/product/lmx-gap.c" > "$d/gap.out" 2>&1; then
        printf '%s\tGAP-FAIL: %s\n' "$name" "$(tail -n 1 "$d/gap.out")" >> "$OUT/asan-gaps.tsv"
        continue
    fi
    if ! timeout 900 gcc -std=gnu11 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer $CFLAGS \
            -o "$d/product/lmx-gap" "$d/product/lmx-gap.c" $LMX_CSOURCES $LIBS > "$d/gap-compile.out" 2>&1; then
        printf '%s\tGAP-COMPILE-FAIL\n' "$name" >> "$OUT/asan-gaps.tsv"
        continue
    fi
    cp "$d/product/lmx.lmx" "$d/product/lmx-gap.lmx" || { printf '%s\tNO-LMX-COPY\n' "$name" >> "$OUT/asan-gaps.tsv"; continue; }
    ( cd "$T" && exec timeout 120 "$d/product/lmx-gap" > "$d/gap-run.out" 2> "$d/gap-run.err" )
    rc=$?
    ( cd "$T" && LMX_POISON_FREED=1 exec timeout 120 "$d/product/lmx-gap" > "$d/gap-poison.out" 2> "$d/gap-poison.err" )
    rp=$?
    v=$(verdict "$d/gap-run.err" "$rc" "$expected")
    vp=$(verdict "$d/gap-poison.err" "$rp" "$expected")
    printf '%s\tplain=%s\tpoisoned=%s\trc=%s/%s expected=%s\n' "$name" "$v" "$vp" "$rc" "$rp" "$expected" >> "$OUT/asan-gaps.tsv"
done
echo "== gap batch $BATCH done"
cat "$OUT/asan-gaps.tsv" 2>/dev/null
echo "== done"
