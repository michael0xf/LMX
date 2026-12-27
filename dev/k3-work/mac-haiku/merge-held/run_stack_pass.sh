#!/bin/sh
# run_stack_pass.sh (mac-haiku, 27 December 2026): the runs on the 227 stacks mac-opus named, in one chain. Run from the repository root,
# through the memory window (python3 -I dev/k3-work/texts/window/window.py run ... -- sh dev/k3-work/mac-haiku/merge-held/run_stack_pass.sh).
#   1. the runner of k227p (tool g3), built by the release commit's own build script (macOS copy, LM3_TREE=1) from the folder repo-227p
#      (commit d52cb02c7 with the stack's kernel tree in lmx-dev/kernel-3);
#   2. the graph-field matrix on g3 + k227p, both roads;
#   3. the runner of k227o (tool d3), the same way, from repo-227o;
#   4. the PASS matrices on d3 + k227o: the step-by-name matrix (63 rows, without the package rows) and the write-by-name matrix (71 rows);
#   5. the empty-text rows on d3 + k227o (the mend is in the 227 tree).
# Each step writes its own file under build/mac-haiku/; the exit code of each step is printed.
set -u
R=$(pwd)
B=$R/build/mac-haiku
M=$R/dev/k3-work/mac-haiku
N=$(grep -E '^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)+$' "$M/store-by-name-227/PASS.md" | head -n 1)
echo "PASS names (step matrix): $(echo "$N" | tr ',' '\n' | wc -l | tr -d ' ')"

LMX_PROG_CC=clang LM3_TREE=1 LM3_SOURCES=$B/repo-227p LM3_REPO=$B/repo-227p \
    sh $B/repo-227p/tools/lm3/build.sh $B/tool-g3/lmx $B/lm3-runner-227p > $B/lm3-build-227p.log 2>&1
echo "1 runner 227p: exit $?"

MT_FOLDER=$M/graph-field-227 python3 -B $M/store-by-name-227/run_store.py $B/k227p-copy $B/tool-g3/lmx $B/lm3-runner-227p \
    > $B/graph-field-227p.tsv 2> $B/graph-field-227p.log
echo "2 graph-field on g3 + k227p: exit $?"

LMX_PROG_CC=clang LM3_TREE=1 LM3_SOURCES=$B/repo-227o LM3_REPO=$B/repo-227o \
    sh $B/repo-227o/tools/lm3/build.sh $B/tool-d3/lmx $B/lm3-runner-227o > $B/lm3-build-227o.log 2>&1
echo "3 runner 227o: exit $?"

sh $M/step-by-name-227/run_steps.sh $B/k227o-copy $B/tool-d3/lmx $B/lm3-runner-227o 227o "$N"
echo "4a step-by-name on d3 + k227o: exit $?"
python3 -B $M/store-by-name-227/run_store.py $B/k227o-copy $B/tool-d3/lmx $B/lm3-runner-227o \
    > $B/store-by-name-227o.tsv 2> $B/store-by-name-227o.log
echo "4b write-by-name on d3 + k227o: exit $?"

MT_FOLDER=$M/empty-text-227 python3 -B $M/store-by-name-227/run_store.py $B/k227o-copy $B/tool-d3/lmx $B/lm3-runner-227o \
    > $B/empty-text-227o.tsv 2> $B/empty-text-227o.log
echo "5 empty-text on d3 + k227o: exit $?"
echo "stack chain done"
