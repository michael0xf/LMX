#!/bin/sh
# Is the shadow's program the same from one run to the next? Runs one built shadow twice on ONE small module and compares
# the two outputs: what differs between two runs of one binary is not a difference of a change in the walk (the values that
# the lines B print for places are differences of addresses).
# Usage (inside the VM): sh shadow_twice_wsl.sh <binary> <test root> <module, relative to the test root> <out folder>
set -u
if [ $# -lt 4 ]; then
    echo "usage: shadow_twice_wsl.sh <binary> <test root> <module> <out folder>" >&2
    exit 2
fi
cd /tmp
mkdir -p "$4"
for run in 1 2; do
    LMX_KERNEL_TEST_ROOT="$2" LMX_KERNEL_TEST_MODULES="$3" timeout 120 "$1" > "$4/run$run.out" 2>&1
    echo "run $run exit $?"
done
if cmp -s "$4/run1.out" "$4/run2.out"; then
    echo "the two runs: IDENTICAL"
else
    echo "the two runs: DIFFERENT"
    diff "$4/run1.out" "$4/run2.out" | head -6 | cut -c1-220
fi
echo "lines: $(wc -l < "$4/run1.out")"
