#!/bin/sh
# Pass a directory with the platform DLLs or shared objects and a fresh
# directory for the two BMP captures. Do not replace a normal executable.
set -eu
[ "$#" = 3 ] || { echo 'usage: sh gui/check.sh TOOL RUNTIME NEW_CAPTURE_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
mkdir "$3"
out=$(cd "$3" && pwd -P)
mkdir "$out/Left" "$out/Right" "$out/bin"
printf "%s\n" mix-probe 漢字 > "$out/probe.txt"
cp "$here"/../../layout.lmx "$here"/../../menus.lmx "$out/Left/"
cp "$here"/../../example.lmx "$out/Right/"
# Reuse the exact two-pixel decoder fixtures, including one truncated PNG.
"${PYTHON:-python3}" -B - "$here" "$out/Left" <<'PYDATA'
from pathlib import Path
import runpy, sys
data = runpy.run_path(str(Path(sys.argv[1]) / 'image_check.py'))
for name, kind in zip(('a.bmp', 'b.gif', 'c.jpg', 'd.png', 'e.webp'),
                      ('BMP', 'GIF', 'JPEG', 'PNG', 'WEBP')):
    (Path(sys.argv[2]) / name).write_bytes(data[kind])
(Path(sys.argv[2]) / 'f.png').write_bytes(data['PNG'][:9])
PYDATA
app=lmx_commander
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) app=lmx_commander.exe; cp "$2/SDL3.dll" "$2/ncfont.dll" "$2/nc_image.dll" "$out/bin/" ;;
    Darwin) cp "$2"/lib*.dylib "$out/bin/" ;;
    *) cp "$2"/lib*.so* "$out/bin/" ;;
esac
NC_SDL=1 NC_SDL_CHECK=1 sh "$here/../build.sh" "$1" "$out/bin"
cd "$out"
export LMX_LEFT=Left LMX_RIGHT=Right
unset LMX_COMMANDER_API LMX_COMMANDER_PIPE LMX_COMMANDER_SOCKET
SDL_VIDEO_DRIVER=dummy "$out/bin/$app"
test -s landscape.bmp && test -s portrait.bmp
