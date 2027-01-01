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
if [ "$LMX_KIT_TARGET" = win ]; then
    # The same package rows serve TinyCC and GCC. With MinGW use SDK
    # import libraries and compile the generated unit with Winsock 2 first.
    for arg do
        shift
        case "$arg" in
            -ladvapi32.lib|*/pins_advapi32.def) arg=-ladvapi32 ;;
            # Keep dyad's local fallback distinct from the Winsock import in libpq.
            */dyad.c) set -- "$@" -Dinet_ntop=lmx_dyad_inet_ntop ;;
            */lmx.c) set -- "$@" -DMICROSOFT_WINDOWS_WINBASE_H_DEFINE_INTERLOCKED_CPLUSPLUS_OVERLOADS=0 -include winsock2.h ;;
        esac
        set -- "$@" "$arg"
    done
    set -- -Os -static -s "$@"
fi
if [ "$LMX_KIT_TARGET" = linux ]; then
    # gui/link.sh supplies the flags for the bundled dynamic loader.
    if [ "${LMX_BUNDLED_MUSL:-0}" != 1 ]; then set -- -static "$@"; fi
    set -- -Os -s "$@"
fi
if [ "$LMX_KIT_TARGET" = host ] || [ "$LMX_KIT_TARGET" = arm64-gnu ]; then
    set -- -include "$here/linux-c99.h" "$@"
    # Object-only C99 probes do not need link flags or optimization.
    if [ "${LMX_C99_PROBE:-0}" != 1 ]; then
        set -- -Os -s "$@"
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
# Commander links two archives of LMX adapters. Their entry points may
# be reached later by an LMX program even without a direct C reference.
# Scope retention to these archives, never to system or compiler libraries.
case " $* " in
    *"/lmx_commander "*|*"/lmx_commander.exe "*)
        for arg do
            shift
            case "$arg" in
                */https.a|*/liblmx_server_clients.a)
                    if [ "$LMX_KIT_TARGET" = mac ]; then
                        set -- "$@" -Xlinker -force_load -Xlinker "$arg"
                    else
                        set -- "$@" -Wl,--whole-archive "$arg" -Wl,--no-whole-archive
                    fi ;;
                *) set -- "$@" "$arg" ;;
            esac
        done ;;
esac
exec "$LMX_KIT_CC" "$@"
