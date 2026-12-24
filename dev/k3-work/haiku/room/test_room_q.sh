#!/bin/bash
# test_room_q.sh (haiku, 24 December 2026): checks of room_wsl_q.sh with sleeps only, in a ROOM_DIR of its own (not the shared room).
# It is run inside one place of the shared room, so that it counts as a run:
#   room_wsl.sh bash dev/k3-work/haiku/room/test_room_q.sh tools/lmx_dev/room_wsl_q.sh     (the path of the script, in WSL)
# Checks: the default of five places; the order of the waiters (the tickets); at most ROOM_PLACES runs at once;
# a waiter killed while it waits is dropped from the queue, and the next waiter takes its turn; the whole mode; an empty queue at the end.
set -u
Q=${1:?the path of room_wsl_q.sh}
D=/tmp/k3-room-test-$$
export ROOM_DIR=$D ROOM_MIN_MIB=0 ROOM_GATE_S=1
fail=0
ok()  { echo "PASS $*"; }
bad() { echo "FAIL $*"; fail=1; }
mkdir -p "$D"

# 1. the default: five places, and the status is printed without a pipe (a pipe that closes early could leave the ticket lock held)
st=$(ROOM_PLACES= bash "$Q" --status)
n=$(printf '%s\n' "$st" | grep -c '^place ')
[ "$n" = 5 ] && ok "default places = 5" || bad "default places = $n"

# 2. the order: five waiters on two places start in the order they came
export ROOM_PLACES=2
for i in 1 2 3 4 5; do ROOM_WHO=w$i bash "$Q" sleep 3 & sleep 0.3; done
wait
order=$(awk '$2=="start"{printf "%s ", $3}' "$D/log")
[ "$order" = "w1 w2 w3 w4 w5 " ] && ok "start order $order" || bad "start order: $order"
peak=$(awk '$2=="start"{c++; if(c>m)m=c} $2=="end"{c--} END{print m+0}' "$D/log")
[ "$peak" -le 2 ] && ok "at most two at once (peak $peak)" || bad "peak $peak with two places"

# 3. a waiter killed while it waits is dropped; the next one takes the place when it is free
export ROOM_PLACES=1
ROOM_WHO=dA bash "$Q" sleep 4 & A=$!
sleep 1.5
ROOM_WHO=dB bash "$Q" sleep 1 & B=$!
sleep 0.5
ROOM_WHO=dC bash "$Q" sleep 1 & C=$!
sleep 1
kill -9 "$B" 2>/dev/null
wait "$A"
wait "$C"
grep -q ' start dC ' "$D/log" && ok "the next waiter started after the killed one" || bad "dC did not start"
grep -q ' start dB ' "$D/log" && bad "the killed waiter started" || ok "the killed waiter did not start"
left=$(ls "$D/queue" 2>/dev/null | wc -l)
[ "$left" = 0 ] && ok "queue empty at the end" || bad "queue holds $left tickets"

# 4. the whole mode takes place.whole and no small place
ROOM_WHO=wh bash "$Q" --whole sleep 1
grep -q ' start wh place=whole ' "$D/log" && ok "whole mode" || bad "whole mode not logged"

rm -rf "$D"
echo "TEST-END fail=$fail"
exit "$fail"
