#!/bin/sh
# From Linux, with the same seed-built Tool and TinyCC as the native UI.
set -eu
. "$(dirname "$0")/../build_options.sh"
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
sound=enabled
dl=-ldl
set -- -I"$vendor/miniaudio" -DLMX_TEST_AUDIO
if [ "${LMX_NO_AUDIO:-0}" = 1 ]; then sound=disabled; dl=; set --; fi
cat "$here/audio/$sound.lm2" >> "$work/src/modules/tools_ui.lm2"
printf '%s\n' 'CommanderCheck.start\run()' > "$work/program.lm2"
"$tool" "$here/../../validation/native/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$tool.build" "${ATOMIC:-}"
${CC:-tcc} $CFLAGS -std=c99 -I"$here" "$@" -I"$vendor/decnumber" \
    -DDECNUMDIGITS=34 -o "$work/bin/lmx" "$work/bin/lmx.c" \
    "$vendor/decnumber/decNumber.c" "$vendor/decnumber/decContext.c" $dl $LIBS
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
# One-pixel PNG and the four desktop launchers of the Applications fixture.
mkdir -p launchers theme/32x32/apps invalid/32x32/apps escape/32x32/apps
printf '\211\120\116\107\015\012\032\012\000\000\000\015\111\110\104\122\000\000\000\001\000\000\000\001\010\004\000\000\000\265\034\014\002\000\000\000\013\111\104\101\124\170\332\143\144\370\017\000\001\005\001\001\047\030\343\146\000\000\000\000\111\105\116\104\256\102\140\202' > theme/32x32/apps/demo.png
cp theme/32x32/apps/demo.png invalid/32x32/apps/demo.png
printf '\201' | dd of=invalid/32x32/apps/demo.png bs=1 seek=19 conv=notrunc 2>/dev/null
ln -s ../../../theme/32x32/apps/demo.png escape/32x32/apps/demo.png
printf '[Desktop Entry]\nType=Application\nName=App\nName[ru]=Пример\nIcon=demo\nExec=touch ran\n' > launchers/demo.desktop
cp launchers/demo.desktop launchers/hidden.desktop
printf 'Hidden=true\n' >> launchers/hidden.desktop
sed 's@Icon=demo@Icon=../../demo@' launchers/demo.desktop > launchers/escape.desktop
ln -s ../outside.desktop launchers/link.desktop
printf '[Desktop Entry]\nType=Application\nName=Invalid\000bytes\n' > apps/binary.desktop
cp apps/edit.desktop apps/long.desktop
printf 'X' | dd of=apps/long.desktop bs=1 seek=131072 conv=notrunc 2>/dev/null
# Unpadded MPEG-1 layer III frames, mono, 32 kbit/s at 44100 Hz.
# Each 104-byte silent frame supplies 1152 samples; no external encoder.
write_silence() {
    awk -v frames="$1" 'BEGIN {
        for(i=0;i<frames;i++) {
            printf "%c%c%c%c",255,251,16,196
            for(j=0;j<100;j++) printf "%c",0
        }
    }'
}
LC_ALL=C write_silence 230 >tracks/2.mp3
LC_ALL=C write_silence 39 >tracks/10.MP3
cp tracks/2.mp3 tracks/sub/other.mp3
ln -s sub/other.mp3 tracks/link.mp3
# User entries take precedence over system entries. A hidden override
# must not reveal the lower-priority entry when both roots are searched.
mkdir -p user/applications user/icons/hicolor/32x32/apps system/applications/sub system/pixmaps
mkdir -p Bundles/Utilities/Sample.app/Contents/Nested.app/Contents Bundles/Fake.app
touch Bundles/Utilities/Sample.app/Contents/Info.plist Bundles/Utilities/Sample.app/Contents/Nested.app/Contents/Info.plist
ln -s Utilities/Sample.app Bundles/Alias.app
cp launchers/demo.desktop user/applications/demo.desktop
cp launchers/hidden.desktop user/applications/hidden.desktop
cp apps/edit.desktop system/applications/hidden.desktop
cp apps/edit.desktop system/applications/demo.desktop
cp apps/edit.desktop system/applications/sub/extra.desktop
printf 'Icon=extra.png\n' >> system/applications/sub/extra.desktop
cp theme/32x32/apps/demo.png user/icons/hicolor/32x32/apps/
cp theme/32x32/apps/demo.png system/pixmaps/extra.png
ln -s sub system/applications/alias
HOME=$work XDG_DATA_HOME=$work/user XDG_DATA_DIRS="relative:$work/system:$work/system" ./bin/lmx
cmp theme/32x32/apps/demo.png chosen.png
test ! -e ran
