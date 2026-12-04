#!/bin/bash
# bash start_pf_s5.sh LABEL [--quick FULL_LABEL | --resume-graph STOPPED_LABEL]
# Opus, 2 Dec 2026 (moved here from the session scratchpad for the handoff, from_opus.md).
# Overlay the executors' COMMITTED files (git archive HEAD, never a file in the middle of an edit) into tree-LABEL
# (stop on any overlay or dedent failure), build LABEL with the frontend FE0_OVERRIDE (default lw13a's), then
# self-tests and the four parts of the set. --quick compares with a named full build,
# runs the required producers and kernel self-tests, and leaves the wide set to run_lw_parts.sh.
# --resume-graph checks the four successful upstream phases of STOPPED_LABEL and rebuilds Graph.
set -uo pipefail
if [[ $# -ne 1 ]] && [[ $# -ne 3 || (${2:-} != --quick && ${2:-} != --resume-graph) ]]; then
  echo "usage: bash start_pf_s5.sh LABEL [--quick FULL_LABEL | --resume-graph STOPPED_LABEL]" >&2; exit 2
fi
L=$1
REF=${3:-}
[[ $L =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || { echo "invalid label: $L" >&2; exit 2; }
if [[ $# == 3 && ! $REF =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]]; then echo "invalid reference label" >&2; exit 2; fi
. "$(dirname "${BASH_SOURCE[0]}")/host.sh"   # R (this checkout), LW_HOST, PYBIN, LW_GUARD: the host-dependent parts (host.sh)
D=$R/dev/leaf_writer/opus/l1
O=$R/build2/opus-lw
X=$O/head-$L
# opus, 2026-12-04: the generated overlay tree is a build output (the author's rule of 4 Dec: no development work in
# build2/, no build output in dev/): build2/opus-lw/tree-src-LABEL.
TREE=$O/tree-src-$L
if [[ -n $REF ]]; then
  SEED=$O/stage-$REF/opus-$REF-feh01/l2trans.exe
  [[ -f $SEED ]] || { echo "missing reference frontend: $SEED" >&2; exit 2; }
  TREE=$X/tree
fi
LOCK=$R/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
cd $R || exit 2
for path in "$O/tree-src-$L" "$O/stage-$L" "$O/$L" "$X" "${X}-s5" "$O/$L-overlay.out"; do
  [[ ! -e $path ]] || { echo "label $L already used: $path" >&2; exit 4; }
done
until [ ! -e "$LOCK" ]; do sleep 2; done
SECONDS=0
mkdir -p "$O" || exit 4
mkdir "$X" || exit 4
# A full run also has a terminal result if overlay, build or checks stop early.
receipt="$X/quick.exit"
if [[ -z $REF ]]; then
  receipt="$X/full.status"
  printf 'running\n' > "$receipt.tmp" && mv "$receipt.tmp" "$receipt" || exit 4
fi
record_exit() {
  local rc=$?
  printf '%s\n' "$rc" > "$receipt.tmp" && mv "$receipt.tmp" "$receipt"
}
trap record_exit EXIT
REV=$(git rev-parse --verify HEAD) || exit 4
echo "HEAD $REV" > $O/$L-overlay.out
PF=""; for e in sonnet helper haiku; do for d in src tools; do git cat-file -e "$REV:dev/pointer_forms/$e/$d" 2>/dev/null && PF="$PF dev/pointer_forms/$e/$d"; done; done
echo "PF:$PF" >> $O/$L-overlay.out
git archive "$REV" dev/leaf_writer/opus/l1/tree1c dev/leaf_writer/sonnet/l1_3 dev/leaf_writer/helper/l1_3 dev/leaf_writer/haiku/l1_3 $PF | tar -x -C $X \
  || { echo "ARCHIVE FAILED" >> $O/$L-overlay.out; exit 4; }
Y=${X}-s5; mkdir -p $Y || exit 4
S5=""; for e in sonnet helper haiku; do git cat-file -e "$REV:dev/pointer_forms/$e/s5" 2>/dev/null && S5="$S5 dev/pointer_forms/$e/s5"; done
echo "S5:$S5" >> $O/$L-overlay.out
[ -n "$S5" ] && { git archive "$REV" $S5 | tar -x -C $Y || { echo "S5 ARCHIVE FAILED" >> $O/$L-overlay.out; exit 4; }; }
# sonnet, 4 Dec 2026: on Linux the s5 sources (the base stage s3-01 under them) have no POSIX branch in the kernel clock, deadline and manager, and the
# recipe has no compiler choice; Astra's Linux delivery merged into them (dev/linux_bootstrap/sonnet/WSL-BUILD.md) is laid on top as one more overlay,
# taken from HEAD like the others. LW_EXTRA_OVERLAY (repo-relative folders, blank-separated, laid last) names such overlays: it defaults to that folder
# on Linux and to nothing on Windows; LW_EXTRA_OVERLAY= (empty) lays none.
if [[ -z ${LW_EXTRA_OVERLAY+x} && $LW_HOST == linux ]]; then LW_EXTRA_OVERLAY=dev/linux_bootstrap/sonnet/astra_port; fi
EXTRA_ARGS=""
for d in ${LW_EXTRA_OVERLAY:-}; do
  git archive "$REV" "$d" | tar -x -C $X || { echo "EXTRA ARCHIVE FAILED $d" >> $O/$L-overlay.out; exit 4; }
  EXTRA_ARGS="$EXTRA_ARGS $X/$d"
done
echo "EXTRA:${LW_EXTRA_OVERLAY:-}" >> $O/$L-overlay.out
# opus, 2026-12-04 (seed/README.md): when the base stage of build2/ is missing, or LW_SEED_ONLY=1, the base stage and the
# other build2 inputs come from the seed build (tools/build_from_seed.sh; LW_SEED_ONLY=1 or a list such as FE0,T1,BASE names
# the inputs taken from it even where build2 holds them); lw_build.sh and lw_selftests.sh get its seed.env
# as LW_SEED_ENV. With the build2 stages present and LW_SEED_ONLY unset nothing changes.
if [[ ",${LW_SEED_ONLY:-}," == *,1,* || ",${LW_SEED_ONLY:-}," == *,BASE,* || ( -z ${LW_BASE_STAGE:-} && ! -e $R/build2/opus-s3/stage-s3-01/inputs.sha256 ) ]]; then
  while :; do
    LW_SEED_ENV=$(bash "$R/tools/build_from_seed.sh" --env); seed_rc=$?
    [[ $seed_rc == 4 ]] || break   # 4: the machine lock is held, wait for the other producer
    sleep 2
  done
  [[ $seed_rc == 0 ]] || { echo "SEED BUILD FAILED ($seed_rc)" >> $O/$L-overlay.out; exit 4; }
  export LW_SEED_ENV
  . "$LW_SEED_ENV"
  export LW_BASE_STAGE=$LW_SEED_BASE
  echo "SEED $LW_SEED_ENV" >> $O/$L-overlay.out
fi
$PYBIN -I $D/overlay_tree.py $R $X/dev/leaf_writer/opus/l1/tree1c "$TREE" $X/dev/leaf_writer/sonnet/l1_3 $X/dev/leaf_writer/helper/l1_3 \
  $X/dev/leaf_writer/haiku/l1_3 $(for e in sonnet helper haiku; do [ -d $X/dev/pointer_forms/$e ] && echo $X/dev/pointer_forms/$e; done) $(for e in sonnet helper haiku; do [ -d $Y/dev/pointer_forms/$e/s5 ] && echo $Y/dev/pointer_forms/$e/s5; done) $EXTRA_ARGS >> $O/$L-overlay.out 2>&1 || { echo "OVERLAY FAILED" >> $O/$L-overlay.out; exit 4; }
$PYBIN -I $D/check_dedent.py $(find "$TREE" -name "*.lm2") >> $O/$L-overlay.out 2>&1 \
  || { echo "DEDENT FAILED" >> $O/$L-overlay.out; exit 4; }
for f in src/l2src/lmx_graph.lm2 src/l2src/lmx_graph_run.lm2 src/l2src/lmx_walk_values.lm2 src/l2src/l2_graph_tool.lm2; do
  echo "$f $(sha256sum "$TREE/$f" | cut -c1-16)" >> $O/$L-overlay.out
done
echo "OVERLAY OK" >> $O/$L-overlay.out
if [[ -n $REF ]]; then
  export LW_FE0=$SEED
else
  export LW_FE0=${FE0_OVERRIDE:-$R/build2/opus-lw/stage-lw13a/opus-lw13a-feh01/l2trans.exe}
fi
echo "FE0 $LW_FE0" >> $O/$L-overlay.out
if [[ -n $REF ]]; then
  quick_args=("$REF")
  if [[ $2 == --resume-graph ]]; then quick_args+=(--resume-graph); fi
  bash "$D/lw_build.sh" "$L" "$TREE" "${quick_args[@]}" 2>&1 | tee "$O/$L-build.out" || exit 3
  build_seconds=$SECONDS
  bash "$D/lw_selftests.sh" "$L" "$REF" 2>&1 | tee "$O/$L-selftests.out"
  self_rc=$?
  echo "quick $L build ${build_seconds}s, kernel self-tests exit $self_rc, total ${SECONDS}s" | tee "$O/$L/quick-timing.txt"
  exit "$self_rc"
fi
bash "$D/lw_build.sh" "$L" "$TREE" > "$O/$L-build.out" 2>&1 || exit 3
bash "$D/lw_selftests.sh" "$L" > "$O/$L-selftests.out" 2>&1
SELF_RC=$?
if [[ -n ${LW_SKIP_PARTS:-} ]]; then   # sonnet, 4 Dec 2026: a build and its kernel self-tests only, without the wide graph set
  PARTS_RC=0; echo "parts skipped (LW_SKIP_PARTS)" > $O/chain-$L-parts.out
else
  bash $D/run_lw_parts.sh $L > $O/chain-$L-parts.out 2>&1
  PARTS_RC=$?
fi
(( SELF_RC == 0 )) || exit "$SELF_RC"
exit "$PARTS_RC"
