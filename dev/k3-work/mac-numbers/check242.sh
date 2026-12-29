# 234: the parts of mac-numbers over opus's joined tree (base234/234cm over d17032612): shapewords (mac-haiku), ptrwords, listlinks,
# sourcecount, onestep and their rows (rows234); three generations from mac's 233M tool, then the rows and the neighbours. mac-haiku
# runs it, mac-numbers judges.
#   sh dev/k3-work/mac-numbers/check242.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py)
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
FINAL=$ROOT/build/mac/t233m
W=$ROOT/dev/k3-work
mkdir -p "$T" "$D/gen/3" "$D/base/3" "$D/vendor"
git archive d17032612 lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
git archive HEAD tests/parser | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$W/opus/base234/234cm-over-d17032612.patch")
python3 -B "$W/mac-haiku/shapewords/apply_text.py" "$T/lmx-dev/kernel-3" --write > "$D/assemble.log" 2>&1 || { echo "shapewords does not lay"; tail -3 "$D/assemble.log"; exit 1; }
for p in ptrwords listlinks sourcecount onestep; do python3 -B "$W/mac-numbers/$p/apply.py" "$T" >> "$D/assemble.log" 2>&1 || { echo "$p does not lay"; tail -3 "$D/assemble.log"; exit 1; }; done
python3 -B "$W/mac-numbers/rows234/apply.py" "$T" >> "$D/assemble.log" 2>&1
cp -R "$T/lmx-dev/kernel-3" "$D/sources"
cp "$FINAL/3/lmx" "$FINAL/3/lmx.c" "$FINAL/3/lmx.lmx" "$FINAL/3/lmx.build" "$D/base/3/"
for n in 1 2 3; do
  mkdir -p "$D/$n"
  if [ $n = 1 ]; then tool=$D/base/3/lmx; else tool=$D/$((n-1))/lmx; fi
  (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/$n/lmx" "$D/$n/lmx.c" -lpthread -lm || { echo "generation $n FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/$n/run.err" | head -8; exit 1; }
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$T/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
python3 -B - "$D" "$W" <<'PYEOF'
import pathlib, re, sys
D, W = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); T = D / "tree"; K = D / "sources"
table = (T / "tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines()
own = {line.split("\t")[0] for line in (W / "mac-numbers/rows234/ACCEPTANCE-ROWS.tsv").read_text().splitlines()} | {"refused_rows_g", "debug_slice"}
pick = []
for r in table:
    p = r.split("\t")
    if len(p) < 4:
        continue
    f = K / "tests" / p[1]
    s = f.read_text(errors="replace") if f.is_file() else ""
    s = re.sub(r"(?m)^\s*#.*$", "", s)
    if (p[0] in own or re.search(r"matrix|vector|array_op|array_address|array_pointer|array_axes|slice|merge|copy", p[0])
            or re.search(r"\]\s*\[[^\]]*\]\s*[A-Za-z_]", s) or re.search(r"(?<![\w\\])(merge|copy)\(", s)):
        pick.append(r)
(D / "near.tsv").write_text("\n".join(pick) + "\n")
print("table", len(table), "own", len(own), "chosen", len(pick))
PYEOF
LMX_PACKAGES=$T/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/near" --table "$D/near.tsv" --jobs 3 > "$D/near.log" 2>&1 || true
grep -v '| PASS' "$D/near.log" | grep '| \(FAIL\|REFUSED\|TCC\)' | cut -c1-200 || true
grep -h '=== .*PASS' "$D/near.log" || echo "no PASS line"
