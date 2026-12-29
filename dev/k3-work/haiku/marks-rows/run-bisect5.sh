#!/bin/sh
# run-bisect5.sh (haiku, 28 Dec 2026; opus: the bisect again with walk version 5 (the structure refusal of the := branch added to the declaration branch),
# the builder of the base, no cases: generations only). Runs through room_wsl_q.sh only; log /tmp/k3-coder-fast-haiku-nob5/log, last line FAST-DONE.
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/bisect5
TOOLDIR=/tmp/k3-opus-tool229b
D=/tmp/k3-haiku-nob5
T=$D/tree
rm -rf "$D" /tmp/k3-coder-fast-haiku-nob5
mkdir -p "$T" || exit 2
test -f "$TOOLDIR/lmx" && test -f "$TOOLDIR/lmx.lmx" || { echo "no ready tool folder at $TOOLDIR"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
cd "$T" || exit 2
bash tools/lmx_dev/fast_check_wsl.sh haiku-nob5 "$T" "$TOOLDIR"
echo "bisect5 check started $(date '+%H:%M:%S')"
