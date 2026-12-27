#!/bin/sh
# prepare-and-gate.sh (haiku, 27 Dec 2026; opus): the proof that the gate sees a difference. A copy of the 227 tree (WSL-local) gets the
# program stranger_two_catches.lm2 from the join228 worktree and its row from ACCEPTANCE-ROWS.tsv at the end of tools/lmx_dev/acceptance_cases.tsv;
# then gate.sh runs the eight rows (the one of 228 and the seven of 227) with the tool of 227. Expected: stranger_two_catches DIFFER, exit 1.
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/stranger-gate
W=/mnt/c/Nyasha_Planet/worktrees/join228
A=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/texts/alias-typedef/ACCEPTANCE-ROWS.tsv
T=/tmp/k3-haiku-gatetree
rm -rf "$T" && cp -r /tmp/k3-tree-opus-j227c "$T" || { echo "copy of the 227 tree failed"; exit 2; }
test -f "$W/lmx-dev/kernel-3/programs/stranger_two_catches.lm2" || { echo "the program is not in the join228 worktree"; exit 2; }
cp "$W/lmx-dev/kernel-3/programs/stranger_two_catches.lm2" "$T/lmx-dev/kernel-3/programs/" || { echo "program copy failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
if [ "$(tail -c1 "$C" | wc -l)" = 0 ]; then printf '\n' >> "$C"; fi
grep '^stranger_two_catches' "$A" >> "$C" || { echo "row not found in ACCEPTANCE-ROWS.tsv"; exit 2; }
echo "row appended: $(tail -n 1 "$C" | cut -c1-140)"
sh "$S/gate.sh" "$T" /home/mtk/k3-tool /tmp/k3-coder-gate-proof227 "$S/rows-proof.txt"
echo "proof gate exit $?"
