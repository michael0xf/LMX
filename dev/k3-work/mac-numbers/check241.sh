# 234 (check241): as check240 with onestep, without linkrows (not in 234) and with the interpreter rows kept as the table has them; was: the joint check over 233M (opus) from the 233M tool of mac: shapewords, ptrwords, listlinks, sourcecount, the rows (opus, 29 December: «your mends over it»): 233D already holds rowstore and pointerpath; over it ptrwords
# (mac-numbers) and shapewords (mac-haiku, where it lays), three generations from mac's 232N tool; then the rows of the delivered parts and
# the neighbours. The expectations of mac-haiku's rows are put into the forms the acceptance knows (abort, refused:11); words from the runs.
#   sh dev/k3-work/mac-numbers/check238.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py)
set -e
ROOT=$PWD
mkdir "$1"
D=$(cd "$1" && pwd)
T=$D/tree
FINAL=$ROOT/build/mac/t233m
W=$ROOT/dev/k3-work
mkdir -p "$T" "$D/gen/3" "$D/base/3" "$D/vendor"
git archive 7a222fa51 lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$T"
git archive HEAD tests/parser | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$W/opus/base233/233M-over-7a222fa51.patch")
python3 -B "$W/mac-haiku/shapewords/apply_text.py" "$T/lmx-dev/kernel-3" --write >> "$D/assemble.log" 2>&1 || echo "shapewords does not lay: left out"
for p in ptrwords listlinks sourcecount onestep; do python3 -B "$W/mac-numbers/$p/apply.py" "$T" >> "$D/assemble.log" 2>&1 || { echo "$p does not lay"; tail -3 "$D/assemble.log"; exit 1; }; done
python3 -B - "$T" "$W" <<'PYEOF'
import pathlib, sys
T, W = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
tests = T / "lmx-dev/kernel-3/tests"
table = T / "tools/lmx_dev/acceptance_cases.tsv"
rows = []
for part, prefix in (("rowstore", "rs_"), ("grouping", "gr_"), ("axeswords", "aw_"), ("rowrefs", "rr_"), ("pointerpath", "pp_"), ("pathbelow", "pb_")):
    base = W / "mac-haiku" / part
    for line in (base / "ROWS.tsv").read_text().splitlines():
        c = line.split("\t")
        if len(c) < 4 or line.startswith("#") or c[0] == "name":
            continue
        name, file, entry, expected = c[0], c[1], c[2], c[3]
        src = base / file
        if not src.is_file():
            print("no program", part, file)
            continue
        new = prefix + name
        (tests / (new + ".lm2")).write_text(src.read_text())
        if expected == "abort:134":
            expected = "abort"
        if expected == "refused":
            expected = "0" if name.endswith("_interp") else "126" if name.endswith("_letter") else "refused:11"
        rows.append("\t".join([new, new + ".lm2", entry, expected, part]))
for line in (W / "mac-haiku/assignrefs/cases.tsv").read_text().splitlines():
    c = line.split("\t")
    if len(c) < 4 or line.startswith("#"):
        continue
    name, file, entry, expected = c[0], c[1], c[2], c[3]
    src = W / "mac-haiku/assignrefs" / file
    if not src.is_file():
        print("no program assignrefs", file)
        continue
    new = "as_" + name
    (tests / (new + ".lm2")).write_text(src.read_text())
    if expected.startswith("refused"):
        expected = "126" if "_letter_" in name else "refused:11"
    rows.append("\t".join([new, new + ".lm2", entry, expected, "assignrefs"]))
for line in (W / "mac-haiku/sources-count/ROWS.tsv").read_text().splitlines():
    c = line.split("\t")
    if len(c) < 4 or line.startswith("#"):
        continue
    name, file, entry, expected = c[0], c[1], c[2], c[3]
    src = W / "mac-haiku/sources-count/programs" / file
    if not src.is_file():
        src = W / "mac-haiku/sources-count" / file
    if not src.is_file():
        print("no program sources-count", file)
        continue
    new = "sc_" + name
    (tests / (new + ".lm2")).write_text(src.read_text())
    if expected == "refused":
        expected = "126" if name.endswith("_l") else "refused:11"
    rows.append("\t".join([new, new + ".lm2", entry, expected, "sources-count"]))
# the new words of the 232 rows that shapewords turns (mac-haiku): the row of the name is replaced
words = {}
for line in (W / "mac-haiku/inputaxes/ACCEPTANCE-ROWS-words.tsv").read_text().splitlines():
    c = line.split("\t")
    if len(c) >= 4 and c[3].startswith("refused") and not c[0].endswith("_interp"):
        words[c[0]] = c
kept = []
for line in table.read_text().rstrip("\n").split("\n"):
    name = line.split("\t")[0]
    kept.append("\t".join(words[name]) if name in words else line)
table.write_text("\n".join(kept) + "\n")
print("rows with new words", sum(1 for line in kept if line.split("\t")[0] in words))
extra = W / "mac-haiku/inputaxes/tests/array_axes_pointer_result_dyn_letter.lm2"
(tests / "array_axes_pointer_result_dyn_letter.lm2").write_text(extra.read_text())
rows.append("array_axes_pointer_result_dyn_letter\tarray_axes_pointer_result_dyn_letter.lm2\t-\t61\ta pointer result with an open axis by a letter")
(tests / "i_axes.lm2").write_text((W / "mac-numbers/inputaxes/probes/i_axes.lm2").read_text())
rows.append("array_axes_probe\ti_axes.lm2\tAxesProbe\\run\t0\tred on purpose: one line a place in run.out")
table.write_text(table.read_text().rstrip("\n") + "\n" + "\n".join(rows) + "\n")
(T.parent / "own.txt").write_text("\n".join(r.split("\t")[0] for r in rows) + "\n")
print("own rows", len(rows))
PYEOF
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
own = set((D / "own.txt").read_text().split())
pick = []
for r in table:
    p = r.split("\t")
    if len(p) < 4:
        continue
    f = K / "tests" / p[1]
    s = f.read_text(errors="replace") if f.is_file() else ""
    s = re.sub(r"(?m)^\s*#.*$", "", s)
    if p[0] in own or re.search(r"matrix|vector|array_op|array_address|array_pointer|array_axes|slice", p[0]) or re.search(r"\]\s*\[[^\]]*\]\s*[A-Za-z_]", s):
        pick.append(r)
(D / "near.tsv").write_text("\n".join(pick) + "\n")
print("table", len(table), "own", len(own), "chosen", len(pick))
PYEOF
LMX_PACKAGES=$T/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/near" --table "$D/near.tsv" --jobs 2 > "$D/near.log" 2>&1 || true
grep -v '| PASS' "$D/near.log" | grep '| \(FAIL\|REFUSED\|TCC\)' | cut -c1-200 || true
grep -h '=== .*PASS' "$D/near.log" || echo "no PASS line"
cat "$D/near/array_axes_probe/run.out" 2>/dev/null
