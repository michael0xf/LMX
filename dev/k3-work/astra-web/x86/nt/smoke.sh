#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
test "$#" = 1 || test "$#" = 2
"$CC" -std=c99 -march=i686 -m32 -Werror -Os -static-libgcc \
    -D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -mconsole \
    -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 \
    -Wl,--no-insert-timestamp -s -o "$1" "$here/smoke.c" -lversion -ladvapi32 -lgdi32 -luser32
if [ "$#" = 2 ]; then
    "$CC" -std=c99 -march=i686 -m32 -Werror -Os -static-libgcc \
        -D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -DLMX_NT_TERMINAL -mconsole \
        -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 \
        -Wl,--no-insert-timestamp -s -o "$2" "$here/terminal-check.c"
fi
