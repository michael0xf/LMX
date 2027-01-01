#!/usr/bin/env bash
# Linux: build the release seed directly from src. Only --write installs it.
set -euo pipefail
mode=${1:---check}
if (( $# > 1 )) || [[ $mode != --check && $mode != --write ]]; then
    echo "Usage: bash $0 [--check|--write]" >&2
    exit 2
fi
[[ $(uname -s) == Linux ]] || { echo "Run on Linux with GCC" >&2; exit 2; }
cd "$(dirname "$0")/../.."
ulimit -s 65536
work=$(mktemp -d /tmp/lmx-seed.XXXXXXXX)
trap 'rm -rf "$work"' EXIT
source tools/lmx_dev/target_row.sh
sh tools/lmx_dev/about.sh "$work/lmx_about.h"

same_seed() {
    cmp -s "$1/lmx.c" "$2/lmx.c" &&
    cmp -s "$1/lmx.lmx" "$2/lmx.lmx" &&
    cmp -s "$1/lmx.build" "$2/lmx.build"
}

prev=$work/0
mkdir "$prev"
cp seed/linux/lmx.{c,lmx,build} "$prev/"
# The first translation can still reflect the previous writer. Compare
# successive generations, then independently replay the fixed point twice.
for generation in 1 2 3; do
    next=$work/$generation
    mkdir "$next"
    lmx_target "$prev/lmx.build" "${ATOMIC:-}"
    gcc $CFLAGS -O0 -I"$work" -I"$prev" tools/lmx_dev/tool_main.c -o "$prev/lmx" $LIBS
    "$prev/lmx" about | cmp LICENSE -
    "$prev/lmx" src/tool/recipe.lm2 src/kernel src/tool/tool-program.lm2 "$next"
    if same_seed "$prev" "$next"; then break; fi
    [[ $generation != 3 ]] || { echo "Seed did not stabilize in three generations" >&2; exit 1; }
    prev=$next
done
CC=gcc sh tools/build_from_seed.sh "$next" src "$work/replay"
sha256sum "$next"/lmx.{c,lmx,build}
if same_seed "$next" seed/linux; then
    echo "seed/linux matches src"
elif [[ $mode == --write ]]; then
    same_seed "$work/0" seed/linux || { echo "seed/linux changed during the build" >&2; exit 1; }
    stage=$(mktemp -d seed/linux/.refresh.XXXXXXXX)
    trap 'rm -rf "$work" "$stage"' EXIT
    install -m 644 "$next"/lmx.{c,lmx,build} "$stage/"
    mv "$stage"/lmx.{c,lmx,build} seed/linux/
    same_seed "$next" seed/linux
    echo "Updated seed/linux from src"
else
    echo "seed/linux differs from src. Run bash $0 --write to update it." >&2
    exit 1
fi
