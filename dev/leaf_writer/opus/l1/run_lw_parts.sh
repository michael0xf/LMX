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
  if [ -r /proc/meminfo ]; then
    awk '/MemAvailable:/ {printf "%d", $2/1024}' /proc/meminfo
  elif command -v powershell >/dev/null 2>&1; then
    powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r'
  else
    # macOS: reclaimable pages (free + speculative + inactive + purgeable), same estimate as guarded_build.sh
    /usr/bin/vm_stat 2>/dev/null | awk '
      /page size of/ { ps = $8 }
      /^Pages free:/ { gsub(/\./, "", $3); f = $3 }
      /^Pages speculative:/ { gsub(/\./, "", $3); s = $3 }
      /^Pages inactive:/ { gsub(/\./, "", $3); i = $3 }
      /^Pages purgeable:/ { gsub(/\./, "", $3); p = $3 }
      END { if (ps + 0 == 0) ps = 4096; printf "%d", int((f + s + i + p) * ps / 1024 / 1024) }
    '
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
# The fixtures are the stage's own tests (the default of lw_graph_part.sh): an s5 stage holds the texts of its
# line, and the checkout's selfbuild/tests/graph lags behind them. linux-s5-07 read the checkout's set (coder,
# 4 Dec 2026): 96 programs and 2 expectations were other texts, and the 101 verdict differences against
# seed-e1-20261204 were all theirs -- of the 565 rows whose program was the same text, 563 verdicts are identical
# and 2 differ only by the expectation file read from the checkout. A stage built from the seed holds only the
# old tests: such a caller exports FIXTURES=$R/selfbuild/tests/graph before this script.
for p in 1 2 3 4; do
  step "$L-part$p" "$A/$L-part$p.out" bash "$part_runner" "$L" "$p" "graph-part$p" "$R" || exit 1
done
echo "$L chain done $(date +%H:%M:%S)"
