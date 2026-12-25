#!/bin/sh
# pkg_variants.sh (haiku, 24 December 2026): the recipe of a packaged case, three variants, run one by one through the wrapper of the smoke base
# (the same five arguments the driver gives: case, recipe, sources, program, entry). The case's folder is the one the manual preparer made
# (/tmp/prep449-b/src, from native_rows_call with LMX_CASE_PACKAGES=numbers); nothing there is deleted. Prints the wrapper's last lines.
set -u
TREE=/tmp/k3-haiku-tree-f15eab394
SRC=/tmp/prep449-b/src
WRAP=/tmp/k3-haiku-count-smoke5/wrapper/product/acceptance-run
OUT=/tmp/prep449-b/variants
mkdir -p "$OUT/built" || exit 2
[ -f "$SRC/recipe.lm2" ] || { echo "no prepared case at $SRC"; exit 2; }
cp "$SRC/recipe.lm2" "$OUT/v0.lm2"
printf 'recipe:\n    components: kernel numbers test\n    packages: numbers test\n    product: "lmx.c"\n    checks:\n' > "$OUT/v1.lm2"
printf 'recipe:\n    components: kernel test numbers\n    packages: numbers test\n    product: "lmx.c"\n    checks:\n' > "$OUT/v2.lm2"
printf 'recipe:\n    components: kernel numbers\n    packages: numbers\n    product: "lmx.c"\n    checks:\n' > "$OUT/v3.lm2"
export LMX_KERNEL_TEST_ROOT="$TREE"
export LMX_KERNEL_TEST_MODULES="$(cd "$TREE" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')"
export LMX_KERNEL_TEST_OUT="$OUT/built"
printf 'recipe:\n    components: kernel numbers test\n    packages: numbers\n    product: "lmx.c"\n    checks:\n' > "$OUT/v4.lm2"
printf 'recipe:\n    components: kernel numbers test\n    packages: numbers test\n    product: "lmx.c"\n    checks:\n' > "$OUT/v5.lm2"
for v in v1 v4 v5; do
    echo "== $v: $(tr '\n' ' ' < "$OUT/$v.lm2" | cut -c1-150)"
    (cd "$OUT" && timeout 120 "$WRAP" native_rows_call "$OUT/$v.lm2" "$SRC" "$SRC/program.lm2" NativeRowsCall\\run > "$OUT/$v.out" 2> "$OUT/$v.err")
    echo "exit $?"
    grep -h "^RESULT\|^NOT-RUN" "$OUT/$v.out" | cut -c1-220
done
