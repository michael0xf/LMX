#!/bin/sh
# useroperator_run.sh (haiku, 28 December 2026): one run for the coder. The program
# dev/k3-work/coder/kernel-3/programs/useroperator_01_binary.lm2 (it registers an operator and uses it) on the tool
# /tmp/k3-coder-os3/gens/tool-gcc/lmx with the tree /tmp/k3-coder-os3/tree. The tree is read only: it is copied, the program and
# the row go to the copy. Through room_wsl.sh (ROOM_WHO=haiku).
set -u
SRC=/tmp/k3-coder-os3/tree
TOOL=/tmp/k3-coder-os3/gens/tool-gcc/lmx
T=/tmp/k3-haiku-useroperator/tree
OUT=/tmp/k3-coder-haiku-useroperator/out
PROG=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/coder/kernel-3/programs/useroperator_01_binary.lm2
test -x "$TOOL" || { echo "no tool $TOOL"; exit 2; }
test -f "$SRC/tools/lmx_dev/acceptance_cases.tsv" || { echo "no tree $SRC"; exit 2; }
test -f "$PROG" || { echo "no program $PROG"; exit 2; }
rm -rf /tmp/k3-haiku-useroperator
mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || exit 2
cp "$PROG" "$T/lmx-dev/kernel-3/tests/haiku_useroperator_01_binary.lm2" || exit 2
printf 'haiku_useroperator_01_binary\thaiku_useroperator_01_binary.lm2\tProbe\\run\t0\tcoder request: the words of the refusal and the exit only\n' >> "$T/tools/lmx_dev/acceptance_cases.tsv" || exit 2
mkdir -p "$(dirname "$OUT")" || exit 2
rm -rf "$OUT" "$OUT.log"
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list haiku_useroperator_01_binary > "$OUT.log" 2>&1
echo "useroperator exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-300
echo "--- log tail"
tail -n 12 "$OUT.log" | cut -c1-300
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "useroperator done $(date '+%H:%M:%S')"
