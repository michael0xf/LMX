#!/bin/bash
# batch_job.sh BASE TREE B [N] (haiku, 24 December 2026): one room job of the interpreted count: the cases of batch B (N cases each, default 40),
# four side by side (xargs -P 4), each case one process (case_one.sh). Prints the start (clock and epoch) and the end of the batch.
set -u
BASE=$1; TREE=$2; B=$3; N=${4:-40}
TOTAL=$(awk -F'\t' '$1 !~ /^#/' "$BASE/population.tsv" | wc -l)
F=$((B * N)); T=$((F + N - 1)); [ "$T" -ge "$TOTAL" ] && T=$((TOTAL - 1))
echo "BATCH $B START $(date +%H:%M:%S) epoch $(date +%s) cases $F..$T of $TOTAL"
seq "$F" "$T" | xargs -P 4 -I{} bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run/case_one.sh "$BASE" "$TREE" {}
echo "BATCH $B END $(date +%H:%M:%S)"
