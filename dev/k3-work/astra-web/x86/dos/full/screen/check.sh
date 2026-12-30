#!/bin/sh
# Cross-build both devices against one independently compiled NcFrame client.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
dos=$here/../..
native=$here/../../../../../../../docs/com.mtk.map/lmx_commander/native
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
: "${DOS_CC:=i586-pc-msdosdjgpp-gcc}"
if [ "$#" -gt 0 ]; then
    libs=$1
else
    libs=$tmp/libs
    sh "$here/../libs/build.sh" "$libs"
fi
sh "$here/render.sh" "$tmp"
cc() {
    "$DOS_CC" -march=i386 -std=gnu99 -Os -Werror \
        -I"$dos/threads" -I"$here" -I"$tmp" -I"$native" "$@"
}
: >"$tmp/assets.h"
cc -DNC_TERM_KEYBOARD -c "$here/check.c" -o "$tmp/check.o"
cc -c "$dos/threads/threads.c" -o "$tmp/threads.o"
cc -c "$dos/video/video.c" -o "$tmp/video.o"
for device in text graphics; do
    set --
    if [ "$device" = graphics ]; then set -- -DLMX_DOS_VIDEO "$tmp/video.o"; fi
    cc -s "$tmp/check.o" "$here/screen.c" "$tmp/threads.o" "$@" "$libs/local.a" -lm -lemu -o "$tmp/main.exe"
    MEM=16 sh "$dos/threads/boot.sh" main "$tmp/main.exe" >"$tmp/log" ||
        { cat "$tmp/log"; exit 1; }
    grep 'restore PASS' "$tmp/log"
done
