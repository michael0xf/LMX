#!/bin/sh
# The generated LMX unit and scheduler are identical for both DOS displays.
set -eu
[ "$#" = 2 ] || { echo 'usage: build.sh PRODUCT_DIR OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
product=$(cd "$1" && pwd)
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
mkdir -p "$2"
out=$(cd "$2" && pwd)
work=$(mktemp -d "$out/.build.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
compile() {
    "$cc" -march=i386 -std=gnu99 -Os -Werror -I"$here/threads" -I"$here" -I"$here/device" "$@"
}
set --
if [ "${LMX_DOS_TOOL:-0}" = 1 ]; then set -- -include "$here/toolio.h"; fi
compile -include "$here/platform.h" "$@" -fsanitize-coverage=trace-pc -c "$product/lmx.c" -o "$work/lmx.o"
compile -Wall -Wextra -c "$here/threads/threads.c" -o "$work/threads.o"
link() {
    name=$1
    shift
    mkdir -p "$out/$name"
    compile -s -o "$work/lmx.exe" "$work/lmx.o" "$work/threads.o" "$@" -lemu
    cp "$product/lmx.lmx" "$out/$name/lmx.lmx"
    mv "$work/lmx.exe" "$out/$name/"
}
if ! grep -Fq '#include <panel_device.h>' "$product/lmx.c"; then
    link tool
    if [ "${LMX_DOS_TOOL:-0}" = 1 ]; then
        # Ship the very object used to link the guest Tool for local rebuilds.
        cp "$work/threads.o" "$out/tool/threads.o"
    fi
    exit
fi
compile -Wall -Wextra -c "$here/video/video.c" -o "$work/video.o"
for display in terminal graphics; do
    set --
    if [ "$display" = graphics ]; then set -- -DLMX_DOS_VIDEO; fi
    compile -Wall -Wextra "$@" -c "$here/device/panel_device.c" -o "$work/panel.o"
    compile -Wall -Wextra "$@" -DLMX_DOS_SMOKE -c "$here/device/panel_device.c" -o "$work/smoke.o"
    set --
    if [ "$display" = graphics ]; then set -- "$work/video.o"; fi
    link "$display" "$work/panel.o" "$@"
    link "test-$display" "$work/smoke.o" "$@"
done
