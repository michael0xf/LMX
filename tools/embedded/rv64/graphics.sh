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
export LMX_NO_GRAPHICS=0 LMX_NO_AUDIO=0 LMX_DB_CLIENTS=1
PLATFORM_CC="$work/cc" NC_SYSTEM_RENDERERS=0 IMAGE_TARGET=Linux \
    sh "$native/gui/build_image.sh" "$bin"
sh "$native/gui/embed_font.sh" /usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf "$bin/nc_font_ttf.inc"
"$work/cc" -std=c99 -fPIC -shared -Wl,-z,defs -Wl,-soname,libncfont.so \
    -DNC_FONT_FALLBACK_TTF -I"$bin" -I"$sys/include" -I"$sys/include/freetype2" -I"$sys/include/harfbuzz" \
    "$native/gui/font_linux.c" "$runtime"/{libfontconfig.so.1,libfreetype.so.6,libharfbuzz.so.0} \
    -o "$bin/libncfont.so"
# CMake and the libpq configure script use the identical RV64 compiler.
# Keep the toolchain local to this build so the host Tool stays native.
cat > "$work/rv64.cmake" <<EOF
set(CMAKE_SYSTEM_NAME Linux)
set(CMAKE_SYSTEM_PROCESSOR riscv64)
set(CMAKE_C_COMPILER "$work/cc")
set(CMAKE_CROSSCOMPILING_EMULATOR "$QEMU_RV")
EOF
CMAKE_TOOLCHAIN_FILE="$work/rv64.cmake" LMX_DB_CC="$work/cc" LMX_DB_BUILD="$work/db" \
    LMX_DB_CARES=ON LMX_DB_JOBS="${LMX_DB_JOBS:-3}" \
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
cp -R "$runtime/alsa" "$dest/"
test -s "$dest/alsa/alsa.conf"
riscv64-linux-gnu-strip --strip-unneeded "$bin/lmx_commander" -o "$dest/lmx-gui"
for lib in libncfont.so libnc_image.so; do
    riscv64-linux-gnu-strip --strip-unneeded "$bin/$lib" -o "$dest/$lib"
done
file "$dest/lmx" | grep 'RISC-V.*double-float ABI.*statically linked'
file "$dest/lmx-gui" | grep 'RISC-V.*double-float ABI.*dynamically linked'
"$QEMU_RV" "$dest/$loader" --library-path "$dest" --list "$dest/lmx-gui"
[[ $(dd if="$dest/lmx.sqlite" bs=1 skip=68 count=4 status=none) == LMXD ]]
LMX_KIT_TARGET=linux sh "$kit/licenses.sh" "$dest" linux
grep -Fq 'c-ares (MIT)' "$dest/licenses/DB-NOTICES.txt"
cp "$runtime/licenses/"*.txt "$dest/licenses/"
cp /usr/share/doc/fonts-dejavu-core/copyright "$dest/licenses/DejaVuSansMono.txt"
cp "$bin"/*.txt "$bin"/*.md "$dest/licenses/"
cp "$here/graphics.md" "$dest/README.md"
# Exercise a copy so that no runtime profile or test data gets distributed.
cp -R "$dest" "$work/test"
mkdir "$work/empty-root"
"$QEMU_RV" -s 67108864 -L "$work/empty-root" "$work/test/$loader" \
    --library-path "$work/test" "$work/test/lmx-gui" --db-clients
xvfb-run -a -s '-screen 0 1280x900x24' python3 -Bu "$here/../commander_x11.py" "$work/test/lmx" "$work/empty-root"
# Verify the complete GUI closure before staging the independent ABI library.
python3 -B "$here/../check_runtime.py" rv64 "$dest"
source "$here/abi.sh" nested
mkdir -p "$out"
mv -T "$dest" "$out/LMX"
