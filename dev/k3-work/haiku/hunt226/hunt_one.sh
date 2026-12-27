#!/bin/sh
# hunt_one.sh TOOL CASE (haiku, 27 Dec 2026): one row of the acceptance table (by its case name) through the tool /tmp/k3-haiku-hunt/TOOL/lmx,
# with the time it takes; the row's expected answer is printed beside the result. Usage in the room:
#   ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_one.sh t226f bigint_into_pointer
set -u
TOOL=${1:?tool name: t226f, coll or m7}
CASE=${2:?case name}
H=/tmp/k3-haiku-hunt
CK=${HUNT_CK:-$H/root226}
HERE=$(cd "$(dirname "$0")" && pwd)
line=$(grep -v '^#' "$CK/tools/lmx_dev/acceptance_cases.tsv" | awk -F'\t' -v c="$CASE" '$1 == c')
[ -n "$line" ] || { echo "no case $CASE"; exit 3; }
file=$(printf '%s' "$line" | cut -f2)
entry=$(printf '%s' "$line" | cut -f3)
expected=$(printf '%s' "$line" | cut -f4)
group=$(printf '%s' "$entry" | cut -d'\' -f1)
t0=$(date +%s)
out=$(LMX_TOOL_PATH=$H/$TOOL/lmx sh "$HERE/hunt_row.sh" "$CK" "$CK/lmx-dev/kernel-3/tests/$file" "$group" "$H/one/$TOOL/$CASE")
t1=$(date +%s)
printf '%s %s expected [%s]: %s (in %s s)\n' "$TOOL" "$CASE" "$expected" "$out" "$((t1 - t0))"
