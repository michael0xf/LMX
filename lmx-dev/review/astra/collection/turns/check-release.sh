#!/usr/bin/env bash
# Run from the Linux repository root. Observe real munmap separately from the quarantine.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
unset LD_PRELOAD
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" "$(gcc -print-file-name=libatomic.so.1)"
mkdir -p "$work/src/test" "$work/product"
cp "$here/idle-drop.lm2" "$work/src/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf 'Test.run()\n' > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/product"
"${CC:-gcc}" $CFLAGS -Ithird_party/sljit/sljit_src -o "$work/product/lmx" "$work/product/lmx.c" $LIBS
gcc -O2 -fPIC -shared "$here/os-release.c" -ldl -o "$work/os-release.so"
LD_PRELOAD="$work/os-release.so" "$work/product/lmx" 2>"$work/release"
cat "$work/release"
test "$(grep -c '^munmap 4194369 returned 0$' "$work/release")" = 2
