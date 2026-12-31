#!/bin/sh
set -eu
[ "$#" = 3 ] || { echo "usage: link.sh STAGED_DIR DEPS_DIR OUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
dos=$(cd "$here/.." && pwd)
root=$(cd "$dos/../../../../.." && pwd)
native=$root/docs/com.mtk.map/lmx_commander/native
vendor=$root/third_party/lmx_c99_compact/vendor
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
stage=$(cd "$1" && pwd)
deps=$(cd "$2" && pwd)
mkdir -p "$3"
out=$(cd "$3" && pwd)
work=$(mktemp -d "$out/.link.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
python3 "$here/headers.py" "$native" "$work/headers"
compile() {
    "$cc" -std=gnu99 -march=i386 -Os -fno-strict-aliasing -Werror \
        -I"$dos/threads" -I"$dos" -I"$stage" "$@"
}
# Only the translated code is preemptible. libc, drivers and the scheduler
# itself must never be instrumented.
compile -I"$here" -I"$here/session" -I"$here/screen" $(cat "$deps/data/cflags") \
    -I"$work/headers" $(cat "$deps/libs/cflags") -I"$native" \
    -I"$root/lmx-dev/libraries/install" -I"$vendor/libssh2/include" $(cat "$deps/net/cflags") \
    -DNC_TERM_KEYBOARD -DNC_EXTERNAL_PLAYER=0 -include "$dos/platform.h" \
    -include "$here/fs.h" -include "$dos/compact/port.h" -include "$work/headers/port_local.h" \
    -include "$work/headers/port_links.h" -include "$here/screen/port_console.h" \
    -fsanitize-coverage=trace-pc -c "$stage/product/lmx.c" -o "$work/lmx.o"
compile -c "$dos/threads/threads.c" -o "$work/threads.o"
compile -c "$dos/video/video.c" -o "$work/video.o"
for display in terminal graphics; do
    set --
    if [ "$display" = graphics ]; then set -- -DLMX_DOS_VIDEO; fi
    compile "$@" -I"$here/screen" -I"$native" -c "$here/screen/screen.c" -o "$work/screen.o"
    set --
    if [ "$display" = graphics ]; then set -- "$work/video.o"; fi
    compile -s -o "$work/lmx.exe" "$work/lmx.o" "$work/threads.o" "$work/screen.o" "$@" \
        -Wl,--start-group $(cat "$deps/libs/libs" "$deps/net/libs" "$deps/data/libs") \
        -Wl,--end-group -lm -lemu
    mkdir -p "$out/$display"
    cp "$stage/product/lmx.lmx" "$out/$display/LMX.LMX"
    cp "$stage/LMX.DB" "$out/$display/LMX.DB"
    mv "$work/lmx.exe" "$out/$display/LMX.EXE"
done
python3 "$here/standalone.py" "$out"
