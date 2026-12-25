#!/bin/sh
# dev/k3-work/mac-haiku/sljit/run_step.sh (mac-haiku, 25 December 2026): one step of the silent limits of tests/sljit_emit.lm2,
# run as ONE job of the window (--jobs 1), from the root of the checkout:
#   python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 15 --mib 300 "mac-haiku: sljit limits <step>" -- \
#       sh dev/k3-work/mac-haiku/sljit/run_step.sh tool <export> <tool folder>            (the tool, once)
#       sh dev/k3-work/mac-haiku/sljit/run_step.sh rows <step> <export> <tool folder>     (the rows of the cases, per step)
# tool: the commit's own tool_from_seed_mac.sh, run in the export (the folder is made here, not there already).
# rows: the export's kernel and tests are laid beside the tool as its sources (the tests with the step's sljit_emit.lm2), the cases
# of cases/ are copied beside sljit_emit.lm2, and the rows (ROWS.tsv) run by rows_tool.sh of the export. The tool's own product takes
# only kernel/ (recipe.lm2: components: kernel), so a change of tests/sljit_emit.lm2 reaches a case through its sources, not the tool.
# Output: build/mac-haiku/sljit-run/rows-<step>.tsv and build-<step>.out (under build/mac-haiku/, never in the checkout's source folders).
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
MODE=${1:?tool or rows}
CASES=$ROOT/dev/k3-work/mac-haiku/sljit/cases
ROWS=$ROOT/dev/k3-work/mac-haiku/sljit/ROWS.tsv
RUNS=$ROOT/build/mac-haiku/sljit-run
mkdir -p "$RUNS" || exit 2
case "$MODE" in
tool)
    EXP=${2:?export folder}
    TOOL=${3:?tool folder}
    case "$TOOL" in "$ROOT"/build/mac-haiku/*) ;; *) echo "the tool folder must be under build/mac-haiku/"; exit 2 ;; esac
    if [ ! -x "$TOOL/b/lmx" ]; then
        rm -rf "$TOOL" || exit 2
        ( cd "$EXP" && sh dev/k3-work/examples/tool_from_seed_mac.sh "$TOOL" ) > "$RUNS/build-$(basename "$TOOL").out" 2>&1 \
            || { echo "the tool failed; see $RUNS/build-$(basename "$TOOL").out"; exit 3; }
        rm -rf "$TOOL/seed" "$TOOL/cut" "$TOOL/whole" "$TOOL/a"
    fi
    test -x "$TOOL/b/lmx" && test -f "$TOOL/b/lmx.lmx" && test -f "$TOOL/b/lmx.build" || { echo "no tool in $TOOL/b"; exit 3; }
    sha=$(shasum -a 256 "$TOOL/b/lmx") || exit 2
    echo "tool ${sha%% *} at $TOOL/b/lmx"
    ;;
rows)
    STEP=${2:?step}
    EXP=${3:?export folder}
    TOOL=${4:?tool folder}
    OUT=$RUNS/rows-$STEP.tsv
    test -x "$TOOL/b/lmx" || { echo "no tool at $TOOL/b"; exit 3; }
    # the sources of the tool for this step: the export's kernel and tests (sljit_emit.lm2 as the export holds it now)
    rm -rf "$TOOL/b/sources/kernel" "$TOOL/b/sources/tests" || exit 2
    mkdir -p "$TOOL/b/sources" || exit 2
    cp -R "$EXP/lmx-dev/kernel-3/kernel" "$EXP/lmx-dev/kernel-3/tests" "$TOOL/b/sources/" || exit 2
    # EMIT (optional) is the file that stands as sljit_emit.lm2 for this run: the export's own by default; the commit's for the baseline
    EMIT=${EMIT:-$EXP/lmx-dev/kernel-3/tests/sljit_emit.lm2}
    cp "$EMIT" "$TOOL/b/sources/tests/sljit_emit.lm2" || exit 2
    cp "$CASES"/*.lm2 "$TOOL/b/sources/tests/" || exit 2
    echo "sljit_emit.lm2 of the step $STEP (from $EMIT): $(shasum -a 256 "$TOOL/b/sources/tests/sljit_emit.lm2" | cut -c1-16)"
    ( cd "$EXP" && sh dev/k3-work/mac-haiku/acceptance/rows_tool.sh "$TOOL/b" "$ROWS" "$OUT" ) > "$RUNS/rows-$STEP.log" 2>&1
    echo "rows of $STEP: exit $? ; $OUT"
    cat "$OUT"
    ;;
*)
    echo "mode is tool or rows"; exit 2 ;;
esac
