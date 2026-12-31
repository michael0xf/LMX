#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
cc=$here/../full/cc.sh
dir=$1
cd "$2"
for mode in console gdi; do
    mkdir -p "$mode"
    case "$mode" in
        console) flags=-mconsole ;;
        gdi) flags="-mwindows -DNT_GDI" ;;
    esac
    "$cc" -std=gnu99 -Os -Wall -Werror $flags "$here/main.c" \
        -Wl,--no-insert-timestamp,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0,--stack,8388608 \
        -static-libgcc -Wl,--gc-sections -o "$mode/lmx.exe" loader.o "$dir/compat.o" \
        -Wl,--start-group "$dir/libs/local.a" "$dir/packages.a" "$dir/https/https.a" -Wl,--end-group \
        -lws2_32 -ladvapi32 -luser32 -lgdi32
done
if [ -n "${NT4_DLLS:-}" ]; then
    python3 "$here/../check-exports.py" "$NT4_DLLS" console/lmx.exe gdi/lmx.exe
fi
