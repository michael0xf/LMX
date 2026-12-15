#!/bin/bash
# sonnet, 4 Dec 2026 (OPUS-SONNET-WSL-BUILD-20261204-02). Probe: can the Windows chain translate the kernel for the POSIX
# target? The frontend selects the branches of `os:` blocks by L2_OS_TARGET=win|default (lm_compiler_os_target,
# selfbuild/src/l2src/l2_frontend_helpers.lm2:3621); a translation for another target writes the L1 of that target.
# This runs one recipe phase (build-runtime) of a FINISHED stage's own tool and frontend with L2_OS_TARGET=default on a
# private copy of that stage, and keeps whatever it writes: the translated modules, the amalgamated driver.c, the logs.
# It stops where the Windows host cannot go on (the C compiler on POSIX code); the C that was generated is the result.
#
#   bash cross_target_probe.sh STAGE_LABEL PROBE_NAME [PHASE]
# STAGE_LABEL: a finished full s5 stage, build2/opus-lw/stage-STAGE_LABEL (its tool01 and feh01 are used).
# PHASE: build-runtime (default); the result goes to build2/linux-probe/PROBE_NAME. Nothing in build2/opus-lw is changed.
set -u
if [[ $# -lt 2 ]]; then echo "usage: bash cross_target_probe.sh STAGE_LABEL PROBE_NAME [PHASE]" >&2; exit 2; fi
L=$1; NAME=$2; PHASE=${3:-build-runtime}
R=C:/Nyasha_Planet/LMX
SRC=$R/build2/opus-lw/stage-$L
TAG=opus-$L
OUT=$R/build2/linux-probe/$NAME
S=$OUT/stage
LOCK=$R/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
[[ -d $SRC && -x $SRC/$TAG-tool01/lmxtool-tool.exe ]] || { echo "PROBE-REFUSED: no finished stage $SRC"; exit 2; }
[[ ! -e $OUT ]] || { echo "PROBE-REFUSED: $OUT exists"; exit 5; }
mkdir -p "$(dirname "$LOCK")"
mkdir "$LOCK" 2>/dev/null || { echo "PROBE-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4; }
trap 'rmdir "$LOCK" 2>/dev/null; echo "lock released"' EXIT
mkdir -p "$S" || exit 5
for d in headers src tests tools; do cp -r "$SRC/$d" "$S/$d" || exit 5; done
cp "$SRC/inputs.sha256" "$SRC/inputs.list" "$S/"
for role in tool01 feh01; do mkdir -p "$S/$TAG-$role" && cp "$SRC/$TAG-$role"/* "$S/$TAG-$role/" 2>/dev/null; done
T2=$S/$TAG-tool01/lmxtool-tool.exe; FE=$S/$TAG-feh01/l2trans.exe
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
export L2_OS_TARGET=default
echo "probe $NAME: $PHASE with L2_OS_TARGET=$L2_OS_TARGET from stage $L, $(date '+%H:%M:%S')"
$PS -Tool "$T2" -Dir "$S" -Log "$OUT/$PHASE.log" -Out "$OUT/$PHASE.log.guard" -FloorMB 600 \
  -ToolArgs "0 entry 0 -- $PHASE $R $S $OUT $FE opus-lnx-rt01"
rc=$?
echo "$PHASE exit $rc | $(tail -n 1 "$OUT/$PHASE.log.guard")"
tail -n 6 "$OUT/$PHASE.log" | cut -c1-240
