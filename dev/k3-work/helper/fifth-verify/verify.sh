#!/bin/sh
# verify.sh (helper, 28 December 2026; fifth's request): apply_room.py (fifth's release folder) over refs/opus/graph4 in a tree made by git archive;
# then three generations from the released tool through generations_wsl.sh with LMX_GENERATIONS_BOUND=900; then the rows whose names contain memory,
# ownership, name, join, arrays, collect, repair or thread, with fifth's tool b/3. Nothing in the code is changed beyond apply_room.py. Through room_wsl_q.sh.
# ARCHIVE is the tar of git archive refs/opus/graph4 lmx-dev tools third_party docs. (/opt/apps/LMX/vendor does not exist here: third_party comes from the archive.)
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-fifth-verify/tree
OUT=/tmp/k3-coder-helper-fifth-verify
# the tool for the rows is generation b/3 of this run (built from the patched tree), not a foreign tool
: "${ARCHIVE:?set ARCHIVE to the tar of git archive refs/opus/graph4 lmx-dev tools third_party docs}"
rm -rf /tmp/k3-helper-fifth-verify "$OUT"
mkdir -p "$T" "$OUT" || exit 2
tar -x -f "$ARCHIVE" -C "$T" || exit 2
mkdir -p "$T/third_party/lmx_c99_compact" || exit 2
[ -e "$T/third_party/lmx_c99_compact/vendor" ] || ln -s /opt/apps/LMX/third_party/lmx_c99_compact/vendor "$T/third_party/lmx_c99_compact/vendor" || exit 2
cd "$T" || exit 2
echo "== apply_room.py (fifth's release folder) over graph4"
python3 -I "$REPO/dev/k3-work/fifth/release/apply_room.py" "$T/lmx-dev/kernel-3/kernel" || { echo "apply_room.py failed: exit $?"; exit 2; }
echo "== generations: three runs from the released tool, LMX_GENERATIONS_BOUND=900"
LMX_GENERATIONS_BOUND=900 sh tools/lmx_dev/generations_wsl.sh "$T" "$OUT/gen"
echo "generations exit $?"
echo "== verdict"
cat "$OUT/gen/verdict.txt" 2>/dev/null
echo "== rows: names with memory, ownership, name, join, arrays, collect, repair or thread; tool b/3"
awk -F'\t' 'NF>=4 && $1 !~ /^#/ && $1 ~ /(memory|ownership|name|join|arrays|collect|repair|thread)/' tools/lmx_dev/acceptance_cases.tsv > "$OUT/rows.tsv"
echo "rows selected: $(wc -l < "$OUT/rows.tsv")"
if [ ! -x "$OUT/gen/b/3/lmx" ]; then
    echo "generation b/3 is missing in $OUT/gen: no rows run"
    ls -R "$OUT/gen" 2>/dev/null | head -n 40
    exit 3
fi
B3="$OUT/gen/b/3/lmx"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$B3" "$OUT/acc" --jobs 1 --table "$OUT/rows.tsv"
echo "acceptance exit $?"
echo "== results"
cat "$OUT/acc/results.tsv" 2>/dev/null
echo "== red rows (not PASS), verbatim"
grep -v -e 'PASS$' -e '^#' "$OUT/acc/results.tsv" 2>/dev/null
echo "== done"
