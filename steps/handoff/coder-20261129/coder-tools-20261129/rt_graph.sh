#!/bin/bash
# A runtime and its graph producer built in a stage by an explicitly given tool and frontend (no chain, no tool
# rebuild: for a change that touches the kernel sources only); both builds under the machine lock.
#   bash rt_graph.sh STAGE TOOL FE ACC_DIR RT_LABEL GRAPH_LABEL
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TOOL=$2; FE=$3; A=$4; RT=$5; GL=$6
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
mkdir -p $A
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "lock taken $(date '+%H:%M:%S')"
cd $S || exit 2
$PS -Tool $TOOL -Dir $S -Log $A/build-rt.log -Out $A/build-rt.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-runtime $R $S $B $FE $RT"
RC=$?
echo "build-runtime exit $RC | $(tail -n 1 $A/build-rt.guard)"
[ $RC = 0 ] || { tail -n 6 $A/build-rt.log | cut -c1-240; rmdir $T/machine.lock.d; exit 1; }
echo "runtime: driver.o $(sha256sum $S/$RT/driver.o | cut -c1-8) observe $(sha256sum $S/$RT/driver-observe.o | cut -c1-8) at $(date '+%H:%M:%S')"
$PS -Tool $TOOL -Dir $S -Log $A/build-graph.log -Out $A/build-graph.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-graph $R $S $B $FE $S/$RT $GL"
echo "build-graph exit $? | $(tail -n 1 $A/build-graph.guard) | graph $(sha256sum $S/$GL/graph_trans-prod.exe | cut -c1-8)"
rmdir $T/machine.lock.d
