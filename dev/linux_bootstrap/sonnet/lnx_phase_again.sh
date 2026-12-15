#!/bin/bash
# sonnet, 4 Dec 2026. The POSIX-target phases again on a probe stage that lnx_port_probe.sh made (its merged Windows tool T3 stays), after the
# merged files of astra_port/ were changed: they are laid over the stage again and build-runtime, build-self and build-frontend-host run with
# L2_OS_TARGET=default into new folders opus-lnx-rt$SUF, opus-lnx-tool$SUF, opus-lnx-feh$SUF. build-runtime goes first and, when it did not reach
# driver.c, the script stops and says which module the frontend refused.
#   bash lnx_phase_again.sh PROBE_NAME STAGE_LABEL SUFFIX
set -u
NAME=$1; L=$2; SUF=$3
R=C:/Nyasha_Planet/LMX; TAG=opus-$L
OUT=$R/build2/linux-probe/$NAME; S=$OUT/stage; PORT=$R/dev/linux_bootstrap/sonnet/astra_port
LOCK=$R/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
T3=$S/opus-lnx-tool00/lmxtool-tool.exe; FE=$S/$TAG-feh01/l2trans.exe; RT=$S/$TAG-rt02
[[ -x $T3 ]] || { echo "no merged tool $T3"; exit 2; }
mkdir -p "$(dirname "$LOCK")"; mkdir "$LOCK" 2>/dev/null || { echo "PROBE-REFUSED: machine.lock.d exists"; exit 4; }
trap 'rmdir "$LOCK" 2>/dev/null; echo "lock released"' EXIT
cp -r "$PORT/src/." "$S/src/" && cp -r "$PORT/tools/." "$S/tools/" || exit 5
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
export L2_OS_TARGET=default
run() { local ph=$1; shift; local label=${!#}; echo "== $ph $(date '+%H:%M:%S')"
  $PS -Tool "$T3" -Dir "$S" -Log "$OUT/$ph-$label.log" -Out "$OUT/$ph-$label.log.guard" -FloorMB 600 -ToolArgs "0 entry 0 -- $ph $R $S $OUT $*"
  echo "$ph exit $? | $(tail -n 1 "$OUT/$ph-$label.log.guard")"; }
run build-runtime "$FE" opus-lnx-rt$SUF
if [[ ! -f $S/opus-lnx-rt$SUF/driver.c ]]; then
  echo "build-runtime did not reach driver.c; refused modules:"
  for f in "$S/opus-lnx-rt$SUF"/*.L2.log; do grep -H "l2trans error\|l2trans detail" "$f" | sed "s#$S/##" | cut -c1-260; done
  exit 3
fi
run build-self "$FE" "$RT/driver.o" opus-lnx-tool$SUF
run build-frontend-host "$FE" "$S/opus-lnx-rt$SUF" opus-lnx-feh$SUF
