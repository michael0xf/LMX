#!/bin/sh
# run_judge.sh (haiku, 2 January 2027): fable_pc's judge (judge_grow.lm2, beside this script) on the two fresh copies of judge_gen.sh: /tmp/k3-haiku-judge-base and
# /tmp/k3-haiku-judge-78. Each runs with ITS OWN generation tool (b/3 of /tmp/k3-coder-haiku-judge-<tag>-gen). The program goes into the copy's tests folder only.
# Outputs: /tmp/k3-coder-haiku-judge-<tag>-run (new); the printed lines are the run.out of judge_grow in that folder. Run this only after judge_gen.sh has finished.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/judge-grow
ROWS=/tmp/k3-haiku-judge-rows.tsv
cp "$HERE/judge_rows.tsv" "$ROWS" || exit 5
for TAG in base 78; do
    C=/tmp/k3-haiku-judge-$TAG
    G=/tmp/k3-coder-haiku-judge-$TAG-gen
    T=$G/generations/b/3/lmx
    OUT=/tmp/k3-coder-haiku-judge-$TAG-run
    [ -d "$C/lmx-dev/kernel-3/tests" ] || { echo "no copy $C: stop"; exit 3; }
    [ -x "$T" ] || { echo "no b/3 of $TAG: stop"; exit 4; }
    [ -e "$OUT" ] && { echo "exists $OUT: stop"; exit 6; }
    cp "$HERE/judge_grow.lm2" "$C/lmx-dev/kernel-3/tests/judge_grow.lm2" || exit 7
    LMX_CASE_WAY=short timeout 3000 bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$T" "$OUT" --table "$ROWS" --jobs 1
    echo "judge $TAG exit $? at $(date +%H:%M:%S)"
    echo "== $TAG run.out:"
    cat "$OUT/judge_grow/run.out" 2>/dev/null | head -n 8
    echo "== $TAG result: $(cat "$OUT/judge_grow/result.tsv" 2>/dev/null)"
done
echo "run_judge end"
