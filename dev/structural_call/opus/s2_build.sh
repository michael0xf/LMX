#!/bin/bash
# opus, 2026-11-29: the build of an S2 candidate of the structural-call design (dev/structural_call/opus/
# DESIGN-STRUCTURAL-CALL.md §5, agreed by Fable, sections 21-22 of his review): the same recipe as s1_build.sh -- the
# changed kernel, graph-tool and builder sources over the accepted stage of S3 (stage-s3-01), built by the accepted S3
# tool (build-runtime, build-frontend-host, build-runtime with the hosted frontend, build-graph). No exported name is
# added, so the tool and its list graph_run_names stay as they are. One heavy producer: the common machine.lock.d for
# the whole script; each build under the memory guard dev/acceptance/guarded_build.ps1. Nothing is removed.
#   bash s2_build.sh LABEL TREE REL...
# LABEL names the stage and receipts (build2/opus-s2/stage-LABEL, build2/opus-s2/LABEL); TREE is a directory whose
# files at REL (paths under the stage root, as under selfbuild/) replace the stage's.
set -u
LABEL=$1; TREE=$2; shift 2
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
B=$CF/cold-candidate48/full48/g2/frontend
BASE=$R/build2/opus-s3/stage-s3-01
T1=$BASE/opus-s301-tool01/lmxtool-tool.exe
FE0=$R/build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-feh01/l2trans.exe
S=$R/build2/opus-s2/stage-$LABEL
A=$R/build2/opus-s2/$LABEL
TAG=opus-$LABEL
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
[ -e "$S" ] && { echo "S2-REFUSED: the stage exists $S"; exit 5; }
[ -e "$A" ] && { echo "S2-REFUSED: the receipts exist $A"; exit 5; }
mkdir -p "$A"
if mkdir "$LOCK" 2>/dev/null; then echo "s2 build $LABEL $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "S2-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
build() {
  local name=$1 log=$2; shift 2
  local args=""; for a in "$@"; do args="$args $a"; done
  $PS -Tool $T1 -Dir $S -Log $log -Out $log.guard -FloorMB 600 -ToolArgs "$args"
  local rc=$?
  echo "$name exit $rc | $(tail -n 1 $log.guard)"
  [ $rc = 0 ] || { echo "S2-STOPPED at $name $(date '+%H:%M:%S')"; tail -n 5 $log; exit 3; }
}
echo "start $(date '+%H:%M:%S')"
echo "accepted: tool $(sha256sum $T1 | cut -c1-8) frontend $(sha256sum $FE0 | cut -c1-8)"
# d7_stage.py wants a tree root with src/: the build input tree is assembled in build2 from TREE.
IN=$R/build2/opus-s2/tree-$LABEL
[ -e "$IN" ] && { echo "S2-REFUSED: the input tree exists $IN"; exit 5; }
mkdir -p "$IN/src"
for rel in "$@"; do mkdir -p "$(dirname "$IN/$rel")"; cp "$TREE/$rel" "$IN/$rel" || { echo "S2-STOPPED at the input tree: $rel"; exit 3; }; done
python -I C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/d7_stage.py "$BASE" "$S" "$IN" "$@" > $A/stage.log 2>&1 \
  || { echo "S2-STOPPED at the stage"; cat $A/stage.log; exit 3; }
echo "stage: $(tail -n 1 $A/stage.log)"
for rel in "$@"; do cmp -s "$S/$rel" "$TREE/$rel" || { echo "S2-STOPPED: $rel of the stage is not the tree's"; exit 3; }; echo "  $rel $(sha256sum "$S/$rel" | cut -c1-16)"; done
$T1 0 entry 0 -- verify $S/inputs.sha256 $S > $A/verify-stage.log 2>&1
rc=$?
echo "verify stage exit $rc | $(tail -n 1 $A/verify-stage.log)"
[ $rc = 0 ] || { echo "S2-STOPPED at verify stage"; exit 3; }
cd "$S" || exit 2
build "build-runtime (accepted frontend)" $A/build-rt01.log 0 entry 0 -- build-runtime $R $S $B $FE0 $TAG-rt01
echo "rt01: driver.o $(sha256sum $S/$TAG-rt01/driver.o | cut -c1-8) observe $(sha256sum $S/$TAG-rt01/driver-observe.o | cut -c1-8)"
build "build-frontend-host" $A/build-feh01.log 0 entry 0 -- build-frontend-host $R $S $B $FE0 $S/$TAG-rt01 $TAG-feh01
echo "feh01: $(sha256sum $S/$TAG-feh01/l2trans.exe | cut -c1-8)"
build "build-runtime (hosted frontend)" $A/build-rt02.log 0 entry 0 -- build-runtime $R $S $B $S/$TAG-feh01/l2trans.exe $TAG-rt02
for f in driver.o driver-observe.o; do
  cmp -s $S/$TAG-rt01/$f $S/$TAG-rt02/$f && echo "rt02 $f = rt01 ($(sha256sum $S/$TAG-rt02/$f | cut -c1-8))" || echo "rt02 $f DIFFERS from rt01"
done
build "build-graph" $A/build-graph02.log 0 entry 0 -- build-graph $R $S $B $S/$TAG-feh01/l2trans.exe $S/$TAG-rt02 $TAG-graph02
echo "graph02: $(sha256sum $S/$TAG-graph02/graph_trans-prod.exe | cut -c1-8)"
echo "S2-BUILT $(date '+%H:%M:%S')"
