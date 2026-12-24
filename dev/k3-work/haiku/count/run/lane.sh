#!/bin/bash
# lane.sh BASE TREE L NL NB (haiku, 24 December 2026): one lane of the interpreted count: its batches L, L+NL, ... one after another; each batch is one
# room job (room_wsl_q.sh waits for a place; the wait is the time from SUBMIT to START, both printed in BASE/full/lane-L.log). LANE-DONE L at the end.
# Two lanes side by side (NL=2) are two jobs at once when the room has places.
set -u
BASE=$1; TREE=$2; L=$3; NL=$4; NB=$5
FULL=$BASE/full; LOG=$FULL/lane-$L.log
ROOMQ=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh
mkdir -p "$FULL" || exit 2
for B in $(seq "$L" "$NL" "$((NB - 1))"); do
  SUB=$(date +%s)
  ROOM_WHO=haiku-count-$L bash "$ROOMQ" bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run/batch_job.sh "$BASE" "$TREE" "$B" 40 > "$FULL/batch-$B.out" 2>&1
  RC=$?
  END=$(date +%s)
  START_EPOCH=$(grep -h "^BATCH $B START" "$FULL/batch-$B.out" | sed 's/.*epoch \([0-9]*\).*/\1/')
  WAIT=$(( ${START_EPOCH:-$END} - SUB ))
  echo "batch $B submitted $(date -d "@$SUB" +%H:%M:%S) started $(date -d "@${START_EPOCH:-$END}" +%H:%M:%S) ended $(date -d "@$END" +%H:%M:%S) waited_s $WAIT room_exit $RC" >> "$LOG"
done
echo "LANE-DONE $L $(date +%H:%M:%S)" >> "$LOG"
