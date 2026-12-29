#!/bin/sh
# run-marks-check.sh (haiku, 28 Dec 2026; opus: the order of proof for the marks: the generations equal, then the seven rows, mrk_gives and s3215/01a).
# Tree: the scratch copy of join229 with apply_marks.py applied (scratchpad uncalled/marks_run), copied to WSL /tmp/k3-haiku-marks-check/tree.
# The ready tool of 229 translates the changed sources (generation 1), the three generations are built, then the named cases run. It detaches itself:
# log /tmp/k3-coder-fast-haiku-marks/log, last line FAST-DONE. Runs through room_wsl_q.sh only.
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/marks_run
TOOLDIR=/tmp/k3-opus-tool229b
D=/tmp/k3-haiku-marks-check
T=$D/tree
rm -rf "$D" /tmp/k3-coder-fast-haiku-marks
mkdir -p "$T" || exit 2
test -f "$TOOLDIR/lmx" && test -f "$TOOLDIR/lmx.lmx" || { echo "no ready tool folder at $TOOLDIR"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
cd "$T" || exit 2
# the bound of one run of the tool: 900 s under the present load (opus, 28 December; generations_wsl.sh reads LMX_GENERATIONS_BOUND, default 300)
export LMX_GENERATIONS_BOUND=900
bash tools/lmx_dev/fast_check_wsl.sh haiku-marks "$T" "$TOOLDIR" decl_s3215 decl_gives mrk_double mrk_char mrk_text mrk_hex mrk_neg mrk_store mrk_at mrk_gives
echo "marks check started $(date '+%H:%M:%S')"
