#!/bin/bash
set -eu
full=$(cd "$(dirname "$0")" && pwd)
dir=$1
. "$dir/params"
cc=$full/cc.sh
python3 "$full/headers.py" "$full/../../../../../../docs/com.mtk.map/lmx_commander/native" "$full/../../../../../../third_party/lmx_c99_compact/vendor" "$dir/headers"
flags="-std=gnu99 -Wl,--no-insert-timestamp,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0,--stack,8388608"
"$cc" $flags $CFLAGS -include "$full/prefix.h" -include "$full/../../abi.h" -include "$full/../files.h" -Dmain=nt_commander_main -include port_frame.h -Os -fno-strict-aliasing -c "$dir/nt.c" -o "$dir/nt.o"
"$cc" -Os -std=gnu99 -c "$full/compat.c" -o "$dir/compat.o"
"$cc" -Os -std=gnu99 -c "$full/terminal.c" -o "$dir/terminal.o"
native=$full/../../../../../../docs/com.mtk.map/lmx_commander/native
python3 "$full/paint_port.py" "$native/gui" "$dir/headers"
vendor=$full/../../../../../../third_party/lmx_c99_compact/vendor
# Use the independent path parser, without a browser DOM or network loader.
svg=$vendor/libsvgtiny
sed '/^#include "svgtiny_internal.h"/d' "$svg/src/svgtiny_path.c" > "$dir/svg_path.inc"
cp "$svg/COPYING" "$dir/libsvgtiny-COPYING.txt"
"$cc" -Os -std=gnu99 -I"$dir" -I"$dir/pdf/pdfio" -I"$vendor/yxml" \
    -I"$svg/include" -I"$svg/src" -c "$full/document.c" -o "$dir/document.o"
for variant in console gdi; do
    case $variant in
        console) subsystem=-mconsole; draw=; document= ;;
        gdi) subsystem=-mwindows; draw=-DNT_GDI; document=$dir/document.o ;;
    esac
    "$cc" -Os -std=gnu99 $draw -I"$dir/headers" -I"$native/gui" -c "$full/picture.c" -o "$dir/picture.o"
    "$cc" -Os -std=gnu99 -c "$full/$variant.c" -o "$dir/$variant.o"
    "$cc" $flags "$subsystem" -static-libgcc -Wl,--gc-sections -s \
        -o "$dir/$variant.exe" "$dir/nt.o" "$dir/terminal.o" "$dir/picture.o" "$dir/$variant.o" "$dir/compat.o" \
        $document -Wl,-Map,"$dir/$variant.map" \
        -Wl,--start-group "$dir/commander.a" "$dir/https/https.a" -Wl,--end-group \
        -lws2_32 -ladvapi32 -luser32 -lgdi32
done
