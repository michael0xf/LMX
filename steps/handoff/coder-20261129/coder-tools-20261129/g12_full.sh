#!/bin/bash
# The steps that `bootstrap full` adds to a generation, run on G2 (the set of the two generations of g12_generations.sh),
# each under the memory watchdog and the machine lock:
#   graph     the graph producer of G2 (for the graph-check rows)
#   witness   the os walk witness, then the child and its self-test (as build_generation does in the mode full)
#   full      the unchanged full list tests/full-suite.tsv of the stage; its red names against the names of the stage
#             border of 2026-11-18 (steps/witnesses/m10-code-places-step1-20261117/full-suite-red-names.txt)
# Usage: bash g12_full.sh STAGE ACC_DIR G2TOOL G2FE_DIR G2RT_DIR graph|witness|full
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
S=$1; A=$2; TOOL=$3; FE=$4; RT=$5; WHAT=$6
LOCK=$T/machine.lock.d
if [ ! -x "$TOOL" ] || [ ! -x "$FE" ] || [ ! -e "$RT/driver.o" ] || [ ! -d "$S/src" ]; then
  echo "G12-REFUSED: an argument is missing"; exit 5
fi
if mkdir "$LOCK" 2>/dev/null; then echo "g12 $WHAT $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "G12-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
mkdir -p $A
cd $S || exit 2
run() {
  local name=$1; shift
  local args=""; for a in "$@"; do args="$args $a"; done
  echo "$name start $(date '+%H:%M:%S')"
  $PS -Tool $TOOL -Dir $S -Log $A/$name.log -Out $A/$name.guard -FloorMB 600 -ToolArgs "$args"
  local rc=$?
  echo "$name exit $rc | $(tail -n 1 $A/$name.guard)"
  return $rc
}
case $WHAT in
  graph)
    run build-graph 0 entry 0 -- build-graph $R $S $B $FE $RT selfhost/g2-graph
    echo "graph producer of G2: $(sha256sum $S/selfhost/g2-graph/graph_trans-prod.exe | cut -c1-8)"
    ;;
  witness)
    run os-walk-witness 0 entry 0 -- os-walk-witness $R $S $B $FE $RT/driver.o $RT/driver-observe.o $S/tests/os/os_walk_values.lm2 $A/witness 7 os_mix=2,os_twice=2
    run build-child 0 entry 0 -- build-child $R $S $B $FE $RT/driver.o $A/child
    run selftest 0 entry 0 -- selftest $A/selftest $A/child/lmxchild-prod.exe
    ;;
  full)
    echo "start $(date '+%H:%M:%S')" > $A/full.time
    run full-suite 0 entry 0 -- suite $S/tests/full-suite.tsv $R $S $B $FE $RT/driver.o $A/full $RT/driver-observe.o
    RC=$?
    echo "exit $RC end $(date '+%H:%M:%S')" >> $A/full.time
    grep -a -E '^SUITE' $A/full-suite.log | cut -c1-200
    echo "PASS lines: $(grep -a -c -E '^PASS ' $A/full-suite.log)  FAIL lines: $(grep -a -c -E '^FAIL ' $A/full-suite.log)"
    grep -a -E '^FAIL ' $A/full-suite.log | awk '{print $2}' | grep -v '^\[' | sort -u > $A/full-red-names.txt
    sort -u $R/steps/witnesses/m10-code-places-step1-20261117/full-suite-red-names.txt | grep -v '^$' > $A/border-red-names.txt
    echo "red names now: $(wc -l < $A/full-red-names.txt); at the border of 2026-11-18: $(wc -l < $A/border-red-names.txt)"
    echo "--- red now, not red at the border:"; comm -23 $A/full-red-names.txt $A/border-red-names.txt | tr '\n' ' '; echo
    echo "--- red at the border, green now:"; comm -13 $A/full-red-names.txt $A/border-red-names.txt | tr '\n' ' '; echo
    ;;
  *) echo "graph, witness or full"; RC=2 ;;
esac
rm -f "$A.lock.txt"
rmdir "$LOCK" 2>/dev/null
echo "G12-$WHAT done at $(date '+%H:%M:%S')"
exit ${RC:-0}
