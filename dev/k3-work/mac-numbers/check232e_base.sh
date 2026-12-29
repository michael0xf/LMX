# The base of a red row of check232e: the joined tree of 232 WITHOUT the slice parts, three generations, then only the rows named.
#   sh dev/k3-work/mac-numbers/check232e_base.sh OUTDIR ROW...          (OUTDIR under build/<agent>/, must not exist; through window.py --jobs 2)
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
shift
T=$D/tree
TOOL=$ROOT/build/mac/g230/3
mkdir -p "$D/sources" "$D/gen/3" "$D/base/3" "$D/vendor"
sh dev/k3-work/mac-numbers/slices232/assemble.sh "$T" > "$D/assemble.log" 2>&1 || { tail -5 "$D/assemble.log"; exit 1; }
cp dev/k3-work/examples/array-mend-231/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
python3 -B - "$T/tools/lmx_dev/acceptance_cases.tsv" dev/k3-work/examples/array-mend-231/ROWS.tsv <<'EOF'
import pathlib, sys
table = pathlib.Path(sys.argv[1])
lines = table.read_text().splitlines()
for f in sys.argv[2:]:
    rows = [l for l in pathlib.Path(f).read_text().splitlines() if l and not l.startswith("#")]
    names = {r.split("\t")[0] for r in rows}
    lines = [l for l in lines if l.split("\t")[0] not in names] + rows
table.write_text("\n".join(lines) + "\n")
EOF
cp -R "$T"/lmx-dev/kernel-3/. "$D/sources/"
cp "$TOOL/lmx" "$TOOL/lmx.c" "$TOOL/lmx.lmx" "$TOOL/lmx.build" "$D/base/3/"
for n in 1 2 3; do
  mkdir -p "$D/$n"
  if [ $n = 1 ]; then tool=$D/base/3/lmx; else tool=$D/$((n-1))/lmx; fi
  (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/$n/lmx" "$D/$n/lmx.c" -lpthread -lm || { echo "generation $n FAILED"; exit 1; }
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$T/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
python3 -B - "$T/tools/lmx_dev/acceptance_cases.tsv" "$D/base.tsv" "$@" <<'EOF'
import pathlib, sys
rows = [r for r in pathlib.Path(sys.argv[1]).read_text().splitlines() if r.split("\t")[0] in sys.argv[3:]]
pathlib.Path(sys.argv[2]).write_text("\n".join(rows) + "\n")
print("base rows", len(rows))
EOF
LMX_PACKAGES=$T/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/base-rows" --table "$D/base.tsv" --jobs 2 > "$D/base-rows.log" 2>&1 || true
grep -h '| \(PASS\|FAIL\|REFUSED\)' "$D/base-rows.log" | cut -c1-220 || true
grep -h '=== .*PASS' "$D/base-rows.log" || echo "no PASS line"
