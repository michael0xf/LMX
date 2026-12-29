#!/bin/sh
# hunt227_flake_job.sh (haiku, 27 Dec 2026; Opus: the flake of start_compact_asks on the candidate 227, before the thirty rows of the tool's
# memcheck): one room job. 1. the twin of the candidate tool: its C (/tmp/k3-coder-fast-j227c/generations/tool-gcc/lmx.c) with the five
# TYPE-index address hashes at 0 (hunt227/hunt227_five.py, which asserts the five sites by name), built by gcc -O1 with the default switches of the
# candidate's lmx.build, its text beside it. 2. hunt227_flake.sh plain, then hunt227_flake.sh twin, one after the other (never side by side).
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_flake_job.sh
set -u
H=/tmp/k3-haiku-flake
HERE=$(cd "$(dirname "$0")" && pwd)
HUNT227=$(cd "$HERE/../hunt227" && pwd)
SRC=/tmp/k3-coder-fast-j227c/generations/tool-gcc
mkdir -p "$H/twin" || exit 2
if [ ! -x "$H/twin/lmx" ]; then
  python3 -I -B "$HUNT227/hunt227_five.py" "$SRC/lmx.c" "$H/twin/lmx.c" || { echo "TWIN: five sites refused"; exit 3; }
  cp "$SRC/lmx.build" "$H/twin/lmx.build" && cp "$SRC/lmx.lmx" "$H/twin/lmx.lmx" || exit 3
  SW=$(grep '^default.switches=' "$H/twin/lmx.build" | cut -d= -f2-)
  LIBS=""
  for l in $(grep '^default.libraries=' "$H/twin/lmx.build" | cut -d= -f2-); do LIBS="$LIBS -l$l"; done
  ( cd "$H/twin" && gcc -O1 $SW -o lmx lmx.c $LIBS ) > "$H/twin/compile.out" 2>&1 || { echo "TWIN BUILD FAILED"; exit 4; }
  echo "twin built: sha16 $(sha256sum "$H/twin/lmx" | cut -c1-16) at $(date '+%H:%M:%S')"
fi
sh "$HERE/hunt227_flake.sh" plain
sh "$HERE/hunt227_flake.sh" twin
echo "flake job done $(date '+%H:%M:%S')"
