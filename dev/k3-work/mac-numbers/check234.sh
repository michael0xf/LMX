# The check of the open Array operand (openoperand) over the joined tree of 232, the slice parts, sliceops, examples' two and sliceoperand:
# three generations from the 230 tool, then the rows these can turn. WITHOUT=1 leaves openoperand out (the base of a red row).
#   sh dev/k3-work/mac-numbers/check234.sh OUTDIR          (OUTDIR under build/<agent>/, must not exist; run from the root of the checkout, through window.py --jobs 2)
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
# examples' parts stand under mine; a snapshot of them, so that a change of theirs during the run is not read
mkdir "$D/examples"
for p in array-deref-operand array-product-depth; do cp -R dev/k3-work/examples/$p "$D/examples/$p"; done
for p in array-deref-operand array-product-depth; do
  python3 -B "$D/examples/$p/apply.py" "$T/lmx-dev/kernel-3/kernel" >> "$D/assemble.log" 2>&1 || { tail -5 "$D/assemble.log"; exit 1; }
  cp "$D/examples/$p"/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
done
python3 -B dev/k3-work/mac-numbers/sliceoperand/apply.py "$T" >> "$D/assemble.log" 2>&1 || { tail -5 "$D/assemble.log"; exit 1; }
if [ -z "${WITHOUT:-}" ]; then
  python3 -B dev/k3-work/mac-numbers/openoperand/apply.py "$T" >> "$D/assemble.log" 2>&1 || { tail -5 "$D/assemble.log"; exit 1; }
fi
# the rows that the joined parts add or turn
cp dev/k3-work/examples/array-mend-231/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
FILES=dev/k3-work/examples/array-mend-231/ROWS.tsv
case " $PARTS " in *" slicestore "*) FILES="$FILES dev/k3-work/mac-numbers/slicestore/ACCEPTANCE-CHANGED.tsv" ;; esac
FILES="$FILES $D/examples/array-deref-operand/ROWS.tsv $D/examples/array-product-depth/ROWS.tsv"
FILES="$FILES dev/k3-work/mac-numbers/sliceoperand/ACCEPTANCE-CHANGED.tsv"
if [ -z "${WITHOUT:-}" ]; then FILES="$FILES dev/k3-work/mac-numbers/openoperand/ACCEPTANCE-CHANGED.tsv"; fi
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
for f in [D / "examples" / e / "ROWS.tsv" for e in ("array-deref-operand", "array-product-depth")] + [pathlib.Path("dev/k3-work/mac-numbers") / p / n for p in ("sliceoperand", "openoperand") for n in ("ACCEPTANCE-ROWS.tsv", "ACCEPTANCE-CHANGED.tsv")]:
    own |= {l.split("\t")[0] for l in f.read_text().splitlines() if not l.startswith("#")}
own |= {"sljit_places", "sljit_call_index", "interpreter_sizes"}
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
