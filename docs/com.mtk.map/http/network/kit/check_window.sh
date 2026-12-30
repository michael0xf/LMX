#!/bin/sh
# Inspect this exact Linux runtime, not an SDL installation from the host.
set -eu
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
require_graphics
[ "$#" -ge 2 ] || { echo 'Usage: sh check_window.sh TOOL FOLDER [--runtime] [--open]' >&2; exit 2; }
tool=$(realpath "$1")
folder=$(cd "$2" && pwd -P)
shift 2
unset CHECK_RUNTIME CHECK_OPEN
for flag in "$@"; do
    case "$flag" in
        --runtime) export CHECK_RUNTIME=1 ;;
        --open) export CHECK_OPEN=1 ;;
        *) echo "Unexpected option $flag" >&2; exit 2 ;;
    esac
done
here=$(cd "$(dirname "$0")" && pwd -P)
cd "$here/../../../../.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$work/src/modules" "$work/product"
cp "$here/check_window.lm2" "$work/src/modules/"
cp docs/com.mtk.map/validation/native/recipe.lm2 "$work/"
printf '%s\n' 'KitWindow.start\run()' > "$work/program.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/product"
. tools/lmx_dev/target_row.sh
if [ -x "$folder/ld-musl-x86_64.so.1" ]; then
    # Compile the test against the same libc as the GUI. A host-side
    # glibc dlopen cannot be used for this runtime.
    lmx_target "$tool.build" ""
    set --
    for lib in $LIBS; do [ "$lib" = -latomic ] || set -- "$@" "$lib"; done
    cp "$folder/ld-musl-x86_64.so.1" "$work/product/"
    ln -s ld-musl-x86_64.so.1 "$work/product/libc.musl-x86_64.so.1"
    "${MUSL_CC:-musl-gcc}" $CFLAGS -std=c99 -DLMX_BUNDLED_MUSL -DSDL_MAIN_HANDLED \
        -I"$work" -Ithird_party/lmx_c99_compact/vendor/sdl3/include \
        -Ithird_party/sljit/sljit_src -Wl,--no-dynamic-linker "-Wl,-rpath-link,$work/product:$folder" \
        -o "$work/product/lmx-gui" docs/com.mtk.map/lmx_commander/native/gui/launch.c \
        "$folder/libSDL3.so.0" -ldl "$@"
    cd "$folder"
    "$work/product/ld-musl-x86_64.so.1" --library-path "$folder" "$work/product/lmx-gui"
    exit 0
fi
lmx_target "$tool.build" "${ATOMIC:-}"
"${CC:-tcc}" $CFLAGS -std=c99 -DSDL_MAIN_HANDLED -Ithird_party/lmx_c99_compact/vendor/sdl3/include \
    -o "$work/product/lmx" "$work/product/lmx.c" "$folder/libSDL3.so.0" -ldl $LIBS
cd "$folder"
LD_LIBRARY_PATH="$folder${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" "$work/product/lmx"
