#!/bin/bash
# run229.sh (finder, 28 December 2026): PREPARED, NOT STARTED. The programs of the 49 ranks of NOT-WRITTEN-228 (the first of each rank,
# and every further program of an OPEN rank), run one at a time, timeout 120 each, through tools/lmx_dev/room_wsl.sh, each beside the
# expected value of CHECKS-225-all.tsv. The list is RUN-LIST-229.tsv (84 rows) beside this file.
#
# Run it inside WSL, in the clone (main checkout is /opt/apps/LMX on WSL):
#   TOOL=/tmp/k3-coder-fast-t229d/generations/tool-gcc/lmx  bash dev/k3-work/finder/run229.sh
# It refuses to start while RUN_STEP is not set, because the step that runs one prepared program is not yet confirmed (see below).
# The tool is waited for: the file must exist and be executable before the first program.
#
# Outputs (agent-owned, not under build/): dev/k3-work/finder/run229-out/<rank>-<n>/{prep.err,run.out,run.err,exit} and
# dev/k3-work/finder/RUN-229-RESULTS.tsv: rank, road, program, verdict(228), expected, exit, first line of run.out, one line of run.err.

set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
LIST="$HERE/RUN-LIST-229.tsv"
BOOKS="$REPO/dev/k3-work/astra-web/books"
OUT="$HERE/run229-out"
RESULTS="$HERE/RUN-229-RESULTS.tsv"
KERNEL="$REPO/lmx-dev/kernel-3"
TOOL="${TOOL:-/tmp/k3-coder-fast-t229d/generations/tool-gcc/lmx}"

# THE RUN STEP: how one prepared program is run by the tool. Not confirmed yet: opus to give it. Until then the script stops here.
RUN_STEP="${RUN_STEP:-}"
if [ -z "$RUN_STEP" ]; then
  echo "run229: RUN_STEP is not set; the way to run one prepared program is not confirmed. Nothing was run." >&2
  exit 2
fi

# wait for the tool (its generations must be equal first; opus writes when they are)
while [ ! -x "$TOOL" ]; do sleep 60; done

mkdir -p "$OUT"
printf 'rank\troad\tprogram\tverdict_228\texpected\texit\tfirst_out\tfirst_err\n' > "$RESULTS"

n=0
tail -n +2 "$LIST" | while IFS=$'\t' read -r rank road prog role verdict expected exists; do
  [ "$exists" = "yes" ] || continue
  n=$((n+1))
  dir="$OUT/$rank-$n"
  mkdir -p "$dir"
  # one program at a time, through the room; a 10 s gap between runs is the room's own
  bash "$REPO/tools/lmx_dev/room_wsl.sh" sh -c '
    p="$1"; d="$2"; t="$3"; k="$4"
    LMX_PREPARE_TOOL="$t" sh "$k/../../tools/lmx_dev/prepare_case.sh" "$k" "$d/case" "$p" > "$d/prep.out" 2> "$d/prep.err" || true
    cd "$d" && timeout 120 '"$RUN_STEP"' > run.out 2> run.err; echo $? > exit
  ' _ "$BOOKS/$prog" "$dir" "$TOOL" "$KERNEL"
  code=$(cat "$dir/exit" 2>/dev/null || echo "no-exit")
  fo=$(head -n 1 "$dir/run.out" 2>/dev/null | tr '\t' ' ')
  fe=$(head -n 1 "$dir/run.err" 2>/dev/null | tr '\t' ' ')
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$rank" "$road" "$prog" "$verdict" "$expected" "$code" "$fo" "$fe" >> "$RESULTS"
done
echo "run229: done, $n programs; results in $RESULTS"
