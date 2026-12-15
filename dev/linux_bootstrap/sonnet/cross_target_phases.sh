#!/bin/bash
# sonnet, 4 Dec 2026 (OPUS-SONNET-WSL-BUILD-20261204-02). The next recipe phases for the POSIX target on a probe stage that
# cross_target_probe.sh made: build-self (the tool's C) and build-frontend-host (the frontend's C and the L1 backend's C), each
# with L2_OS_TARGET=default. The Windows host cannot compile or link POSIX code, so a phase ends at its C compiler or linker;
# the C files that were generated before that are the result (the same way the first probe ended on driver.c).
#   bash cross_target_phases.sh PROBE_NAME STAGE_LABEL
set -u
NAME=$1; L=$2
R=C:/Nyasha_Planet/LMX; TAG=opus-$L
OUT=$R/build2/linux-probe/$NAME; S=$OUT/stage
LOCK=$R/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
RT0=$R/build2/seed-build/seed-fa9350098a6c/opus-seed-rt0   # only a path for the link line that the Windows host never reaches
[[ -d $S ]] || { echo "no probe stage $S"; exit 2; }
mkdir -p "$(dirname "$LOCK")"; mkdir "$LOCK" 2>/dev/null || { echo "PROBE-REFUSED: machine.lock.d exists"; exit 4; }
trap 'rmdir "$LOCK" 2>/dev/null; echo "lock released"' EXIT
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
T2=$S/$TAG-tool01/lmxtool-tool.exe; FE=$S/$TAG-feh01/l2trans.exe
export L2_OS_TARGET=default
run() { local ph=$1; shift; echo "== $ph $(date '+%H:%M:%S')"
  $PS -Tool "$T2" -Dir "$S" -Log "$OUT/$ph.log" -Out "$OUT/$ph.log.guard" -FloorMB 600 -ToolArgs "0 entry 0 -- $ph $R $S $OUT $*"
  echo "$ph exit $? | $(tail -n 1 "$OUT/$ph.log.guard")"; tail -n 4 "$OUT/$ph.log" | cut -c1-200; }
run build-self $FE $RT0/driver.o opus-lnx-tool01
run build-frontend-host $FE $S/opus-lnx-rt01 opus-lnx-feh01
