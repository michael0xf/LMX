#!/bin/bash
# Build the native Commander graph for i686. Keep generated files off the source tree.
set -eu
[ "$#" = 2 ] || { echo 'usage: bash build.sh HOST_TOOL OUTPUT' >&2; exit 2; }
full=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$full/../../../../../.." && pwd)
here=$root/docs/com.mtk.map/lmx_commander/native
docs=$here/..
tool=$(realpath "$1")
mkdir -p "$2"
out=$(cd "$2" && pwd)
dir=$out/work
mkdir "$dir"
export TARGET=win LMX_START=full LMX_DB_CLIENTS=0 LMX_NO_AUDIO=1
unset NC_SDL NC_MIRROR_RUNTIME LMX_TEST_AUDIO
export CC="$full/cc.sh" HOSTCC=gcc WINDOWS_AR=i686-w64-mingw32-ar
ulimit -s 65536
cd "$root"
. "$here/build_options.sh"
stage() {
    # Reuse the native source list, assets, packages and entry point.
    awk '/^mkdir -p "\$dir\/src\/modules"/{take=1}
         /^LMX_CHAT=1 /{next}
         /^"\$tool" /{exit}
         take' "$here/build.sh" > "$dir/stage.inc"
    . "$dir/stage.inc"
    python3 "$full/editor.py" "$dir/src/modules"
    python3 "$full/terminal.py" "$dir/src/modules"
    python3 "$full/viewer.py" "$here/gui" "$dir/src/modules"
    sed -i '/^    checks:/d' "$dir/src/recipe.lm2"
    sed '/^        dos:/,$d' "$full/../../targets.lm2" >> "$dir/src/recipe.lm2"
    echo '    checks:' >> "$dir/src/recipe.lm2"
    "$tool" "$dir/src/recipe.lm2" "$dir/src" "$dir/src/program.lm2" "$dir/product"
    python3 "$full/../adapt.py" "$dir/product/lmx.c" "$dir/nt.c"
    sh "$root/docs/com.mtk.map/http/network/kit/catalogue.sh" "$tool" "$dir/product" "$out/lmx.sqlite"
}
vendor=$root/third_party/lmx_c99_compact/vendor
lib=$root/lmx-dev/libraries
job() {
    local name=$1; shift
    ( "$@" ) >"$dir/$name.log" 2>&1 &
    jobs+=($!)
}
jobs=()
job stage stage
job https env LMX_CHAT=1 sh "$lib/install/https/build.sh" "$dir/https"
job ssh sh "$here/ssh_build.sh" "$vendor" "$dir/ssh" win "$lib/install/https"
job tables sh "$here/tables/build.sh" "$vendor" "$dir/tables" win
job pdf bash "$full/pdf.sh" "$here" "$vendor" "$dir/pdf" win
failed=0
for j in "${jobs[@]}"; do wait "$j" || failed=1; done
if [ "$failed" != 0 ]; then echo "See $dir/*.log" >&2; exit 1; fi
. "$full/compile.sh"
bash "$full/link.sh" "$dir"
for variant in console gdi; do
    mkdir "$out/$variant"
    cp "$dir/$variant.exe" "$out/$variant/lmx.exe"
    cp "$dir/product/lmx.lmx" "$out/lmx.sqlite" "$out/$variant/"
done
if [ -n "${NT4_DLLS:-}" ]; then
    python3 "$full/check.py" "$out" "$NT4_DLLS"
else
    python3 "$full/check.py" "$out"
fi
python3 "$full/package.py" "$out"
