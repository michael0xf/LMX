#!/bin/sh
# The generations of the kernel with the files of this folder laid over lmx-dev/kernel-3 (none: main's kernel as it is), then tests/interpreter_check.lm2 by the tool of
# generation 3, then main's kernel by that tool against main's kernel by main's own tool (the C and the text are to be the same). Run from the root of the checkout,
# through the window tool; remove the out folder when it is read.
#   sh dev/k3-work/mac-sonnet/interpreter_generations.sh <out folder, not there yet>
set -u
OUT=${1:-}
M=dev/k3-work/mac-sonnet
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
SEED=seed/linux
[ -n "$OUT" ] && [ ! -e "$OUT" ] && [ -d lmx-dev/kernel-3 ] && [ -f "$SEED/lmx.c" ] && [ -x "$TCC" ] || { sed -n '4p' "$0"; exit 2; }
SHIM=$(pwd)/dev/k3-work/mac/mac_shim.h
mkdir -p "$OUT/sources" "$OUT/main" "$OUT/1" "$OUT/2" "$OUT/3" "$OUT/4" "$OUT/5" "$OUT/same-main" "$OUT/same-mine" "$OUT/check" || exit 2
OUT=$(cd "$OUT" && pwd)
cp -R lmx-dev/kernel-3/. "$OUT/main/" && cp -R lmx-dev/kernel-3/. "$OUT/sources/" || exit 2
# OVER=<a folder like kernel-3>: files of another share this one is to stand on, laid before mine
[ -z "${OVER:-}" ] || cp -R "$OVER/." "$OUT/sources/" || exit 2
[ ! -d "$M/kernel-3" ] || cp -R "$M/kernel-3/." "$OUT/sources/" || exit 2
# AFTER=<a folder like kernel-3>: files tried over mine, not yet in my folder
[ -z "${AFTER:-}" ] || cp -R "$AFTER/." "$OUT/sources/" || exit 2

build() {  # <the C> <the binary>
    if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$1"; then
        "$TCC" -pthread -D_GNU_SOURCE -o "$2" "$1" || { echo "not built: $1"; exit 2; }
    else
        "$TCC" -pthread -D_GNU_SOURCE -include "$SHIM" -o "$2" "$1" || { echo "not built: $1"; exit 2; }
    fi
}
translate() {  # <the tool> <the sources> <the program> <the folder of the product> <what>
    ( cd "$4" && "$1" "$2/recipe.lm2" "$2" "$3" "$4" > run.out 2> run.err )
    code=$?
    echo "--- $5: exit $code"
    [ "$code" = 0 ] && [ -f "$4/lmx.c" ] || { grep -v '^every method\|^the program\|^for:' "$4/run.out" | tail -12 | cut -c1-300; head -10 "$4/run.err" | cut -c1-300; echo "$5: no C"; exit 2; }
}

sed -E -e 's/^void __atomic_(load|store|exchange)\((size_t size[^;]*)\);/void lmx_seed_\1(\2) __asm__("___atomic_\1");/' \
       -e 's/__atomic_(load|store|exchange)\(sizeof/lmx_seed_\1(sizeof/g' "$SEED/lmx.c" > "$OUT/1/seed-copy.c" || exit 2
build "$OUT/1/seed-copy.c" "$OUT/1/lmx"
[ ! -f "$SEED/lmx.lmx" ] || cp "$SEED/lmx.lmx" "$OUT/1/lmx.lmx" || exit 2
# the tool knows its own kernel by the C beside it
cp "$SEED/lmx.c" "$OUT/1/lmx.c" || exit 2
for n in 2 3 4; do
    p=$((n - 1))
    translate "$OUT/$p/lmx" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/$n" "product $p"
    build "$OUT/$n/lmx.c" "$OUT/$n/lmx"
done
for n in 2 3 4; do echo "$n: C $(shasum -a 256 "$OUT/$n/lmx.c" | cut -c1-16)"; done
# from a seed older than the kernel the generations may settle one later (mac, 24 December: the header line of the third): then the fourth and the fifth are compared
if ! { cmp -s "$OUT/3/lmx.c" "$OUT/4/lmx.c" && cmp -s "$OUT/3/lmx.lmx" "$OUT/4/lmx.lmx"; }; then
    translate "$OUT/4/lmx" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/5" "product 4"
    cmp -s "$OUT/4/lmx.c" "$OUT/5/lmx.c" && cmp -s "$OUT/4/lmx.lmx" "$OUT/5/lmx.lmx" || { echo "=== GENERATIONS DIFFER"; exit 1; }
fi
echo "=== GENERATIONS EQUAL"

# the check of the interpreter: the kernel and the test's one file as two components, the program its run
mkdir -p "$OUT/check/sources/kernel" "$OUT/check/sources/test" "$OUT/check/product" || exit 2
cp "$OUT"/sources/kernel/*.lm2 "$OUT/check/sources/kernel/" && cp "$OUT/sources/tests/interpreter_check.lm2" "$OUT/check/sources/test/" || exit 2
# the check is code of the kernel, as the kernel's own tests are: a package read into the system's root, reached by the dot
printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$OUT/check/sources/recipe.lm2"
printf '%s\n' 'InterpreterCheck.run()' > "$OUT/check/sources/program.lm2"
translate "$OUT/3/lmx" "$OUT/check/sources" "$OUT/check/sources/program.lm2" "$OUT/check/product" "interpreter_check"
build "$OUT/check/product/lmx.c" "$OUT/check/product/check"
cp "$OUT/check/product/lmx.lmx" "$OUT/check/product/check.lmx" || exit 2
( cd "$OUT/check/product" && ./check > ../run.out 2>&1 )
echo "=== interpreter_check: exit $?"
tail -20 "$OUT/check/run.out" | cut -c1-300

# SKIP_MAIN=1 where the share changes what the translator writes: then main by main's tool and by mine differ by design
if [ -z "${SKIP_MAIN:-}" ]; then
    # main's kernel by main's own tool (the seed's generation of main) and by mine
    translate "$OUT/1/lmx" "$OUT/main" "$OUT/main/tool-program.lm2" "$OUT/same-main" "main by the seed's tool"
    build "$OUT/same-main/lmx.c" "$OUT/same-main/lmx"
    translate "$OUT/same-main/lmx" "$OUT/main" "$OUT/main/tool-program.lm2" "$OUT/same-main" "main by main's tool"
    translate "$OUT/3/lmx" "$OUT/main" "$OUT/main/tool-program.lm2" "$OUT/same-mine" "main by my tool"
    # the second line of the C ends with the sign of the tool that wrote it: another kernel has another (mac-opus, as in dev/k3-work/texts/prove.sh)
    LC_ALL=C sed '2s/ [0-9a-f]* \*\/$/ *\//' "$OUT/same-main/lmx.c" > "$OUT/same-main/lmx.c.unsigned"
    LC_ALL=C sed '2s/ [0-9a-f]* \*\/$/ *\//' "$OUT/same-mine/lmx.c" > "$OUT/same-mine/lmx.c.unsigned"
    if cmp -s "$OUT/same-main/lmx.c.unsigned" "$OUT/same-mine/lmx.c.unsigned" && cmp -s "$OUT/same-main/lmx.lmx" "$OUT/same-mine/lmx.lmx"; then
        echo "=== MAIN SAME"
    else
        echo "=== MAIN DIFFERS"; exit 1
    fi
fi

# one more check in the same run: ALSO=<name of a file of tests without .lm2> ALSO_RUN=<its program>
if [ -n "${ALSO:-}" ]; then
    mkdir -p "$OUT/also/sources/kernel" "$OUT/also/sources/test" "$OUT/also/product" || exit 2
    cp "$OUT"/sources/kernel/*.lm2 "$OUT/also/sources/kernel/" && cp "$OUT/sources/tests/$ALSO.lm2" "$OUT/also/sources/test/" || exit 2
    cp "$OUT/check/sources/recipe.lm2" "$OUT/also/sources/recipe.lm2"
    printf '%s\n' "$ALSO_RUN" > "$OUT/also/sources/program.lm2"
    translate "$OUT/3/lmx" "$OUT/also/sources" "$OUT/also/sources/program.lm2" "$OUT/also/product" "$ALSO"
    build "$OUT/also/product/lmx.c" "$OUT/also/product/check"
    cp "$OUT/also/product/lmx.lmx" "$OUT/also/product/check.lmx" || exit 2
    ( cd "$OUT/also/product" && ./check > ../run.out 2>&1 )
    echo "=== $ALSO: exit $?"
    grep -v '^tool: the check' "$OUT/also/run.out" | tail -8 | cut -c1-300
fi
