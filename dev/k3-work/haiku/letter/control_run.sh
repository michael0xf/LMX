#!/bin/sh
# control_run.sh (haiku, 28 December 2026): the control of the LETTER driver on the tool of generation gen5. Two programs of the kernel's own
# tests, with the expectations of their acceptance rows: array_automatic (DIRECT, expected 0) and array_automatic_letter (the same driver
# as make_letter.py appends, expected 77). If the letter control gives 77, the driver returns the program's answer with this tool; a 126
# (the driver's own default) would mean that no answer came back in twenty turns. Runs in the letter tree of letter_run.sh, through the WSL room.
set -u
T=/tmp/k3-haiku-letter-rows/tree
TOOL=/tmp/k3-haiku-fence-gen5/out/b/3/lmx
OUT=/tmp/k3-coder-haiku-letter-control/out
test -f "$T/lmx-dev/kernel-3/tests/array_automatic_letter.lm2" || { echo "no letter tree $T (run letter_run.sh first)"; exit 2; }
test -x "$TOOL" || { echo "no tool $TOOL"; exit 2; }
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list array_automatic array_automatic_letter > "$OUT.log" 2>&1
echo "control exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-200
echo "control done $(date '+%H:%M:%S')"
