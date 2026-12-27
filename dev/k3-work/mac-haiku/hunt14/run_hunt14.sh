#!/bin/sh
# run_hunt14.sh TOOL (mac-haiku, 26 December 2026): minimize the eight library paths with code 14 (the rows of KERNEL-STATUS.md), one after another.
set -u
TOOL=$1
M="python3 -B dev/k3-work/mac-haiku/hunt14/minimize_fn14.py"
$M 'FxProfileRange\range' "$TOOL"
$M 'FxSeqConcat\concat' "$TOOL"
$M 'FxStdJoin\join' "$TOOL"
$M 'FxTextJoin\join' "$TOOL"
$M 'FxStdCycle\cycle' "$TOOL"
$M 'FxTextCycle\cycle' "$TOOL"
$M 'FxTextPad\padLeft' "$TOOL"
$M 'FxTextPad\padRight' "$TOOL"
echo "hunt minimization done"
