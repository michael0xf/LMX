#!/bin/sh
# hunt_combo.sh (haiku, 27 Dec 2026): one room job for the two questions of 27 Dec, in this order: the ten runs of the walk_check products of
# t226f and of coll (hunt_walk10.sh: the same binary, ten times), then the `& 63U` tool (hunt_mask_job.sh 63: built, and the bigint row with its
# time). One job, so that the room holds one place for it: the three table jobs stay three.
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_combo.sh
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
sh "$HERE/hunt_walk10.sh" t226f
sh "$HERE/hunt_walk10.sh" coll
sh "$HERE/hunt_mask_job.sh" 63
echo "combo done $(date '+%H:%M:%S')"
