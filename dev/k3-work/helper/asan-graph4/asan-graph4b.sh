#!/bin/sh
# asan-graph4b.sh (helper, 28 December 2026; opus's order: the rows where a table grows while a checkpoint is open, on refs/opus/graph4 (the final 231),
# under AddressSanitizer and UndefinedBehaviorSanitizer, one batch at a time through the room). Second version, after opus's reading of the first:
# the ASAN options carry allocator_may_return_null=1 in every run (ownership asks an impossible size and must be refused by words); the rows that name
# a package (sljit, number) get the package's flags and C sources from packages_apply, as the acceptance does, with the base flags restored before each row.
# STAGE=1: the acceptance by the tool with LMX_KEEP=1. STAGE=2 BATCH=k: rows k*6+1 .. k*6+6 of rows-asan-g4.tsv: gcc with the sanitizers and the switches of
# lmx.build; the program text copied beside the binary as <binary>.lmx; each row runs plain and with LMX_POISON_FREED=1; verdicts go to $OUT/asan.tsv,
# reports stay in $OUT/acc/<case>/. ARCHIVE is git archive refs/opus/graph4 lmx-dev/kernel-3 tools seed lmx-dev/libraries/sljit lmx-dev/libraries/number.
# TOOL is the graph4 tool binary. Through room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
HERE_HELPER=$REPO/dev/k3-work/helper/asan-graph4
T=/tmp/k3-helper-asan-graph4/tree
OUT=/tmp/k3-coder-helper-asan-graph4
STAGE=${STAGE:-1}
if [ "$STAGE" = 1 ]; then
    : "${ARCHIVE:?set ARCHIVE to the tar of git archive refs/opus/graph4 lmx-dev/kernel-3 tools seed lmx-dev/libraries/sljit lmx-dev/libraries/number}"
    : "${TOOL:?set TOOL to the graph4 tool binary}"
    rm -rf /tmp/k3-helper-asan-graph4 "$OUT"
    mkdir -p "$T" "$OUT" || exit 2
    tar -x -f "$ARCHIVE" -C "$T" || exit 2
    ln -s "$REPO/third_party" "$T/third_party" || exit 2
    cp "$HERE_HELPER/rows-asan-g4.tsv" "$T/rows.tsv" || exit 2
    cd "$T" || exit 2
    echo "== stage 1: the acceptance by the tool, LMX_KEEP=1"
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
echo "== stage 2, batch $BATCH: rows $first to $last; base switches: $BASE_CFLAGS; libraries: $BASE_LIBS"
sed -n "${first},${last}p" rows.tsv | while IFS=$TAB read -r name file entry expected note; do
    [ -n "$name" ] || continue
    d="$OUT/acc/$name"
    CFLAGS=$BASE_CFLAGS
    LIBS=$BASE_LIBS
    LMX_CSOURCES=$BASE_CSOURCES
    if [ ! -f "$d/product/lmx.c" ] || [ ! -f "$d/product/lmx.lmx" ]; then
        printf '%s\tNO-C\n' "$name" >> "$OUT/asan.tsv"
        continue
    fi
    if ! packages_apply "$d/sources.packages" "$d/product/lmx.c" > "$d/packages-apply.out" 2>&1; then
        printf '%s\tPACKAGE-FAIL\n' "$name" >> "$OUT/asan.tsv"
        continue
    fi
    if ! timeout 900 gcc -std=gnu11 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer $CFLAGS \
            -o "$d/product/lmx-asan" "$d/product/lmx.c" $LMX_CSOURCES $LIBS > "$d/asan-compile.out" 2>&1; then
        printf '%s\tCOMPILE-FAIL\n' "$name" >> "$OUT/asan.tsv"
        continue
    fi
    cp "$d/product/lmx.lmx" "$d/product/lmx-asan.lmx" || { printf '%s\tNO-LMX-COPY\n' "$name" >> "$OUT/asan.tsv"; continue; }
    ( cd "$T" && exec timeout 120 "$d/product/lmx-asan" > "$d/asan-run.out" 2> "$d/asan-run.err" )
    rc=$?
    ( cd "$T" && LMX_POISON_FREED=1 exec timeout 120 "$d/product/lmx-asan" > "$d/asan-poison.out" 2> "$d/asan-poison.err" )
    rp=$?
    v=$(verdict "$d/asan-run.err" "$rc" "$expected")
    vp=$(verdict "$d/asan-poison.err" "$rp" "$expected")
    printf '%s\tplain=%s\tpoisoned=%s\trc=%s/%s expected=%s\n' "$name" "$v" "$vp" "$rc" "$rp" "$expected" >> "$OUT/asan.tsv"
done
echo "== batch $BATCH done"
cat "$OUT/asan.tsv" 2>/dev/null
echo "== done"
