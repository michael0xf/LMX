#!/bin/sh
# Check the public codec API against a built runtime, without SDL or an LMX tool.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" = 1 ] || { echo 'Usage: sh gui/image_roundtrip.sh RUNTIME_DIR' >&2; exit 2; }
runtime=$(cd "$1" && pwd -P)
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT TERM HUP
compiler=${CC:-cc}
case $(uname -s) in
    Darwin) set -- "$runtime/libnc_image.dylib" ;;
    MINGW*|MSYS*|CYGWIN*)
        set -- "$runtime/nc_image.dll"
        case "$compiler" in
            *tcc|*tcc.exe)
                printf '%s\n' 'LIBRARY nc_image.dll' EXPORTS nc_image_decode nc_image_decode_page nc_image_free nc_image_encode nc_image_release nc_image_decode_source nc_image_encode_source nc_gif_read > "$out/nc_image.def"
                set -- "$out/nc_image.def" ;;
        esac ;;
    *) set -- "$runtime/libnc_image.so" ;;
esac
"$compiler" -std=c99 -I"$here" -o "$out/check" "$here/image_roundtrip.c" "$@"
PATH="$runtime:$PATH" LD_LIBRARY_PATH="$runtime" DYLD_LIBRARY_PATH="$runtime" "$out/check"
