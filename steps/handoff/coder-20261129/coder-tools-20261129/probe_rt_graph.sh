#!/bin/bash
# A probe runtime and its graph producer in a private stage (kernel sources changed there), by the accepted tool and
# frontend; both builds under the machine lock. No chain: a probe is not a candidate.
#   bash probe_rt_graph.sh STAGE TAG ACC_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; A=$3
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
mkdir -p $A
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "lock taken $(date '+%H:%M:%S')"
cd $S || exit 2
$PS -Tool $TOOL -Dir $S -Log $A/build-rt.log -Out $A/build-rt.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-runtime $R $S $B $FE $TAG-probe-rt"
RC=$?
echo "build-runtime exit $RC | $(tail -n 1 $A/build-rt.guard)"
tail -n 4 $A/build-rt.log | cut -c1-240
if [ $RC = 0 ]; then
    $PS -Tool $TOOL -Dir $S -Log $A/build-graph.log -Out $A/build-graph.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-graph $R $S $B $FE $S/$TAG-probe-rt $TAG-probe-graph"
    echo "build-graph exit $? | $(tail -n 1 $A/build-graph.guard)"
    echo "probe runtime: driver.o $(sha256sum $S/$TAG-probe-rt/driver.o | cut -c1-8) graph $(sha256sum $S/$TAG-probe-graph/graph_trans-prod.exe | cut -c1-8)"
fi
rmdir $T/machine.lock.d
