#!/bin/sh
# Exercise the staged production code in a separate, disposable FreeDOS guest.
set -eu
[ "$#" = 2 ] || { echo "usage: test-tags.sh DEPS_DIR COMPACT_BUILD_DIR" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
dos=$(cd "$here/.." && pwd)
install=$(cd "$dos/../../../../../lmx-dev/libraries/install" && pwd)
deps=$(cd "$1" && pwd)
build=$(cd "$2" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
"${DOS_CC:-i586-pc-msdosdjgpp-gcc}" -std=gnu99 -march=i386 -Os -fno-strict-aliasing -Werror \
    -I"$dos/threads" -I"$dos" -I"$build" -I"$install" $(cat "$deps/data/cflags" "$deps/libs/cflags") \
    -include "$dos/platform.h" -include "$dos/full/fs.h" -include "$here/port.h" \
    "$here/test-tags.c" "$build/threads.o" -Wl,--start-group $(cat "$deps/libs/libs" "$deps/data/libs") \
    -Wl,--end-group -lm -lemu -s -o "$work/test.exe"
cd "$work"
mkdir APPS
python3 - <<'PY'
from zipfile import ZipFile, ZIP_DEFLATED
for name in ("GUI","TERM","CMPGUI","CMPTERM"):
    with ZipFile("APPS/"+name+".ZIP","w",ZIP_DEFLATED) as z:
        z.write("test.exe","LMX/LMX.EXE")
        if name in ("GUI","TERM"):
            z.writestr("LMX/LMX.LMX","sample graph")
            z.writestr("LMX/LMX.DB","sample database")
PY
MEM=${MEM:-128} TIMEOUT=${TIMEOUT:-180} sh "$dos/threads/boot.sh" "test" "$work/test.exe" "$work/APPS"
