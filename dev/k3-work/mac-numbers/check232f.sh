# The check of the slice parts and sliceops over the joined tree of 232: three generations from the 230 tool, then the rows they can turn: their own, the start
# rows, the rows of slices, of signs and `[*]` over Arrays and of stores into slices (check232e.sh runs every other row with a square).
#   sh dev/k3-work/mac-numbers/check232f.sh OUTDIR          (OUTDIR under build/<agent>/, must not exist; run from the root of the checkout, through window.py --jobs 2)
# PARTS="" runs the joined tree without the slices (the base of a red row). Prints «GENERATIONS 2=3 EQUAL», the red rows and the two PASS lines. Writes under OUTDIR alone.
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
TOOL=$ROOT/build/mac/g230/3
PARTS=${PARTS-"slicefixed sliceflat slicerow slicestore sliceops"}
mkdir -p "$D/sources" "$D/gen/3" "$D/base/3" "$D/vendor"
sh dev/k3-work/mac-numbers/slices232/assemble.sh "$T" $PARTS > "$D/assemble.log" 2>&1 || { tail -5 "$D/assemble.log"; exit 1; }
# the rows that the joined parts add or turn
cp dev/k3-work/examples/array-mend-231/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
FILES=dev/k3-work/examples/array-mend-231/ROWS.tsv
case " $PARTS " in *" slicestore "*) FILES="$FILES dev/k3-work/mac-numbers/slicestore/ACCEPTANCE-CHANGED.tsv" ;; esac
python3 -B - "$T/tools/lmx_dev/acceptance_cases.tsv" $FILES <<'EOF'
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
  (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/$n/lmx" "$D/$n/lmx.c" -lpthread -lm || { echo "generation $n FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/$n/run.out" | head -6 | cut -c1-220; exit 1; }
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$T/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
python3 -B - "$D" $PARTS <<'EOF'
import pathlib, re, sys
D = pathlib.Path(sys.argv[1]); T = D / "tree"; K = D / "sources"
table = (T / "tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines()
own = set()
for p in sys.argv[2:]:
    for n in ("ACCEPTANCE-ROWS.tsv", "ACCEPTANCE-CHANGED.tsv"):
        f = pathlib.Path(f"dev/k3-work/mac-numbers/{p}/{n}")
        if f.is_file():
            own |= {l.split("\t")[0] for l in f.read_text().splitlines()}
pick = []
for r in table:
    p = r.split("\t")
    if len(p) < 4:
        continue
    f = K / "tests" / p[1]
    s = f.read_text(errors="replace") if f.is_file() else ""
    s = re.sub(r"(?m)^\s*#.*$", "", s)
    if p[0] in own or (len(p) > 4 and "start:" in p[4]) or re.search(r"slice|array_op|array_group|broadcast|array_pointer|copy_|interpreter_array|matrix|vector", p[0]) or "[*]" in s or re.search(r"\[[^\[\]\n]*:[^\[\]\n]*\]\s*(:=|\.:|\+=)|\.:", s):
        pick.append(r)
(D / "near.tsv").write_text("\n".join(pick) + "\n")
print("table", len(table), "own", len(own), "chosen", len(pick))
EOF
LMX_PACKAGES=$T/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/near" --table "$D/near.tsv" --jobs 2 > "$D/near.log" 2>&1 || true
grep -h '| \(FAIL\|REFUSED\)' "$D/near.log" | cut -c1-220 || true
grep -h '=== .*PASS' "$D/near.log" || echo "no PASS line"
