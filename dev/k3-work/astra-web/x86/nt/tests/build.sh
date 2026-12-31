#!/bin/bash
# Build the guest checks against the same headers and entry point as Full.
set -eu
nt=$(cd "$(dirname "$0")/.." && pwd)
root=$(cd "$nt/../../../../.." && pwd)
native=$root/docs/com.mtk.map/lmx_commander/native
full=$nt/full
out=${1:?usage: bash tests/build.sh OUTPUT}
mkdir -p "$out/headers"
python3 -B "$full/headers.py" "$native" "$root/third_party/lmx_c99_compact/vendor" "$out/headers"
cc=$full/cc.sh
flags=(-Os -std=gnu99 -static-libgcc -Wl,--gc-sections,--no-insert-timestamp,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0,--stack,8388608)
"$cc" "${flags[@]}" -I"$out/headers" -I"$full" -I"$native/win" -I"$native" \
    "$nt/tests/probe.c" "$full/compat.c" "$full/terminal.c" -o "$out/probe.exe" \
    -lws2_32 -ladvapi32 -luser32
if [ -n "${NT4_DLLS:-}" ]; then
    python3 -B "$nt/check-exports.py" "$NT4_DLLS" "$out/probe.exe"
fi
