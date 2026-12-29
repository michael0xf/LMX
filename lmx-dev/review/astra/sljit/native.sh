#!/usr/bin/env bash
# Linux. Emit executable code and compare with ordinary L2 methods.
set -euo pipefail
[[ $# -eq 1 ]] || { echo "usage: bash $0 TOOL" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
tool=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
mkdir -p "$work/source/test" "$work/out"
cp "$here"/{receiver,machine,native-test,branches}.lm2 "$work/source/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' >"$work/source/recipe.lm2"
printf 'NativeTest.run()\n' >"$work/source/program.lm2"
"$tool" "$work/source/recipe.lm2" "$work/source" "$work/source/program.lm2" "$work/out"
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$tool.build" "$(gcc -print-file-name=libatomic.so.1)"
python3 "$here/meter.py" "$work/out/lmx.c" "$work/out/meter.c"
"${CC:-gcc}" $CFLAGS -I"$root/third_party/sljit/sljit_src" -o "$work/out/lmx" "$work/out/meter.c" $LIBS
(cd "$work/out" && timeout 90 ./lmx </dev/null) | tee "$work/events"
grep -Fxq "PASS native, 0 C names" "$work/events"
