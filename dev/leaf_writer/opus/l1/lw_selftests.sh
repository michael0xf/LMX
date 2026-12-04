#!/bin/bash
# opus, 2026-11-30: the kernel self-tests (the dyn/graph_* rows and arena_hot_subsequence of the stage's full list) on a
# physical-write candidate of pw_build.sh (build2/opus-lw/stage-LABEL), run by the candidate's own tool. The selftests
# branch of dev/acceptance/a4-wide/gen_accept.sh, as s2_selftests.sh runs it. Under machine.lock.d;
# nothing is removed.
#   bash lw_selftests.sh LABEL [REFERENCE_FULL_LABEL]
set -u
LABEL=$1
. "$(dirname "${BASH_SOURCE[0]}")/host.sh"   # R (this checkout), LW_HOST, PYBIN, LW_GUARD: the host-dependent parts (host.sh)
CF=$R/build2/codex_fix250generationchain01
B=$CF/cold-candidate48/full48/g2/frontend
LOCK=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
# opus, 2026-12-04: the frontend-directory argument B is passed on and never read; a clean clone has no such folder, so the
# seed build's stands in (LW_SEED_ENV, set by start_pf_s5.sh), and the lock's folders are made (seed/README.md).
if [[ ! -e $B/. && -n ${LW_SEED_ENV:-} ]]; then . "$LW_SEED_ENV" && B=$LW_SEED_B; fi
mkdir -p "$(dirname "$LOCK")"
S=$R/build2/opus-lw/stage-$LABEL
TAG=opus-$LABEL
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
A=$R/build2/opus-lw/$LABEL/selftests-run
for p in "$TOOL" "$FE" "$RT/driver.o" "$RT/driver-observe.o"; do [ -e "$p" ] || { echo "SELFTESTS-REFUSED: missing $p"; exit 5; }; done
[ -e "$A" ] && { echo "SELFTESTS-REFUSED: the receipts exist $A"; exit 5; }
LIST=$S/tests/selftests-$TAG.tsv
grep "dyn/graph_\|dyn/arena_hot_subsequence" "$S/tests/full-suite.tsv" > "$LIST" || exit 5
echo "rows in the list: $(wc -l < "$LIST") | tool $(sha256sum $TOOL | cut -c1-8) fe $(sha256sum $FE | cut -c1-8) rt $(sha256sum $RT/driver.o | cut -c1-8)"
if [[ -n ${2:-} ]] && grep -Fxq 'plan quick reuse reuse reuse' "$R/build2/opus-lw/$LABEL/quick-plan.log"; then
  REF=$2
  [[ $REF =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || exit 2
  PREV=$R/build2/opus-lw/stage-$REF
  PREV_RUN=$R/build2/opus-lw/$REF/selftests-run
  count=$(wc -l < "$LIST")
  identical=true
  for rel in tool01/lmxtool-tool.exe feh01/l2trans.exe feh01/launch.txt feh01/l1trans.exe feh01/l2_libc.o rt02/driver.o rt02/driver-observe.o; do
    cmp -s "$S/$TAG-$rel" "$PREV/opus-$REF-$rel" || identical=false
  done
  if $identical && cmp -s "$S/inputs.sha256" "$PREV/inputs.sha256" &&
     cmp -s "$LIST" "$PREV/tests/selftests-opus-$REF.tsv" &&
     grep -Fxq "SUITE $count rows, 0 failures" "$PREV_RUN/selftests.log" &&
     grep -Eq '^exit 0 at ' "$PREV_RUN/selftests.log.guard"; then
    mkdir "$A" || exit 5
    echo "reused $count passing kernel rows from $PREV_RUN/selftests.log (identical inputs, list and producers)" \
      | tee "$A/reused-from.txt" || exit 5
    exit 0
  fi
fi
if ! mkdir "$LOCK" 2>/dev/null; then
  echo "SELFTESTS-REFUSED: machine.lock.d exists (another producer holds the machine)" >&2
  exit 4
fi
trap 'rmdir "$LOCK"' EXIT
echo "lock taken $(date '+%H:%M:%S')"
mkdir "$A" || exit 5
LOG=$A/selftests.log
$LW_GUARD \
  -Tool "$TOOL" -Dir "$S" -Log "$LOG" -Out "$LOG.guard" -FloorMB 600 \
  -ToolArgs "0 entry 0 -- suite $LIST $R $S $B $FE $RT/driver.o $A/selftests $RT/driver-observe.o"
RC=$?
echo "selftests: exit $RC | $(tail -n 1 "$LOG.guard")"
echo "kernel self-tests: exit $RC | $(grep -a -E '^SUITE ' $A/selftests.log | tail -n 1 | cut -c1-120)"
exit $RC
