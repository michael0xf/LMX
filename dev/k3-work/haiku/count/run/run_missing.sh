#!/bin/bash
# run_missing.sh BASE TREE [FIRST] [N] (haiku, 24 December 2026): the batches of the interpreted count that have no END line in BASE/full/batch-B.out,
# run one after another, each one room job (one place of the room at a time: the rule of 24 December; a batch runs its cases four side by side,
# as batch_job.sh does). It does not change finished batches; the batch files it writes are the same as lane.sh's.
set -u
BASE=$1; TREE=$2; FIRST=${3:-0}; N=${4:-40}
TOTAL=$(awk -F'\t' '$1 !~ /^#/' "$BASE/population.tsv" | wc -l)
LAST=$(( (TOTAL + N - 1) / N - 1 ))
for B in $(seq "$FIRST" "$LAST"); do
  if grep -q "BATCH $B END" "$BASE/full/batch-$B.out" 2>/dev/null; then
    echo "batch $B already done, skipped"
    continue
  fi
  ROOM_WHO=haiku-count bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run/batch_job.sh "$BASE" "$TREE" "$B" "$N" > "$BASE/full/batch-$B.out" 2>&1
  echo "batch $B room-exit $? ended $(date +%H:%M:%S)"
done
echo "MISSING-DONE $(date +%H:%M:%S) last batch $LAST of $TOTAL rows"
