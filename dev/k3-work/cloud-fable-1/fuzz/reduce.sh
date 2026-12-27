#!/bin/sh
# reduce.sh <seed> <step> [<folder>] : the find of a seed is reduced by itself to a few lines (step 4 of START.md).
# The seed is made as run.sh makes it (FUZZ_METHODS, FUZZ_CALLS, FUZZ_STYLE or the seed's own writing, FUZZ_FAULT for the control of the tool),
# then reduce.lm2 leaves out and simplifies while the roads differ in the same way. At the end the reduced program goes through every road once
# more, and the report is printed: the methods that are left (the copy C), the calls, the expected answer and the answer of every road.
# Files: <folder>/reduced.lm2 (the whole program), <folder>/report.txt (what is printed). Exit: 0 reduced; 1 nothing differs; 2 not done.
set -u
SEED=${1:?usage: reduce.sh <seed> <step> [<folder>]}
STEP=${2:?the step}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
WORK=${3:-$REPO/build/cloud-fable-1/reduce-$STEP-$SEED}
B=${FUZZ_BUILD:-$REPO/build/cloud-fable-1/fuzz}
export FUZZ_BUILD=$B
[ -x "$B/reduce/lmx" ] && [ -x "$B/jit/lmx" ] || sh "$HERE/build.sh" "$B" || exit 2
rm -rf "$WORK"; mkdir -p "$WORK/out" || exit 2
STYLE=${FUZZ_STYLE:-$((SEED % 216))}
# the order rule is on; FUZZ_ORDER=1 turns it off (the seeds made before 27 December 2026): the generator's avoid word gets 2048
ORDER_OFF=0
[ "${FUZZ_ORDER:-0}" = 1 ] && ORDER_OFF=2048
export FUZZ_STYLE=$STYLE FUZZ_ONE=$HERE/one.sh FUZZ_RED_STEP=$STEP FUZZ_RED_OUT=$WORK/out FUZZ_GIVEN=$WORK/cur FUZZ_KEEP=1
echo "$SEED $STEP ${FUZZ_METHODS:-30} ${FUZZ_CALLS:-2} $((STYLE % 36 + 36 * (STYLE / 72))) ${FUZZ_FAULT:-0} $((${FUZZ_AVOID:-0} + ORDER_OFF)) $WORK" | "$B/reduce/lmx" > "$WORK/reduce.out" 2>&1; rc=$?
cat "$WORK/reduce.out"
[ "$rc" = 0 ] || exit "$rc"
# the reduced program through every road, for the report
FUZZ_GIVEN=$WORK/reduced FUZZ_ROADS="c i gc gi j" sh "$HERE/one.sh" 0 "$STEP" "$WORK/final" > /dev/null 2>&1
F=$WORK/final/0
{
    echo "seed $SEED, step $STEP, writing $STYLE${FUZZ_FAULT:+, the control: the fault $FUZZ_FAULT is put into the copy C on purpose}"
    echo "the verdict of the reduced program: $(cut -d' ' -f2- "$F/verdict")"
    echo "--- the methods that are left (the copy C; the copy I is the same text under the names I...):"
    awk '/^IB?[0-9]+:$/ || /^Ask:$/ { exit } seen { print } /^CB?[0-9]+:$/ && !seen { seen = 1; print }' "$WORK/reduced.lm2"
    echo "--- the calls of the root, the expected answer and the answers of the roads:"
    while read -r call want; do
        text=$(sed -n "s/^ *c.printf(\"c %d %lld\\\\n\" $call (cast: (longlong) (\(.*\))))\$/\1/p" "$WORK/reduced.lm2" | head -n 1)
        line="call $call: $text; expected $want"
        for road in c i gc gi j; do
            [ -f "$F/$road.out" ] || continue
            letter=$road; case $road in gc) letter=c ;; gi) letter=i ;; esac
            got=$(awk -v L="$letter" -v K="$call" '$1 == L && $2 == K { print $3 }' "$F/$road.out")
            line="$line; $road ${got:-none}"
        done
        printf '%s\n' "$line"
    done < "$WORK/reduced.expect"
} > "$WORK/report.txt"
cat "$WORK/report.txt"
exit 0
