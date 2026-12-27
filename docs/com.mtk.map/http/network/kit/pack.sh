#!/bin/sh
# Stage the four independently built components. Also used to repack a
# tested build. The input directory is never used as a runtime profile.
set -eu
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
[ "$#" = 2 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
out=$1
src=$2
cc=${CC:-tcc}
suffix=
case "$TARGET" in
    mac) set -- -D_DARWIN_C_SOURCE ;;
    linux) set -- ;;
    win) suffix=.exe; set -- -municode -lws2_32 ;;
    *) exit 2 ;;
esac
mkdir "$out"
tmp=$(mktemp -d "$out/.pack.XXXXXXXX")
trap 'rm -rf "$tmp"; rmdir "$out" 2>/dev/null || true' EXIT
trap 'exit 1' HUP INT TERM
application() {
    mkdir "$tmp/$3"
    cp "$1/$2$suffix" "$1/$2.lmx" "$tmp/$3/"
}
application "$src/pair" mix-pair pair
application "$src/net/tree/product" lmx tree
application "$src/net/client" lmx client
application "$src/terminal" lmx_commander terminal
if [ -n "${LMX_KIT_VERSION:-}" ]; then
    application "$src/check" lmx check
    sh "$here/finish.sh" "$tmp" "$src/net/client"
    mv "$tmp"/* "$out/"
    echo "Ready: $out/mix$suffix"
    exit 0
fi
if [ "${LMX_NO_GRAPHICS:-0}" != 1 ] && [ -d "$src/window" ]; then
    if [ "${LMX_NO_AUDIO:-0}" = 1 ] && ! window_without_audio "$src/window"; then
        echo 'Rebuild the window with noaudio before repacking it.' >&2
        exit 2
    fi
    application "$src/window" lmx_commander window
    sh "$here/runtime.sh" "$src/window" "$tmp/window"
fi
sh "$here/licenses.sh" "$tmp" "$TARGET"
# Keep end-user links valid in an extracted, offline kit. Test instructions
# and links to source modules stay in the repository.
mkdir "$tmp/mcp"
cp "$here/../mcp/agent.py" "$here/../mcp/tools.jsonl" "$tmp/mcp/"
sed -e 's|(../mcp/README.md)|(mcp/README.md)|g' -e 's|(../IMAGES.md)|(IMAGES.md)|g' "$here/START.md" > "$tmp/START.md"
sed -E -e '/^## Проверка/,$d' -e 's/\[([^]]*)\]\([^)]+\)/\1/g' "$here/../IMAGES.md" > "$tmp/IMAGES.md"
sed -E -e '/^## Протокол и проверка/,$d' -e 's/\[([^]]*)\]\([^)]+\)/\1/g' "$here/../mcp/README.md" > "$tmp/mcp/README.md"
"$cc" -std=c99 -Werror -Wimplicit-function-declaration -I"$root/lmx-dev/libraries/wwm" \
    "$here/mix.c" "$@" -o "$tmp/mix$suffix"
mv "$tmp"/* "$out/"
echo "Ready: $out/mix$suffix"
