# The parts of mac-numbers over opus's last tree of 234 (base234/234hn over main): openaxis, rowwords and rulewins; every row that asks
# 15 is run too, with the rows given for them;
# three generations from the seed's tool, then those rows and the neighbours (Arrays, slices, merge, copy, every row of rows233/rows234).
#   sh dev/k3-work/mac-numbers/rowwords/build.sh OUTDIR [ROWSDIR]     (ROWSDIR: ACCEPTANCE-ROWS.tsv and tests/; OUTDIR under build/<agent>/,
# must not exist; from the root, through window.py)
set -e
ROOT=$PWD
ROWS=${2:-}
mkdir -p "$(dirname "$1")"
mkdir "$1"
D=$(cd "$1" && pwd)
W=$ROOT/dev/k3-work
mkdir -p "$D/tree" "$D/seed" "$D/vendor" "$D/gen/3" "$D/1" "$D/2" "$D/3"
git archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev tests/parser third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree"
(cd "$D/tree" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$W/opus/base234/234hn-over-main.patch")
python3 -B "$W/mac-numbers/openaxis/apply.py" "$D/tree"
python3 -B "$W/mac-numbers/rowwords/apply.py" "$D/tree"
python3 -B "$W/mac-numbers/rulewins/apply.py" "$D/tree"
[ -z "$ROWS" ] || python3 -B - "$D/tree" "$ROWS" <<'PYEOF'
import pathlib, shutil, sys
tree, rows = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
shutil.copytree(rows / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
new = {l.split("\t")[0]: l for l in (rows / "ACCEPTANCE-ROWS.tsv").read_text().splitlines() if l and not l.startswith("#")}
kept = [new.pop(l.split("\t")[0], l) for l in table.read_text().rstrip("\n").split("\n")]
table.write_text("\n".join(kept + list(new.values())) + "\n")
PYEOF
cp -R "$D/tree/lmx-dev/kernel-3" "$D/sources"
build() {  # <the C> <the binary>; the shim is for a C with no `mac:` branch (an older seed)
    if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$1"; then clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$2" "$1" -lpthread -lm
    else clang -std=gnu99 -O1 -w -D_GNU_SOURCE -include "$W/mac/mac_shim.h" -o "$2" "$1" -lpthread -lm; fi
}
cp seed/linux/lmx.c seed/linux/lmx.lmx seed/linux/lmx.build "$D/seed/"
build "$D/seed/lmx.c" "$D/seed/lmx"
tool=$D/seed/lmx
for n in 1 2 3; do
  (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && build "$D/$n/lmx.c" "$D/$n/lmx" || { echo "generation $n FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/$n/run.err" | head -8; exit 1; }
  tool=$D/$n/lmx
  echo "generation $n made"
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$D/tree/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
python3 -B - "$D" "$W" "$ROWS" <<'PYEOF'
import pathlib, re, sys
D, W, rows = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
table = (D / "tree/tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines()
K = D / "sources/tests"
own = {"array_strides_formal", "array_formal_open_index"}
for f in [str(W / "mac-numbers/rows233/ACCEPTANCE-ROWS.tsv"), str(W / "mac-numbers/rows234/ACCEPTANCE-ROWS.tsv")] + ([rows + "/ACCEPTANCE-ROWS.tsv"] if rows else []):
    own |= {l.split("\t")[0] for l in pathlib.Path(f).read_text().splitlines() if l and not l.startswith("#")}
pick = []
for r in table:
    p = r.split("\t")
    if len(p) < 4:
        continue
    f = K / p[1]
    s = re.sub(r"(?m)^\s*#.*$", "", f.read_text(errors="replace") if f.is_file() else "")
    if (p[0] in own or p[3].startswith("refused:15") or re.search(r"matrix|vector|array|slice|merge|copy", p[0]) or re.search(r"\]\s*\[[^\]]*\]\s*[A-Za-z_@]", s)
            or re.search(r":\[[^\]]*\][^\n]*\[", s)):
        pick.append(r)
(D / "near.tsv").write_text("\n".join(pick) + "\n")
print("table", len(table), "own", len(own), "chosen", len(pick))
PYEOF
LMX_PACKAGES=$D/tree/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/near" --table "$D/near.tsv" --jobs 3 > "$D/near.log" 2>&1 || true
grep -v '| PASS' "$D/near.log" | grep '| \(FAIL\|REFUSED\|TCC\)' | cut -c1-220 || true
grep -h '=== .*PASS' "$D/near.log" || echo "no PASS line"
sh tools/lmx_dev/own_judge.sh "$D/near" "$D/near.tsv" 2>&1 | tail -8 || true
# opus: which rows that asked 15 answer 11 now, and with what words (each is then changed by the book, one by one)
echo "---- rows of 15 that answer 11"
awk -F'\t' '$4 ~ /^refused:15/ { print $1 }' "$D/near.tsv" | while read -r name; do
  if grep -q "^$name .*exit 11, expected a refusal 15" "$D/near.log"; then
    printf '%s: %s\n' "$name" "$(grep -v 'bytes taken\|is walked\|another kernel\|kernel of the graph\|^warning\|^$' "$D/near/$name/tool.out" 2>/dev/null | head -1 | cut -c1-200)"
  fi
done
