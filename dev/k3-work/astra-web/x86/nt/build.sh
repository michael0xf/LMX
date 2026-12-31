#!/bin/sh
# Input is a private ILP32 unit and its matching LMX graph.
set -eu
[ "$#" = 2 ] || { echo 'usage: build.sh PREPARED_C OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
graph=$(dirname "$1")/lmx.lmx
test -s "$graph"
mkdir -p "$2"
out=$(cd "$2" && pwd)
dir=$(mktemp -d "$out/.nt.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
python3 "$here/adapt.py" "$1" "$dir/lmx.c"
cc=${CC:-i686-w64-mingw32-gcc}
if grep -Fq '#include <panel_device.h>' "$dir/lmx.c"; then
    case ${NT_FRONTEND:-gui} in
        gui) set -- -mwindows -luser32 -lgdi32; kind=gui ;;
        terminal) set -- -mconsole -DLMX_NT_TERMINAL; kind=terminal ;;
        *) echo 'Expected gui or terminal' >&2; exit 2 ;;
    esac
else
    set -- -mconsole
    kind=console
fi
"$cc" -std=c99 -march=i686 -m32 -Werror -Os -static-libgcc \
    -include "$here/../abi.h" -include "$here/files.h" -D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -I"$here" \
    -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 \
    -Wl,--stack,8388608 -Wl,--no-insert-timestamp -s -o "$dir/lmx.exe" "$dir/lmx.c" "$@"
sh "$here/check.sh" "$dir/lmx.exe" "$kind"
cp "$graph" "$dir/lmx.lmx"
mv "$dir/lmx.exe" "$dir/lmx.lmx" "$out/"
