#!/bin/sh
# Copy only runtime files. Never overlay a working installation or a panel ZIP.
set -eu
[ "$#" = 4 ] || { echo 'usage: sh assemble.sh HOST_TOOL BASE_KIT BUILD NEW_OUTPUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
base=$(cd "$2" && pwd)
build=$(cd "$3" && pwd)
mkdir "$4"
out=$(cd "$4" && pwd)
unset TARGET
python3 -B "$here/parity/check.py" compare "$build/native" "$build/wasi" > "$build/graphs.json"
for name in LICENSE LMX-Tool abi core host licenses wasi.mjs; do
    cp -R "$base/$name" "$out/"
done
mkdir -p "$out/programs/commander" "$out/commander"
cp "$here/posix/debugger.py" "$out/programs/commander/"
cp -R "$base/programs/services" "$out/programs/"
cp "$root/third_party/lmx_c99_compact/vendor/sdl3/LICENSE.txt" "$out/licenses/SDL3.txt"
cp "$build/wasi/media/"*LICENSE* "$build/wasi/media/pdfio-NOTICE.txt" "$out/licenses/"
cp "$here/kit.md" "$out/README.md"
cp "$here/entry.mjs" "$out/commander.mjs"
cp "$here/launch.mjs" "$out/commander/"
for file in tty/tty.mjs posix/index.mjs posix/focus.mjs posix/portable.mjs posix/portable-worker.mjs \
            db/index.mjs db/worker.mjs network/network.mjs network/tcp.mjs \
            gui/index.mjs gui/audio.mjs gui/display.mjs gui/tk.mjs gui/x11.mjs gui/window.py; do
    mkdir -p "$out/commander/${file%/*}"
    cp "$here/$file" "$out/commander/$file"
done
for view in terminal window; do
    src=$build/wasi/$view
    dest=$out/$view
    mkdir "$dest"
    cp -R "$src/src" "$out/programs/commander/$view"
    cp "$src/product/commander.wasm" "$dest/lmx.wasm"
    cp "$src/product/lmx.lmx" "$dest/"
    # The WASI translator's rows also index its bootstrap Stub. Only import
    # rows from the matching native translation checked above.
    CC=${HOSTCC:-gcc} sh "$root/docs/com.mtk.map/http/network/kit/catalogue.sh" \
        "$tool" "$build/native/$view/product" "$dest/lmx.sqlite"
done
python3 -B "$root/tools/embedded/check_runtime.py" wasi "$out"
