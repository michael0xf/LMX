#!/bin/bash
# opus, 2026-11-30: the checks of a built leaf-writer candidate (lw_build.sh LABEL): the kernel self-tests first (the
# new row dyn/graph_leaf_rows among the dyn/graph_* rows), then the four parts of the graph set compared with the
# published pwc02 (lw_graph_part.sh). Each step takes machine.lock.d itself; the chain stops at the first step that does
# not end with 0.
#   bash run_lw.sh LABEL > build2/opus-lw/chain-LABEL.out 2>&1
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
step $L-selftests $A/$L-selftests.out bash $D/lw_selftests.sh $L || exit 1
for p in 1 2 3 4; do
  step $L-part$p $A/$L-part$p.out bash $D/lw_graph_part.sh $L $p graph-part$p || exit 1
done
echo "$L chain done $(date +%H:%M:%S)"
