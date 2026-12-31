#!/usr/bin/env bash
# Build the Linux RV64GC window edition. The desktop supplies musl and SDL.
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(realpath -m "${1:?usage: graphics.sh OUTPUT_DIRECTORY}")
[[ ! -e "$out/LMX" ]] || { echo "Output already exists" >&2; exit 2; }
source "$here/prepare.sh"

native=$PWD/docs/com.mtk.map/lmx_commander/native
sys=$work/sysroot
bin=$work/graphics
mkdir "$bin"
PYTHONPATH="$native/gui" python3 -B "$here/graphics_sysroot.py" "$sys" "${RV_APK_CACHE:-$work/apks}"

# Apply one release configuration to all translation units, including the
# generated Commander. Mixing Zig debug objects with this link requires UBSan.
cat > "$work/cc" <<'CC'
#!/usr/bin/env bash
for arg; do
    if [[ $arg == -lSDL3 ]]; then set -- -dynamic "$@"; break; fi
done
exec "$RV_CC" "$@" -Os -g0 -fno-sanitize=all
CC
chmod +x "$work/cc"
export LMX_NO_GRAPHICS=0 LMX_NO_AUDIO=1 LMX_DB_CLIENTS=0
PLATFORM_CC="$work/cc" NC_SYSTEM_RENDERERS=0 IMAGE_TARGET=Linux \
    sh "$native/gui/build_image.sh" "$bin"
"$work/cc" -std=c99 -fPIC -shared -Wl,-z,defs -Wl,-soname,libncfont.so \
    -I"$sys/include" -I"$sys/include/freetype2" -I"$sys/include/harfbuzz" \
    "$native/gui/font_linux.c" "$sys/lib"/{libfontconfig.so.1,libfreetype.so.6,libharfbuzz.so.0} \
    -o "$bin/libncfont.so"
ln -s "$sys/lib/libSDL3.so.0" "$bin/libSDL3.so"
CC="$work/cc" TARGET=linux LMX_START=full NC_SDL=1 NC_SDL_CHECK=0 LMX_BUNDLED_MUSL=0 \
    sh "$native/build.sh" "$TOOL" "$bin"

dest=$work/LMX
mkdir "$dest"
cp "$bin/lmx_commander.lmx" "$dest/lmx.lmx"
cp "$bin/lmx.sqlite" "$dest/"
riscv64-linux-gnu-strip --strip-unneeded "$bin/lmx_commander" -o "$dest/lmx"
for lib in libncfont.so libnc_image.so; do
    riscv64-linux-gnu-strip --strip-unneeded "$bin/$lib" -o "$dest/$lib"
done
file "$dest/lmx" | grep 'RISC-V.*double-float ABI.*dynamically linked'
readelf -l "$dest/lmx" | grep -F '/lib/ld-musl-riscv64.so.1'
readelf -d "$dest/lmx" | grep -F '[$ORIGIN]'
[[ $(dd if="$dest/lmx.sqlite" bs=1 skip=68 count=4 status=none) == LMXD ]]
LMX_KIT_TARGET=linux sh docs/com.mtk.map/http/network/kit/licenses.sh "$dest" linux
cp "$native/gui/GLYPHS-LICENSE.txt" "$bin"/*.txt "$bin"/*.md "$dest/licenses/"
cp third_party/lmx_c99_compact/vendor/sdl3/LICENSE.txt "$dest/licenses/SDL3.txt"
cp "$here/graphics.md" "$dest/README.md"
# Exercise a copy so that no runtime profile or test data gets distributed.
cp -R "$dest" "$work/test"
xvfb-run -a -s '-screen 0 1280x900x24' python3 -Bu "$here/../commander_x11.py" "$work/test/lmx" "$sys"
mkdir -p "$out"
mv -T "$dest" "$out/LMX"
