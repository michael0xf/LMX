#!/bin/sh
# l232n-run.sh REF GEN GEN_LOG (helper, 29 December 2026; opus's order: the last tree of 232 is REF = refs/opus/232N; its tool is generation 3 of opus's
# jm232 build (GEN = /tmp/k3-coder-fast-jm232/generations/b/3), taken only when GEN_LOG says GENERATIONS EQUAL; no generations are made here).
# Then, one place (this run): 1. the tree from REF (git archive of lmx-dev, tools, third_party, docs; vendor linked as in the measures);
#  2. GEN and GEN_LOG checked; 3. the quarantined tool from GEN (TinyCC with the row of its lmx.build, quarantine.py at 4096, quarantine_pages.py);
#  4. the kernel translated ONCE by the quarantined tool (LMX_QUARANTINE=1), exit must be 0; 5. the 151 cases of the batch lists (merge 58, instance 11,
#  thread 20, collect 2, the first 60 letters; helper/jk232/cases-*.txt), one case at a time, LMX_QUARANTINE=1, in a copy of the tree's kernel-3 and tools.
# Each family's OUT folder is RUNDIR-<family> (RUNDIR under /tmp/k3-coder-, as the harness requires). A case's verdict is in its OUT/<case>/result.tsv
# when the case ends (the harness writes results.tsv only at the end); a monitor watches those files for red verdicts (anything but PASS).
set -u
REF=${1:?usage: l232n-run.sh REF GEN GEN_LOG RUNDIR}
GEN=${2:?GEN}
GEN_LOG=${3:?GEN_LOG}
RUNDIR=${4:?RUNDIR under /tmp/k3-coder-}
case "$RUNDIR" in /tmp/k3-coder-*) ;; *) echo "RUNDIR must be under /tmp/k3-coder-" >&2; exit 2;; esac
R=/mnt/c/Nyasha_Planet/LMX
L=/tmp/k3-helper-l232n
SUM=$L/summary.txt
LISTS=$R/dev/k3-work/helper/jk232
TABLE=$R/dev/k3-work/opus/base232/acceptance_cases-232.tsv
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
H=$R/dev/k3-work/helper/quarantine

rm -rf "$L"
mkdir -p "$L/tree" "$L/q/run" || exit 2
echo "ref: $REF $(git -C "$R" rev-parse --short "$REF" 2>/dev/null)" > "$SUM"

# 1. the tree from the ref
git -C "$R" archive "$REF" lmx-dev tools third_party docs | tar -x -C "$L/tree" || { echo "== stage 1: archive of $REF failed" >> "$SUM"; exit 1; }
V=$L/tree/third_party/lmx_c99_compact/vendor
mkdir -p "$V"
for d in /opt/apps/LMX/third_party/lmx_c99_compact/vendor/*; do [ -e "$V/$(basename "$d")" ] || ln -s "$d" "$V/"; done
echo "stage 1: tree made from $REF" >> "$SUM"

# 2. the generation of opus: its files and its log's verdict
[ -f "$GEN/lmx.c" ] && [ -f "$GEN/lmx.lmx" ] && [ -f "$GEN/lmx.build" ] && [ -x "$GEN/lmx" ] || { echo "== stage 2: generation 3 files not all there in $GEN" >> "$SUM"; exit 1; }
grep -a -q 'GENERATIONS EQUAL' "$GEN_LOG" || { echo "== stage 2: $GEN_LOG does not say GENERATIONS EQUAL" >> "$SUM"; exit 1; }
echo "stage 2: generation 3 of jm232 taken; lmx.c sha256 $(sha256sum "$GEN/lmx.c" | cut -c1-16); its log says GENERATIONS EQUAL" >> "$SUM"

# 3. the quarantined tool from generation 3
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
echo "stage 3: quarantined tool built (threshold 4096)" >> "$SUM"

# 4. the kernel once, by the quarantined tool
K=$L/tree/lmx-dev/kernel-3
cd "$L/q/run" && LMX_QUARANTINE=1 timeout 14400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "stage 4: the kernel by the quarantined tool: exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
[ "$code" -eq 0 ] || { tail -n 3 run.err >> "$SUM"; echo "== stage 4 RED: the kernel did not translate; the 151 cases are not run" >> "$SUM"; cat "$SUM"; exit 1; }

# 5. the 151 cases, one at a time, in a copy of the tree's kernel-3 and tools (the harness writes into its checkout)
C=$L/case-tree
mkdir -p "$C/lmx-dev" "$C/tools" || exit 2
cp -r "$L/tree/lmx-dev/kernel-3" "$C/lmx-dev/" && cp -r "$L/tree/tools/lmx_dev" "$C/tools/" || exit 2
[ -d "$L/tree/tools/lm3" ] && cp -r "$L/tree/tools/lm3" "$C/tools/"
export LMX_LIBRARIES="$L/tree/third_party/lmx_c99_compact/vendor"
export LMX_QUARANTINE=1
red=0
for fam in merge instance thread collect letter; do
  list=$LISTS/cases-$fam.txt
  [ -s "$list" ] || { echo "== stage 5 $fam: no list $list" >> "$SUM"; red=1; continue; }
  out=$RUNDIR-$fam
  [ -e "$out" ] && { echo "== stage 5 $fam: out exists, not run: $out" >> "$SUM"; red=1; continue; }
  echo "== stage 5 $fam: $(grep -c . "$list") cases, out $out" >> "$SUM"
  # shellcheck disable=SC2046
  bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$L/q/run/tool" "$out" --jobs 1 --table "$TABLE" $(cat "$list") > "$L/$fam.log" 2>&1
  hc=$?
  echo "== stage 5 $fam: harness exit $hc; PASS $(awk -F'\t' '$2 == "PASS"' "$out/results.tsv" 2>/dev/null | wc -l) of $(grep -vc '^#' "$out/results.tsv" 2>/dev/null)" >> "$SUM"
  [ "$hc" -eq 0 ] || red=1
done
echo "== l232n run done; red=$red" >> "$SUM"
cat "$SUM"
exit $red
