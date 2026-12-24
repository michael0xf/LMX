#!/bin/sh
# dev/k3-work/mac-haiku/examples-batch/run_examples_at.sh (mac-haiku, 23 December 2026; one program per window job from 24 December 2026,
# after mac-opus's order about the disk): the examples of one commit run ALONE on the tool that build_commit_tool.sh built for the same commit (tag).
# The snapshot is the export that build_commit_tool.sh made (git archive), so the runner, the case preparer and the programs are that commit's.
# Each program is one window job. Its folder (a copy of the kernel text, about 13 MB) is deleted as soon as its line is in run.out, so one copy
# exists at a time. When every program has its line, the export (about 2 GB) and the program folders are deleted; run.out and the tool stay.
#   sh dev/k3-work/mac-haiku/examples-batch/run_examples_at.sh <tag>        (from the root of the checkout; the tool-<tag> build must exist)
#   LMX_NAMES="e072 e087" sh dev/k3-work/mac-haiku/examples-batch/run_examples_at.sh <tag>      (only these programs, for a check)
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
NAMES=${LMX_NAMES:-$(ls "$EXPORT/dev/k3-work/examples/programs" | sed -n 's/\.lm2$//p' | tr '\n' ' ')}
for name in $NAMES; do
    python3 -B "$WINDOW" run --jobs 1 --minutes 5 --mib 600 "mac-haiku: example $name on $COMMIT ($TAG)" -- \
        sh -c "cd '$EXPORT' && LMX_TOOL='$TOOL/b' LMX_PROGRAMS='$EXPORT/dev/k3-work/examples/programs' sh dev/k3-work/examples/run_examples.sh '$WORK' $name" \
        >> "$RUNS/run.out" 2>&1
    rm -rf "$WORK/$name"
done
printf '%s\n' $NAMES | sort > "$SCR/names-$TAG.txt"
cut -d' ' -f1 "$RUNS/run.out" | sort -u | comm -12 - "$SCR/names-$TAG.txt" > "$SCR/have-$TAG.txt"
want=$(wc -l < "$SCR/names-$TAG.txt" | tr -d ' ')
have=$(wc -l < "$SCR/have-$TAG.txt" | tr -d ' ')
echo "programs with a line in run.out: $have of $want"
if [ "$have" = "$want" ]; then
    rm -rf "$EXPORT" "$WORK"
    echo "export and program folders of $TAG deleted; run.out and the tool stay"
else
    echo "not every program has a line: the export and the program folders stay"
fi
echo "done: $(grep -c . "$RUNS/run.out") lines in $RUNS/run.out"
