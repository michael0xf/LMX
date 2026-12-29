# One generation of base232 with the part, for probes of the translator (not a check: a check takes three generations).
#   sh dev/k3-work/mac-numbers/arraytarget/probe-build.sh OUTDIR      (under build/<agent>/, must not exist; from the root, through window.py)
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
FINAL=$ROOT/build/mac/final5
mkdir -p "$T" "$D/1"
git archive c2409cf9d lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$ROOT/dev/k3-work/opus/base232/232.patch")
python3 -B dev/k3-work/mac-numbers/arraytarget/apply.py "$T"
python3 -B dev/k3-work/mac-numbers/arrayreturn/apply.py "$T"
cp -R "$T/lmx-dev/kernel-3" "$D/sources"
(cd "$D/1" && "$FINAL/3/lmx" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/1/lmx" "$D/1/lmx.c" -lpthread -lm || { echo "generation 1 FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/1/run.out" | head -6 | cut -c1-220; grep -m3 error "$D/1/run.err" | cut -c1-220; exit 1; }
echo "generation 1 built"
