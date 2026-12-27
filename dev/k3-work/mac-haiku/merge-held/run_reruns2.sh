#!/bin/sh
# run_reruns2.sh (mac-haiku, 27 December 2026): the continuation of run_reruns.sh after its first step (the plain graph rows on g3 +
# k227p were run: 30 rows, exit 0). Order:
#   0. the method rows M0a-M0d on g3 + k227p (mac-opus asked for the shortest refusing form among the programs that carry a method);
#   2. the PASS matrices on d3 + k227o: the step-by-name matrix (63 rows, without the package rows) and the write-by-name matrix (71);
#   3. the empty-text rows on d3 + k227o;
#   4. the clean 226 (tool c5, kernel k226, runner-226): the graph matrix (34 rows, with the method rows), the array matrix, the empty text.
# Run from the repository root, through the memory window (python3 -I dev/k3-work/texts/window/window.py run ... -- sh <this file>).
# Each step writes its own file under build/mac-haiku/; the exit code of each step is printed.
set -u
R=$(pwd)
B=$R/build/mac-haiku
M=$R/dev/k3-work/mac-haiku
N=$(grep -E '^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)+$' "$M/store-by-name-227/PASS.md" | head -n 1)

# step 0 (the method rows on g3) was run on its own on 27 December: graph-field-m-227p.tsv, graph-field-m2-227p.tsv, graph-field-m3-227p.tsv.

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
