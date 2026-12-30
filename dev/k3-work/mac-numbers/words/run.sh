# The words of my refusal letters on the new launch (opus, 29 December): the programs of words/tests (migrate.pl over rows233 and rows234)
# by a tool of the 234 tree that mac-haiku built (build/mac-haiku/g234, read only); the expected exit is 999 so that every case keeps its
# run.out and run.err.
#   sh dev/k3-work/mac-numbers/words/run.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py)
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
mkdir -p "$D/gen" "$D/tree" "$D/vendor"
git archive d17032612 lmx-dev/libraries third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree"
cp -R build/mac-haiku/g234/3 "$D/gen/3"
cp -R build/mac-haiku/g234/sources "$D/gen/sources"
cp dev/k3-work/mac-numbers/words/tests/*.lm2 "$D/gen/sources/tests/"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$D/tree/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
LMX_PACKAGES=$D/tree/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old LMX_KEEP=1 sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/out" --table dev/k3-work/mac-numbers/words/letters.tsv --jobs 3 > "$D/acc.log" 2>&1 || true
while IFS="$(printf '\t')" read -r name rest; do
  c=$D/out/$name
  printf '== %s: %s\n' "$name" "$(grep "^$name " "$D/acc.log" | sed 's/^[^|]*| //' | cut -c1-60)"
  printf '   err: %s\n' "$(head -c 300 "$c/run.err" 2>/dev/null | tr '\n' ' ')"
  printf '   out: %s\n' "$(head -c 300 "$c/run.out" 2>/dev/null | tr '\n' ' ')"
done < dev/k3-work/mac-numbers/words/letters.tsv
