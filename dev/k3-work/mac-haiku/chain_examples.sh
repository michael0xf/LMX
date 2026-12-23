#!/bin/sh
# dev/k3-work/mac-haiku/chain_examples.sh (mac-haiku, 23 December 2026, for examples): reruns every program of
# dev/k3-work/examples/programs on the tool they named, build/examples/gen61/2, in name order: five programs a window job, each job at
# most five minutes, one job at a time. The runner's lines of each job go to build/examples/rerun/logs/chunk<N>.txt, all of them to
# build/examples/rerun/all.txt at the end. The programs and the runner are not changed.
#   sh dev/k3-work/mac-haiku/chain_examples.sh     (from the root of the checkout)
set -u
ROOT=$(pwd)
TOOL=$ROOT/build/examples/gen61/2
OUT=$ROOT/build/examples/rerun
LOGS=$OUT/logs
[ -f "$TOOL/lmx" ] && [ -d "$TOOL/sources" ] || { echo "no tool at $TOOL"; exit 2; }
mkdir -p "$LOGS" || exit 2
names=$(ls dev/k3-work/examples/programs/*.lm2 | sed 's#.*/##; s#\.lm2$##')
i=0
n=0
chunk=""
run_chunk() {
    i=$((i + 1))
    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 5 --mib 400 "mac-haiku: examples rerun, chunk $i" -- sh -c "LMX_TOOL=$TOOL sh dev/k3-work/examples/run_examples.sh $OUT $chunk > $LOGS/chunk$i.txt 2>&1"
}
for name in $names; do
    chunk="$chunk $name"
    n=$((n + 1))
    if [ "$n" -eq 5 ]; then
        run_chunk
        chunk=""
        n=0
    fi
done
if [ -n "$chunk" ]; then
    run_chunk
fi
cat "$LOGS"/chunk*.txt > "$OUT/all.txt" 2>/dev/null
echo "done: $i chunks, lines in $OUT/all.txt: $(wc -l < "$OUT/all.txt" | tr -d ' ')"
