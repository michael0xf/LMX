#!/usr/bin/env bash
# Build the Linux RV64GC window edition. Ship the private musl loader and GUI DSOs.
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(realpath -m "${1:?usage: graphics.sh OUTPUT_DIRECTORY}")
[[ ! -e "$out/LMX" ]] || { echo "Output already exists" >&2; exit 2; }
source "$here/prepare.sh"

native=$PWD/docs/com.mtk.map/lmx_commander/native
sys=$work/sysroot
runtime=$sys/runtime
bin=$work/graphics
mkdir "$bin"
PYTHONPATH="$native/gui" python3 -B "$here/graphics_sysroot.py" "$sys" "${RV_APK_CACHE:-$work/apks}"

# Apply one release configuration to all translation units, including the
# generated Commander. Mixing Zig debug objects with this link requires UBSan.
# Zig 0.15 does not accept GNU --no-dynamic-linker or -rpath-link.
# LLD can drop .interp at link time. The private loader resolves its DSOs.
echo 'SECTIONS { /DISCARD/ : { *(.interp) } } INSERT BEFORE .text;' > "$work/musl.ld"
cat > "$work/cc" <<'CC'
#!/usr/bin/env bash
set -eu
args=()
for arg; do
    case "$arg" in
        -Wl,-rpath-link,*) continue ;;
        -Wl,--no-dynamic-linker) args+=("-T${0%/*}/musl.ld") ;;
        -l:libSDL3.so.0) args+=(-dynamic "${0%/*}/sysroot/runtime/libSDL3.so.0") ;;
        *) args+=("$arg") ;;
    esac
done
exec "$RV_CC" "${args[@]}" -Os -g0 -fno-sanitize=all
CC
chmod +x "$work/cc"
export LMX_NO_GRAPHICS=0 LMX_NO_AUDIO=0 LMX_DB_CLIENTS=0
PLATFORM_CC="$work/cc" NC_SYSTEM_RENDERERS=0 IMAGE_TARGET=Linux \
    sh "$native/gui/build_image.sh" "$bin"
"$work/cc" -std=c99 -fPIC -shared -Wl,-z,defs -Wl,-soname,libncfont.so \
    -I"$sys/include" -I"$sys/include/freetype2" -I"$sys/include/harfbuzz" \
    "$native/gui/font_linux.c" "$runtime"/{libfontconfig.so.1,libfreetype.so.6,libharfbuzz.so.0} \
    -o "$bin/libncfont.so"
CC="$work/cc" TARGET=linux LMX_START=full NC_SDL=1 NC_SDL_CHECK=0 LMX_BUNDLED_MUSL=1 \
    sh "$native/build.sh" "$TOOL" "$bin"

dest=$work/LMX
mkdir "$dest"
cp "$bin/lmx_commander.lmx" "$dest/lmx.lmx"
cp "$bin/lmx.sqlite" "$dest/"
loader=ld-musl-riscv64.so.1
kit=docs/com.mtk.map/http/network/kit
"$work/cc" -std=c99 -static "-DLMX_MUSL_LOADER=\"$loader\"" "$kit/window-musl.c" -o "$dest/lmx"
cp "$sys/libc.so" "$dest/$loader"
cp "$runtime"/*.so* "$dest/"
riscv64-linux-gnu-strip --strip-unneeded "$bin/lmx_commander" -o "$dest/lmx-gui"
for lib in libncfont.so libnc_image.so; do
    riscv64-linux-gnu-strip --strip-unneeded "$bin/$lib" -o "$dest/$lib"
done
file "$dest/lmx" | grep 'RISC-V.*double-float ABI.*statically linked'
file "$dest/lmx-gui" | grep 'RISC-V.*double-float ABI.*dynamically linked'
"$QEMU_RV" "$dest/$loader" --library-path "$dest" --list "$dest/lmx-gui"
[[ $(dd if="$dest/lmx.sqlite" bs=1 skip=68 count=4 status=none) == LMXD ]]
LMX_KIT_TARGET=linux sh "$kit/licenses.sh" "$dest" linux
cp "$runtime/licenses/"*.txt "$dest/licenses/"
cp "$bin"/*.txt "$bin"/*.md "$dest/licenses/"
cp "$here/graphics.md" "$dest/README.md"
# Exercise a copy so that no runtime profile or test data gets distributed.
cp -R "$dest" "$work/test"
mkdir "$work/empty-root"
xvfb-run -a -s '-screen 0 1280x900x24' python3 -Bu "$here/../commander_x11.py" "$work/test/lmx" "$work/empty-root"
mkdir -p "$out"
mv -T "$dest" "$out/LMX"
