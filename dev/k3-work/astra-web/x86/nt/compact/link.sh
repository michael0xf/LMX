#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
lib=$root/lmx-dev/libraries
sdk=$lib/install/compact
full=$here/../full
dir=$1
out=$2
cc=$full/cc.sh
. "$dir/params"
cd "$out"
# The Full work tree can predate a catalogue update. Embed the current
# signed bytes in the SDK using its own first include directory.
sh "$lib/install/embed.sh" "$out/install_list.h"
cp "$root/html/c-api/lmx.h" "$lib/api/lmx_module.h" "$sdk/lmx_loader.h" "$sdk/check.c" .
sed -n 's/^ *\(lmx_[A-Za-z0-9_]*\);$/\1/p' "$sdk/exports.map" >exports.txt
{ printf '%s\n' 'LIBRARY lmx.dll' EXPORTS; cat exports.txt; } >lmx.def
flags="-std=gnu99 -Os -static-libgcc -Wl,--no-insert-timestamp,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0,--stack,8388608"
"$cc" -std=gnu99 -I"$out" $CFLAGS -include "$full/prefix.h" -include "$here/../../abi.h" \
        -include "$here/../files.h" -DLMX_INSTALL_STANDALONE -DCJSON_HIDE_SYMBOLS \
        -Os -fno-strict-aliasing -c "$sdk/host.c" -o host.o
"$cc" -Os -std=gnu99 -DLMX_EMBEDDED -c "$full/compat.c" -o compat.o
# Keep cJSON scratch state per OS thread and its symbols private.
json=$root/third_party/lmx_c99_compact/vendor/cjson
awk '/^static error global_error =/ { sub(/^static /,"static __thread "); n++ }
     { print } END { if (n != 1) exit 2 }' "$json/cJSON.c" >cJSON.c
"$cc" -Os -std=gnu99 -DCJSON_HIDE_SYMBOLS -I"$json" -c cJSON.c -o cJSON.o
"$cc" $flags -s -static -shared host.o compat.o cJSON.o lmx.def \
   -Wl,--out-implib,liblmx.dll.a,-Map,library.map -o lmx.dll \
   -Wl,--start-group "$dir/libs/local.a" "$dir/packages.a" "$dir/https/https.a" -Wl,--end-group \
   -lws2_32 -ladvapi32 -luser32
i686-w64-mingw32-objdump -p lmx.dll >symbols
awk '/^\[Ordinal\/Name Pointer\] Table/ { names=1; next }
     names && /^$/ { exit }
     names && /^[[:space:]]*\[/ { print $NF }' symbols >exported
cmp exports.txt exported
"$cc" $flags -I. check.c liblmx.dll.a -o check.exe
# Only the two UI clients differ. Neither embeds a second graph or loader.
"$cc" -Os -std=gnu99 -I. -Wall -Werror -c "$sdk/client.c" -o client.o
for mode in console gdi; do
    mkdir -p "$mode"
    case "$mode" in
        console) ui=-mconsole ;;
        gdi) ui="-mwindows -DNT_GDI" ;;
    esac
    "$cc" $flags -s -Wall -Werror $ui "$here/main.c" client.o liblmx.dll.a -o "$mode/lmx.exe"
    cp lmx.dll "$mode/"
done
i686-w64-mingw32-objdump -p check.exe console/lmx.exe gdi/lmx.exe >>symbols
if grep -Eq '[[:space:]]_strtou?i64[[:space:]]*$' symbols; then
    echo 'Compact imports a 64-bit conversion unavailable in the NT4 CRT' >&2
    exit 1
fi
if [ -n "${NT4_DLLS:-}" ]; then
    python3 -B "$here/../check-exports.py" "$NT4_DLLS" lmx.dll check.exe console/lmx.exe gdi/lmx.exe
fi
