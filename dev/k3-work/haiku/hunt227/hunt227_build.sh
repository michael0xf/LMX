#!/bin/sh
# hunt227_build.sh (haiku, 27 Dec 2026): the three tools of the 227 trial (Opus, 27 Dec), built by gcc -O1 with the switches of the 227
# generation's lmx.build (default row), each beside the 227 program text (lmx.lmx):
#   p227  the 227 C as it is (the mend of the joint tree is in it);
#   z227  the same C with the five TYPE-index hashes at 0 (hunt227_five.py: by function name);
#   m227  the same C with `& 63U` on every address hash (hunt226/hunt_mask7.py with 63).
# A binary that exists is not built again. Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_build.sh
set -u
H=/tmp/k3-haiku-hunt
S=$H/t227/src
HERE=$(cd "$(dirname "$0")" && pwd)
HUNT226=$(cd "$HERE/../hunt226" && pwd)
SW=$(grep '^default.switches=' "$S/lmx.build" | cut -d= -f2-)
LIBS=""
for l in $(grep '^default.libraries=' "$S/lmx.build" | cut -d= -f2-); do LIBS="$LIBS -l$l"; done
echo "switches: $SW"
echo "libraries:$LIBS"
mkdir -p "$H/p227" "$H/z227" "$H/m227" || exit 2
cp "$S/lmx.c" "$H/p227/lmx.c" || exit 3
python3 -I -B "$HERE/hunt227_five.py" "$S/lmx.c" "$H/z227/lmx.c" || { echo "FIVE REFUSED"; exit 3; }
python3 -I -B "$HUNT226/hunt_mask7.py" "$S/lmx.c" "$H/m227/lmx.c" 63 || { echo "MASK REFUSED"; exit 3; }
for v in p227 z227 m227; do
  cp "$S/lmx.lmx" "$H/$v/lmx.lmx" || exit 4
  if [ ! -x "$H/$v/lmx" ]; then
    ( cd "$H/$v" && gcc -O1 $SW -o lmx lmx.c $LIBS ) || { echo "BUILD $v FAILED"; exit 5; }
  fi
  echo "$v built: sha16 $(sha256sum "$H/$v/lmx" | cut -c1-16) size $(wc -c < "$H/$v/lmx")"
done
echo "build done $(date '+%H:%M:%S')"
