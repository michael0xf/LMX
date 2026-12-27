#!/bin/sh
# hunt_m7_job.sh (haiku, 27 Dec 2026): the `& 7U` tool m7 (eight chains) built from the release C: hunt_mask7.py on /tmp/k3-opus-t226f/lmx.c,
# the release's program text beside it (lmx.lmx), gcc -O1 with the switches of lmx.build; then the bigint row once (the first check before the
# sample of 200 rows). Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_m7_job.sh
set -u
H=/tmp/k3-haiku-hunt
CK=$H/root226
HERE=$(cd "$(dirname "$0")" && pwd)
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
mkdir -p "$H/m7" || exit 2
python3 -I -B "$HERE/hunt_mask7.py" /tmp/k3-opus-t226f/lmx.c "$H/m7/lmx.c" || { echo "PATCH REFUSED"; exit 3; }
cp /tmp/k3-opus-t226f/lmx.lmx "$H/m7/lmx.lmx" || exit 4
echo "m7 source sha16 $(sha256sum "$H/m7/lmx.c" | cut -c1-16); the release C is 8ab0279c55e10c36"
if [ ! -x "$H/m7/lmx" ]; then
  ( cd "$H/m7" && gcc -O1 $FL -o lmx lmx.c -latomic -lm ) || { echo "BUILD m7 FAILED"; exit 5; }
fi
echo "m7 built: sha16 $(sha256sum "$H/m7/lmx" | cut -c1-16) size $(wc -c < "$H/m7/lmx")"
line=$(LMX_TOOL_PATH=$H/m7/lmx sh "$HERE/hunt_row.sh" "$CK" "$CK/lmx-dev/kernel-3/tests/bigint_into_pointer.lm2" BigintIntoPointer "$H/repro/m7-1")
echo "m7 bigint row: $line"
echo "m7 job done $(date '+%H:%M:%S')"
