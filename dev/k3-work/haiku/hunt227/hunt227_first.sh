#!/bin/sh
# hunt227_first.sh (haiku, 27 Dec 2026): one room job for the first step of the 227 trial (Opus, 27 Dec: walk_check first): the three tools
# (hunt227_build.sh), then walk_check through p227 and z227 (hunt227_walk.sh). Usage in the room:
#   ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_first.sh
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
sh "$HERE/hunt227_build.sh" || { echo "FIRST STOPPED: build"; exit 1; }
sh "$HERE/hunt227_walk.sh"
echo "first done $(date '+%H:%M:%S')"
