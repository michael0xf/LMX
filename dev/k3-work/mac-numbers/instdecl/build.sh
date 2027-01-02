#!/bin/sh
# The parts of mac-numbers over opus's tree of 234 (base234/234in over main): openaxis, rowwords, rulewins and instdecl; three generations
# from a tool of the 234 tree (START: a folder with lmx, lmx.lmx, lmx.build; by default mac-opus's build/texts/r234in/gen/3, copied).
#   sh dev/k3-work/mac-numbers/instdecl/build.sh OUTDIR          (under build/<agent>/, must not exist; from the root, through window.py)
# OUTDIR/gen is the folder that mac_acceptance.sh and probe.sh take; OUTDIR/near.tsv the rows that go the interpreter's road or make an
# Array of Structures.
set -e
ROOT=$PWD
START=${START:-$ROOT/build/texts/r234in/gen/3}
mkdir -p "$(dirname "$1")"
mkdir "$1"
D=$(cd "$1" && pwd)
W=$ROOT/dev/k3-work
mkdir -p "$D/tree" "$D/start" "$D/gen/3" "$D/1" "$D/2" "$D/3"
git archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev tests/parser third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree"
(cd "$D/tree" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --exclude='docs/*' "$W/opus/base234/234in-over-main.patch")
for part in openaxis rowwords rulewins instdecl; do python3 -B "$W/mac-numbers/$part/apply.py" "$D/tree"; done
cp -R "$D/tree/lmx-dev/kernel-3" "$D/sources"
cp "$START/lmx" "$START/lmx.lmx" "$START/lmx.build" "$D/start/"
tool=$D/start/lmx
for n in 1 2 3; do
  (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err) && clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$D/$n/lmx" "$D/$n/lmx.c" -lpthread -lm || { echo "generation $n FAILED"; grep -v "bytes taken\|is walked\|another kernel\|kernel of the graph" "$D/$n/run.err" | head -8; exit 1; }
  tool=$D/$n/lmx
  echo "generation $n made"
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/"
cp -R "$D/sources" "$D/gen/sources"
python3 -B - "$D" <<'PYEOF'
import pathlib, re, sys
D = pathlib.Path(sys.argv[1])
table = (D / "tree/tools/lmx_dev/acceptance_cases.tsv").read_text().splitlines()
K = D / "sources/tests"
pick = []
for r in table:
    p = r.split("\t")
    if r.startswith("#") or len(p) < 4:
        continue
    f = K / p[1]
    s = f.read_text(errors="replace") if f.is_file() else ""
    if ("letter" in p[0] or "interp" in p[0] or p[3].startswith("126") or "sys.interpreter" in s or re.search(r"\bpost:\s*$", s, re.M)
            or re.search(r":[\[\]0-9]*\[[0-9]*\][A-Z]", s)):
        pick.append(r)
(D / "near.tsv").write_text("\n".join(pick) + "\n")
print("table", len(table), "chosen", len(pick))
PYEOF
