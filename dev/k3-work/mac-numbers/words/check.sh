# rows233 and rows234 as they are now (new launch, outputs, says=) on the tool words/build.sh made (build/mac-haiku/words234): no
# generations; then the judge of the words and of the class.
#   sh dev/k3-work/mac-numbers/words/check.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py)
set -e
ROOT=$PWD
mkdir -p "$(dirname "$1")"
mkdir "$1"
D=$(cd "$1" && pwd)
G=$ROOT/build/mac-haiku/words234
mkdir -p "$D/gen/3"
cp "$G/gen/3/lmx" "$G/gen/3/lmx.c" "$G/gen/3/lmx.lmx" "$G/gen/3/lmx.build" "$D/gen/3/"
cp -R "$G/gen/sources" "$D/gen/sources"
cp dev/k3-work/mac-numbers/rows233/tests/* dev/k3-work/mac-numbers/rows234/tests/* "$D/gen/sources/tests/"
cat dev/k3-work/mac-numbers/rows233/ACCEPTANCE-ROWS.tsv dev/k3-work/mac-numbers/rows234/ACCEPTANCE-ROWS.tsv > "$D/t.tsv"
LMX_PACKAGES=$G/tree/lmx-dev/libraries LMX_LIBRARIES=$G/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/out" --table "$D/t.tsv" --jobs 3 > "$D/acc.log" 2>&1 || true
grep -v '| PASS' "$D/acc.log" | grep '| \(FAIL\|REFUSED\|TCC\)' | cut -c1-220 || true
grep -h '=== .*PASS' "$D/acc.log" || echo "no PASS line"
sh tools/lmx_dev/own_judge.sh "$D/out" "$D/t.tsv" 2>&1 | tail -15 || true
