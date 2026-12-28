# The neighbours of bareindex: every entry_, probe_, bare_ and array_ row of the table of 230, both roads (opus, 28 December): three generations, then their own rows, the start rows and a sample of the neighbours.
#   sh dev/k3-work/mac-numbers/check231f.sh OUTDIR          (OUTDIR under build/<agent>/, must not exist; run from the root of the checkout, through window.py --jobs 2)
# Prints «GENERATIONS 2=3 EQUAL», the red rows and the PASS line. Writes under OUTDIR alone.
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
BASE=be5e0b91d
PARTS="arrvalue blockstep bareindex"
TOOL=$ROOT/build/mac/g230/3
mkdir -p "$T" "$D/sources" "$D/gen/3" "$D/base/3" "$D/vendor"
git archive $BASE lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
for p in $PARTS; do python3 -B dev/k3-work/mac-numbers/$p/apply.py "$T" >/dev/null; done
cp -R "$T"/lmx-dev/kernel-3/. "$D/sources/"
cp "$TOOL/lmx" "$TOOL/lmx.c" "$TOOL/lmx.lmx" "$TOOL/lmx.build" "$D/base/3/"
python3 -B - "$D" $PARTS <<'EOF'
import pathlib, random, re, sys
D = pathlib.Path(sys.argv[1]); T = D / "tree"; K = D / "sources"
table = (T / "tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines()
own = [l.split("\t")[0] for p in sys.argv[2:] for l in pathlib.Path(f"dev/k3-work/mac-numbers/{p}/ACCEPTANCE-ROWS.tsv").read_text().splitlines()]
mine = [r for r in table if r.split("\t")[0] in own]
# the rows that bareindex turns (opus, 28 December): the changed expectations, by name
for c in (pathlib.Path(f"dev/k3-work/mac-numbers/{p}/ACCEPTANCE-CHANGED.tsv") for p in sys.argv[2:]):
    if c.is_file():
        new = {l.split("\t")[0]: l for l in c.read_text().splitlines()}
        table = [new.get(r.split("\t")[0], r) for r in table]
        mine = [new.get(r.split("\t")[0], r) for r in mine]
pick = mine + [r for r in table if r.split("\t")[0] not in own and re.match(r"(entry_|probe_|bare_|array_)", r.split("\t")[0])]
(D / "near.tsv").write_text("\n".join(pick) + "\n")
print("table", len(table), "own", len(mine), "chosen", len(pick))
EOF
for n in 1 2 3; do
  mkdir -p "$D/$n"
  if [ $n = 1 ]; then tool=$D/base/3/lmx; else tool=$D/$((n-1))/lmx; fi
  (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/$n/lmx" "$D/$n/lmx.c" -lpthread -lm || { echo "generation $n FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/$n/run.out" | head -4 | cut -c1-200; exit 1; }
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$T/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
LMX_PACKAGES=$T/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/near" --table "$D/near.tsv" --jobs 3 > "$D/near.log" 2>&1 || true
grep -h '| \(FAIL\|REFUSED\)' "$D/near.log" | cut -c1-200 || true
grep -h '=== .*PASS' "$D/near.log"
