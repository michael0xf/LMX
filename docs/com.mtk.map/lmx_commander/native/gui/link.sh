# Sourced by build.sh after the target's C99 flags have been selected.
# Keep the GUI in a separate output directory so .lmx matches its executable.
gui=$here/gui
CFLAGS="$CFLAGS -DNC_GUI -I$vendor/sdl3/include"
if [ "${NC_SDL_CHECK:-0}" = 1 ]; then CFLAGS="$CFLAGS -DNC_SDL_TEST"; fi
set -- "$gui/port_sdl.c"
case $target in
    win)
        # MinGW can resolve imports from the actual runtime DLLs.
        LIBS="$LIBS -luser32 -lshell32 -lgdi32"
        if "${CC:-tcc}" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __MINGW64__ '; then
            set -- "$@" "$out/nc_image.dll" "$out/SDL3.dll" "$out/ncfont.dll" -mwindows
        else
            # TinyCC accepts a .def as an import library. Use only actual calls.
            {
                echo 'LIBRARY SDL3.dll'
                echo EXPORTS
                grep -hEo 'SDL_[a-zA-Z0-9_]+\(' "$gui/port_sdl.c" "$gui/screen_view.h" "$gui/divider.h" "$gui/app_icons.h" "$gui/item_previews.h" "$gui/key_maps.h" "$gui/key_compose.h" "$gui/nav_faces.h" "$gui/key_faces.h" "$gui/picture.h" "$gui/paint.h" "$gui/paint_frames.h" "$gui/math_plot.h" "$gui/editor_test.h" "$here/tests"/sdl_*.h |
                    tr -d '(' | grep -E '^SDL_[A-Z][a-z]' | grep -v '^SDL_CreateThread$' | sort -u
                echo SDL_CreateThreadRuntime
                echo SDL_IOFromDynamicMem
                echo SDL_UCS4ToUTF8
                echo SDL_strcasecmp
                echo SDL_free
            } > "$dir/SDL3.def"
            printf '%s\n' 'LIBRARY ncfont.dll' EXPORTS nc_font_open nc_font_close nc_font_draw > "$dir/ncfont.def"
            printf '%s\n' 'LIBRARY nc_image.dll' EXPORTS nc_image_decode nc_image_decode_page nc_image_free nc_image_encode nc_image_release nc_image_decode_source nc_image_encode_source nc_gif_read nc_gif_write > "$dir/nc_image.def"
            grep -E '^NC_IMAGE_API ' "$here/pdf/port_pdf_api.h" | grep -Eo 'nc_pdf_[a-zA-Z0-9_]+\(' | tr -d '(' >> "$dir/nc_image.def"
            set -- "$@" "$dir/nc_image.def" "$dir/SDL3.def" "$dir/ncfont.def" -Wl,-subsystem=gui
        fi ;;
    linux)
        if [ "${LMX_BUNDLED_MUSL:-0}" = 1 ]; then
            CFLAGS="$CFLAGS -DLMX_BUNDLED_MUSL"
            set -- "$@" "-L$out" "-Wl,-rpath-link,$out" -l:libSDL3.so.0 -lncfont -lnc_image -Wl,--no-dynamic-linker
        else
            set -- "$@" "-L$out" -lSDL3 -lncfont -lnc_image '-Wl,-rpath=$ORIGIN'
        fi ;;
    mac)
        if "${CC:-tcc}" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __clang__ '; then
            CFLAGS="$CFLAGS -DNC_MAC_APPS"
            set -- "$@" "$gui/apps_mac.m" -framework Carbon -framework CoreFoundation -framework AppKit -framework CoreGraphics
        fi
        set -- "$@" "-L$out" -lSDL3 -lncfont -lnc_image ;;
esac
