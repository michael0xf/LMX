#!/bin/sh
# Reuse the graph and CLI from the stock compact loader in both interfaces.
set -eu
[ "$#" = 2 ] || { echo "usage: build.sh DEPS_DIR COMPACT_BUILD_DIR" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
deps=$(cd "$1" && pwd)
out=$(cd "$2" && pwd)
compile() {
    "${DOS_CC:-i586-pc-msdosdjgpp-gcc}" -march=i386 -std=gnu99 -Os -Wall -Werror -c "$@"
}
compile "$here/../video/video.c" -o "$out/video.o"
for mode in terminal graphics; do
    mkdir -p "$out/$mode"
    set --
    if [ "$mode" = graphics ]; then set -- -DLMX_DOS_VIDEO; fi
    compile "$@" "$here/menu.c" -o "$out/menu.o"
    set --
    if [ "$mode" = graphics ]; then set -- "$out/video.o"; fi
    sh "$here/../compact/link.sh" "$deps" "$out" "$out/$mode/LMX.EXE" "$out/menu.o" "$@"
done
python3 "$here/../full/standalone.py" "$out"
