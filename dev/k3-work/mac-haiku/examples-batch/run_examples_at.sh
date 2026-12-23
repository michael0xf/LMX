#!/bin/sh
# dev/k3-work/mac-haiku/examples-batch/run_examples_at.sh (mac-haiku, 23 December 2026): the examples of one commit run ALONE on the tool
# that build_commit_tool.sh built for the same commit (tag). The snapshot is the export that build_commit_tool.sh made (git archive), so
# the runner, the case preparer and the programs are that commit's. Two window jobs of at most 57 programs each, one at a time.
#   sh dev/k3-work/mac-haiku/examples-batch/run_examples_at.sh <tag>        (from the root of the checkout; the tool-<tag> build must exist)
# Output: build/mac-haiku/examples-<tag>/run.out, one line a program (plus the window's lines).
set -u
ROOT=$(pwd)
TAG=${1:?tag}
SCR=/private/tmp/claude-501/s/431164140249/scratchpad
EXPORT=$SCR/export-$TAG
WORK=$SCR/examples-$TAG-work
TOOL=$ROOT/build/mac-haiku/tool-$TAG
RUNS=$ROOT/build/mac-haiku/examples-$TAG
WINDOW=$ROOT/dev/k3-work/texts/window/window.py
test -x "$TOOL/b/lmx" && test -f "$TOOL/b/lmx.lmx" && test -d "$EXPORT/dev/k3-work/examples/programs" \
    || { echo "no tool or export for $TAG: build it first with build_commit_tool.sh"; exit 3; }
COMMIT=$(cat "$TOOL/ID.txt" | sed -n 's/^commit //p')
mkdir -p "$RUNS" "$WORK" || exit 2
echo "examples on commit $COMMIT (tool $TAG)" > "$RUNS/run.out"
NAMES=$(ls "$EXPORT/dev/k3-work/examples/programs" | sed -n 's/\.lm2$//p')
N1=$(echo "$NAMES" | sed -n '1,57p' | tr '\n' ' ')
N2=$(echo "$NAMES" | sed -n '58,$p' | tr '\n' ' ')
for part in 1 2; do
    if [ "$part" = 1 ]; then LIST=$N1; else LIST=$N2; fi
    [ -n "$LIST" ] || continue
    python3 -B "$WINDOW" run --jobs 1 --minutes 60 --mib 600 "mac-haiku: examples part $part alone on $COMMIT ($TAG)" -- \
        sh -c "cd '$EXPORT' && LMX_TOOL='$TOOL/b' LMX_PROGRAMS='$EXPORT/dev/k3-work/examples/programs' sh dev/k3-work/examples/run_examples.sh '$WORK' $LIST" \
        >> "$RUNS/run.out" 2>&1 || { echo "part $part failed; see $RUNS/run.out"; exit 4; }
done
echo "done: $(grep -c . "$RUNS/run.out") lines in $RUNS/run.out"
