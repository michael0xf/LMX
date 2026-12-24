#!/bin/bash
# room_wsl.sh (haiku, 23 December 2026, for opus; to publish as tools/lmx_dev/room_wsl.sh): the room of WSL runs. Every lock is a file under
# ROOM_DIR (default /tmp/k3-room), held with flock for as long as this script lives:
#   place.1 .. place.N   (ROOM_PLACES, default 2): one small run each (a build, a probe);
#   place.whole          a whole acceptance, one at a time; it takes no small place, so it runs beside two small builds;
#   gate                 the start gate: a run waits for ROOM_MIN_MIB (default 1500) MiB of MemAvailable under the gate, starts its command, and
#                        gives the gate back only ROOM_GATE_S (default 10) seconds after the command has begun, so the next run sees the memory
#                        the first one has taken (the hang of 23 December came from everybody seeing free memory in the same second).
# The command does not inherit the gate's descriptor (it is started with 30>&-); it keeps its own small place or whole place while it runs.
# Usage:  room_wsl.sh [--whole] COMMAND [ARGS...]        room_wsl.sh --status
# Env:    ROOM_DIR (/tmp/k3-room), ROOM_PLACES (3), ROOM_MIN_MIB (1500), ROOM_GATE_S (10), ROOM_WHO (the name in the log; default $USER)
# The log is ROOM_DIR/log: one start and one end line per run (time, who, place, free memory, command, exit code).
set -u
ROOM_DIR=${ROOM_DIR:-/tmp/k3-room}
N=${ROOM_PLACES:-3}
MIN=${ROOM_MIN_MIB:-1500}
GATE_S=${ROOM_GATE_S:-10}
WHO=${ROOM_WHO:-${USER:-unknown}}
FD_WHOLE=20
FD_GATE=30
mkdir -p "$ROOM_DIR" || exit 2
for i in $(seq 1 "$N"); do eval "exec $((9 + i))>\"$ROOM_DIR/place.$i\"" || exit 2; done
eval "exec $FD_WHOLE>\"$ROOM_DIR/place.whole\"" || exit 2
eval "exec $FD_GATE>\"$ROOM_DIR/gate\"" || exit 2

if [ "${1:-}" = "--status" ]; then
    for i in $(seq 1 "$N"); do
        if flock -n $((9 + i)); then flock -u $((9 + i)); echo "place $i free"; else echo "place $i busy"; fi
    done
    if flock -n $FD_WHOLE; then flock -u $FD_WHOLE; echo "whole free"; else echo "whole busy"; fi
    if flock -n $FD_GATE; then flock -u $FD_GATE; echo "gate free"; else echo "gate busy"; fi
    exit 0
fi

WHOLE=0
if [ "${1:-}" = "--whole" ]; then WHOLE=1; shift; fi
[ $# -ge 1 ] || { echo "usage: room_wsl.sh [--whole] COMMAND [ARGS...] | room_wsl.sh --status"; exit 2; }

log() { printf '%s %s\n' "$(date '+%H:%M:%S')" "$*" >> "$ROOM_DIR/log"; }
free_mib() { awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo; }

PLACE=""
if [ "$WHOLE" = 1 ]; then
    until flock -n $FD_WHOLE; do sleep 2; done
    PLACE="whole"
else
    until [ -n "$PLACE" ]; do
        for i in $(seq 1 "$N"); do
            if flock -n $((9 + i)); then PLACE="$i"; break; fi
        done
        [ -n "$PLACE" ] || sleep 2
    done
fi

flock $FD_GATE
while [ "$(free_mib)" -lt "$MIN" ]; do sleep 5; done
log "start $WHO place=$PLACE free=$(free_mib)MiB cmd=$*"
"$@" <&0 30>&- &
PID=$!
sleep "$GATE_S"
flock -u $FD_GATE
wait "$PID"
rc=$?
log "end $WHO place=$PLACE rc=$rc"
exit $rc
