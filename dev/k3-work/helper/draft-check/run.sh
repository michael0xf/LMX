#!/bin/sh
# run.sh TOOL [OUT] (helper, 28 December 2026; opus's request): the draft's own check of the native runtime server, built as its recipe says: the
# kernel's tool TOOL translates check/recipe.lm2 (the emitter from this checkout, tests/sljit_emit.lm2), the platform's C compiler (CC, gcc by default)
# compiles the product with the flags of TOOL's lmx.build, and the program runs. Exit 0 and one line PASS; otherwise FAIL with the step.
set -eu
[ "$#" -ge 1 ] && [ "$#" -le 2 ] || { echo "usage: sh run.sh TOOL [OUT]" >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
out=${2:-$(mktemp -d)}
mkdir -p "$out/src/modules" "$out/out"
cp "$root/lmx-dev/kernel-3/tests/sljit_emit.lm2" "$here/../"*.lm2 "$out/src/modules/"
for f in "$here"/*.lm2; do case "$f" in */program.lm2|*/recipe.lm2) ;; *) cp "$f" "$out/src/modules/" ;; esac; done
"$tool" "$here/recipe.lm2" "$out/src" "$here/program.lm2" "$out/out" > "$out/translate.log" 2>&1 || { echo "FAIL translate: $out/translate.log"; exit 1; }
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$tool")/lmx.build" ""
${CC:-gcc} $CFLAGS -O0 -I"$root/third_party/sljit/sljit_src" -DSLJIT_PROT_EXECUTABLE_ALLOCATOR=1 -o "$out/out/lmx" "$out/out/lmx.c" $LIBS > "$out/compile.log" 2>&1 || { echo "FAIL compile: $out/compile.log"; exit 1; }
(cd "$out/out" && ./lmx) > "$out/run.log" 2>&1 || { echo "FAIL run (exit $?): $out/run.log"; exit 1; }
echo "PASS docs_runtime_server_sljit (exit 0)"
