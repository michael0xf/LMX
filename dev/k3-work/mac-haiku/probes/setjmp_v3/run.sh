#!/bin/sh
# dev/k3-work/mac-haiku/probes/setjmp_v3/run.sh (mac-haiku, 23 December 2026, for haiku's probe of setjmp): setjmp_v3.lm2 on the Mac the
# way examples' run_examples.sh runs a program: prepare_case with the entry Case\run, the tool translates, TinyCC builds with mac_shim.h,
# the program runs with the same environment. It prints three lines: the translation exit, the build exit, and the run exit, which is the
# value of Case\run (42 is expected: the jump landed, and Holder\reached := 1 did not run).
#   sh dev/k3-work/mac-haiku/probes/setjmp_v3/run.sh <tool folder with lmx and sources> <work folder, outside the checkout>
set -u
ROOT=$(pwd)
M=${1:?tool folder with lmx and sources}
W=${2:?work folder}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
PROG=$ROOT/dev/k3-work/mac-haiku/probes/setjmp_v3/setjmp_v3.lm2
MODS=$(ls "$M"/sources/kernel/*.lm2 "$M"/sources/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
rm -rf "$W"
mkdir -p "$W/product" "$W/out" || exit 2
if ! sh tools/lmx_dev/prepare_case.sh "$M/sources" "$W/sources" "$PROG" 'Case\run' > "$W/prep.out" 2>&1; then
    echo "prepare: $(head -n 1 "$W/prep.out")"
    exit 2
fi
( cd "$W" && "$M/lmx" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err" )
t=$?
echo "translate exit $t"
if [ "$t" != 0 ] || [ ! -f "$W/product/lmx.c" ]; then
    head -n 3 "$W/tool.out" "$W/tool.err"
    exit 1
fi
"$TCC" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -include "$ROOT/dev/k3-work/mac/mac_shim.h" \
    -o "$W/product/lmx" "$W/product/lmx.c" > "$W/cc.out" 2>&1
b=$?
echo "build exit $b"
if [ "$b" != 0 ]; then
    head -n 3 "$W/cc.out"
    exit 1
fi
( cd "$W" && LMX_KERNEL_TEST_ROOT="$ROOT" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell LMX_KERNEL_TEST_OUT="$W/out" \
    perl -e 'alarm 60; exec @ARGV' "$W/product/lmx" > "$W/run.out" 2> "$W/run.err" )
r=$?
echo "run exit $r"
head -n 3 "$W/run.out" "$W/run.err"
