#!/bin/bash
# The control of the speed measure: runtime and Graph of HEAD's kernel with one word of a comment changed.
#   bash k3n_control.sh
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R2=$TMP/k3n-control/repo
S2=$CF/coder-k3n-control
A=$TMP/k3n-accept01/control
ST=$CF/sol-typed297-stable01/typed297-g/g2
TOOL=$ST/tool/lmxtool-tool.exe
FE=$ST/frontend/l2trans.exe
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
B=$CF/cold-candidate48/full48/g2/frontend
if [ ! -d "$R2/selfbuild/src" ] || [ ! -d "$S2/src" ]; then echo "prepare the control first"; exit 5; fi
if ! mkdir $T/machine.lock.d 2>/dev/null; then echo "LOCKED"; exit 4; fi
mkdir -p $A
cd $S2 || exit 2
$PS -Tool $TOOL -Dir $S2 -Log $A/build-rt.log -Out $A/build-rt.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-runtime $R2 $S2 $B $FE coder-k3n-control-rt01"
RC=$?
echo "build-runtime exit $RC | $(tail -n 1 $A/build-rt.guard)"
if [ $RC = 0 ]; then
  echo "control runtime: driver.o $(sha256sum $S2/coder-k3n-control-rt01/driver.o | cut -c1-16) (baseline ab1fe986…, candidate 39f1ea1a…)"
  $PS -Tool $TOOL -Dir $S2 -Log $A/build-graph.log -Out $A/build-graph.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-graph $R2 $S2 $B $FE $S2/coder-k3n-control-rt01 coder-k3n-control-graph01"
  RC=$?
  echo "build-graph exit $RC | $(tail -n 1 $A/build-graph.guard)"
  echo "control graph: $(sha256sum $S2/coder-k3n-control-graph01/graph_trans-prod.exe | cut -c1-16) (baseline e9cb4394…)"
fi
rmdir $T/machine.lock.d
