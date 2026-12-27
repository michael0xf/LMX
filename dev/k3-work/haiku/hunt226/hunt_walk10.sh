#!/bin/sh
# hunt_walk10.sh TOOL (haiku, 27 Dec 2026): the walk_check product of TOOL (/tmp/k3-haiku-hunt/out/TOOL/rows/walk_check/product/lmx, built by the
# tool in the table run) run ten times, each in its own folder, with the environment of hunt_row.sh. For each run it prints: the exit, the time,
# the expressions count of the group `square` and of the group `a counted step that is called` (the line after the group's name under
# "form not written yet:"), and the sha16 of its output. The question (Opus, 27 Dec): does the same binary answer the same every time?
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt_walk10.sh t226f
set -u
TOOL=${1:?tool name: t226f or coll}
H=/tmp/k3-haiku-hunt
CK=$H/root226
P=$H/out/$TOOL/rows/walk_check/product/lmx
[ -x "$P" ] || { echo "no product $P"; exit 3; }
MODS=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
i=1
while [ "$i" -le 10 ]; do
  W=$H/walk10/$TOOL/$i
  rm -rf "$W" && mkdir -p "$W" || exit 2
  t0=$(date +%s)
  ( cd "$W" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell nice -n 19 timeout 300 "$P" ) > "$W/run.out" 2> "$W/run.err"
  rc=$?
  t1=$(date +%s)
  sq=$(awk '{ if (prev == "form not written yet:" && $0 == "square") { getline n; print n; exit } prev = $0 }' "$W/run.out")
  ct=$(awk '{ if (prev == "form not written yet:" && $0 == "a counted step that is called") { getline n; print n; exit } prev = $0 }' "$W/run.out")
  printf '%s run%s exit %s in %s s: square [%s] counted [%s] outsha %s\n' "$TOOL" "$i" "$rc" "$((t1 - t0))" "${sq:--}" "${ct:--}" "$(sha256sum "$W/run.out" | cut -c1-16)"
  i=$((i + 1))
done
echo "walk10 $TOOL done $(date '+%H:%M:%S')"
