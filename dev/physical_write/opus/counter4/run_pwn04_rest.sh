#!/bin/bash
# opus, 2026-11-30: the rest of the counter pwn04 after part 1 was invalid (chain16: the watcher shell was stopped for
# low memory, the chain lost its console, and 166 of 167 rows could not start their tool, exit 0xC0000142). The stage
# build2/opus-s2/stage-pwn04 (built 11:08-11:21, rc 0) is reused. Part 1 runs again under a new receipts name, then
# parts 2-4 and the kernel self-tests, as in run_pwn04.sh. Each step takes machine.lock.d itself.
#   bash run_pwn04_rest.sh LABEL PART1NAME > build2/opus-s2/chain17.out 2>&1
set -u
L=$1; P1=$2
R=C:/Nyasha_Planet/LMX
O=$R/dev/structural_call/opus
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
step $L-part1 $A/$L-$P1.out bash $O/s2_graph_part.sh $L 1 $P1 || exit 1
for p in 2 3 4; do
  step $L-part$p $A/$L-part$p.out bash $O/s2_graph_part.sh $L $p graph-part$p || exit 1
done
step $L-selftests $A/$L-selftests.out bash $O/s2_selftests.sh $L || exit 1
echo "$L chain done $(date +%H:%M:%S)"
