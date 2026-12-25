#!/bin/sh
# From Linux, with the same seed-built Tool and TinyCC as the native UI.
set -eu
[ "$#" -eq 1 ] || { echo "usage: tools.sh TOOL" >&2; exit 2; }
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")/.." && pwd)
root=$(cd "$here/../../../.." && pwd)
vendor=$root/third_party/lmx_c99_compact/vendor
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' TERM INT HUP
work=$(cd "$work" && pwd)
mkdir -p "$work/src/modules" "$work/bin" "$work/apps" "$work/tracks/sub"
cp "$here/tools_ui.lm2" "$here/../playlist.lm2" "$here/tests/tools.lm2" "$here/tests/calculator.lm2" "$work/src/modules/"
printf '%s\n' 'CommanderCheck.start\run()' > "$work/program.lm2"
"$tool" "$here/../../validation/native/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$tool.build" "${ATOMIC:-}"
${CC:-tcc} $CFLAGS -std=c99 -I"$here" -I"$vendor/miniaudio" -I"$vendor/decnumber" \
    -DDECNUMDIGITS=34 -DLMX_TEST_AUDIO -o "$work/bin/lmx" "$work/bin/lmx.c" \
    "$vendor/decnumber/decNumber.c" "$vendor/decnumber/decContext.c" -ldl $LIBS
cd "$work"
printf '[Desktop Entry]\r\nName=Viewer\r\nName[ru]=Тест\r\nType=Application\r\nIcon=orange\r\nExec=touch ran\r\n[Desktop Action New]\r\nName=Other\r\n' > apps/viewer.desktop
printf '[Desktop Entry]\nType=Application\nName=Editor\n' > apps/edit.desktop
printf '[Desktop Entry]\nType=Application\nName=Hidden\nHidden=true\n' > apps/hidden.desktop
printf '[Desktop Entry]\nType=Application\nName=Other\nNoDisplay=yes\n' > apps/private.desktop
printf '[Desktop Entry]\nType=Link\nName=Link\n' > apps/link.desktop
printf '[Desktop Entry]\nType=Application\nName=\033[1m\n' > apps/control.desktop
printf '[Desktop Entry]\nType=Application\nName=\300\200\n' > apps/utf8.desktop
cp apps/edit.desktop outside.desktop
ln -s ../outside.desktop apps/alias.desktop
mkfifo apps/pipe.desktop
ffmpeg -v error -f lavfi -i 'sine=frequency=440:duration=6' tracks/2.mp3
ffmpeg -v error -f lavfi -i 'sine=frequency=660:duration=1' tracks/10.MP3
cp tracks/2.mp3 tracks/sub/other.mp3
ln -s sub/other.mp3 tracks/link.mp3
./bin/lmx
test ! -e ran
