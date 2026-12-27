#!/bin/sh
# hunt_repro.sh (haiku, 27 Dec 2026): the row of bigint_into_pointer (expected refused:11) through each of the four tools (plain, zero: the seed
# pair; t226f, coll: the release pair), twice each, to see whether the answer and its words are the same every time. Prints one line per run.
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_repro.sh
set -u
H=/tmp/k3-haiku-hunt
CK=$H/root226
HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$CK/lmx-dev/kernel-3/tests/bigint_into_pointer.lm2
[ -f "$SRC" ] || { echo "no row file $SRC"; exit 3; }
for v in plain zero t226f coll; do
  [ -x "$H/$v/lmx" ] || { echo "$v: no tool"; continue; }
  for i in 1 2; do
    line=$(LMX_TOOL_PATH=$H/$v/lmx sh "$HERE/hunt_row.sh" "$CK" "$SRC" BigintIntoPointer "$H/repro/$v-$i")
    echo "$v run$i: $line"
  done
done
echo "repro done $(date '+%H:%M:%S')"
