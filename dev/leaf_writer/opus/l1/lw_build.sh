#!/bin/bash
# opus, 2026-11-30: the build of a leaf-writer candidate (dev/leaf_writer/opus/DESIGN-LEAF-WRITER.md; l1/make_l1_*.py),
# copied from dev/physical_write/opus/kernel2/pw2_build.sh with its file list. The frontend and the header text of
# selfbuild/tools/build.lm2 change, so the tool is built first by build-self from the candidate stage, and the new tool runs the recipe (to_fable2_fast_build.md:47): build-runtime with the accepted
# frontend, build-frontend-host, build-runtime with the hosted frontend, build-graph -- the recipe of s2_build.sh. The
# stage is the accepted S3 stage (stage-s3-01) with the files of TREE (make_candidate.py). build-self takes the accepted
# frontend and the driver.o of the published runtime (the S2 fix, s2k04 rt02). One heavy producer: the common
# machine.lock.d for the whole script; each build under the memory guard dev/acceptance/guarded_build.ps1 (floor 600 MB).
# Nothing is removed.
#   bash lw_build.sh LABEL TREE [FULL_LABEL]
#   bash lw_build.sh LABEL TREE STOPPED_LABEL --resume-graph
# LABEL names the stage and receipts (build2/opus-lw/stage-LABEL, build2/opus-lw/LABEL); TREE holds the files at their
# paths under the stage root and inputs.sha256.
set -u
if [[ $# -lt 2 || $# -gt 4 || ($# == 4 && ($4 != --resume-graph || -z $3)) ]]; then
  echo "usage: bash lw_build.sh LABEL TREE [REFERENCE [--resume-graph]]" >&2; exit 2
fi
LABEL=$1; TREE=$2; REF=${3:-}
quick_args=()
if [[ $# == 4 ]]; then quick_args+=(--resume-graph); fi
[[ $LABEL =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || exit 2
if [[ -n $REF && ! $REF =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]]; then exit 2; fi
. "$(dirname "${BASH_SOURCE[0]}")/host.sh"   # R (this checkout), LW_HOST, PYBIN, LW_GUARD: the host-dependent parts (host.sh)
D=$R/dev/leaf_writer/opus/l1
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
B=$CF/cold-candidate48/full48/g2/frontend
BASE=$R/build2/opus-s3/stage-s3-01
T1=$BASE/opus-s301-tool01/lmxtool-tool.exe
# LW_FE0 overrides the accepted frontend: a step that makes the kernel call generated profile functions needs a
# frontend whose generator emits them (L1.2 takes the frontend of the verified L1.1 build lw11b).
FE0=${LW_FE0:-$R/build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-feh01/l2trans.exe}
RT0=$R/build2/opus-s2/stage-s2k04/opus-s2k04-rt02
S=$R/build2/opus-lw/stage-$LABEL
A=$R/build2/opus-lw/$LABEL
TAG=opus-$LABEL
PS=$LW_GUARD
[ -e "$S" ] && { echo "LW-REFUSED: the stage exists $S"; exit 5; }
[ -e "$A" ] && { echo "LW-REFUSED: the receipts exist $A"; exit 5; }
# opus, 2026-12-04: a clean clone has no build2/ (the lock's folders, build2/opus-lw): they are made, nothing is moved.
mkdir -p "$(dirname "$LOCK")" "$R/build2/opus-lw"
if mkdir "$LOCK" 2>/dev/null; then echo "lw build $LABEL $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "LW-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
mkdir "$A" || exit 5
build() {
  local tool=$1 name=$2 log=$3; shift 3
  local args=""; for a in "$@"; do args="$args $a"; done
  $PS -Tool $tool -Dir $S -Log $log -Out $log.guard -FloorMB 600 -ToolArgs "$args"
  local rc=$?
  echo "$name exit $rc | $(tail -n 1 $log.guard)"
  [ $rc = 0 ] || { echo "LW-STOPPED at $name $(date '+%H:%M:%S')"; tail -n 5 $log; exit 3; }
}
echo "start $(date '+%H:%M:%S')"
if [[ -n $REF ]]; then
  FE0=$R/build2/opus-lw/stage-$REF/opus-$REF-feh01/l2trans.exe
fi
# opus, 2026-12-04 (the author's rule of 4 Dec: the C snapshot of the kernel is in git, nothing else of build2/ is):
# every input taken from build2/ above has a fallback in seed/ (tools/build_from_seed.sh makes the tool, the frontend
# bundle, the runtime objects and the base stage from the committed C with gcc alone). An input whose build2 path is
# missing, or all of them under LW_SEED_ONLY=1 (or just the named ones: LW_SEED_ONLY=FE0,T1 with BASE, T1, FE0, RT0, B),
# comes from the seed build that LW_SEED_ENV names (start_pf_s5.sh passes it) or that is made now. With every path
# present and LW_SEED_ONLY unset nothing changes.
seed_loaded=0
seed_load() {
  [[ $seed_loaded == 1 ]] && return 0
  local envfile=${LW_SEED_ENV:-}
  if [[ -z $envfile ]]; then
    envfile=$(LMX_SEED_LOCK_HELD=1 bash "$R/tools/build_from_seed.sh" --env) || { echo "LW-STOPPED: the build from the seed"; exit 3; }
  fi
  . "$envfile" || { echo "LW-STOPPED: cannot read $envfile"; exit 3; }
  seed_loaded=1
}
use_seed() { [[ ",${LW_SEED_ONLY:-}," == *,1,* || ",${LW_SEED_ONLY:-}," == *",$1,"* || ! -e $2 ]]; }
if use_seed BASE "$BASE/inputs.sha256"; then seed_load; BASE=$LW_SEED_BASE; fi
if use_seed T1 "$T1"; then seed_load; T1=$LW_SEED_T1; fi
if use_seed FE0 "$FE0"; then seed_load; FE0=$LW_SEED_FE0; fi
if use_seed RT0 "$RT0/driver.o"; then seed_load; RT0=$LW_SEED_RT0; fi
if use_seed B "$B/."; then seed_load; B=$LW_SEED_B; fi
[[ $seed_loaded == 1 ]] && echo "seed: $LW_SEED_ROOT (base $BASE, tool $T1, frontend $FE0, runtime $RT0)"
echo "accepted: tool $(sha256sum $T1 | cut -c1-8) frontend $(sha256sum $FE0 | cut -c1-8) driver.o $(sha256sum $RT0/driver.o | cut -c1-8)"
# The overlay is already a tree with src/. The checked-in stage copier verifies every copy.
# bash 3.2 (macOS /bin/bash) has no mapfile; the while-read form is the same list on bash 4+.
rels=()
while IFS= read -r _rel; do rels+=("$_rel"); done < <(cd "$TREE" && find . -type f | sed 's#^\./##' | LC_ALL=C sort)
unset _rel
$PYBIN -I "$R/steps/handoff/coder-20261129/coder-tools-20261129/d7_stage.py" "$BASE" "$S" "$TREE" "${rels[@]}" > "$A/stage.log" 2>&1 \
  || { echo "LW-STOPPED at the stage"; cat $A/stage.log; exit 3; }
echo "stage: $(tail -n 1 $A/stage.log)"
$T1 0 entry 0 -- verify $S/inputs.sha256 $S > $A/verify-stage.log 2>&1
rc=$?
echo "verify stage exit $rc | $(tail -n 1 $A/verify-stage.log)"
[ $rc = 0 ] || { echo "LW-STOPPED at verify stage"; exit 3; }
cd "$S" || exit 2
mode=full; tool_action=build; runtime_action=build; graph_action=build
if [[ -n $REF ]]; then
  plan=$($PYBIN -I "$D/quick_s5.py" "$R/build2/opus-lw/stage-$REF" "$S" "${quick_args[@]}" 2>"$A/quick-plan.log") || {
    cat "$A/quick-plan.log"; exit 3;
  }
  read -r mode tool_action runtime_action graph_action <<< "${plan%$'\r'}"
  echo "plan $mode $tool_action $runtime_action $graph_action" >> "$A/quick-plan.log"
  echo "plan: $plan | reference $REF | $A/quick-plan.log"
fi
if [[ $tool_action == build ]]; then
  build $T1 "build-self" $A/build-self.log 0 entry 0 -- build-self $R $S $B $FE0 $RT0/driver.o $TAG-tool01
fi
T2=$S/$TAG-tool01/lmxtool-tool.exe
[ -x "$T2" ] || { echo "LW-STOPPED: no new tool $T2"; exit 3; }
if [[ $tool_action == build ]]; then
  echo "new tool: $(sha256sum $T2 | cut -c1-16)"
else
  echo "reused tool: $(sha256sum $T2 | cut -c1-16)"
fi
if [[ $mode == quick ]]; then
  # Keep the normal bundle paths for suite, graph-check and run_controls.py.
  # rt02 here is the runtime used by Graph, built once with the pinned frontend.
  FE=$S/$TAG-feh01/l2trans.exe
  if [[ $runtime_action == build ]]; then
    build $T2 "build-runtime (reference frontend)" $A/build-rt01.log 0 entry 0 -- build-runtime $R $S $B $FE $TAG-rt02
  fi
  if [[ $graph_action == build ]]; then
    build $T2 "build-graph" $A/build-graph02.log 0 entry 0 -- build-graph $R $S $B $FE $S/$TAG-rt02 $TAG-graph02
  fi
  for product in "$S/$TAG-rt02/driver.o" "$S/$TAG-rt02/driver-observe.o" "$S/$TAG-graph02/graph_trans-prod.exe"; do
    [[ -s $product ]] || { echo "LW-STOPPED: missing product $product"; exit 3; }
    sha256sum "$product" || exit 3
  done
  echo "LW-QUICK-BUILT $(date '+%H:%M:%S')"
  exit 0
fi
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
echo "LW-BUILT $(date '+%H:%M:%S')"
