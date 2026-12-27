#!/bin/sh
# run_reruns.sh (mac-haiku, 27 December 2026): the reruns after the case runner's preparation fix (block-l2/run_case_full.py passes the
# given tool and the repository root to prepare_case.sh; before that every translator road stopped at prepare: 2 with exit 4).
# Both roads, in this order:
#   1. the graph-field matrix on tool g3 + kernel k227p (the runner of k227p: runner-227p);
#   2. the PASS matrices on tool d3 + kernel k227o: the step-by-name matrix (63 rows, without the package rows) and the write-by-name
#      matrix (71 rows);
#   3. the empty-text rows on d3 + k227o (the mend is in the 227 tree);
#   4. the clean 226 (tool c5, kernel k226, runner-226): the graph-field matrix, the array-field matrix, the empty-text rows.
# Run from the repository root, through the memory window (python3 -I dev/k3-work/texts/window/window.py run ... -- sh <this file>).
# Each step writes its own file under build/mac-haiku/; the exit code of each step is printed.
set -u
R=$(pwd)
B=$R/build/mac-haiku
M=$R/dev/k3-work/mac-haiku
N=$(grep -E '^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)+$' "$M/store-by-name-227/PASS.md" | head -n 1)

MT_FOLDER=$M/graph-field-227 python3 -B $M/store-by-name-227/run_store.py $B/k227p-copy $B/tool-g3/lmx $B/lm3-runner-227p \
    > $B/graph-field-227p.tsv 2> $B/graph-field-227p.log
echo "1 graph-field on g3 + k227p: exit $?"

sh $M/step-by-name-227/run_steps.sh $B/k227o-copy $B/tool-d3/lmx $B/lm3-runner-227o 227o "$N"
echo "2a step-by-name on d3 + k227o: exit $?"
python3 -B $M/store-by-name-227/run_store.py $B/k227o-copy $B/tool-d3/lmx $B/lm3-runner-227o \
    > $B/store-by-name-227o.tsv 2> $B/store-by-name-227o.log
echo "2b write-by-name on d3 + k227o: exit $?"

MT_FOLDER=$M/empty-text-227 python3 -B $M/store-by-name-227/run_store.py $B/k227o-copy $B/tool-d3/lmx $B/lm3-runner-227o \
    > $B/empty-text-227o.tsv 2> $B/empty-text-227o.log
echo "3 empty-text on d3 + k227o: exit $?"

MT_FOLDER=$M/graph-field-227 python3 -B $M/store-by-name-227/run_store.py $B/k226-copy $B/tool-c5/lmx $B/lm3-runner-226 \
    > $B/graph-field-226.tsv 2> $B/graph-field-226.log
echo "4a graph-field on clean 226: exit $?"
MT_FOLDER=$M/array-by-name-227 python3 -B $M/store-by-name-227/run_store.py $B/k226-copy $B/tool-c5/lmx $B/lm3-runner-226 \
    > $B/array-by-name-226.tsv 2> $B/array-by-name-226.log
echo "4b array-field on clean 226: exit $?"
MT_FOLDER=$M/empty-text-227 python3 -B $M/store-by-name-227/run_store.py $B/k226-copy $B/tool-c5/lmx $B/lm3-runner-226 \
    > $B/empty-text-226.tsv 2> $B/empty-text-226.log
echo "4c empty-text on clean 226: exit $?"
echo "reruns done"
