#!/usr/bin/env bash
# Linux x86-64, build from seed/linux. Run prepare.sh first.
set -euo pipefail
[[ $# = 2 ]] || { echo "usage: bash $0 PREPARED NEW_BUILD_DIRECTORY" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
src="$(realpath "$1")/tree/lmx-dev/kernel-3"
build=$(realpath -m "$2")
mkdir "$build"
ulimit -s 65536
. "$root/tools/lmx_dev/target_row.sh"
git -C "$root" archive d170326123a8a9b5d28598662812dbebb453311e seed/linux | tar -xf - -C "$build"
compile() (
    cd "$1"
    lmx_target "$PWD/lmx.build" ""
    gcc $CFLAGS -o lmx -I"$root/third_party/sljit/sljit_src" lmx.c $LIBS
)
prev="$build/seed/linux"
compile "$prev"
for n in 1 2 3; do
    out="$build/g$n"
    mkdir "$out"
    (cd "$out" && "$prev/lmx" "$src/recipe.lm2" "$src" "$src/tool-program.lm2" "$out")
    compile "$out"
    prev="$out"
done
cd "$build"
for file in lmx.c lmx.lmx lmx.build lmx; do
    cmp "g2/$file" "g3/$file"
    sha256sum "g2/$file"
done
grep -v '^/\* text ' g2/lmx.c | sha256sum
