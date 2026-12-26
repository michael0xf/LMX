#!/bin/sh
# The package builder accepts -l names. As in shared/secure/build.sh,
# also accept a path to the installed runtime without a development symlink.
set -eu
for arg do
    if [ "$arg" = -c ]; then exec "$BUSINESS_CC" "$@"; fi
done
if [ -z "${SODIUM:-}" ]; then
    SODIUM=-lsodium
    if [ "${TARGET:-}" != win ]; then
        for f in /usr/lib/*/libsodium.so.23 /lib/*/libsodium.so.23; do
            if [ -f "$f" ]; then SODIUM=$f; break; fi
        done
    fi
fi
here=$(cd "$(dirname "$0")" && pwd)
exec "$BUSINESS_CC" -I"$LMX_LIBRARIES/libsodium/src/libsodium/include" \
    -I"$here/../../../lmx_commander/native" "$@" "$SODIUM"
