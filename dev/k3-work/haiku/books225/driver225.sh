#!/bin/sh
# driver225.sh (haiku, 27 Dec 2026): the 319 rows of the books on the 225 tool (the copy /tmp/k3-haiku-225-tool, commit 677f60eed), one chunk
# after another, each chunk one room run (chunk225_body.sh, runner225.py). A chunk the room refuses as busy (exit 75) is tried again after a minute.
# Output in WSL: /tmp/k3-haiku-225/out (chunk-rNN-st.tsv, chunk-rNN-op.tsv, chunk-rNN.log) and /tmp/k3-haiku-225/driver225.log.
# Run in WSL: sh /tmp/k3-haiku-225/driver225.sh (from wsl.exe, as a background run).
S=/tmp/k3-haiku-225
for N in r01 r02 r03 r04 r05 r06 r07; do
  if [ -f "$S/STOP225" ]; then echo "STOP225 before chunk $N at $(date +%H:%M:%S)" >> "$S/driver225.log"; break; fi
  if [ -f "$S/out/chunk-$N.done" ]; then continue; fi
  echo "start chunk $N at $(date +%H:%M:%S)" >> "$S/driver225.log"
  n=0
  rc=75
  while [ "$rc" -eq 75 ] && [ "$n" -lt 400 ]; do
    ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh "$S/chunk225_body.sh" "$N"
    rc=$?
    if [ "$rc" -eq 75 ]; then n=$((n + 1)); sleep 60; fi
  done
  echo "end chunk $N rc=$rc after $n gated tries at $(date +%H:%M:%S)" >> "$S/driver225.log"
done
echo "driver225 finished at $(date +%H:%M:%S)" >> "$S/driver225.log"
