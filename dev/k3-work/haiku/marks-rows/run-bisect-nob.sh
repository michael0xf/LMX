#!/bin/sh
# run-bisect-nob.sh (haiku, 28 Dec 2026; opus: the bisect of the marks generations failure). The tree is the marks tree with the BASE builder.lm2 restored,
# so only the walk and the interpreter of v4 (and the decl-value literal case) differ from the base. Generations only (no cases): the test is whether
# generation 2 and generation 3 are equal. Runs through room_wsl_q.sh only; log /tmp/k3-coder-fast-haiku-nob/log, last line FAST-DONE.
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/bisect_nob
TOOLDIR=/tmp/k3-opus-tool229b
D=/tmp/k3-haiku-nob
T=$D/tree
rm -rf "$D"
mkdir -p "$T" || exit 2
test -f "$TOOLDIR/lmx" && test -f "$TOOLDIR/lmx.lmx" || { echo "no ready tool folder at $TOOLDIR"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
cd "$T" || exit 2
bash tools/lmx_dev/fast_check_wsl.sh haiku-nob "$T" "$TOOLDIR"
echo "bisect check started $(date '+%H:%M:%S')"
