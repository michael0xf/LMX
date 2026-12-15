#!/bin/bash
# opus, 2026-11-30: the build of a physical-write candidate (plan v3 §21.18; dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md,
# draft 7). The export lists of selfbuild/tools/build.lm2 change, so the tool is built first by build-self from the
# candidate's stage, and the new tool runs the recipe (to_fable2_fast_build.md:47): build-runtime with the accepted
# frontend, build-frontend-host, build-runtime with the hosted frontend, build-graph -- the recipe of s2_build.sh. The
# stage is the accepted S3 stage (stage-s3-01) with the files of TREE (make_candidate.py). build-self takes the accepted
# frontend and the driver.o of the published runtime (the S2 fix, s2k04 rt02). One heavy producer: the common
# machine.lock.d for the whole script; each build under the memory guard dev/acceptance/guarded_build.ps1 (floor 600 MB).
# Nothing is removed.
#   bash pw_build.sh LABEL TREE
# LABEL names the stage and receipts (build2/opus-pw/stage-LABEL, build2/opus-pw/LABEL); TREE holds the files at their
# paths under the stage root and inputs.sha256.
set -u
LABEL=$1; TREE=$2
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
B=$CF/cold-candidate48/full48/g2/frontend
BASE=$R/build2/opus-s3/stage-s3-01
T1=$BASE/opus-s301-tool01/lmxtool-tool.exe
FE0=$R/build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-feh01/l2trans.exe
RT0=$R/build2/opus-s2/stage-s2k04/opus-s2k04-rt02
S=$R/build2/opus-pw/stage-$LABEL
A=$R/build2/opus-pw/$LABEL
TAG=opus-$LABEL
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
RELS="src/l2src/lmx_graph_run.lm2 src/l2src/lmx_graph.lm2 src/l2src/l2_graph_tool.lm2 src/l2src/l2_graph_build.lm2
tools/build.lm2 tests/dyn/graph_fn_data_typed.lm2 tests/dyn/graph_mutation.lm2 tests/dyn/graph_scalar_working.lm2
tests/graph/checks_reference_path_int_takes_structure.expected tests/graph/checks_reference_path_structure_takes_int.expected
tests/graph/uninit_reference_visibility.expected inputs.sha256"
[ -e "$S" ] && { echo "PW-REFUSED: the stage exists $S"; exit 5; }
[ -e "$A" ] && { echo "PW-REFUSED: the receipts exist $A"; exit 5; }
mkdir -p "$A"
if mkdir "$LOCK" 2>/dev/null; then echo "pw build $LABEL $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "PW-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
build() {
  local tool=$1 name=$2 log=$3; shift 3
  local args=""; for a in "$@"; do args="$args $a"; done
  $PS -Tool $tool -Dir $S -Log $log -Out $log.guard -FloorMB 600 -ToolArgs "$args"
  local rc=$?
  echo "$name exit $rc | $(tail -n 1 $log.guard)"
  [ $rc = 0 ] || { echo "PW-STOPPED at $name $(date '+%H:%M:%S')"; tail -n 5 $log; exit 3; }
}
echo "start $(date '+%H:%M:%S')"
echo "accepted: tool $(sha256sum $T1 | cut -c1-8) frontend $(sha256sum $FE0 | cut -c1-8) driver.o $(sha256sum $RT0/driver.o | cut -c1-8)"
# d7_stage.py wants a tree root with src/: the build input tree is assembled in build2 from TREE.
IN=$R/build2/opus-pw/tree-$LABEL
[ -e "$IN" ] && { echo "PW-REFUSED: the input tree exists $IN"; exit 5; }
mkdir -p "$IN/src"
for rel in $RELS; do mkdir -p "$(dirname "$IN/$rel")"; cp "$TREE/$rel" "$IN/$rel" || { echo "PW-STOPPED at the input tree: $rel"; exit 3; }; done
python -I C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/d7_stage.py "$BASE" "$S" "$IN" $RELS > $A/stage.log 2>&1 \
  || { echo "PW-STOPPED at the stage"; cat $A/stage.log; exit 3; }
echo "stage: $(tail -n 1 $A/stage.log)"
for rel in $RELS; do cmp -s "$S/$rel" "$TREE/$rel" || { echo "PW-STOPPED: $rel of the stage is not the tree's"; exit 3; }; echo "  $rel $(sha256sum "$S/$rel" | cut -c1-16)"; done
$T1 0 entry 0 -- verify $S/inputs.sha256 $S > $A/verify-stage.log 2>&1
rc=$?
echo "verify stage exit $rc | $(tail -n 1 $A/verify-stage.log)"
[ $rc = 0 ] || { echo "PW-STOPPED at verify stage"; exit 3; }
cd "$S" || exit 2
build $T1 "build-self" $A/build-self.log 0 entry 0 -- build-self $R $S $B $FE0 $RT0/driver.o $TAG-tool01
T2=$S/$TAG-tool01/lmxtool-tool.exe
[ -x "$T2" ] || { echo "PW-STOPPED: no new tool $T2"; exit 3; }
echo "new tool: $(sha256sum $T2 | cut -c1-16)"
build $T2 "build-runtime (accepted frontend)" $A/build-rt01.log 0 entry 0 -- build-runtime $R $S $B $FE0 $TAG-rt01
echo "rt01: driver.o $(sha256sum $S/$TAG-rt01/driver.o | cut -c1-8) observe $(sha256sum $S/$TAG-rt01/driver-observe.o | cut -c1-8)"
build $T2 "build-frontend-host" $A/build-feh01.log 0 entry 0 -- build-frontend-host $R $S $B $FE0 $S/$TAG-rt01 $TAG-feh01
echo "feh01: $(sha256sum $S/$TAG-feh01/l2trans.exe | cut -c1-8)"
build $T2 "build-runtime (hosted frontend)" $A/build-rt02.log 0 entry 0 -- build-runtime $R $S $B $S/$TAG-feh01/l2trans.exe $TAG-rt02
for f in driver.o driver-observe.o; do
  cmp -s $S/$TAG-rt01/$f $S/$TAG-rt02/$f && echo "rt02 $f = rt01 ($(sha256sum $S/$TAG-rt02/$f | cut -c1-8))" || echo "rt02 $f DIFFERS from rt01"
done
build $T2 "build-graph" $A/build-graph02.log 0 entry 0 -- build-graph $R $S $B $S/$TAG-feh01/l2trans.exe $S/$TAG-rt02 $TAG-graph02
echo "graph02: $(sha256sum $S/$TAG-graph02/graph_trans-prod.exe | cut -c1-8)"
echo "PW-BUILT $(date '+%H:%M:%S')"
