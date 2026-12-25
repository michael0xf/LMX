#!/bin/bash
# hang300.sh BASE TREE LIST (haiku, 24 December 2026, item 4 of Opus's five points): the rows of LIST (population indices, one a line) that
# were `hang` at 20 s in the pass, run ALONE each with a 300 s limit, two at a time (the even and the odd lines of LIST), each row its own process
# (case_one.sh with COUNT_TIMEOUT=300). The tables and runs of those rows are overwritten in BASE (the pass's own folder). Nothing else is run.
# Each row's outcome: its RESULT / NOT-RUN / THREAD-LEFT line when it ends, or `hang` again when it does not end in 300 s.
set -u
BASE=$1; TREE=$2; LIST=$3
CO=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count
test -f "$LIST" || { echo "no list $LIST"; exit 2; }
N=$(grep -c . "$LIST")
echo "hang rerun at 300 s: $N rows, two at a time; free WSL memory $(free -m | awk '/Mem:/ {print $7}') MiB; $(date +%H:%M:%S)"
ev=$(awk 'NR % 2 == 1' "$LIST"); od=$(awk 'NR % 2 == 0' "$LIST")
# every row is one room job (room_wsl_q.sh waits for a place and the memory); the two lanes run side by side
( for i in $ev; do ROOM_WHO=haiku-hang300-0 COUNT_TIMEOUT=300 bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash "$CO/run/case_one.sh" "$BASE" "$TREE" "$i"; done ) > "$BASE/hang300-0.log" 2>&1 &
( for i in $od; do ROOM_WHO=haiku-hang300-1 COUNT_TIMEOUT=300 bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash "$CO/run/case_one.sh" "$BASE" "$TREE" "$i"; done ) > "$BASE/hang300-1.log" 2>&1 &
wait
echo "hang rerun done $(date +%H:%M:%S)"
for i in $(cat "$LIST"); do
  echo "$i: $(cat "$BASE/full/runs/r$i/"process-*.out 2>/dev/null | tr -d '\r' | grep -E '^(RESULT|NOT-RUN|THREAD-LEFT)' | tr '\n' ' ' | cut -c1-200) $(tr -d '\r' < "$BASE/full/runs/r$i/"process-*.exit 2>/dev/null | head -n 1 | cut -c1-80)"
done
