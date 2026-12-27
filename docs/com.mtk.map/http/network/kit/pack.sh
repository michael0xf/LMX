#!/bin/sh
# Stage the four independently built components. Also used to repack a
# tested build. The input directory is never used as a runtime profile.
set -eu
[ "$#" = 2 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
v=$root/third_party/lmx_c99_compact/vendor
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
mkdir "$tmp/licenses"
for name in libsodium llhttp dyad cjson miniaudio miniz libvterm; do
    cp "$v/$name/LICENSE" "$tmp/licenses/$name.txt"
done
cp "$v/decnumber/ICU-license.html" "$tmp/licenses/"
if [ -d "$src/window" ]; then
    application "$src/window" lmx_commander window
    sh "$here/runtime.sh" "$src/window" "$tmp/window"
    cp "$v/sdl3/LICENSE.txt" "$tmp/licenses/SDL3.txt"
    cp "$v/stb/LICENSE" "$tmp/licenses/stb.txt"
    cp "$v/libwebp/COPYING" "$tmp/licenses/libwebp.txt"
    cp "$v/libwebp/PATENTS" "$tmp/licenses/libwebp-PATENTS.txt"
fi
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
