#!/bin/bash
# run-db20.sh (haiku, 24 December 2026): the 26 probes of sonnet's table on main's kernel at db20e96fc with the kernel and test files of sonnet's
# folder at db20e96fc overlaid (kernel/layout.lm2, kernel/walk.lm2; tests/piece_call.lm2, iterate_square.lm2, refused_iterate_line.lm2,
# refused_iterate_seven.lm2). The first generation is the shared translator (COMMIT 1df1a8fcc); product 2 (build folder b/3 of the generation
# script, the first product that translates with the overlaid kernel) runs the probes. Nothing is removed; the folders are new under /tmp.
# Inputs: the two archives of db20e96fc made by the caller (db20-tools.tar, sonnet-db20.tar) in the scratch folder, the probes of this folder.
set -u
T=/tmp/k3-haiku-tree-db20b
G=/tmp/k3-haiku-gen-db20b
OUTRUN=/tmp/k3-coder-haiku-sonnet-db20b
ARC=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/db20
PROBES=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/sonnet-table
test ! -e "$T" || { echo "the tree is there: $T"; exit 2; }
mkdir -p "$T" "$ARC/sonnet" || exit 2
tar -x -C "$T" -f "$ARC/db20-tools.tar" || exit 2
tar -x -C "$ARC/sonnet" -f "$ARC/sonnet-db20.tar" || exit 2
SK="$ARC/sonnet/dev/k3-work/sonnet/kernel-3"
for f in layout walk; do cp "$SK/kernel/$f.lm2" "$T/lmx-dev/kernel-3/kernel/$f.lm2" || exit 2; done
for f in piece_call iterate_square refused_iterate_line refused_iterate_seven; do cp "$SK/tests/$f.lm2" "$T/lmx-dev/kernel-3/tests/$f.lm2" || exit 2; done
cp "$PROBES"/plain_*.lm2 "$PROBES"/recv_*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
printf 'base=db20e96fc\noverlay=sonnet kernel-3 files of db20e96fc (layout, walk; piece_call, iterate_square, refused_iterate_line, refused_iterate_seven)\n' > "$T/.k3-work"
echo "tree ready: kernel $(ls "$T/lmx-dev/kernel-3/kernel" | wc -l) files, tests $(ls "$T/lmx-dev/kernel-3/tests" | wc -l)"
echo "== generations (the shared translator as the first generation)"
LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx LMX_GENERATIONS_BOUND=1800 sh "$T/tools/lmx_dev/generations_wsl.sh" "$T" "$G" > "$G.log" 2>&1
echo "generations exit $?"
grep -E "GENERATIONS|EQUAL|differ|verdict" "$G.log" | tail -n 8 | cut -c1-180
test -x "$G/b/3/lmx" || { echo "no product 2 at b/3"; exit 3; }
echo "== the 26 probes with product 2"
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$G/b/3/lmx" "$OUTRUN" --jobs 2 --table "$PROBES/probes_sonnet.tsv" > "$OUTRUN.log" 2>&1
echo "acceptance exit $?"
grep -E "PASS|FAIL|REFUSED|===" "$OUTRUN.log" | tail -n 40 | cut -c1-180
