#!/bin/sh
# Build only the SDL3 runtime, out of tree. Commander itself uses TinyCC.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" = 1 ] || { echo 'usage: sh gui/build_sdl.sh OUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
src=$(cd "$here/../../../../../third_party/lmx_c99_compact/vendor/sdl3" && pwd -P)
mkdir -p "$1"
out=$(cd "$1" && pwd -P)
case "$out/" in "$src/"*) echo "choose OUT outside the SDL sources" >&2; exit 2 ;; esac
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
# CC may be TinyCC in the parent build. This dependency uses the system compiler.
export CC=${SDL_CC:-cc}
set -- -DCMAKE_BUILD_TYPE=MinSizeRel -DSDL_SHARED=ON -DSDL_STATIC=OFF \
    -DSDL_TEST_LIBRARY=OFF -DSDL_EXAMPLES=OFF -DSDL_TESTS=OFF -DSDL_INSTALL=OFF \
    -DSDL_VIDEO=ON -DSDL_RENDER=ON -DSDL_AUDIO=OFF -DSDL_CAMERA=OFF \
    -DSDL_JOYSTICK=OFF -DSDL_HAPTIC=OFF -DSDL_SENSOR=OFF -DSDL_HIDAPI=OFF \
    -DSDL_GPU=OFF -DSDL_POWER=OFF -DSDL_DIALOG=OFF -DSDL_TRAY=OFF \
    -DSDL_VULKAN=OFF -DSDL_KMSDRM=OFF -DSDL_OFFSCREEN=OFF -DSDL_DUMMYVIDEO=ON
alias_name=
case $(uname -s) in
    Linux)
        runtime=libSDL3.so.0
        alias_name=libSDL3.so
        case ${NC_SDL_HEADLESS:-0} in
            0) # Wayland needs a texture renderer to present a window surface.
                set -- "$@" -DSDL_OPENGL=OFF -DSDL_OPENGLES=ON \
                    -DSDL_X11="${NC_SDL_X11:-ON}" -DSDL_WAYLAND="${NC_SDL_WAYLAND:-ON}" ;;
            1) set -- "$@" -DSDL_X11=OFF -DSDL_WAYLAND=OFF -DSDL_DBUS=OFF \
                    -DSDL_IBUS=OFF -DSDL_OPENGL=OFF -DSDL_OPENGLES=OFF \
                    -DSDL_UNIX_CONSOLE_BUILD=ON -DSDL_OFFSCREEN=ON ;;
            *) echo "NC_SDL_HEADLESS must be 0 or 1" >&2; exit 2 ;;
        esac ;;
    Darwin)
        runtime=libSDL3.0.dylib
        alias_name=libSDL3.dylib
        # The temporary CMake directory is deleted before linking Commander.
        set -- "$@" -DCMAKE_BUILD_WITH_INSTALL_NAME_DIR=ON -DCMAKE_INSTALL_NAME_DIR=@loader_path \
            -DSDL_OPENGL=OFF -DSDL_OPENGLES=OFF -DSDL_METAL=ON -DSDL_RENDER_METAL=ON
        if [ -n "${CMAKE_OSX_ARCHITECTURES:-}" ]; then
            set -- "$@" -DCMAKE_OSX_ARCHITECTURES="$CMAKE_OSX_ARCHITECTURES"
        fi ;;
    MINGW*|MSYS*|CYGWIN*)
        runtime=SDL3.dll
        set -- "$@" -DSDL_OPENGL=OFF -DSDL_OPENGLES=OFF -DSDL_RENDER_D3D=OFF \
            -DSDL_RENDER_D3D11=OFF -DSDL_RENDER_D3D12=OFF
        if [ -z "${CMAKE_GENERATOR:-}" ]; then
            if command -v ninja >/dev/null; then set -- "$@" -G Ninja
            else set -- "$@" -G 'MinGW Makefiles'; fi
        fi ;;
    *) echo "unsupported SDL host: $(uname -s)" >&2; exit 2 ;;
esac
cmake -S "$src" -B "$work" "$@"
cmake --build "$work" --config MinSizeRel --target SDL3-shared --parallel "${JOBS:-2}"
product=$work/$runtime
if [ ! -f "$product" ]; then product=$work/MinSizeRel/$runtime; fi
cp -L "$product" "$out/$runtime"
if [ -n "$alias_name" ]; then ln -sf "$runtime" "$out/$alias_name"; fi
cp "$src/LICENSE.txt" "$out/SDL3-LICENSE.txt"
echo "built $out/$runtime"
