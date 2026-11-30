#!/bin/bash
# opus, 2026-11-30: the second physical-write candidate with the walker list grown (Fable 9.20): pw2_build.sh (build-self
# first, then the recipe), the four parts of the graph set with the published lists against s2k04 (pw2_graph_part.sh),
# the kernel self-tests (candidate/pw_selftests.sh), then Sonnet's 25 controls and the visibility control on the
# candidate's Graph tool. The chain stops at the first heavy step that does not end with 0. Run it in its own console:
#   bash run_pwc2.sh LABEL > build2/opus-pw/chain-LABEL.out 2>&1
set -u
L=$1
R=C:/Nyasha_Planet/LMX
K=$R/dev/physical_write/opus/kernel2
C=$R/dev/physical_write/opus/candidate
A=$R/build2/opus-pw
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
step $L-build $A/$L-build.out bash $K/pw2_build.sh $L $K/tree || exit 1
for p in 1 2 3 4; do
  step $L-part$p $A/$L-part$p.out bash $K/pw2_graph_part.sh $L $p graph-part$p || exit 1
done
step $L-selftests $A/$L-selftests.out bash $C/pw_selftests.sh $L || exit 1
G=$A/stage-$L/opus-$L-graph02/graph_trans-prod.exe
step $L-controls2 $A/$L-controls2.out python -I -B $R/dev/physical_write/sonnet/controls2/run_candidate2.py $G $L
step $L-visibility $A/$L-visibility.out python -I -B $R/dev/physical_write/sonnet/controls2/run_visibility.py $G $L
echo "$L chain done $(date +%H:%M:%S)"
