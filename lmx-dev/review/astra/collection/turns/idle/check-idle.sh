#!/usr/bin/env bash
# Linux x86-64, GCC. Invoke in the repository root, one tool per run.
set -eu
if [[ $# != 1 && $# != 2 ]] || [[ $# = 2 && $2 != --count-only ]]; then
    echo "Usage: bash $0 TOOL [--count-only]" >&2
    exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
root=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
mkdir -p "$work/src/test" "$work/product"
test_path=dev/k3-work/texts/collect-turns/tests/idle_l11.lm2
if [[ -f "$test_path" ]]; then
    cp "$test_path" "$work/src/test/"
else
    git show "HEAD:$test_path" >"$work/src/test/idle_l11.lm2"
fi
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf 'IdleLarge.run()\n' > "$work/src/program.lm2"
cd "$work/product"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$PWD"
sha256sum lmx.c
gcc -O0 -S $CFLAGS -I"$root/third_party/sljit/sljit_src" -o original.s lmx.c
python3 "$here/count.py" < original.s > count.s
gcc -no-pie -o lmx count.s "$here/report.c" $LIBS
./lmx > count.out
cat count.out
grep -q '^live 100000 .* canonical 0$' count.out
if [[ ${2:-} = --count-only ]]; then exit 0; fi
python3 "$here/timed.py"
gcc -O0 $CFLAGS -I"$root/third_party/sljit/sljit_src" -o lmx timed.c $LIBS
timeout 160 ./lmx > time.out
cat time.out
grep -q '^live 100000 .* canonical 0$' time.out
