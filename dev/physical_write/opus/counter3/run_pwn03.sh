#!/bin/bash
# opus, 2026-11-30: the counter pwn03 of the physical write (make_pw_counter3.py; the second design §4, Fable
# 9.16): its build over the S3 stage with the published builder,
# the four parts of the graph set and the kernel self-tests, one after the other, as chain11 ran pwn01. Each step takes
# machine.lock.d itself (s2_build.sh, s2_graph_part.sh, s2_selftests.sh); a part refuses below 2500 MiB of free commit
# memory. The chain stops at the first step that does not end with 0. Only the printed PW3 lines are used.
#   bash run_pwn03.sh [LABEL] > build2/opus-s2/chain13.out 2>&1   (LABEL defaults to pwn03)
set -u
L=${1:-pwn03}
R=C:/Nyasha_Planet/LMX
O=$R/dev/structural_call/opus
T=$R/dev/physical_write/opus/counter3/tree
A=$R/build2/opus-s2
free_mb() { powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r'; }
step() {
  local name=$1 log=$2; shift 2
  echo "$name start $(date +%H:%M:%S), free commit $(free_mb) MiB"
  "$@" > "$log" 2>&1
  local rc=$?
  echo "$name rc $rc $(date +%H:%M:%S)"
  return $rc
}
step $L-build $A/$L-build.out bash $O/s2_build.sh $L $T src/l2src/lmx_graph_run.lm2 src/l2src/lmx_graph.lm2 src/l2src/l2_graph_tool.lm2 \
  src/l2src/l2_graph_build.lm2 inputs.sha256 || exit 1
for p in 1 2 3 4; do
  step $L-part$p $A/$L-part$p.out bash $O/s2_graph_part.sh $L $p graph-part$p || exit 1
done
step $L-selftests $A/$L-selftests.out bash $O/s2_selftests.sh $L || exit 1
echo "$L chain done $(date +%H:%M:%S)"
