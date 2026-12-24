#!/bin/bash
# long_hang.sh (haiku, 24 December 2026): the nine rows of the merged count over f9373e0f9 that gave no outcome within 20 s (hang), run again with a
# limit of 300 s each (case_long.sh), four side by side; the new tables are in BASE/long/tables. Population indexes by the non-comment rows of BASE.
set -u
BASE=/tmp/k3-haiku-count-j192; TREE=/tmp/k3-haiku-tree-f9373e0f9
L=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run
IDX=$(awk -F'\t' '$1 !~ /^#/ {print n++ "\t" $1}' "$BASE/population.tsv" | awk -F'\t' '$2=="doc_examples"||$2=="fold_random_gen"||$2=="lexer"||$2=="names_index"||$2=="pair"||$2=="printer"||$2=="running_answer"||$2=="walk_check"||$2=="walk_random_gen3" {print $1}')
echo "indexes: $(echo $IDX | tr '\n' ' ')"
mkdir -p "$BASE/long/tables"
echo "$IDX" | tr ' ' '\n' | grep -v '^$' | xargs -P 4 -I{} bash "$L/case_long.sh" "$BASE" "$TREE" {}
echo "LONG-END $(date +%H:%M:%S)"
