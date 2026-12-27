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
if [ "$LMX_KIT_TARGET" = linux ]; then set -- -include "$here/linux-c99.h" "$@"; fi
if [ "$LMX_KIT_TARGET" = static ]; then set -- -static "$@"; fi
exec "$LMX_KIT_CC" "$@"
