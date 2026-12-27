#!/bin/sh
# Use the original SDK build as a source of flags. Pass this file as
# a compiler driver only in an isolated Linux test build.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
is_host=0
for arg do
    case "$arg" in */compact/host.c) is_host=1 ;; esac
done
if [ "$is_host" = 1 ]; then
    # Link a second, private executable. The public .so keeps its ordinary
    # allocator and export list. A subshell preserves the original arguments.
    (
        for arg do
            shift
            case "$arg" in
                -shared|-Wl,--version-script=*) continue ;;
                */liblmx.so) test_program="$arg.allocation"; arg=$test_program ;;
            esac
            set -- "$@" "$arg"
        done
        gcc -Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc "$here/allocation.c" "$@"
        "$test_program"
        rm "$test_program"
    )
fi
exec gcc "$@"
