#!/bin/sh
# The runner (runner.lm2) translated by the kernel's tool: sh build.sh <the folder to make: sources/, product/lmx.c, lmx.lmx>
# TOOL: the tool with its lmx.c and lmx.lmx beside it (/home/mtk/k3-tool/lmx). The C then goes to TinyCC, to gcc or to ../wasm/build.sh.
set -eu
here=$(cd "$(dirname "$0")" && pwd); out=$1; TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
rm -rf "$out/sources" "$out/product"; mkdir -p "$out/sources/run" "$out/product"
cp "$here/runner.lm2" "$out/sources/run/"; sh "$here/doors.sh" > "$out/sources/run/doors.lm2"
printf 'recipe:\n    packages: run\n    product: "lmx.c"\n    checks:\n' > "$out/sources/recipe.lm2"
printf 'Runner.run()\n' > "$out/sources/program.lm2"
"$TOOL" "$out/sources/recipe.lm2" "$out/sources" "$out/sources/program.lm2" "$out/product"
