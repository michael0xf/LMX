#!/bin/sh
# run_variant.sh NAME FILE ENTRY [SECONDS]: one program through the same pipeline as a case of the acceptance table
# (own_count, prepare_case, the tool, the C compiler, the run; see move-field/alone-215/alone215.sh). The program is copied
# into the 215 root and the generated tests (build only; nothing tracked is touched), and a row is added to that root's table.
# NAME must be new in each call (its folders are not removed); GEN (default build/mac-haiku/k215/gen3) is the generations.
R=/Users/mtk0xf/nyahska_planet/git/LMX
ROOT=$R/build/mac-haiku/k215/root
GEN=${GEN:-$R/build/mac-haiku/k215/gen3}
M=$R/dev/k3-work/mac-haiku/move-field/alone-215
n=$1; f=$2; e=$3; sec=${4:-100}
[ -f "$f" ] || { echo "no program $f"; exit 2; }
cp "$f" "$ROOT/lmx-dev/kernel-3/tests/$n.lm2" && cp "$f" "$GEN/sources/tests/$n.lm2" || exit 2
printf '%s\t%s.lm2\t%s\t0\tvariant (mac-haiku)\n' "$n" "$n" "$e" >> "$ROOT/tools/lmx_dev/acceptance_cases.tsv"
GEN=$GEN sh "$M/alone215.sh" "$n" "$sec"
