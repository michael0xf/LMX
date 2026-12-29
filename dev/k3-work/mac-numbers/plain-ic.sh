# One row on the base232 tree with NO part of mac-numbers: whether a red of a check is the base's. One generation from the final 231 tool.
#   sh dev/k3-work/mac-numbers/plain-ic.sh OUTDIR ROWNAME        (under build/<agent>/, must not exist; from the root, through window.py --jobs 1)
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
FINAL=$ROOT/build/mac/final5
mkdir -p "$T" "$D/1" "$D/gen/3"
git archive c2409cf9d lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
git archive HEAD tests/parser | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$ROOT/dev/k3-work/opus/base232/232.patch")
cp -R "$T/lmx-dev/kernel-3" "$D/sources"
(cd "$D/1" && "$FINAL/3/lmx" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/1/lmx" "$D/1/lmx.c" -lpthread -lm || { echo "generation 1 FAILED"; exit 1; }
cp "$D/1/lmx" "$D/1/lmx.c" "$D/1/lmx.lmx" "$D/1/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
grep -P "^$2\t" dev/k3-work/opus/base232/acceptance_cases-232.tsv > "$D/one.tsv"
LMX_PACKAGES=$T/lmx-dev/libraries LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/one" --table "$D/one.tsv" --jobs 1 > "$D/one.log" 2>&1 || true
cat "$D/one/results.tsv" | cut -c1-240
tail -3 "$D/one/$2/run.err" 2>/dev/null | cut -c1-200
