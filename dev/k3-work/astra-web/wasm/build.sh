#!/bin/sh
# --full builds the shared Commander. The two-argument form bootstraps its base kit.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
if [ "${1:-}" = --full ]; then
    shift
    exec sh "$here/commander/full.sh" "$@"
fi
if [ "${1:-}" = --full-objects ]; then
    shift
    sh "$here/commander/translate.sh" "$@"
    exec sh "$here/commander/objects.sh" "$3/wasi"
fi
[ "$#" = 2 ] || { echo 'usage: sh build.sh --full HOST_TOOL BASE_KIT NEW_OUTPUT or sh build.sh HOST_TOOL OUT_DIR | sh build.sh --full-objects HOST_TOOL WASI_TOOL_DIR NEW_OUTPUT' >&2; exit 2; }
root=$(cd "$here/../../../.." && pwd)
wasi=$root/dev/k3-work/cloud-opus-2/wasm
mkdir -p "$2"
out=$(cd "$2" && pwd)
tmp=$(mktemp -d "$out/.wasm.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
# Keep the exact panel translation inputs so Tool can reproduce the graph.
app=$out/programs/panels
mkdir -p "$app/modules"
cp "$root/docs/com.mtk.map/lmx_commander/list.lm2" "$root/docs/com.mtk.map/lmx_commander/shell.lm2" \
    "$here/../x86/panels/panels.lm2" "$app/modules/"
printf '%s\n' 'recipe:' '    start: compact' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$app/recipe.lm2"
printf '%s\n' 'Panels.app\run()' > "$app/program.lm2"
"$tool" "$app/recipe.lm2" "$app" "$app/program.lm2" "$tmp"
# The compact recipe uses the seed's default build switches for WASI.
cp "$root/seed/linux/lmx.build" "$tmp/lmx.build"
vendor="$root/third_party/lmx_c99_compact/vendor"
gui="$root/docs/com.mtk.map/lmx_commander/native/gui"
sh "$here/assets.sh" "$tmp" "$out" "$vendor" "$gui"
cd "$here"
ZIG=${ZIG:-zig} \
    OPT="${OPT:--O1} -I. -I$tmp -I$vendor -I$vendor/stb -I$gui screen.c $gui/font_stb.c -D_WASI_EMULATED_MMAN" sh "$wasi/build.sh" "$tmp" "$tmp/lmx.wasm"
cp "$tmp/lmx.wasm" "$tmp/lmx.lmx" "$wasi/wasi.mjs" "$here/device.mjs" \
    "$here/commander.mjs" "$here/files.mjs" "$here/screen.mjs" "$here/x11.mjs" "$here/window.py" "$here/README.md" "$root/LICENSE" "$out/"
