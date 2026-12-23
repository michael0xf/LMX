#!/bin/sh
# dev/k3-work/mac-haiku/run_programs.sh (mac-haiku, 23 December 2026): runs the programs of tables A and B, their controls and the
# nested pair (tests/throws_value_rethrow_nested.lm2 and its control) with the tool that main's kernel makes (build/mac-haiku/tool/2),
# through examples' runner. Each program is copied to a folder of its own (LMX_PROGRAMS) with its top unit renamed to the runner's
# upper-case entry, so no other program joins its case; the sources are not changed. The copies stay in SCRATCH, a folder outside the
# checkout (AGENTS: no agent files in build/). Output: build/mac-haiku/programs-run/logs/<name>.txt, the runner's line and the exit
# code: VALUE (0), DIFFERS (1), ENDED with the exit code (a check number), REFUSED, TCC.
#   SCRATCH=<folder outside the checkout> sh dev/k3-work/mac-haiku/run_programs.sh     (from anywhere; inside window.py)
set -u
SCRATCH=${SCRATCH:?a folder outside the checkout, for the copies of the programs}
R=$(cd "$(dirname "$0")/../../.." && pwd) || exit 2
cd "$R" || exit 2
MINE=dev/k3-work/mac-haiku
TOOL=$R/build/mac-haiku/tool
BASE=$R/build/mac-haiku/programs-run
OUT=$BASE/work
LOGS=$BASE/logs
PROG=$SCRATCH/programs-run
[ -f "$TOOL/2/lmx" ] && [ -d "$TOOL/sources" ] || { echo "no tool at $TOOL/2 (lmx and sources)"; exit 2; }
[ -d "$TOOL/2/sources" ] || cp -R "$TOOL/sources" "$TOOL/2/sources" || exit 2
export LMX_TOOL=$TOOL/2
mkdir -p "$OUT" "$LOGS" "$PROG" || exit 2
for spec in \
    kernel-3/tests/throws_value.lm2:ThrowsValue \
    kernel-3/tests/throws_value_taken.lm2:ThrowsValueTaken \
    kernel-3/tests/throws_value_two.lm2:ThrowsValueTwo \
    kernel-3/tests/throws_value_before_exit.lm2:ThrowsValueBeforeExit \
    kernel-3/tests/throws_value_depth.lm2:ThrowsValueDepth \
    kernel-3/tests/throws_value_rethrow.lm2:ThrowsValueRethrow \
    kernel-3/tests/throws_value_shared.lm2:ThrowsValueShared \
    kernel-3/tests/refused_throws_value_many.lm2:RefusedThrowsValueMany \
    kernel-3/tests/throws_value_control.lm2:ThrowsValueControl \
    kernel-3/tests/throws_value_taken_control.lm2:ThrowsValueTakenControl \
    kernel-3/tests/throws_value_two_control.lm2:ThrowsValueTwoControl \
    kernel-3/tests/throws_value_before_exit_control.lm2:ThrowsValueBeforeExitControl \
    kernel-3/tests/throws_value_depth_control.lm2:ThrowsValueDepthControl \
    kernel-3/tests/throws_value_rethrow_control.lm2:ThrowsValueRethrowControl \
    kernel-3/tests/throws_value_shared_control.lm2:ThrowsValueSharedControl \
    kernel-3/tests/throws_value_rethrow_nested.lm2:NestedThrowsValueRethrow \
    kernel-3/tests/throws_value_rethrow_control_nested.lm2:NestedThrowsValueRethrowControl \
    kernel-3/tests/throws_in_sum.lm2:ThrowsInSum \
    kernel-3/tests/throws_in_argument.lm2:ThrowsInArgument \
    kernel-3/tests/throws_in_two.lm2:ThrowsInTwo \
    kernel-3/tests/throws_in_condition.lm2:ThrowsInCondition \
    kernel-3/tests/refused_throws_while.lm2:ThrowsWhile \
    kernel-3/tests/throws_in_sum_control.lm2:ThrowsInSumControl \
    kernel-3/tests/throws_in_argument_control.lm2:ThrowsInArgumentControl \
    kernel-3/tests/throws_in_two_control.lm2:ThrowsInTwoControl \
    kernel-3/tests/throws_in_condition_control.lm2:ThrowsInConditionControl
do
    rel=${spec%%:*}
    top=${spec#*:}
    file=$(basename "$rel")
    name=${file%.lm2}
    upper=$(printf '%s' "$name" | tr '[:lower:]' '[:upper:]')
    dir=$PROG/$name
    mkdir -p "$dir" || exit 2
    sed "s/^$top:/$upper:/" "$MINE/$rel" > "$dir/$file" || exit 2
    LMX_PROGRAMS=$dir sh dev/k3-work/examples/run_examples.sh "$OUT" "$name" > "$LOGS/$name.txt" 2>&1
    echo "exit $?" >> "$LOGS/$name.txt"
done
echo done
