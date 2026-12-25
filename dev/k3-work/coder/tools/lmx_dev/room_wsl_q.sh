#!/bin/bash
# room_wsl_q.sh (haiku, 24 December 2026): the room of WSL runs, with a queue for the small places.
# It takes the same locks as room_wsl.sh (ROOM_DIR files place.1 .. place.N, place.whole and gate, each under flock), so the two
# scripts exclude each other while both are in use. What is new: a small run takes a ticket, and only the lowest living ticket
# tries the places, so the waiters go in the order they came. (Before, every waiter tried once in two seconds, and whoever hit
# the moment went in: one waiter was passed by later ones for more than thirty minutes.) A waiter whose process is gone drops its ticket.
#   ROOM_DIR/counter       the next ticket number
#   ROOM_DIR/queue/<n>     one waiting run: "<pid> <who> <command>"; removed when the run takes its place or ends
#   ROOM_DIR/ticket.lock   held while a ticket is taken or the queue is read, so that no ticket is read half written
# Usage:  room_wsl_q.sh [--whole] COMMAND [ARGS...]        room_wsl_q.sh --status
# Env:    ROOM_DIR (/tmp/k3-room), ROOM_PLACES (5), ROOM_MIN_MIB (1500), ROOM_GATE_S (10), ROOM_WHO (the name in the log)
# The log is ROOM_DIR/log: one start and one end line per run (time, who, place, free memory, command, exit code).
set -u
ROOM_DIR=${ROOM_DIR:-/tmp/k3-room}
N=${ROOM_PLACES:-5}
MIN=${ROOM_MIN_MIB:-1500}
GATE_S=${ROOM_GATE_S:-10}
WHO=${ROOM_WHO:-${USER:-unknown}}
FD_WHOLE=20
FD_GATE=30
FD_TICKET=40
MYTICKET=""
mkdir -p "$ROOM_DIR/queue" || exit 2
for i in $(seq 1 "$N"); do eval "exec $((9 + i))>\"$ROOM_DIR/place.$i\"" || exit 2; done
eval "exec $FD_WHOLE>\"$ROOM_DIR/place.whole\"" || exit 2
eval "exec $FD_GATE>\"$ROOM_DIR/gate\"" || exit 2
eval "exec $FD_TICKET>\"$ROOM_DIR/ticket.lock\"" || exit 2

log() { printf '%s %s\n' "$(date '+%H:%M:%S')" "$*" >> "$ROOM_DIR/log"; }
free_mib() { awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo; }
cleanup() { [ -n "$MYTICKET" ] && rm -f "$ROOM_DIR/queue/$MYTICKET"; return 0; }
trap cleanup EXIT
trap 'exit 130' INT TERM HUP

# the living waiters, lowest ticket first, one per line; the ticket of a process that is gone is removed here.
# The output is taken whole by the caller (no pipe into head: a pipe that closes early would leave the lock held).
living_queue() {
    flock $FD_TICKET
    for f in $(ls "$ROOM_DIR/queue" 2>/dev/null | sort -n); do
        pid=$(awk 'NR==1{print $1}' "$ROOM_DIR/queue/$f" 2>/dev/null)
        if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then echo "$f"; else rm -f "$ROOM_DIR/queue/$f"; fi
    done
    flock -u $FD_TICKET
}

# takes the next ticket and writes it into the queue; the number is MYTICKET
take_ticket() {
    flock $FD_TICKET
    local t
    t=$(cat "$ROOM_DIR/counter" 2>/dev/null || echo 0)
    case "$t" in ''|*[!0-9]*) t=0 ;; esac
    t=$((t + 1))
    echo "$t" > "$ROOM_DIR/counter"
    printf '%s %s %s\n' "$$" "$WHO" "$*" > "$ROOM_DIR/queue/$t"
    flock -u $FD_TICKET
    MYTICKET=$t
}

if [ "${1:-}" = "--status" ]; then
    for i in $(seq 1 "$N"); do
        if flock -n $((9 + i)); then flock -u $((9 + i)); echo "place $i free"; else echo "place $i busy"; fi
    done
    if flock -n $FD_WHOLE; then flock -u $FD_WHOLE; echo "whole free"; else echo "whole busy"; fi
    if flock -n $FD_GATE; then flock -u $FD_GATE; echo "gate free"; else echo "gate busy"; fi
    q=$(living_queue)
    echo "queue waiting: $(printf '%s' "$q" | tr '\n' ' ')"
    exit 0
fi

WHOLE=0
if [ "${1:-}" = "--whole" ]; then WHOLE=1; shift; fi
[ $# -ge 1 ] || { echo "usage: room_wsl_q.sh [--whole] COMMAND [ARGS...] | room_wsl_q.sh --status"; exit 2; }

PLACE=""
if [ "$WHOLE" = 1 ]; then
    until flock -n $FD_WHOLE; do sleep 2; done
    PLACE="whole"
else
    take_ticket "$@"
    until [ -n "$PLACE" ]; do
        q=$(living_queue)
        first=${q%%$'\n'*}
        if [ "$first" = "$MYTICKET" ]; then
            for i in $(seq 1 "$N"); do
                if flock -n $((9 + i)); then PLACE="$i"; break; fi
            done
        fi
        [ -n "$PLACE" ] || sleep 2
    done
    rm -f "$ROOM_DIR/queue/$MYTICKET"
    MYTICKET=""
fi

flock $FD_GATE
while [ "$(free_mib)" -lt "$MIN" ]; do sleep 5; done
log "start $WHO place=$PLACE free=$(free_mib)MiB cmd=$*"
# the run is told what place it holds: a run that asks for the whole place from inside must not ask where it holds it already
ROOM_PLACE="$PLACE" "$@" <&0 30>&- 40>&- &
PID=$!
sleep "$GATE_S"
flock -u $FD_GATE
wait "$PID"
rc=$?
log "end $WHO place=$PLACE rc=$rc"
exit $rc
