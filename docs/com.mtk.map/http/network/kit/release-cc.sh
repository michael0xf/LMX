#!/bin/sh
# Vendor assertions use __FILE__. Compile from the repository root so the
# installation path of the build machine is not part of the executable.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
if [ "$(pwd -P)" = "$root" ]; then
    for arg do
        shift
        if [ "${LMX_KIT_NO_ATOMIC:-0}" = 1 ]; then
            case "$arg" in -latomic|*/libatomic.so.1|"${ATOMIC:-/dev/null}") continue ;; esac
        fi
        case "$arg" in
            "$root"/*.c) arg=${arg#"$root"/} ;;
            -I"$root"/*) arg=-I${arg#-I"$root"/} ;;
        esac
        set -- "$@" "$arg"
    done
fi
if [ "$LMX_KIT_TARGET" = linux ]; then
    set -- -include "$here/linux-c99.h" "$@"
    # Object-only C99 probes do not need link flags or optimization.
    if [ "${LMX_C99_PROBE:-0}" != 1 ]; then
        set -- -Os -ffunction-sections -fdata-sections -Wl,--gc-sections -s "$@"
    fi
fi
if [ "$LMX_KIT_TARGET" = static ]; then
    # Built-in runtime objects can carry source and SDK paths even with -g0.
    # Strip the final ELF during the link, before hashing its bytes.
    for arg do
        if [ "$arg" = -c ]; then exec "$LMX_KIT_CC" -static "$@"; fi
    done
    set -- -static -s "$@"
fi
exec "$LMX_KIT_CC" "$@"
