#!/bin/sh
# night225_prep.sh (haiku, 27 Dec 2026): the night on the 225 release, per Opus's message: the root is the archive of commit 1fcb5aa30 (its src/ and
# seed/linux are the 225 kernel's; lmx-dev/kernel-3 at 677f60eed came first); the tool is built from that seed by tools/build_from_seed.sh.
# The check of the build: exit 0 = the seed reproduces itself byte for byte on this root (generation 2 = the seed). Then the night's tool folder
# holds the seed's own files (lmx.c, lmx.lmx, lmx.build) and the tool (generation 2), so the memory self-check compares like with like.
# The scripts are the mended copies of night224 (instrument: ASLR, FATAL; cases: ASLR switch) plus mend_stack.py (the memory section's stack).
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
C=1fcb5aa30
S=/tmp/k3-night225
R=$REPO/dev/k3-work/haiku/night225
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
rm -rf "$S"; mkdir -p "$S/scripts" "$S/tool" "$S/root" "$S/machines" "$S/shims" || exit 2
printf '#!/bin/sh\nexec %s/usr/bin/tcc -B%s/usr/lib/x86_64-linux-gnu/tcc "$@"\n' "$TCC" "$TCC" > "$S/shims/cc" && chmod +x "$S/shims/cc" || exit 2
CC=$S/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
export CC ATOMIC

# 1. the root: the 225 release's sources, from the archive of its commit
cd "$REPO" || exit 2
git -c safe.directory='*' archive "$C" src seed lmx-dev/kernel-3 lmx-dev/libraries tools third_party html | tar -x -C "$S/root" || { echo "archive failed"; exit 2; }
echo "1 root from $C: $(find "$S/root/src" -type f | wc -l) files in src; seed C sha $(sha256sum "$S/root/seed/linux/lmx.c" | cut -c1-12)"

# 2. the scripts: the mended copies of night224, the repository's night.py, the stack patch
cp -r /tmp/k3-night224/scripts/. "$S/scripts/" || { echo "scripts copy failed"; exit 2; }
cp "$REPO/dev/k3-work/haiku/night224/night.py" "$S/scripts/night.py" || exit 2
cp "$R/night225_run.sh" "$S/scripts/night225_run.sh" || exit 2
python3 -B "$R/mend_stack.py" "$S/scripts" || { echo "stack patch failed"; exit 3; }
echo "2 stack patch in the scripts: $(grep -c 'STACK_UNLIMITED' "$S/scripts/cases.py") in cases.py, $(grep -c 'cases.STACK_UNLIMITED' "$S/scripts/instrument.py") in instrument.py"

# 3. the rest of the night's inputs: the gaps library and the alignment table
cp /tmp/k3-night224/gaps.so "$S/gaps.so" && cp /tmp/k3-night224/machines/alignment.tsv "$S/machines/" || { echo "gaps or alignment copy failed"; exit 2; }

# 4. the tool: built from the seed of the release by the project's own check; exit 0 = byte for byte
cd "$S/root" || exit 2
sh tools/build_from_seed.sh seed/linux src "$S/seed-build" > "$S/build.log" 2>&1; brc=$?
echo "3 build_from_seed exit $brc (0 = the seed reproduces itself byte for byte)"
tail -n 4 "$S/build.log" | cut -c1-200
[ "$brc" = 0 ] || { echo "the seed does not reproduce itself: the night does not start"; exit 4; }

# 5. the night's tool folder: generation 2 beside the seed's own files
cp "$S/seed-build/2/lmx" "$S/tool/lmx" && cp "$S/root/seed/linux/lmx.c" "$S/root/seed/linux/lmx.lmx" "$S/root/seed/linux/lmx.build" "$S/tool/" || exit 2
echo "4 tool folder: lmx $(sha256sum "$S/tool/lmx" | cut -c1-12), lmx.c $(sha256sum "$S/tool/lmx.c" | cut -c1-12), lmx.lmx $(sha256sum "$S/tool/lmx.lmx" | cut -c1-12)"

# 6. the plan of the night, as night.py lists it (memory first)
cd "$S/scripts" || exit 2
python3 -B "$S/scripts/night.py" --root "$S/root" --tool "$S/tool/lmx" --gaps "$S/gaps.so" --out "$S/plan-out" --cursor "$S/plan-cursor.json" --plan > "$S/plan.txt" 2>&1; prc=$?
echo "5 plan exit $prc: $(cut -c1-60 "$S/plan.txt" | tr '\n' '|')"
[ "$prc" = 0 ] || { echo "the plan fails"; exit 5; }
echo "prep done $(date '+%H:%M:%S')"
