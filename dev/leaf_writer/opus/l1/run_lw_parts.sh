#!/bin/bash
# opus, 2026-11-30: the four parts of the graph set of a built leaf-writer candidate, compared with pwc02
# (lw_graph_part.sh), without the self-tests (run_lw.sh runs both). Each step takes machine.lock.d itself.
#   bash run_lw_parts.sh LABEL > build2/opus-lw/chain-LABEL-parts.out 2>&1
set -u
L=$1
D=$(cd -- "$(dirname -- "$0")" && pwd) || exit 2
R=$(cd -- "$D/../../../.." && pwd) || exit 2
A=$R/build2/opus-lw
free_mb() {
  if [ -r /proc/meminfo ]; then awk '/MemAvailable:/ {printf "%d", $2/1024}' /proc/meminfo; else
    powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r'
  fi
}
step() {
  local name=$1 log=$2; shift 2
  echo "$name start $(date +%H:%M:%S), free commit $(free_mb) MiB"
  "$@" > "$log" 2>&1
  local rc=$?
  echo "$name rc $rc $(date +%H:%M:%S)"
  return $rc
}
# All four parts execute the same runner bytes, including after a worktree update.
# Keep the snapshot with the build receipts for a later comparison or retry.
part_runner=$(mktemp "$A/$L/lw_graph_part.sh.XXXXXX") || exit 2
cat "$D/lw_graph_part.sh" > "$part_runner" || exit 2
sha256sum "$part_runner" || exit 2
# The fixtures come from the checkout itself: a stage holds the set it was built with, and a
# seed-built stage holds only the old tests (helper, 4 Dec 2026).
export FIXTURES=$R/selfbuild/tests/graph
for p in 1 2 3 4; do
  step "$L-part$p" "$A/$L-part$p.out" bash "$part_runner" "$L" "$p" "graph-part$p" "$R" || exit 1
done
echo "$L chain done $(date +%H:%M:%S)"
