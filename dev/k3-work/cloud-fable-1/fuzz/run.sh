#!/bin/sh
# run.sh <programs> <first seed> <step of START.md> [<out folder>] : the tool in one command.
# It makes <programs> random programs (seeds <first seed>, +1, ...), sends each through every road (one.sh) and prints the sum:
# how many agreed, what the translator refused (counted by its words), how many calls SLJIT built no code for, and every program that differs.
# Environment: JOBS how many programs run at once (default: the processors); the variables of one.sh.
# Exit: 0 no program differs; 1 some do (their folders stay in the out folder, with every output); 2 a wrong call or no build.
set -u
N=${1:?usage: run.sh <programs> <first seed> <step> [<out folder>]}
FIRST=${2:?the first seed}
STEP=${3:?the step}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
OUT=${4:-$REPO/build/cloud-fable-1/run-$STEP-$FIRST-$N}
B=${FUZZ_BUILD:-$REPO/build/cloud-fable-1/fuzz}
[ -x "$B/gen/lmx" ] && [ -x "$B/jit/lmx" ] || sh "$HERE/build.sh" "$B" || exit 2
mkdir -p "$OUT" || exit 2
# a run takes its own copy of the worker and of the built programs, so that a change of the tool while it runs does not reach it
# (26 December: a run of a thousand lost 921 programs to an edit of one.sh)
rm -rf "$OUT/tool" && mkdir -p "$OUT/tool" && cp "$HERE/one.sh" "$HERE/sum.sh" "$HERE/known_tcc.sed" "$OUT/tool/" && cp -r "$B/gen" "$B/jit" "$OUT/tool/" || exit 2
export FUZZ_BUILD=$OUT/tool FUZZ_REPO=$REPO
JOBS=${JOBS:-$(nproc 2> /dev/null || echo 2)}
i=0
while [ "$i" -lt "$N" ]; do echo $((FIRST + i)); i=$((i + 1)); done | xargs -P "$JOBS" -I{} sh "$OUT/tool/one.sh" {} "$STEP" "$OUT"
sh "$OUT/tool/sum.sh" "$STEP" "$OUT"
