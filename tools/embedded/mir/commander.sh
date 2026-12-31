#!/usr/bin/env bash
# Build the full Commander graph and MIR code on Linux x86-64 (private musl).
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd -P)
MIR_ROOT=$(cd "$here/../../.." && pwd -P)
export MIR_ROOT
out=$(realpath -m "${1:?usage: commander.sh OUTPUT_DIRECTORY [terminal|graphics|all]}")
mode=${2:-all}
case "$mode" in terminal|graphics|all) ;; *) exit 2 ;; esac
[[ $(uname -sm) == "Linux x86_64" ]] || { echo 'Expected x86-64 Linux' >&2; exit 2; }
[[ ! -e "$out/LMX-MIR" ]] || { echo 'Output already exists' >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
dest=$work/LMX-MIR
mkdir "$dest" "$work/tool" "$work/mir"
export MUSL_CC=${MUSL_CC:-musl-gcc}
export MUSL_INCLUDE=${MUSL_INCLUDE:-/usr/include/x86_64-linux-musl}
export MIR_KERNEL=$work/kernel
# OpenSSL and the bulk rename port need the Linux UAPI. Expose only kernel
# headers, keeping glibc out of musl-gcc and c2m's include search path.
mkdir "$MIR_KERNEL"
ln -s /usr/include/{linux,asm-generic} /usr/include/x86_64-linux-gnu/asm "$MIR_KERNEL/"
export C_INCLUDE_PATH=$MIR_KERNEL

# Pin the exact GitHub source archive used for the port.
archive=${MIR_TARBALL:-}
if [[ -z $archive ]]; then
    archive=$work/mir.tar.gz
    curl -fsSL --retry 3 https://codeload.github.com/vnmakarov/mir/tar.gz/b1360f38 -o "$archive"
fi
echo "9f269410e135ac91554b7d97a3457c94aebcd77a5da6687385a56417b5fab768  $archive" | sha256sum -c -
tar xzf "$archive" --strip-components=1 -C "$work/mir"
# The release tarball has no .git directory for c2m's version query.
sed -i 's/^GITCOMMIT:=.*/GITCOMMIT:= b1360f38e4e041b3f79a34e4ddee965214b5eace/' "$work/mir/GNUmakefile"
# Use the libc already provided by the private loader. The upstream Linux
# driver opens absolute host paths before consulting any -L arguments.
sed -i -e 's|{{"/lib/ld-musl-" MUSL_LIB_ARCH ".so.1", NULL}, {"/usr/lib/libc.so", NULL}}|{{"libc.so", NULL}}|' \
    -e 's|std_lib_dirs\[\] = {"/lib", "/usr/lib"}|std_lib_dirs[] = {}|' "$work/mir/c2mir/c2mir-driver.c"
make -C "$work/mir" -j"${JOBS:-2}" CC="$MUSL_CC" LDFLAGS=-Wl,--no-dynamic-linker c2m
"$MUSL_CC" -O2 -I"$work/mir" "$here/run.c" "$work/mir/mir.o" "$work/mir/mir-gen.o" \
    -Wl,--no-dynamic-linker -ldl -pthread -lm -o "$work/mir/mir-run"
cd "$MIR_ROOT"
native=$PWD/docs/com.mtk.map/lmx_commander/native
cp seed/linux/lmx.{build,c,lmx} "$work/tool/"
gcc -std=c99 -D_GNU_SOURCE -pthread "$work/tool/lmx.c" -o "$work/tool/lmx" -latomic -lm

export TARGET=linux HOSTCC=gcc LMX_START=full LMX_DB_CLIENTS=1 LMX_NO_AUDIO=${LMX_NO_AUDIO:-0}
export LMX_DB_CC="$MUSL_CC" LMX_DB_BUILD=$work/db LMX_DB_JOBS=${JOBS:-2} LMX_DB_CARES=ON
export MIR_TEST_PORT=$work/test-sdl.bmir
python3 -B "$here/runtime.py" "$work/runtime" "$mode"
build_commander() {
    local target=$1 bin=$dest/$2 test=$work/test-$1
    cp -a "$work/runtime/$2" "$bin"
    install -m 755 "$work/mir/c2m" "$bin/c2m"
    LMX_BUNDLED_MUSL=1 NC_SDL="$3" NC_SDL_CHECK=0 CC="$here/mir-cc.sh" sh "$native/build.sh" "$work/tool/lmx" "$bin"
    [[ $(dd if="$bin/lmx.sqlite" bs=1 skip=68 count=4 status=none) == LMXD ]]
    rm "$bin/lmx_commander.sqlite"
    rm "$bin/c2m"
    install -m 755 "$work/mir/mir-run" "$bin/mir-run"
    strip --strip-unneeded "$bin/mir-run" "$bin/liblmxlibraries.so"
    cp -a "$bin" "$test"
    # Run the existing offline checks through the real launcher and JIT.
    timeout 180 "$test/lmx_commander" --db-clients
    if [[ $target == graphics ]]; then cp "$MIR_TEST_PORT" "$test/sdl.bmir"; fi
    PYTHONPATH="$native/tests:$native/gui" python3 -Bu "$here/test.py" "$target" "$test/lmx_commander"
    rm -rf "$test"
}

if [[ $mode != graphics ]]; then
    build_commander terminal terminal 0
fi
if [[ $mode != terminal ]]; then
    build_commander graphics window 1
fi
LMX_KIT_TARGET=linux sh docs/com.mtk.map/http/network/kit/licenses.sh "$dest" linux
grep -Fq 'c-ares' "$dest/licenses/DB-NOTICES.txt"
cp "$work/mir/LICENSE" "$dest/licenses/MIR.txt"
cp /usr/share/doc/libatomic1/copyright "$dest/licenses/libatomic.txt"
cp /usr/share/common-licenses/GPL-3 "$dest/licenses/GPL-3.txt"
cp -a "$work/runtime/licenses/." "$dest/licenses/"
cp "$here/README.md" "$dest/"
bash tools/embedded/preview-abi.sh "$work/tool/lmx" "$dest"
mkdir -p "$out"
mv -T "$dest" "$out/LMX-MIR"
