#!/bin/bash
# opus, 2026-11-30: the runs of a physical-write candidate of pw_build.sh (Fable, OPUS-FABLE-PW-COUNTER-LISTS-20261130-02,
# "pwn02 judged"): the four parts of the graph set (pw_graph_part.sh: the candidate's lists, the row-by-row comparison
# with s2k04), then the kernel self-tests (pw_selftests.sh), one after the other. Each step takes machine.lock.d itself;
# a part refuses below 2500 MiB of free commit memory. The chain stops at the first step that does not end with 0 (a
# FAIL row does not change a part's status: the parts of pwn01 and pwn02 ended with 0 over the FAIL rows of the base).
#   bash run_pwk.sh LABEL > build2/opus-pw/LABEL-runs.out 2>&1
set -u
LABEL=$1
R=C:/Nyasha_Planet/LMX
C=$R/dev/physical_write/opus/candidate
A=$R/build2/opus-pw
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
  step $LABEL-part$p $A/$LABEL-part$p.out bash $C/pw_graph_part.sh $LABEL $p graph-part$p || exit 1
done
step $LABEL-selftests $A/$LABEL-selftests.out bash $C/pw_selftests.sh $LABEL || exit 1
echo "$LABEL runs done $(date +%H:%M:%S)"
