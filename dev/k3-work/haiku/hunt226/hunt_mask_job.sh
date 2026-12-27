#!/bin/sh
# hunt_mask_job.sh NUM (haiku, 27 Dec 2026): the tool m<NUM> (`& NUMU` on the index hashes, hunt_mask7.py) built from the release C, with the
# release's program text beside it (lmx.lmx) and gcc -O1 with the switches of lmx.build; then the bigint row once, with its time (Opus, 27 Dec:
# if a row takes more than two minutes, the next mask). Built once; a binary that exists is not built again.
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_mask_job.sh 63
set -u
NUM=${1:?mask number: 63 or 7}
H=/tmp/k3-haiku-hunt
HERE=$(cd "$(dirname "$0")" && pwd)
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
D=$H/m$NUM
mkdir -p "$D" || exit 2
python3 -I -B "$HERE/hunt_mask7.py" /tmp/k3-opus-t226f/lmx.c "$D/lmx.c" "$NUM" || { echo "PATCH REFUSED"; exit 3; }
cp /tmp/k3-opus-t226f/lmx.lmx "$D/lmx.lmx" || exit 4
echo "m$NUM source sha16 $(sha256sum "$D/lmx.c" | cut -c1-16)"
if [ ! -x "$D/lmx" ]; then
  ( cd "$D" && gcc -O1 $FL -o lmx lmx.c -latomic -lm ) || { echo "BUILD m$NUM FAILED"; exit 5; }
fi
echo "m$NUM built: sha16 $(sha256sum "$D/lmx" | cut -c1-16) size $(wc -c < "$D/lmx")"
sh "$HERE/hunt_one.sh" "m$NUM" bigint_into_pointer
echo "m$NUM job done $(date '+%H:%M:%S')"
