#!/bin/sh
# run_all.sh [--apply] TREE   (haiku, 28 December 2026): the fence of `#` for kernel 231, the scripts in their order:
#   kernel   apply_fence_kernel4.py   the reader and the scanner (kernel-3/kernel/reader.lm2, scan.lm2)
#   printer  apply_printer_fence.py   the writer (kernel-3/kernel/printer.lm2)
#   tests    apply_fence.py           the sources with a raw comment of `*` (.lm2 and .lmx in the folders given): to `#`
#   samples  convert_draft.py         Astra's parser draft (lmx-dev/redesign/astra/parser_stream_samples.pending.json)
#   js       apply_js_fence.py        the JavaScript reader (lmx-dev/js-parser/lexer.mjs and its tests)
# TREE is a checkout root (it holds lmx-dev/...). Dry run by default; with --apply every step writes its files.
# The tests step takes the folders of the sources of the repository: give them after TREE/ as the usage of apply_fence.py says.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
APPLY=""
if [ "${1:-}" = "--apply" ]; then APPLY="--apply"; shift; fi
TREE=${1:?usage: run_all.sh [--apply] TREE}
echo "== kernel"; python3 -I -B "$HERE/apply_fence_kernel4.py" $APPLY "$TREE" || exit $?
echo "== printer"; python3 -I -B "$HERE/apply_printer_fence.py" $APPLY "$TREE" || exit $?
echo "== tests"; python3 -I -B "$HERE/apply_fence.py" $APPLY "$TREE/lmx-dev/kernel-3/tests" || exit $?
echo "== samples"; python3 -I -B "$HERE/convert_draft.py" $APPLY "$TREE/lmx-dev/redesign/astra/parser_stream_samples.pending.json" || exit $?
echo "== js"; python3 -I -B "$HERE/apply_js_fence.py" $APPLY "$TREE" || exit $?
echo "run_all done ($([ -n "$APPLY" ] && echo applied || echo dry run))"
