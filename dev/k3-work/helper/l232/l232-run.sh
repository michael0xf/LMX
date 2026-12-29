#!/bin/sh
# l232-run.sh REF (helper, 29 December 2026; opus's order: when 232L is named whole, before all else: the quarantined tool of 232L, the kernel once,
# then the 151 cases that judge a release). NOT run until opus names the ref; REF is the ref that opus names (refs/opus/232L once it is whole).
# Stages: 1. the tree from REF (git archive of lmx-dev, tools, third_party, docs; the vendor libraries linked as in the measures);
#          2. the generations of the tree (tools/lmx_dev/generations_wsl.sh, as in the 232L measure), GENERATIONS EQUAL required;
#          3. the quarantined tool from generation 3 (TinyCC with the row of its lmx.build; quarantine.py at 4096; quarantine_pages.py);
#          4. the kernel translated ONCE by the quarantined tool (LMX_QUARANTINE=1), exit and size;
#          5. the 151 cases of the batch lists (merge 58, instance 11, thread 20, collect 2, the first 60 letters; lists in helper/jk232/cases-*.txt),
#             by the harness of the tree, one case at a time, LMX_QUARANTINE=1, in a copy of the tree's kernel-3 and tools (the harness writes into its checkout).
# Stops at the first failed stage and says which. Results: L/summary.txt and the families' OUT folders under /tmp/k3-coder-helper-l232-*.
set -u
REF=${1:?usage: l232-run.sh REF}
R=/mnt/c/Nyasha_Planet/LMX
L=/tmp/k3-helper-l232
SUM=$L/summary.txt
LISTS=$R/dev/k3-work/helper/jk232
TABLE=$R/dev/k3-work/opus/base232/acceptance_cases-232.tsv
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
H=$R/dev/k3-work/helper/quarantine

rm -rf "$L"
mkdir -p "$L/tree" "$L/g" "$L/q/run" || exit 2
echo "ref: $REF $(git -C "$R" rev-parse --short "$REF" 2>/dev/null)" > "$SUM"

# 1. the tree from the ref
git -C "$R" archive "$REF" lmx-dev tools third_party docs | tar -x -C "$L/tree" || { echo "== stage 1: archive of $REF failed" >> "$SUM"; exit 1; }
V=$L/tree/third_party/lmx_c99_compact/vendor
mkdir -p "$V"
for d in /opt/apps/LMX/third_party/lmx_c99_compact/vendor/*; do [ -e "$V/$(basename "$d")" ] || ln -s "$d" "$V/"; done
echo "stage 1: tree made from $REF" >> "$SUM"

# 2. the generations of the tree
cd "$L/tree" && LMX_GENERATIONS_BOUND=900 LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx timeout 2400 bash tools/lmx_dev/generations_wsl.sh "$L/tree" "$L/g" > "$L/g.log" 2>&1
st=$?
echo "stage 2: generations status $st $(grep -a -o 'GENERATIONS [A-Z]*' "$L/g.log")" >> "$SUM"
grep -a -q 'GENERATIONS EQUAL' "$L/g.log" || { echo "== stage 2: the generations are not equal" >> "$SUM"; exit 1; }
[ -f "$L/g/b/3/lmx.c" ] && [ -f "$L/g/b/3/lmx.lmx" ] && [ -f "$L/g/b/3/lmx.build" ] || { echo "== stage 2: no generation 3 files" >> "$SUM"; exit 1; }

# 3. the quarantined tool from generation 3
GEN=$L/g/b/3
cp "$GEN/lmx.c" "$L/q/lmx.c" || exit 2
TAB=$(printf '\t'); HERE=$L; CHECKOUT=$L/tree; export HERE CHECKOUT TAB ATOMIC
cp "$L/tree/tools/lmx_dev/target_row.sh" "$L/target_row.sh" && . "$L/target_row.sh"
lmx_target "$GEN/lmx.build" "$ATOMIC" || { echo "== stage 3: lmx_target failed" >> "$SUM"; exit 1; }
python3 -I "$H/quarantine.py" "$L/q/lmx.c" "$L/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== stage 3: quarantine failed" >> "$SUM"; exit 1; }
sed -i "s/^#define QUARANTINE_MIN_ 65536U\$/#define QUARANTINE_MIN_ 4096U/" "$L/q/lmx-q.c"
[ "$(grep -c '^#define QUARANTINE_MIN_ 4096U$' "$L/q/lmx-q.c")" = 1 ] || { echo "== stage 3: threshold line not set" >> "$SUM"; exit 1; }
python3 -I "$H/quarantine_pages.py" "$L/q/lmx-q.c" "$L/q/lmx-qp.c" >> "$SUM" 2>&1 || { echo "== stage 3: quarantine_pages failed" >> "$SUM"; exit 1; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$L/q/run/tool" "$L/q/lmx-qp.c" $LIBS ) > "$L/q/build.out" 2>&1
[ -x "$L/q/run/tool" ] || { echo "== stage 3: TinyCC did not build the quarantined tool" >> "$SUM"; tail -n 4 "$L/q/build.out" >> "$SUM"; exit 1; }
cp "$GEN/lmx.lmx" "$L/q/run/tool.lmx" || exit 2
echo "stage 3: quarantined tool built (threshold 4096), lmx.c sha256 $(sha256sum "$GEN/lmx.c" | cut -c1-16)" >> "$SUM"

# 4. the kernel once, by the quarantined tool
K=$L/tree/lmx-dev/kernel-3
cd "$L/q/run" && LMX_QUARANTINE=1 timeout 14400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "stage 4: the kernel by the quarantined tool: exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
[ "$code" -eq 0 ] || { tail -n 3 run.err >> "$SUM"; echo "== stage 4 failed: the cases are not run" >> "$SUM"; cat "$SUM"; exit 1; }

# 5. the 151 cases, one at a time, in a copy of the tree's kernel-3 and tools (the harness writes into its checkout)
C=$L/case-tree
mkdir -p "$C/lmx-dev" "$C/tools" || exit 2
cp -r "$L/tree/lmx-dev/kernel-3" "$C/lmx-dev/" && cp -r "$L/tree/tools/lmx_dev" "$C/tools/" && { [ -d "$L/tree/tools/lm3" ] && cp -r "$L/tree/tools/lm3" "$C/tools/"; } || exit 2
export LMX_LIBRARIES="$L/tree/third_party/lmx_c99_compact/vendor"
export LMX_QUARANTINE=1
STAMP=$(date +%H%M)
for fam in merge instance thread collect letter; do
  list=$LISTS/cases-$fam.txt
  [ -s "$list" ] || { echo "== stage 5: no list $list" >> "$SUM"; continue; }
  out=/tmp/k3-coder-helper-l232-$fam-$STAMP
  n=$(grep -c . "$list")
  echo "== stage 5 $fam: $n cases, out $out" >> "$SUM"
  # shellcheck disable=SC2046
  bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$L/q/run/tool" "$out" --jobs 1 --table "$TABLE" $(cat "$list") > "$L/$fam.log" 2>&1
  echo "== stage 5 $fam: harness exit $? ; results $out/results.tsv" >> "$SUM"
done
echo "== l232 run done" >> "$SUM"
cat "$SUM"
