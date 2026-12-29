#!/bin/sh
# asan-graph2.sh (helper, 28 December 2026; opus's order: the tests of refs/opus/graph2 under AddressSanitizer and UndefinedBehaviorSanitizer on Linux,
# one run at a time through the room, each batch ends by itself). STAGE=1: the acceptance by the tool with LMX_KEEP=1, which keeps every product's C
# (product/lmx.c) under $OUT/acc/<case>. STAGE=2 BATCH=k: the rows k*6+1 .. k*6+6 of rows-asan.tsv; each product's C is built by gcc with
# -fsanitize=address,undefined and the switches and libraries of lmx.build (target_row.sh) and run with ASAN_OPTIONS=detect_leaks=0; the verdict of
# each row goes to $OUT/asan.tsv, the sanitizer report stays in $OUT/acc/<case>/asan-run.err.
# No ulimit -v in stage 2: AddressSanitizer reserves a large address range when it starts, so a memory limit makes it fail before the program runs.
# ARCHIVE is the tar of git archive refs/opus/graph2 lmx-dev/kernel-3 tools seed; TOOL is the graph2 tool (generation b/3). Through room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
HERE=$REPO/dev/k3-work/helper/asan-graph2
T=/tmp/k3-helper-asan-graph2/tree
OUT=/tmp/k3-coder-helper-asan-graph2
STAGE=${STAGE:-1}
if [ "$STAGE" = 1 ]; then
    : "${ARCHIVE:?set ARCHIVE to the tar of git archive refs/opus/graph2 lmx-dev/kernel-3 tools seed}"
    : "${TOOL:?set TOOL to the graph2 tool, generation b/3}"
    rm -rf /tmp/k3-helper-asan-graph2 "$OUT"
    mkdir -p "$T" "$OUT" || exit 2
    tar -x -f "$ARCHIVE" -C "$T" || exit 2
    ln -s "$REPO/third_party" "$T/third_party" || exit 2
    cp "$REPO/dev/k3-work/helper/name-table/tests/"*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
    cp "$HERE/rows-asan.tsv" "$T/rows.tsv" || exit 2
    cd "$T" || exit 2
    echo "== stage 1: the acceptance by the tool, LMX_KEEP=1 (every product's C is kept)"
    LMX_KEEP=1 LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT/acc" --jobs 1 --table "$T/rows.tsv"
    echo "stage 1 exit $?"
    cat "$OUT/acc/results.tsv" 2>/dev/null
    echo "== done"
    exit 0
fi
: "${TOOL:?set TOOL to the graph2 tool, generation b/3}"
: "${BATCH:?set BATCH to the batch number, from 0}"
cd "$T" || exit 2
. tools/lmx_dev/target_row.sh
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export ATOMIC
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC" || exit 2
TAB=$(printf '\t')
first=$(( BATCH * 6 + 1 ))
last=$(( BATCH * 6 + 6 ))
echo "== stage 2, batch $BATCH: rows $first to $last; switches: $CFLAGS; libraries: $LIBS"
verdict() {
    if grep -q 'ERROR: AddressSanitizer' "$1"; then echo ASAN
    elif grep -q 'runtime error:' "$1"; then echo UBSAN
    elif [ "$2" = 124 ]; then echo TIMEOUT
    elif [ "$2" = "$3" ]; then echo CLEAN
    else echo EXIT
    fi
}
sed -n "${first},${last}p" rows.tsv | while IFS=$TAB read -r name file entry expected note; do
    [ -n "$name" ] || continue
    d="$OUT/acc/$name"
    if [ ! -f "$d/product/lmx.c" ]; then
        printf '%s\tNO-C\n' "$name" >> "$OUT/asan.tsv"
        continue
    fi
    if ! timeout 900 gcc -std=gnu11 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer $CFLAGS \
            -o "$d/product/lmx-asan" "$d/product/lmx.c" $LMX_CSOURCES $LIBS > "$d/asan-compile.out" 2>&1; then
        printf '%s\tCOMPILE-FAIL\n' "$name" >> "$OUT/asan.tsv"
        continue
    fi
    ( cd "$T" && ASAN_OPTIONS=detect_leaks=0 UBSAN_OPTIONS=print_stacktrace=1 exec timeout 120 "$d/product/lmx-asan" > "$d/asan-run.out" 2> "$d/asan-run.err" )
    rc=$?
    ( cd "$T" && LMX_POISON_FREED=1 ASAN_OPTIONS=detect_leaks=0 UBSAN_OPTIONS=print_stacktrace=1 exec timeout 120 "$d/product/lmx-asan" > "$d/asan-poison.out" 2> "$d/asan-poison.err" )
    rp=$?
    v=$(verdict "$d/asan-run.err" "$rc" "$expected")
    vp=$(verdict "$d/asan-poison.err" "$rp" "$expected")
    printf '%s\tplain=%s\tpoisoned=%s\trc=%s/%s expected=%s\n' "$name" "$v" "$vp" "$rc" "$rp" "$expected" >> "$OUT/asan.tsv"
done
echo "== batch $BATCH done"
cat "$OUT/asan.tsv" 2>/dev/null
echo "== done"
