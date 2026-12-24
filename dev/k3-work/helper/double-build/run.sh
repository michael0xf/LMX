#!/bin/sh
# helper, 24 December 2026: the double build's run: the product of build.sh with join200's kernel (/tmp/k3-helper-dbl/buildJ/out/lmx)
# over the programs of jobs.txt (data.sh). It executes the product, so it goes through the room (tools/lmx_dev/room_wsl.sh).
# Output: /tmp/k3-helper-dbl/run.out (one block a program: "@@ program", its path, then "alike" or what the comparer says) and run.err.
set -u
OUT=${1:-/tmp/k3-helper-dbl/buildK/out}
JOBS=${2:-run}
D=/tmp/k3-helper-dbl/data
[ -x "$OUT/lmx" ] || { echo "no product: $OUT/lmx"; exit 2; }
cd "$OUT" || exit 2
LMX_KERNEL_TEST_ROOT="$D" DOUBLE_BUILD_PROBE=probe/tn_value.lm2 timeout 2400 stdbuf -o0 ./lmx > "/tmp/k3-helper-dbl/$JOBS.out" 2> "/tmp/k3-helper-dbl/$JOBS.err"
echo "run exit $?"
