#!/bin/bash
# opus, 2026-11-30: the four parts of the graph set of a built leaf-writer candidate, compared with pwc02
# (lw_graph_part.sh), without the self-tests (run_lw.sh runs both). Each step takes machine.lock.d itself.
#   bash run_lw_parts.sh LABEL > build2/opus-lw/chain-LABEL-parts.out 2>&1
set -u
L=$1
R=C:/Nyasha_Planet/LMX
D=$R/dev/leaf_writer/opus/l1
A=$R/build2/opus-lw
free_mb() { powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r'; }
step() {
  local name=$1 log=$2; shift 2
  echo "$name start $(date +%H:%M:%S), free commit $(free_mb) MiB"
  "$@" > "$log" 2>&1
  local rc=$?
  echo "$name rc $rc $(date +%H:%M:%S)"
  return $rc
}
for p in 1 2 3 4; do
  step $L-part$p $A/$L-part$p.out bash $D/lw_graph_part.sh $L $p graph-part$p || exit 1
done
echo "$L chain done $(date +%H:%M:%S)"
