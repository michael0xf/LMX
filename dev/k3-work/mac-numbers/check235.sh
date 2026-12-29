# The whole chain of mac-numbers over the final kernel 231 (build/mac/final5, C 4428bd932a7302d9): the five slice parts, sliceops, examples' array-deref-operand and
# array-product-depth, sliceoperand, openoperand, sliceonly. Three generations from the final 231 tool, then the rows these can turn.
#   sh dev/k3-work/mac-numbers/check235.sh OUTDIR          (OUTDIR under build/<agent>/, must not exist; from the root of the checkout, through window.py --jobs 2)
# Prints «GENERATIONS 2=3 EQUAL», the red rows and the PASS line. Reads build/mac/final5, writes under OUTDIR alone.
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
FINAL=$ROOT/build/mac/final5
mkdir -p "$T/lmx-dev" "$D/sources" "$D/gen/3" "$D/base/3" "$D/vendor" "$D/examples"
git archive be5e0b91d tools/lmx_dev lmx-dev/libraries third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
git archive HEAD tests/parser | tar -x -C "$T"
cp dev/k3-work/opus/base231/acceptance_cases-231.tsv "$T/tools/lmx_dev/acceptance_cases.tsv"
cp -R "$FINAL/sources" "$T/lmx-dev/kernel-3"
for p in slicefixed sliceflat slicerow slicestore sliceops; do python3 -B dev/k3-work/mac-numbers/$p/apply.py "$T" >> "$D/assemble.log" 2>&1 || { echo "$p does not lay"; tail -3 "$D/assemble.log"; exit 1; }; done
for p in array-deref-operand array-product-depth; do
  cp -R dev/k3-work/examples/$p "$D/examples/$p"
  python3 -B "$D/examples/$p/apply.py" "$T/lmx-dev/kernel-3/kernel" >> "$D/assemble.log" 2>&1 || { echo "$p does not lay"; tail -3 "$D/assemble.log"; exit 1; }
  cp "$D/examples/$p"/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
done
for p in sliceoperand openoperand sliceonly; do python3 -B dev/k3-work/mac-numbers/$p/apply.py "$T" >> "$D/assemble.log" 2>&1 || { echo "$p does not lay"; tail -3 "$D/assemble.log"; exit 1; }; done
cp dev/k3-work/examples/array-mend-231/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
M=dev/k3-work/mac-numbers
python3 -B - "$T/tools/lmx_dev/acceptance_cases.tsv" dev/k3-work/examples/array-mend-231/ROWS.tsv $M/slicestore/ACCEPTANCE-CHANGED.tsv "$D/examples/array-deref-operand/ROWS.tsv" "$D/examples/array-product-depth/ROWS.tsv" $M/sliceoperand/ACCEPTANCE-CHANGED.tsv $M/openoperand/ACCEPTANCE-CHANGED.tsv <<'EOF'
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
cp "$FINAL/3/lmx" "$FINAL/3/lmx.c" "$FINAL/3/lmx.lmx" "$FINAL/3/lmx.build" "$D/base/3/"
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
python3 -B - "$D" <<'EOF'
import pathlib, re, sys
D = pathlib.Path(sys.argv[1]); T = D / "tree"; K = D / "sources"
table = (T / "tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines()
M = pathlib.Path("dev/k3-work/mac-numbers")
files = [M / p / n for p in ("slicefixed", "sliceflat", "slicerow", "slicestore", "sliceops", "sliceoperand", "openoperand", "sliceonly") for n in ("ACCEPTANCE-ROWS.tsv", "ACCEPTANCE-CHANGED.tsv")]
files += [D / "examples" / e / "ROWS.tsv" for e in ("array-deref-operand", "array-product-depth")]
own = {l.split("\t")[0] for f in files if f.is_file() for l in f.read_text().splitlines() if not l.startswith("#")}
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
print("table", len(table), "own", len(own), "chosen", len(pick), "missing", len(own - {r.split("\t")[0] for r in table}))
EOF
LMX_PACKAGES=$T/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/near" --table "$D/near.tsv" --jobs 2 > "$D/near.log" 2>&1 || true
grep -v '| PASS' "$D/near.log" | grep '| \(FAIL\|REFUSED\|TCC\)' | cut -c1-240 || true
grep -h '=== .*PASS' "$D/near.log" || echo "no PASS line"
