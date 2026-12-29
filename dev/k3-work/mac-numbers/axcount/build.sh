# The counting tool of the axes: the joined tree of 232 (opus/base232 over c2409cf9d) with the line of count.py, two generations from the final 231 tool.
# The second generation is the counting tool; its own build writes the lines of the kernel's own places to OUTDIR/kernel.log.
#   sh dev/k3-work/mac-numbers/axcount/build.sh OUTDIR        (under build/<agent>/, must not exist; from the root of the checkout, through window.py)
# Leaves OUTDIR/gen/3/lmx and OUTDIR/gen/sources (what mac_acceptance.sh takes), OUTDIR/tree.
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
FINAL=$ROOT/build/mac/final5
mkdir -p "$T" "$D/base/3" "$D/gen/3"
git archive c2409cf9d lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev tests/parser docs/spec/patterns third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$ROOT/dev/k3-work/opus/base232/232.patch")
cp dev/k3-work/opus/base232/acceptance_cases-232.tsv "$T/tools/lmx_dev/acceptance_cases.tsv"
python3 -B dev/k3-work/mac-numbers/axcount/count.py "$T/lmx-dev/kernel-3/kernel"
cp -R "$T/lmx-dev/kernel-3" "$D/sources"
cp "$FINAL/3/lmx" "$FINAL/3/lmx.c" "$FINAL/3/lmx.lmx" "$FINAL/3/lmx.build" "$D/base/3/"
for n in 1 2; do
  mkdir -p "$D/$n"
  if [ $n = 1 ]; then tool=$D/base/3/lmx; else tool=$D/1/lmx; fi
  (cd "$D/$n" && LMX_AXES_LOG=$D/kernel.log "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/$n/lmx" "$D/$n/lmx.c" -lpthread -lm || { echo "generation $n FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/$n/run.out" | head -6 | cut -c1-220; grep -m3 error "$D/$n/run.err" | cut -c1-220; exit 1; }
  echo "generation $n built"
done
cp "$D/2/lmx" "$D/2/lmx.c" "$D/2/lmx.lmx" "$D/2/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
echo "kernel's own places: $([ -f "$D/kernel.log" ] && wc -l < "$D/kernel.log" || echo 0)"
