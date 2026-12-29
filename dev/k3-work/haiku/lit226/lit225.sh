#!/bin/sh
# lit225.sh (haiku, 27 December 2026): the literal mend (apply_literal226.py) over the 225 base (commit 677f60eed), as the README of lit226 asks.
#   1. the base: the archive of 677f60eed (the parts the build and the rows need), in /tmp/k3-lit225/tree;
#   2. the layout of the unpatched flat kernel must equal the committed src/ (checked; the README of src says so);
#   3. the mend on the flat walk.lm2 (anchors must be unique, the second run changes nothing);
#   4. the mended kernel laid out by component (layout_src.sh);
#   5. the generation check: tools/build_from_seed.sh rebuilds the tool twice from the mended sources (exit 0 = generation 2 = 3);
#   6. the rows of ROWS.tsv on both roads: with the mended tool, and with the 225 tool of the books (before).
# Everything is in /tmp/k3-lit225 (WSL). Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
BASE=677f60eed
REPO=/mnt/c/Nyasha_Planet/LMX
L=/tmp/k3-lit225
T=$L/tree
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
rm -rf "$L"; mkdir -p "$T" "$L/shims" || exit 2
# a compiler wrapper for the project's TinyCC 0.9.27 (the one the checks use), as the build and the rows name it in CC
printf '#!/bin/sh\nexec %s/usr/bin/tcc -B%s/usr/lib/x86_64-linux-gnu/tcc "$@"\n' "$TCC" "$TCC" > "$L/shims/cc" && chmod +x "$L/shims/cc" || exit 2
CC=$L/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
export CC ATOMIC
echo "start $(date '+%H:%M:%S') base $BASE"

# 1. the base
cd "$REPO" || exit 2
git -c safe.directory='*' archive "$BASE" src lmx-dev/kernel-3 lmx-dev/libraries tools seed third_party | tar -x -C "$T" || { echo "archive failed"; exit 2; }
echo "1 archive ok: $(ls "$T" | tr '\n' ' ')"

# 2. the layout of the unpatched kernel against the committed src/ (README.md of src is not laid out, so it is left out of the diff)
sh "$T/tools/layout_src.sh" "$T/lmx-dev/kernel-3" "$L/layout-base" > "$L/layout-base.out" 2>&1 || { echo "2 layout of the base failed: $(cat "$L/layout-base.out" | head -n 3)"; exit 3; }
if diff -r -x README.md "$L/layout-base" "$T/src" > "$L/layout-base.diff" 2>&1; then
    echo "2 layout of the base = committed src: SAME"
else
    echo "2 layout of the base DIFFERS from committed src: $(wc -l < "$L/layout-base.diff") diff lines (see $L/layout-base.diff)"
fi

# 3. the mend on the flat walk.lm2
python3 -I -B "$REPO/dev/k3-work/haiku/lit226/apply_literal226.py" "$T" > "$L/mend.out" 2>&1; mrc=$?
echo "3 mend exit $mrc: $(tr '\n' ' ' < "$L/mend.out" | cut -c1-200)"
[ "$mrc" = 0 ] || { echo "mend refused (anchors): the literal patch does not apply over 225"; exit 4; }
python3 -I -B "$REPO/dev/k3-work/haiku/lit226/apply_literal226.py" "$T" > "$L/mend2.out" 2>&1; echo "3 second run: $(tr '\n' ' ' < "$L/mend2.out" | cut -c1-120)"
git -C "$REPO" show "$BASE:lmx-dev/kernel-3/kernel/walk.lm2" > "$L/walk-base.lm2" || exit 2
echo "3 walk.lm2 lines changed by the mend: $(diff "$L/walk-base.lm2" "$T/lmx-dev/kernel-3/kernel/walk.lm2" | grep -c '^[<>]')"

# 4. the mended kernel laid out
sh "$T/tools/layout_src.sh" "$T/lmx-dev/kernel-3" "$L/layout-mended" > "$L/layout-mended.out" 2>&1 || { echo "4 layout of the mended kernel failed"; exit 5; }
echo "4 mended layout: $(find "$L/layout-mended" -type f | wc -l) files"

# 5. the generation check: the sources rebuild the tool twice; exit 0 when generation 2 = 3
cd "$T" || exit 2
sh tools/build_from_seed.sh seed/linux "$L/layout-mended" "$L/gen" > "$L/build.log" 2>&1; brc=$?
echo "5 build_from_seed exit $brc (0 = the mended sources reproduce themselves: generation 2 = 3)"
tail -n 4 "$L/build.log" | cut -c1-200
if [ ! -x "$L/gen/2/lmx" ]; then echo "5 no tool at $L/gen/2/lmx: the rows cannot run"; exit 6; fi

# 6. the rows on both roads: the mended tool, then the 225 tool of the books (before)
cd "$REPO" || exit 2
TOOL=$L/gen/2/lmx python3 -B dev/k3-work/haiku/lit226/lit_probe.py dev/k3-work/haiku/lit226/ROWS.tsv > "$L/rows-mended.log" 2>&1
echo "6 mended rows: $(tail -n 1 "$L/rows-mended.log")"
TOOL=/tmp/k3-haiku-225-tool/lmx python3 -B dev/k3-work/haiku/lit226/lit_probe.py dev/k3-work/haiku/lit226/ROWS.tsv > "$L/rows-225.log" 2>&1
echo "6 225 rows (before): $(tail -n 1 "$L/rows-225.log")"
echo "--- mended rows:"
grep ' | ' "$L/rows-mended.log" | cut -c1-200
echo "--- 225 rows:"
grep ' | ' "$L/rows-225.log" | cut -c1-200
echo "done $(date '+%H:%M:%S')"
