#!/bin/sh
# hunt227_walk.sh (haiku, 27 Dec 2026): walk_check of the 227 table through p227 and z227 on the short way, each product run once, and the two
# outputs compared (Opus, 27 Dec: with the mend the two must print the same; if not, a second fault). Uses the 227 root (HUNT_CK).
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_walk.sh
set -u
H=/tmp/k3-haiku-hunt
HERE=$(cd "$(dirname "$0")" && pwd)
export HUNT_CK=$H/root227
sh "$HERE/../hunt226/hunt_one.sh" p227 walk_check
sh "$HERE/../hunt226/hunt_one.sh" z227 walk_check
A=$H/one/p227/walk_check/run.out
B=$H/one/z227/walk_check/run.out
if [ -f "$A" ] && [ -f "$B" ] && cmp -s "$A" "$B"; then
  echo "WALK_CHECK SAME: p227 and z227 print the same ($(wc -l < "$A") lines)"
else
  echo "WALK_CHECK DIFFERENT (or a run is missing):"
  diff "$A" "$B" 2>&1 | head -n 40
fi
echo "walk done $(date '+%H:%M:%S')"
