#!/usr/bin/env bash
# From the repository root. Linux also observes real munmap separately from the quarantine.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
unset LD_PRELOAD
. tools/lmx_dev/target_row.sh
host=$(uname -s)
atomic=
if [[ $host = Linux ]]; then
    atomic=$(gcc -print-file-name=libatomic.so.1)
fi
lmx_target "$tool.build" "$atomic"
mkdir -p "$work/src/test" "$work/product"
cp "$here/idle-drop.lm2" "$work/src/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf 'Test.run()\n' > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/product"
"${CC:-gcc}" $CFLAGS -Ithird_party/sljit/sljit_src -o "$work/product/lmx" "$work/product/lmx.c" $LIBS
if [[ $host != Linux ]]; then
    echo "SKIP munmap observation: LD_PRELOAD is Linux-only in this test"
    "$work/product/lmx"
    exit 0
fi
gcc -O2 -fPIC -shared "$here/os-release.c" -ldl -o "$work/os-release.so"
LD_PRELOAD="$work/os-release.so" "$work/product/lmx" 2>"$work/release"
cat "$work/release"
test "$(grep -c '^munmap 4194369 returned 0$' "$work/release")" = 2
