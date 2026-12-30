#!/bin/sh
# Native build. Only install a complete GUI with a desktop video driver.
set -eu
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
require_graphics
fail() { echo "$*" >&2; exit 2; }
usage() { fail 'usage: sh window.sh --runtime OUT | KIT GUI_DIR | [--no-audio] KIT --build TOOL'; }
[ "$#" -eq 2 ] || [ "$#" -eq 3 ] || usage
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
native=$root/docs/com.mtk.map/lmx_commander/native
gui=$native/gui
vendor=$root/third_party/lmx_c99_compact/vendor
unset NC_SDL_CHECK NC_MIRROR_RUNTIME LMX_COMPARE_FRAME LMX_TEST_AUDIO IMAGE_TARGET
exe=lmx_commander
case $(uname -s) in
    Linux) TARGET=linux; lib=libSDL3.so.0; font=build_font_linux ;;
    Darwin) TARGET=mac; lib=libSDL3.0.dylib; font=font_mac ;;
    MINGW*|MSYS*|CYGWIN*) TARGET=win; lib=SDL3.dll; font=font_win; exe=$exe.exe ;;
    *) fail 'Use Linux, MSYS2 UCRT64 or macOS.' ;;
esac
export TARGET
if [ "$1" = --runtime ]; then
    [ "$#" -eq 2 ] || usage
    dest=$2
    mode=runtime
else
    if [ "$2" = --build ]; then
        [ "$#" -eq 3 ] || usage
        mode=build
    else
        [ "$#" -eq 2 ] || usage
        if [ "${LMX_NO_AUDIO:-0}" = 1 ] && ! window_without_audio "$2"; then
            fail 'Use noaudio KIT --build TOOL to rebuild a window without playback.'
        fi
        mode=copy
    fi
    kit=$(cd "$1" && pwd -P)
    installed=lmx${exe#lmx_commander}
    test -f "$kit/terminal/$installed" && test -d "$kit/licenses" || fail 'Expected the terminal kit for this OS.'
    dest=$kit/window
fi
[ ! -e "$dest" ] && [ ! -L "$dest" ] || fail "Already exists: $dest"
stage=$(mktemp -d "$(dirname "$dest")/.window.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' INT TERM HUP
mkdir "$stage/window"
if [ -n "${SDL_RUNTIME:-}" ]; then
    [ -z "${SDL3_NATIVE:-}" ] || fail 'Set either SDL_RUNTIME or SDL3_NATIVE.'
    runtime=$SDL_RUNTIME
else
    runtime=$stage/runtime
    mkdir "$runtime"
    if [ -n "${SDL3_NATIVE:-}" ]; then
        cp -L "$SDL3_NATIVE" "$runtime/$lib"
    else
        NC_SDL_HEADLESS=0 sh "$gui/build_sdl.sh" "$runtime"
    fi
    sh "$gui/$font.sh" "$runtime"
    sh "$gui/build_image.sh" "$runtime"
fi
sh "$here/runtime.sh" -- "$runtime" "$stage/window"
case $mode in
    copy)
        cp "$2/$exe" "$2/lmx_commander.lmx" "$stage/window/"
        sh "$here/catalogue.sh" --copy "$2/lmx.sqlite" "$stage/window" ;;
    build)
        NC_SDL=1 sh "$native/build.sh" -- "$3" "$stage/window"
        # The user-facing catalogue is lmx.sqlite. Keep the optional MCP
        # source export out of this new window distribution.
        rm -f "$stage/window/lmx_commander.sqlite" ;;
esac
if [ "$mode" != runtime ]; then
    mv "$stage/window/$exe" "$stage/window/$installed"
    mv "$stage/window/lmx_commander.lmx" "$stage/window/lmx.lmx"
fi
# A copy-only installation can be made without the LMX compiler.
checker=${TOOL:-}
if [ "$mode" = build ]; then checker=$3; fi
set -- "$stage/window"
if [ "$mode" = runtime ]; then set -- "$@" --runtime; fi
if [ "$TARGET" = linux ] && [ -n "$checker" ]; then
    sh "$here/check_window.sh" -- "$checker" "$@"
else
    "${PYTHON:-python3}" -B "$here/check_window.py" "$@"
fi
if [ "$mode" != runtime ]; then
    # Generate the same notices as a kit built with its window from the
    # outset. Keep the terminal's notices in place when adding the window.
    sh "$here/licenses.sh" "$stage" "$TARGET"
    set -- SDL3.txt HIDAPI.txt yuv2rgb.txt dr_libs.txt kissfft.txt stb.txt libwebp.txt libwebp-PATENTS.txt NOTICES.txt
    if [ -f "$stage/licenses/miniaudio.txt" ]; then set -- "$@" miniaudio.txt; fi
    if [ -f "$stage/licenses/DB-NOTICES.txt" ]; then set -- "$@" DB-NOTICES.txt; fi
    for name do
        label=$name
        if [ "$name" = NOTICES.txt ]; then label=window-NOTICES.txt; fi
        if [ -e "$kit/licenses/$label" ]; then
            cmp "$stage/licenses/$name" "$kit/licenses/$label" || fail "Existing license differs: $label"
        else
            cp "$stage/licenses/$name" "$kit/licenses/$label"
        fi
    done
fi
mv "$stage/window" "$dest"
echo "Ready: $dest"
