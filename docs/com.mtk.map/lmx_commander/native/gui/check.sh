#!/bin/sh
# Pass a directory with the platform DLLs or shared objects and a fresh
# directory for the two BMP captures. Do not replace a normal executable.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" = 3 ] || { echo 'usage: sh gui/check.sh TOOL RUNTIME NEW_CAPTURE_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
mkdir "$3"
out=$(cd "$3" && pwd -P)
mkdir "$out/Left" "$out/Right" "$out/bin"
printf "%s\n" mix-probe 漢字 > "$out/probe.txt"
cp "$here"/../../layout.lmx "$here"/../../menus.lmx "$out/Left/"
cp "$here"/../../example.lmx "$out/Right/"
sh "$here/image_roundtrip.sh" "$2"
# Reuse the exact two-pixel decoder fixtures, including one truncated PNG.
sh "$here/image_check.sh" -- "$1" "$2" --fixtures "$out/Left"
app=lmx_commander
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) app=lmx_commander.exe; cp "$2/SDL3.dll" "$2/ncfont.dll" "$2/nc_image.dll" "$out/bin/" ;;
    Darwin) cp "$2"/lib*.dylib "$out/bin/" ;;
    *) cp "$2"/lib*.so* "$out/bin/" ;;
esac
NC_SDL=1 NC_SDL_CHECK=1 sh "$here/../build.sh" -- "$1" "$out/bin"
cd "$out"
export LMX_LEFT=Left LMX_RIGHT=Right
unset LMX_COMMANDER_API LMX_COMMANDER_PIPE LMX_COMMANDER_SOCKET
SDL_VIDEO_DRIVER=dummy "$out/bin/$app"
test -s landscape.bmp && test -s portrait.bmp
LMX_SDL_PAINT=1 SDL_VIDEO_DRIVER=dummy "$out/bin/$app"
test -s Left/paint-copy.png
LMX_SDL_MATH=1 SDL_VIDEO_DRIVER=dummy "$out/bin/$app"

# Three 24x16 frames (red, green, blue) with 100, 200 and 300 ms delays.
# Keep the input independent from the encoder under test.
mkdir Gif
{
    printf '\107\111\106\070\071\141\030\000\020\000\201\000\000\377\000\000'
    printf '\000\000\000\000\000\000\000\000\000\041\377\013\116\105\124\123'
    printf '\103\101\120\105\062\056\060\003\001\000\000\000\041\371\004\010'
    printf '\012\000\000\000\054\000\000\000\000\030\000\020\000\000\010\042'
    printf '\000\001\010\034\110\260\240\301\203\010\023\052\134\310\260\241'
    printf '\303\207\020\043\112\234\110\261\242\305\213\030\063\152\334\150'
    printf '\060\040\000\041\371\004\010\024\000\000\000\054\000\000\000\000'
    printf '\030\000\020\000\201\000\377\000\000\000\000\000\000\000\000\000'
    printf '\000\010\042\000\001\010\034\110\260\240\301\203\010\023\052\134'
    printf '\310\260\241\303\207\020\043\112\234\110\261\242\305\213\030\063'
    printf '\152\334\150\060\040\000\041\371\004\010\036\000\000\000\054\000'
    printf '\000\000\000\030\000\020\000\201\000\000\377\000\000\000\000\000'
    printf '\000\000\000\000\010\042\000\001\010\034\110\260\240\301\203\010'
    printf '\023\052\134\310\260\241\303\207\020\043\112\234\110\261\242\305'
    printf '\213\030\063\152\334\150\060\040\000\073'
} > Gif/a.gif
LMX_LEFT=Gif LMX_SDL_GIF=1 SDL_VIDEO_DRIVER=dummy "$out/bin/$app"
test -s Gif/a-paint.png
test -s Gif/out.gif
