#!/bin/sh
# Native dependencies for the single translation unit emitted by the Tool.
set -eu
for arg do
    if [ "$arg" = -c ]; then exec "$WINDOWS_CC" "$@"; fi
done
here=$(cd "$(dirname "$0")" && pwd)
exec "$WINDOWS_CC" -I"$here" -I"$here/.." \
    -I"$LMX_LIBRARIES/libsodium/src/libsodium/include" "$@" \
    "$here/pins_advapi32.def" "$here/sodium.def"
