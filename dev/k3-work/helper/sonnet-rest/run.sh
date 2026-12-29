#!/bin/sh
# run.sh (helper, 29 December 2026; sonnet's request: rest_and_start.sh for 232 and 233D, through the room as one job). The script does not call the room itself,
# so the whole job goes into room_wsl_q.sh. Its full output, verbatim, is kept in out.txt beside this file, with the exit status at the end.
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work
OUT=$D/helper/sonnet-rest/out.txt
bash "$D/sonnet/judge/rest_and_start.sh" 232=/tmp/k3-coder-fast-jm232/generations/tool-gcc 233D=/tmp/k3-fifth-v233g/b/3 > "$OUT" 2>&1
code=$?
echo "== rest_and_start exit $code" >> "$OUT"
