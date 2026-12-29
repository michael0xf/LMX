#!/usr/bin/env bash
# Run from the repository root with the tool built from the trial 233 sources.
set -euo pipefail
test "$#" = 1 || { echo "Usage: bash $0 PATH_TO_TOOL" >&2; exit 2; }
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
mkdir -p "$work/src/test" "$work/out"
cp "$here/emit_storage.lm2" "$work/src/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
echo 'EmitStorage.run()' > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/out"
cd "$work/out"
"${CC:-gcc}" $CFLAGS -O0 -o lmx lmx.c $LIBS
./lmx
