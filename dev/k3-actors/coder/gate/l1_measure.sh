#!/bin/sh
# The reading of one L1 text by each of the two routes, timed from outside: the binary of tests/l1_two_routes.lm2 built by the gate
# (thread_gate.py), run once with LMX_L1_ROUTE=1 (the one Reader in the Thread) and once with LMX_L1_ROUTE=2 (the parser service);
# for each run the seconds by the clock (GNU time where it is there) and the greatest resident set of the whole run.
# Usage: sh l1_measure.sh <binary in the VM> <test root in the VM> <the text, below the test root> [rounds]
set -u
BINARY="$1"
ROOT="$2"
TEXT="$3"
ROUNDS="${4:-1}"
cd /tmp || exit 2
[ -x "$BINARY" ] || { echo "no binary: $BINARY" >&2; exit 2; }
[ -f "$ROOT/$TEXT" ] || { echo "no text: $ROOT/$TEXT" >&2; exit 2; }
echo "text: $TEXT, $(wc -c < "$ROOT/$TEXT") bytes, $(wc -l < "$ROOT/$TEXT") lines; rounds: $ROUNDS"
if [ -x /usr/bin/time ]; then
    TIMER=/usr/bin/time
else
    TIMER=""
    echo "no GNU time here: the clock of the shell alone"
fi
round=1
while [ "$round" -le "$ROUNDS" ]; do
    for route in 1 2; do
        if [ "$route" = 1 ]; then name="the one Reader"; else name="the parser service"; fi
        start=$(date +%s.%N)
        if [ -n "$TIMER" ]; then
            $TIMER -f "greatest resident set of the run %M KiB" -o /tmp/l1_measure.time.$route \
                env LMX_KERNEL_TEST_ROOT="$ROOT" LMX_L1_TEXT="$TEXT" LMX_L1_ROUTE="$route" stdbuf -oL timeout 900 "$BINARY" > /tmp/l1_measure.$route.out 2>&1
            code=$?
            peak=$(cat /tmp/l1_measure.time.$route 2>/dev/null | tail -1)
        else
            env LMX_KERNEL_TEST_ROOT="$ROOT" LMX_L1_TEXT="$TEXT" LMX_L1_ROUTE="$route" stdbuf -oL timeout 900 "$BINARY" > /tmp/l1_measure.$route.out 2>&1
            code=$?
            peak="peak not measured"
        fi
        end=$(date +%s.%N)
        echo "round $round, $name: exit $code, $(echo "$end $start" | awk '{printf "%.2f", $1 - $2}') seconds by the clock, $peak"
        head -4 /tmp/l1_measure.$route.out
    done
    round=$((round + 1))
done
