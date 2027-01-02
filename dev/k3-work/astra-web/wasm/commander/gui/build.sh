#!/bin/sh
# Compile the shared Commander SDL client against the WASI software renderer.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh build.sh WASI_STAGE' >&2; exit 2; }
gui=$(cd "$(dirname "$0")" && pwd)
base=$(dirname "$gui")
root=$(cd "$base/../../../../.." && pwd)
native=$root/docs/com.mtk.map/lmx_commander/native
vendor=$root/third_party/lmx_c99_compact/vendor
stage=$(cd "$1" && pwd)
dest=$stage/gui
mkdir -p "$dest"
compile() {
    "${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
        -mllvm -wasm-use-legacy-eh=true -std=gnu11 "${OPT:--O1}" -g0 -fno-lto \
        -D_GNU_SOURCE -DNDEBUG -D_WASI_EMULATED_MMAN -D_WASI_EMULATED_SIGNAL \
        -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_PROCESS_CLOCKS \
        -fno-sanitize=undefined -Werror=implicit-function-declaration \
        -I"$base/include" -I"$native" -I"$native/gui" -I"$vendor" -I"$vendor/sdl3/include" \
        -I"$vendor/stb" -I"$vendor/utf8" -I"$vendor/libvterm/include" -I"$stage/window" \
        -I"$dest" -include "$base/include/host.h" -DNC_GUI -DNC_AUDIO -DNC_PHOTO_WEBP \
        -c "$@"
}
set --
extra=
if [ "${NC_SDL_CHECK:-0}" = 1 ]; then
    set -- -DNC_SDL_TEST
    extra="video/dummy/SDL_nullvideo video/dummy/SDL_nullevents"
else
    rm -f "$dest/SDL_nullvideo.o" "$dest/SDL_nullevents.o"
fi
python3 "$gui/prepare.py" "$native/gui" "$dest"
compile "$@" -include "$base/posix/port.h" "$dest/port_sdl.c" -o "$dest/port_sdl.o"
sh "$native/gui/embed_font.sh" "${NC_FONT_TTF:-/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf}" "$dest/nc_font_ttf.inc"
compile "$native/gui/font_stb.c" -o "$dest/font_stb.o"

# Bring in the upstream window, input, clipboard, and event dispatch machinery
# omitted by the surface-only WASI archive. SDL software surfaces, fonts, blits,
# and pixel formats use the same ABI as the shared C library.
sdl=$vendor/sdl3/src
for unit in SDL stdlib/SDL_getenv events/SDL_categories events/SDL_clipboardevents events/SDL_displayevents \
    events/SDL_dropevents events/SDL_events events/SDL_keyboard events/SDL_keymap \
    events/SDL_keysym_to_keycode events/SDL_keysym_to_scancode events/SDL_mouse \
    events/SDL_pen events/SDL_scancode_tables events/SDL_touch events/SDL_windowevents \
    events/imKStoUCS video/SDL_clipboard video/SDL_video video/dummy/SDL_nullframebuffer \
    node_window locale/SDL_locale locale/unix/SDL_syslocale \
    events/SDL_eventwatch events/SDL_quit render/SDL_render render/SDL_yuv_sw render/software/SDL_render_sw render/software/SDL_blendfillrect render/software/SDL_blendline render/software/SDL_blendpoint render/software/SDL_drawline render/software/SDL_drawpoint render/software/SDL_triangle power/SDL_power io/SDL_iostream io/SDL_asyncio io/generic/SDL_asyncio_generic \
    filesystem/SDL_filesystem filesystem/dummy/SDL_sysfilesystem filesystem/dummy/SDL_sysfsops \
    tray/SDL_tray_utils tray/dummy/SDL_tray $extra ; do
    set -- "$sdl/$unit.c"
    case "$unit" in
        node_window) set -- "$gui/video.c" ;;
        video/SDL_video) set -- -DSDL_VIDEO_DRIVER_PRIVATE -include "$gui/config.h" "$@" ;;
        stdlib/SDL_getenv) set -- -DHAVE_GETENV -DHAVE_SETENV -DHAVE_UNSETENV "$@" ;;
        io/SDL_iostream) set -- -DHAVE_STDIO_H -DHAVE_FSEEKO -DHAVE_SYS_STAT_H -DHAVE_LIMITS_H "$@" ;;
        events/SDL_keysym*|events/SDL_scancode_tables|events/imKStoUCS) set -- -DSDL_VIDEO_DRIVER_X11 "$@" ;;
    esac
    if [ -n "$extra" ]; then set -- -DNC_SDL_TEST "$@"; fi
    compile -Wno-macro-redefined -DSDL_BUILDING_LIBRARY -DDYNAPI_NEEDS_DLOPEN -DSDL_DISABLE_ALLOCA \
        -DSDL_TIMER_UNIX -DSDL_CAMERA_DISABLED -DSDL_AUDIO_DISABLED \
        -DHAVE_NANOSLEEP -DHAVE_CLOCK_GETTIME -DHAVE_LIBC -DHAVE_MALLOC -DHAVE_STDLIB_H \
        -DSDL_DISABLE_IMMINTRIN_H -I"$vendor/sdl3/include/build_config" -I"$sdl" \
        "$@" -o "$dest/${unit##*/}.o"
done
