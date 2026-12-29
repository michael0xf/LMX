# The rows of rows233 on kernel 233 alone, by the tool mac already built (build/mac/t233m): no generations.
#   sh dev/k3-work/mac-numbers/rows233/run.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py)
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
mkdir -p "$D/gen/3" "$D/tree" "$D/vendor"
git archive d17032612 lmx-dev/libraries third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree"
cp build/mac/t233m/3/lmx build/mac/t233m/3/lmx.c build/mac/t233m/3/lmx.lmx build/mac/t233m/3/lmx.build "$D/gen/3/"
cp -R build/mac/t233m/sources "$D/gen/sources"
cp dev/k3-work/mac-numbers/rows233/tests/*.lm2 "$D/gen/sources/tests/"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$D/tree/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
LMX_PACKAGES=$D/tree/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/out" --table dev/k3-work/mac-numbers/rows233/ACCEPTANCE-ROWS.tsv --jobs 3 > "$D/acc.log" 2>&1 || true
grep -v '| PASS' "$D/acc.log" | grep '| \(FAIL\|REFUSED\|TCC\)' | cut -c1-200 || true
grep -h '=== .*PASS' "$D/acc.log" || echo "no PASS line"
