#!/bin/bash
# opus, 2026-11-29 (LMX-A4-WIDE-RECOVERY-20261129-02, LMX-A4-WIDE-SOURCES-IN-DEV-20261129-04): a copy of coder's script
# from steps/handoff/coder-20261129/coder-tools-20261129/, changed only in the paths of the removed infrastructure.
# coder: one build of the tool under the commit watchdog and the machine lock (taken once: when another producer
# holds it, the script refuses). Nothing is removed.
#   bash one_build.sh STAGE TOOL_EXE LABEL ACC_DIR -- TOOL_ARGS...
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
PS="powershell -NoProfile -ExecutionPolicy Bypass -File C:/Nyasha_Planet/LMX/dev/acceptance/guarded_build.ps1"
S=$1; TOOL=$2; L=$3; A=$4; shift 5
[ "$1" = "--" ] && shift
LOCK=$T/machine.lock.d
if mkdir "$LOCK" 2>/dev/null; then echo "lock taken $(date '+%H:%M:%S')"; else
  echo "REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
mkdir -p $A
cd $S || { rmdir "$LOCK"; exit 2; }
args=""; for a in "$@"; do args="$args $a"; done
LOG=$A/$L.log
$PS -Tool "$TOOL" -Dir "$S" -Log "$LOG" -Out "$LOG.guard" -FloorMB 600 -ToolArgs "$args"
RC=$?
rmdir "$LOCK"
echo "$L: exit $RC | $(tail -n 1 $LOG.guard)"
exit $RC
