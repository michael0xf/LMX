#!/bin/sh
# dev/k3-work/mac-haiku/examples-batch/run88.sh (mac-haiku, 23 December 2026, for examples): the tool of kernel 88cadc805 and every
# program of dev/k3-work/examples/programs run ALONE on it, one window job per step. The kernel is exported from that commit (git archive,
# into the scratchpad, outside the checkout), so the tool and its sources are the commit's, not the working tree's.
#   1. the tool: dev/k3-work/examples/tool_from_seed_mac.sh, from the export, into build/mac-haiku/tool88/
#   2. the sources beside it (kernel/ and tests/ of the export), as run_examples.sh takes them: build/mac-haiku/tool88/b/sources/
#   3. run_examples.sh on every program, one line each: build/mac-haiku/examples88/run.out
# From the root of the checkout:   sh dev/k3-work/mac-haiku/examples-batch/run88.sh
set -u
ROOT=$(pwd)
COMMIT=88cadc805
EXPORT=/private/tmp/claude-501/s/431164140249/scratchpad/src88
WORK=/private/tmp/claude-501/s/431164140249/scratchpad/run88
TOOL=$ROOT/build/mac-haiku/tool88
RUNS=$ROOT/build/mac-haiku/examples88
WINDOW=$ROOT/dev/k3-work/texts/window/window.py

rm -rf "$EXPORT" "$WORK" && mkdir -p "$EXPORT" "$WORK" || exit 2
git -C "$ROOT" archive "$COMMIT" seed lmx-dev/kernel-3 dev/k3-work/mac/mac_shim.h dev/k3-work/examples/tool_from_seed_mac.sh \
    | tar -x -C "$EXPORT" || exit 2

python3 -B "$WINDOW" run --jobs 1 --minutes 25 --mib 600 "mac-haiku: tool of kernel $COMMIT from its seed" -- \
    sh -c "cd '$EXPORT' && sh dev/k3-work/examples/tool_from_seed_mac.sh '$TOOL'" || { echo "the tool step failed"; exit 3; }
test -x "$TOOL/b/lmx" || { echo "no tool at $TOOL/b/lmx"; exit 3; }

mkdir -p "$TOOL/b/sources" && cp -R "$EXPORT/lmx-dev/kernel-3/kernel" "$EXPORT/lmx-dev/kernel-3/tests" "$TOOL/b/sources/" || exit 2

NAMES=$(ls "$ROOT/dev/k3-work/examples/programs" | sed -n 's/\.lm2$//p' | tr '\n' ' ')
mkdir -p "$RUNS" || exit 2
python3 -B "$WINDOW" run --jobs 1 --minutes 60 --mib 600 "mac-haiku: all examples alone on tool $COMMIT" -- \
    sh -c "cd '$ROOT' && LMX_TOOL='$TOOL/b' sh dev/k3-work/examples/run_examples.sh '$WORK' $NAMES" > "$RUNS/run.out" 2>&1 \
    || { echo "the run step failed; see $RUNS/run.out"; exit 4; }
echo "done: $(grep -c . "$RUNS/run.out") lines in $RUNS/run.out"
