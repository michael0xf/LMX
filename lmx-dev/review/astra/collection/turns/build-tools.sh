#!/usr/bin/env bash
# bash build-tools.sh DIRECTORY_FROM_PREPARE NEW_BUILD_DIRECTORY
# Rebuild the pinned Linux seed in scratch. Use each tool with its own adjacent files.
set -euo pipefail
if [[ $# != 2 ]]; then echo "Usage: bash $0 PREPARED NEW_DIRECTORY" >&2; exit 2; fi
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
prepared=$(realpath "$1")
build=$(realpath -m "$2")
mkdir "$build"
ulimit -s 65536
. "$root/tools/lmx_dev/target_row.sh"
git -C "$root" archive 7a222fa51 seed/linux | tar -xf - -C "$build"
compile_tool() {
    local dir=$1
    lmx_target "$dir/lmx.build" ""
    gcc $CFLAGS -o "$dir/lmx" "$dir/lmx.c" -I"$root/third_party/sljit/sljit_src" $LIBS
}
generation() {
    local from=$1 src=$prepared/$2/lmx-dev/kernel-3 out=$build/$3
    mkdir "$out"
    (cd "$out" && "$build/$from/lmx" "$src/recipe.lm2" "$src" "$src/tool-program.lm2" "$out")
    compile_tool "$out"
}
compile_tool "$build/seed/linux"
generation seed/linux before baseline-1
generation baseline-1 before baseline
generation seed/linux tree one
generation one tree two
generation two tree three
for file in lmx.c lmx.lmx lmx.build lmx; do
    cmp "$build/two/$file" "$build/three/$file"
    sha256sum "$build/two/$file"
done
