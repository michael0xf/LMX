# The two things opus asks for 234 (2 January): the words of my refusal letters and the number of an `import:` with no source. The seed's
# tool, then three generations of the 234 tree (kernel 233 = 034847e3d, base234/234dm) with importrule, then the letters of words/tests
# (expected 999, so that each case keeps what it said) and every `import` row of the table.
#   sh dev/k3-work/mac-numbers/words/build.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py)
set -e
ROOT=$PWD
mkdir -p "$(dirname "$1")"
mkdir "$1"
D=$(cd "$1" && pwd)
W=$ROOT/dev/k3-work
mkdir -p "$D/tree" "$D/seed" "$D/vendor" "$D/gen/3" "$D/1" "$D/2" "$D/3"
git archive 034847e3d lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree"
(cd "$D/tree" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$W/opus/base234/234dm-over-d17032612.patch")
python3 -B "$W/mac-numbers/importrule/apply.py" "$D/tree"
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
cp "$W"/mac-numbers/words/tests/*.lm2 "$D/gen/sources/tests/"
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$D/tree/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
python3 -B - "$D" "$W" <<'PYEOF'
import pathlib, sys
D, W = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
table = [l.split("\t") for l in (D / "tree/tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines() if l.count("\t") >= 3]
rows = [l.split("\t") for l in (W / "mac-numbers/words/letters.tsv").read_text().splitlines()]
rows = [r for r in rows if r[0] != "sc_import_no_source_l"]
for r in table:
    if r[0].startswith(("import_", "sc_import_")) or r[0].endswith("_import"):
        if r[0].startswith("sc_import_no_source"):
            r = r[:3] + ["refused:11 import takes at least one source"] + r[4:]
        rows.append(r)
(D / "t.tsv").write_text("".join("\t".join(r) + "\n" for r in rows))
print("rows", len(rows))
PYEOF
LMX_PACKAGES=$D/tree/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old LMX_KEEP=1 sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/out" --table "$D/t.tsv" --jobs 3 > "$D/acc.log" 2>&1 || true
echo "---- words of the letters"
while IFS="$(printf '\t')" read -r name file entry expected note; do
  c=$D/out/$name
  case $expected in
    999) printf '== %s: %s\n' "$name" "$(grep "^$name " "$D/acc.log" | sed 's/^[^|]*| //' | cut -c1-60)"
         printf '   err: %s\n' "$(head -c 300 "$c/run.err" 2>/dev/null | tr '\n' ' ')"
         printf '   out: %s\n' "$(head -c 300 "$c/run.out" 2>/dev/null | tr '\n' ' ')" ;;
  esac
done < "$D/t.tsv"
echo "---- the other rows"
grep '| \(PASS\|FAIL\|REFUSED\|TCC\)' "$D/acc.log" | grep -i "import" | cut -c1-200
grep -h '=== .*PASS' "$D/acc.log" || echo "no PASS line"
