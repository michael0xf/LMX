#!/bin/sh
# Same terminal, playlist and MP3 device as Commander. No desktop SDK.
set -eu
player=$(cd "$(dirname "$0")" && pwd -P)
native=$(dirname "$player")
root=$(cd "$native/../../../.." && pwd -P)
. "$native/build_options.sh"
[ "$#" = 2 ] || { echo 'usage: sh player/build.sh [nographics] [noaudio] TOOL NEW_DIRECTORY' >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
parent=$(cd "$(dirname "$2")" && pwd -P)
out=$parent/$(basename "$2")
[ ! -e "$out" ] && [ ! -L "$out" ] || { echo 'Use a new output directory.' >&2; exit 2; }
stage=$(mktemp -d "$parent/.player.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' HUP TERM INT
mkdir -p "$stage/src/modules" "$stage/product" "$stage/out/licenses"
modules=$stage/src/modules
vendor=$root/third_party/lmx_c99_compact/vendor
case $(uname -s) in
    Darwin) host=mac ;;
    MINGW*|MSYS*|CYGWIN*) host=win ;;
    Linux) host=linux ;;
    *) exit 2 ;;
esac
target=${TARGET:-$host}
[ "$target" = "$host" ] || [ "$target" = win ] || exit 2
cp "$player/player.lm2" "$native/../playlist.lm2" "$native/console.lm2" "$modules/"
# Keep the shared file checks, sorting and status line. No calculator.
sed -e '/^include: "<decNumber.h>"$/d' -e '/^include: "<decContext.h>"$/d' \
    -e '/^    calc:$/,/^    ---$/d' "$native/tools_ui.lm2" > "$modules/tools_ui.lm2"
sh "$root/tools/lmx_dev/about.sh" "$stage/lmx_about.h"
cp "$root/LICENSE" "$stage/out/licenses/LMX.txt"
set --
if [ "$target" = mac ]; then set -- -D_DARWIN_C_SOURCE -I"$native/mac"; fi
if [ "$target" = win ]; then set -- -I"$native/win"; fi
if [ "${LMX_NO_AUDIO:-0}" = 1 ]; then
    cat "$native/audio/disabled.lm2" >> "$modules/tools_ui.lm2"
    cp "$player/list_only.lm2" "$modules/check.lm2"
else
    cat "$native/audio/enabled.lm2" >> "$modules/tools_ui.lm2"
    cp "$player/decode.lm2" "$modules/check.lm2"
    set -- "$@" -I"$vendor/miniaudio" -DNC_AUDIO
    if [ "${LMX_TEST_AUDIO:-0}" = 1 ]; then set -- "$@" -DLMX_TEST_AUDIO; fi
    awk '/^This software is available as a choice/ {copy=1}
        copy {print} copy && /^SOFTWARE[.]/ {done=1; exit}
        END {if (!done) exit 1}' "$vendor/miniaudio/miniaudio.h" > "$stage/out/licenses/miniaudio.txt"
fi
# The terminal port includes the application asset declarations. This
# executable has no menus, layout or example document to bind.
: > "$stage/assets.h"
if [ "$target" = win ]; then
    sh "$native/win/assemble.sh" "$modules" player
    echo 'include: "<port_files.h>"' >> "$modules/tools_ui.lm2"
fi
sed '/^    asset:$/,/^    device:$/ { /^    device:$/!d; }' "$modules/console.lm2" > "$stage/terminal"
mv "$stage/terminal" "$modules/console.lm2"
printf '%s\n' 'LmxPlayer.app\run()' > "$stage/src/program.lm2"
printf '%s\n' 'recipe:' '    start: compact' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$stage/src/recipe.lm2"
"$tool" "$stage/src/recipe.lm2" "$stage/src" "$stage/src/program.lm2" "$stage/product"
. "$root/tools/lmx_dev/target_row.sh"
row=$tool.build
cc=${CC:-tcc}
suffix=
if [ "$target" = win ]; then
    suffix=.exe
    if [ "$host" != win ]; then
        cc=${CC:-x86_64-win32-tcc}
        sed -n 's/^win\./default./p' "$row" > "$stage/win.build"
        row=$stage/win.build
    fi
elif [ "$target" = mac ]; then
    cc=${CC:-clang}
elif [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$row" "${ATOMIC:-}"
if [ "$target" = linux ] && [ "${LMX_NO_AUDIO:-0}" != 1 ]; then LIBS="-ldl $LIBS"; fi
"$cc" $CFLAGS -std=c99 "$@" -I"$stage" -I"$native" -o "$stage/out/lmx_player$suffix" "$stage/product/lmx.c" $LIBS
mv "$stage/product/lmx.lmx" "$stage/out/lmx_player.lmx"
mv "$stage/out" "$out"
echo "built $out/lmx_player$suffix"
