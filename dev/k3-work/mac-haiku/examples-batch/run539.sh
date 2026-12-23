#!/bin/sh
# dev/k3-work/mac-haiku/examples-batch/run539.sh (mac-haiku, 23 December 2026, for examples' table rerun on the rule of Arrays): the tool
# of kernel 539cefe6e and every program of that commit's dev/k3-work/examples/programs, run ALONE, each step a window job. The whole
# snapshot the run needs (seed/, lmx-dev/kernel-3/, tools/, dev/k3-work/examples/, dev/k3-work/mac/mac_shim.h) is exported from that
# commit with git archive into the scratchpad, so nothing is read from the working tree: the runner, the case preparer, the programs
# and the tool's source are all the commit's. Replaces run88.sh, which named 88cadc805 and never ran on this Mac.
#   sh dev/k3-work/mac-haiku/examples-batch/run539.sh        (from the root of the checkout; MODE=all, the default)
#   MODE=tool sh ...      only the tool;   MODE=examples sh ...   only the programs, the tool must exist already
# Outputs: build/mac-haiku/tool539/b/ (the tool, built from the seed, with its text and sources) and
# build/mac-haiku/examples539/run.out (the window's lines and one line per program).
set -u
ROOT=$(pwd)
COMMIT=539cefe6e
MODE=${MODE:-all}
SCR=/private/tmp/claude-501/s/431164140249/scratchpad
EXPORT=$SCR/src539
WORK=$SCR/run539
TOOL=$ROOT/build/mac-haiku/tool539
RUNS=$ROOT/build/mac-haiku/examples539
WINDOW=$ROOT/dev/k3-work/texts/window/window.py

rm -rf "$EXPORT" "$WORK" && mkdir -p "$EXPORT" "$WORK" "$RUNS" || exit 2
git -C "$ROOT" archive "$COMMIT" seed lmx-dev/kernel-3 tools dev/k3-work/examples dev/k3-work/mac/mac_shim.h \
    | tar -x -C "$EXPORT" || { echo "no export of $COMMIT"; exit 2; }
echo "exported $COMMIT to $EXPORT"

if [ "$MODE" != examples ]; then
    # 1. the tool, built from the seed of the export by that commit's tool_from_seed_mac.sh
    rm -rf "$TOOL" && mkdir -p "$TOOL" || exit 2
    python3 -B "$WINDOW" run --jobs 1 --minutes 25 --mib 600 "mac-haiku: tool of kernel $COMMIT from its seed" -- \
        sh -c "cd '$EXPORT' && sh dev/k3-work/examples/tool_from_seed_mac.sh '$TOOL'" > "$RUNS/tool.out" 2>&1 \
        || { echo "the tool step failed; see $RUNS/tool.out"; exit 3; }
    test -x "$TOOL/b/lmx" || { echo "no tool at $TOOL/b/lmx; see $RUNS/tool.out"; exit 3; }
    # the tool reads its own text beside it (lmx.lmx), written by the translation of its own generation into b; the seed's text is not
    # copied (it is the text of the seed's tool, not of b), and tool_from_seed_mac.sh copies none
    test -f "$TOOL/b/lmx.lmx" || { echo "no lmx.lmx beside $TOOL/b/lmx: the translation of b wrote none; see $RUNS/tool.out"; exit 3; }
    mkdir -p "$TOOL/b/sources" && cp -R "$EXPORT/lmx-dev/kernel-3/kernel" "$EXPORT/lmx-dev/kernel-3/tests" "$TOOL/b/sources/" || exit 2
    echo "tool $COMMIT: $(shasum -a 256 "$TOOL/b/lmx" | cut -c1-64) $TOOL/b/lmx"
fi

if [ "$MODE" != tool ]; then
    test -x "$TOOL/b/lmx" && test -f "$TOOL/b/lmx.lmx" || { echo "no tool at $TOOL/b; run MODE=tool first"; exit 3; }
    # 2. every program alone, in two window jobs of at most 57 programs each (one job at a time)
    NAMES=$(ls "$EXPORT/dev/k3-work/examples/programs" | sed -n 's/\.lm2$//p')
    N1=$(echo "$NAMES" | sed -n '1,57p' | tr '\n' ' ')
    N2=$(echo "$NAMES" | sed -n '58,$p' | tr '\n' ' ')
    : > "$RUNS/run.out"
    for part in 1 2; do
        if [ "$part" = 1 ]; then LIST=$N1; else LIST=$N2; fi
        [ -n "$LIST" ] || continue
        python3 -B "$WINDOW" run --jobs 1 --minutes 60 --mib 600 "mac-haiku: examples part $part alone on tool $COMMIT" -- \
            sh -c "cd '$EXPORT' && LMX_TOOL='$TOOL/b' LMX_PROGRAMS='$EXPORT/dev/k3-work/examples/programs' sh dev/k3-work/examples/run_examples.sh '$WORK' $LIST" \
            >> "$RUNS/run.out" 2>&1 || { echo "part $part failed; see $RUNS/run.out"; exit 4; }
    done
    echo "done: $(grep -c . "$RUNS/run.out") lines in $RUNS/run.out"
fi
