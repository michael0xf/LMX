#!/bin/bash
# coder's component chain for the K3n slice (a Structure result described by a block), from the final sources of the
# tree; fable's acc_chain.sh with the stage and the accepted set as arguments and every build under the commit
# watchdog (guarded_build.ps1):
#   manifest of the tree, verification of the tree and of the stage against it; build-self (tools/build.lm2 changed:
#   a new tool by the accepted tool, frontend and runtime); runtime by the accepted frontend (rt01); hosted frontend
#   over it (feh01); runtime by that frontend (rt02, must be byte-equal to rt01); Graph tool by that frontend and rt02.
# Usage: bash k3n_chain.sh ACC_DIR TAG STAGE TOOL0 FE0 RT0_DIR
# One heavy producer at a time: the chain takes machine.lock.d (mkdir) and refuses to start while it exists.
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
A=$1; TAG=$2; S=$3; T0=$4; FE0=$5; RT0=$6
LOCK=$T/machine.lock.d
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
if [ ! -x "$T0" ] || [ ! -x "$FE0" ] || [ ! -e "$RT0/driver.o" ] || [ ! -d "$S/src" ]; then
  echo "CHAIN-REFUSED: a path of the arguments is missing"; exit 5
fi
# Only the lock directory: the docs-check marker would stop the lmx-dev service for the lead's own checks.
if mkdir "$LOCK" 2>/dev/null; then echo "k3n chain $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "CHAIN-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
mkdir -p $A
cd $S || exit 2
# step NAME LOG command...: run one light step; a failed step ends the chain.
step() {
  local name=$1 log=$2; shift 2
  "$@" > $log 2>&1; local rc=$?
  echo "$name exit $rc"
  [ $rc = 0 ] || { echo "CHAIN-STOPPED at $name $(date '+%H:%M:%S')"; return 1; }
}
# build NAME TOOLDIR LOG command...: one build under the watchdog.
build() {
  local name=$1 tool=$2 log=$3; shift 3
  local args=""; for a in "$@"; do args="$args $a"; done
  $PS -Tool $tool -Dir $S -Log $log -Out $log.guard -FloorMB 600 -ToolArgs "$args"
  local rc=$?
  echo "$name exit $rc | $(tail -n 1 $log.guard)"
  [ $rc = 0 ] || { echo "CHAIN-STOPPED at $name $(date '+%H:%M:%S')"; return 1; }
}
chain() {
  echo "start $(date '+%H:%M:%S')"
  echo "stage $S"
  echo "accepted: tool $(sha256sum $T0 | cut -c1-8) frontend $(sha256sum $FE0 | cut -c1-8) runtime $(sha256sum $RT0/driver.o | cut -c1-8) / $(sha256sum $RT0/driver-observe.o | cut -c1-8)"
  step "manifest" $A/manifest.log $T0 0 entry 0 -- manifest $R/selfbuild/inputs.list $R/selfbuild $A/manifest.sha256 || return 3
  echo "manifest: $(wc -l < $A/manifest.sha256) files, sha $(sha256sum $A/manifest.sha256 | cut -c1-8)"
  step "verify repo" $A/verify-repo.log $T0 0 entry 0 -- verify $A/manifest.sha256 $R/selfbuild || return 3
  step "verify stage" $A/verify-stage.log $T0 0 entry 0 -- verify $A/manifest.sha256 $S || return 3
  build "build-self" $T0 $A/build-self.log 0 entry 0 -- build-self $R $S $B $FE0 $RT0/driver.o $TAG-tool01 || return 3
  T1=$S/$TAG-tool01/lmxtool-tool.exe
  echo "tool: $(sha256sum $T1 | cut -c1-8) at $(date '+%H:%M:%S')"
  build "build-runtime (accepted frontend)" $T1 $A/build-rt01.log 0 entry 0 -- build-runtime $R $S $B $FE0 $TAG-rt01 || return 3
  echo "rt01: driver.o $(sha256sum $S/$TAG-rt01/driver.o | cut -c1-8) observe $(sha256sum $S/$TAG-rt01/driver-observe.o | cut -c1-8) at $(date '+%H:%M:%S')"
  build "build-frontend-host" $T1 $A/build-feh01.log 0 entry 0 -- build-frontend-host $R $S $B $FE0 $S/$TAG-rt01 $TAG-feh01 || return 3
  echo "feh01: $(sha256sum $S/$TAG-feh01/l2trans.exe | cut -c1-8) at $(date '+%H:%M:%S')"
  build "build-runtime (hosted frontend)" $T1 $A/build-rt02.log 0 entry 0 -- build-runtime $R $S $B $S/$TAG-feh01/l2trans.exe $TAG-rt02 || return 3
  for f in driver.o driver-observe.o; do
    cmp -s $S/$TAG-rt01/$f $S/$TAG-rt02/$f && echo "rt02 $f = rt01 ($(sha256sum $S/$TAG-rt02/$f | cut -c1-8))" || echo "rt02 $f DIFFERS from rt01"
  done
  build "build-graph" $T1 $A/build-graph02.log 0 entry 0 -- build-graph $R $S $B $S/$TAG-feh01/l2trans.exe $S/$TAG-rt02 $TAG-graph02 || return 3
  echo "graph02: $(sha256sum $S/$TAG-graph02/graph_trans-prod.exe | cut -c1-8)"
  echo "CHAIN-DONE $(date '+%H:%M:%S')"
}
chain > $A/chain.out 2>&1; RC=$?
rm -f "$A.lock.txt"
rmdir "$LOCK" 2>/dev/null
cat $A/chain.out
exit $RC
