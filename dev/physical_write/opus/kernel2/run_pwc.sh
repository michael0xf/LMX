#!/bin/bash
# opus, 2026-11-30: the candidate of the second physical-write design (make_pw2.py; DESIGN-PHYSICAL-WRITE-2.md draft 5).
# Its build over the S3 stage with the S3 tool (no exported name changes, so no build-self), the four parts of the graph
# set and the kernel self-tests, then Sonnet's 25 controls and the visibility
# control (Fable; not part of this slice, recorded) on the candidate's Graph tool. Each heavy step takes
# machine.lock.d itself; a part refuses below 2500 MiB of free commit memory. The chain stops at the first heavy step
# that does not end with 0 (the controls' result is reported, not a stop). Run it in its own console:
#   bash run_pwc.sh LABEL > build2/opus-s2/chain-LABEL.out 2>&1
set -u
L=$1
R=C:/Nyasha_Planet/LMX
O=$R/dev/structural_call/opus
T=$R/dev/physical_write/opus/kernel2/tree
A=$R/build2/opus-s2
cd $R
free_mb() { powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r'; }
step() {
  local name=$1 log=$2; shift 2
  echo "$name start $(date +%H:%M:%S), free commit $(free_mb) MiB"
  "$@" > "$log" 2>&1
  local rc=$?
  echo "$name rc $rc $(date +%H:%M:%S)"
  return $rc
}
step $L-build $A/$L-build.out bash $O/s2_build.sh $L $T src/l2src/lmx_graph_run.lm2 src/l2src/lmx_graph.lm2 \
  src/l2src/lmx_walk_values.lm2 src/l2src/l2_graph_tool.lm2 src/l2src/l2_graph_build.lm2 \
  tests/dyn/graph_fn_data_typed.lm2 tests/dyn/graph_scalar_working.lm2 inputs.sha256 || exit 1
for p in 1 2 3 4; do
  step $L-part$p $A/$L-part$p.out bash $O/s2_graph_part.sh $L $p graph-part$p || exit 1
done
step $L-selftests $A/$L-selftests.out bash $O/s2_selftests.sh $L || exit 1
G=$A/stage-$L/opus-$L-graph02/graph_trans-prod.exe
step $L-controls2 $A/$L-controls2.out python -I -B $R/dev/physical_write/sonnet/controls2/run_candidate2.py $G $L
step $L-visibility $A/$L-visibility.out python -I -B $R/dev/physical_write/sonnet/controls2/run_visibility.py $G $L
echo "$L chain done $(date +%H:%M:%S)"
