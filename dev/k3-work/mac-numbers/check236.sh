# The order of axes (232, opus, 29 December): base232 (opus/base232 over c2409cf9d) with arrayreturn and inputaxes, three generations from
# the final 231 tool, then the part's rows and the neighbours: rows whose file writes several axes, a pointer to an Array or an Array result.
#   sh dev/k3-work/mac-numbers/check236.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py --jobs 2)
# Prints «GENERATIONS 2=3 EQUAL», the red rows, the PASS line and the lines of the interpreter probe (its row is red on purpose: it keeps run.out).
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
FINAL=$ROOT/build/mac/final5
mkdir -p "$T" "$D/gen/3" "$D/base/3" "$D/vendor"
git archive c2409cf9d lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
git archive HEAD tests/parser | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$ROOT/dev/k3-work/opus/base232/232.patch")
cp dev/k3-work/opus/base232/acceptance_cases-232.tsv "$T/tools/lmx_dev/acceptance_cases.tsv"
for p in arrayreturn inputaxes; do python3 -B dev/k3-work/mac-numbers/$p/apply.py "$T" >> "$D/assemble.log" 2>&1 || { echo "$p does not lay"; tail -3 "$D/assemble.log"; exit 1; }; done
cp dev/k3-work/mac-numbers/inputaxes/probes/i_axes.lm2 "$T/lmx-dev/kernel-3/tests/"
printf 'array_axes_probe\ti_axes.lm2\tAxesProbe\\run\t0\tred on purpose: one line a place in run.out\n' >> "$T/tools/lmx_dev/acceptance_cases.tsv"
cp -R "$T/lmx-dev/kernel-3" "$D/sources"
cp "$FINAL/3/lmx" "$FINAL/3/lmx.c" "$FINAL/3/lmx.lmx" "$FINAL/3/lmx.build" "$D/base/3/"
for n in 1 2 3; do
  mkdir -p "$D/$n"
  if [ $n = 1 ]; then tool=$D/base/3/lmx; else tool=$D/$((n-1))/lmx; fi
  (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/$n/lmx" "$D/$n/lmx.c" -lpthread -lm || { echo "generation $n FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/$n/run.out" | head -6 | cut -c1-220; grep -m3 error "$D/$n/run.err" | cut -c1-220; exit 1; }
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$T/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
python3 -B - "$D" <<'PYEOF'
import pathlib, re, sys
D = pathlib.Path(sys.argv[1]); T = D / "tree"; K = D / "sources"
table = (T / "tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines()
M = pathlib.Path("dev/k3-work/mac-numbers")
own = {l.split("\t")[0] for f in (M / "inputaxes/ACCEPTANCE-ROWS.tsv",) for l in f.read_text().splitlines() if l and not l.startswith("#")}
own |= {"array_axes_probe"}
pick = []
for r in table:
    p = r.split("\t")
    if len(p) < 4:
        continue
    f = K / "tests" / p[1]
    s = f.read_text(errors="replace") if f.is_file() else ""
    s = re.sub(r"(?m)^\s*#.*$", "", s)
    if p[0] in own or re.search(r"matrix|vector|array_op|array_address|array_pointer|deref", p[0]) or re.search(r"\]\s*\[[^\]]*\]\s*[A-Za-z_]", s) or ":@[" in s or re.search(r"return: @?\[", s):
        pick.append(r)
(D / "near.tsv").write_text("\n".join(pick) + "\n")
print("table", len(table), "own", len(own), "chosen", len(pick), "missing", len(own - {r.split("\t")[0] for r in table}))
PYEOF
LMX_PACKAGES=$T/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/near" --table "$D/near.tsv" --jobs 2 > "$D/near.log" 2>&1 || true
grep -v '| PASS' "$D/near.log" | grep '| \(FAIL\|REFUSED\|TCC\)' | cut -c1-240 || true
grep -h '=== .*PASS' "$D/near.log" || echo "no PASS line"
cat "$D/near/array_axes_probe/run.out" 2>/dev/null
