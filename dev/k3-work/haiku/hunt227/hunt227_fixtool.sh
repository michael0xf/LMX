#!/bin/sh
# hunt227_fixtool.sh (haiku, 27 Dec 2026): one room job for the two checks Opus asked for: the fixed walk_check (hunt227_fixcheck.sh), then the
# tool under valgrind on the refusal row bigint_into_pointer (hunt227_toolmem.sh). Usage in the room:
#   ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_fixtool.sh
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
sh "$HERE/hunt227_fixcheck.sh"
sh "$HERE/hunt227_toolmem.sh"
echo "fixtool done $(date '+%H:%M:%S')"
