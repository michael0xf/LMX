#!/bin/sh
# hunt227_repeat.sh (haiku, 27 Dec 2026): the walk_check product of p227 and of z227 (the 227 root, the environment of hunt_row.sh), each run
# three times in its own folder. Question: does the SAME binary print the same output every time? In the first run the form names of the two
# tools were unreadable bytes (memory), in different places; if one binary repeats its garbage, the output is fixed by the binary, if not, by
# memory (Opus, 27 Dec: a walk program carries the kernel's code and may depend on its own memory).
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_repeat.sh
set -u
H=/tmp/k3-haiku-hunt
CK=$H/root227
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
for tool in p227 z227; do
  P=$H/one/$tool/walk_check/product/lmx
  [ -x "$P" ] || { echo "no product $P"; continue; }
  for i in 1 2 3; do
    W=$H/rep227/$tool/$i
    rm -rf "$W" && mkdir -p "$W" || exit 2
    ( cd "$W" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 300 "$P" ) > "$W/run.out" 2> "$W/run.err"
    rc=$?
    echo "$tool run$i exit $rc outsha $(sha256sum "$W/run.out" | cut -c1-16) lines $(wc -l < "$W/run.out")"
  done
done
echo "repeat done $(date '+%H:%M:%S')"
