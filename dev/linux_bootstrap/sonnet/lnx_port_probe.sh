#!/bin/bash
# sonnet, 4 Dec 2026 (OPUS-SONNET-WSL-BUILD-20261204-02). The probe of cross_target_probe.sh again, but with Astra's Linux delivery
# (3f4d3b265: lmx_platform, the clock/deadline/manager files, the recipe's compiler choice, the tool files) merged into the s5
# sources (astra_port/, made by astra_port_merge.py). On a private copy of a FINISHED stage it
#   A. builds the Windows tool from the merged tools (build-self, target win): the module list and the recipe are the merged ones;
#   B. with that tool and L2_OS_TARGET=default: build-runtime, build-self, build-frontend-host -- they end at the Windows C
#      compiler, and the C that was generated for the POSIX target is the result.
#   bash lnx_port_probe.sh STAGE_LABEL PROBE_NAME
set -u
L=$1; NAME=$2
R=C:/Nyasha_Planet/LMX; TAG=opus-$L
SRC=$R/build2/opus-lw/stage-$L; OUT=$R/build2/linux-probe/$NAME; S=$OUT/stage
PORT=$R/dev/linux_bootstrap/sonnet/astra_port
LOCK=$R/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
[[ -x $SRC/$TAG-tool01/lmxtool-tool.exe && -f $SRC/$TAG-rt02/driver.o ]] || { echo "PROBE-REFUSED: no finished stage $SRC"; exit 2; }
[[ ! -e $OUT ]] || { echo "PROBE-REFUSED: $OUT exists"; exit 5; }
mkdir -p "$(dirname "$LOCK")"; mkdir "$LOCK" 2>/dev/null || { echo "PROBE-REFUSED: machine.lock.d exists"; exit 4; }
trap 'rmdir "$LOCK" 2>/dev/null; echo "lock released"' EXIT
mkdir -p "$S" || exit 5
for d in headers src tests tools; do cp -r "$SRC/$d" "$S/$d" || exit 5; done
cp "$SRC/inputs.sha256" "$SRC/inputs.list" "$S/"
for role in tool01 feh01 rt02; do mkdir -p "$S/$TAG-$role" && cp "$SRC/$TAG-$role"/* "$S/$TAG-$role/" 2>/dev/null; done
cp -r "$PORT/src/." "$S/src/" && cp -r "$PORT/tools/." "$S/tools/" || exit 5
echo "overlay: $(cd $PORT && find src tools -type f | wc -l) merged files"
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
T2=$S/$TAG-tool01/lmxtool-tool.exe; FE=$S/$TAG-feh01/l2trans.exe; RT=$S/$TAG-rt02
run() { local tool=$1 ph=$2; shift 2; local label=${!#}; echo "== $ph $(date '+%H:%M:%S') target=${L2_OS_TARGET:-win}"
  $PS -Tool "$tool" -Dir "$S" -Log "$OUT/$ph-$label.log" -Out "$OUT/$ph-$label.log.guard" -FloorMB 600 -ToolArgs "0 entry 0 -- $ph $R $S $OUT $*"
  echo "$ph exit $? | $(tail -n 1 "$OUT/$ph-$label.log.guard")"; tail -n 3 "$OUT/$ph-$label.log" | cut -c1-200; }
unset L2_OS_TARGET
run "$T2" build-self "$FE" "$RT/driver.o" opus-lnx-tool00
T3=$S/opus-lnx-tool00/lmxtool-tool.exe
[[ -x $T3 ]] || { echo "PROBE-STOPPED: the merged tool was not built"; exit 3; }
export L2_OS_TARGET=default
run "$T3" build-runtime "$FE" opus-lnx-rt01
run "$T3" build-self "$FE" "$RT/driver.o" opus-lnx-tool01
run "$T3" build-frontend-host "$FE" "$S/opus-lnx-rt01" opus-lnx-feh01
