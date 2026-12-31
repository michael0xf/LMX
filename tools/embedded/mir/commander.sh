#!/usr/bin/env bash
# Build the full Commander graph and MIR code on Linux x86-64 (glibc).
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
# Let the loader find private X11 clients and their dependencies even when
# dlopen is called from JIT code or SDL. Do not export paths to child commands.
make -C "$work/mir" -j"${JOBS:-2}" CC=gcc \
    'LDFLAGS=-Wl,--disable-new-dtags,-rpath,\$$ORIGIN' c2m
cd "$MIR_ROOT"
native=$PWD/docs/com.mtk.map/lmx_commander/native
cp seed/linux/lmx.{build,c,lmx} "$work/tool/"
gcc -std=c99 -D_GNU_SOURCE -pthread "$work/tool/lmx.c" -o "$work/tool/lmx" -latomic -lm

export TARGET=linux HOSTCC=gcc LMX_START=full LMX_DB_CLIENTS=1 LMX_NO_AUDIO=${LMX_NO_AUDIO:-0}
export LMX_DB_BUILD=$work/db LMX_DB_JOBS=${JOBS:-2} LMX_DB_CARES=ON
export MIR_TEST_PORT=$work/test-sdl.bmir
build_commander() {
    local target=$1 bin=$dest/$2 test=$work/test-$1
    mkdir -p "$bin"
    install -m 755 "$work/mir/c2m" "$bin/c2m"
    NC_SDL="$3" NC_SDL_CHECK=0 CC="$here/mir-cc.sh" sh "$native/build.sh" "$work/tool/lmx" "$bin"
    [[ $(dd if="$bin/lmx.sqlite" bs=1 skip=68 count=4 status=none) == LMXD ]]
    rm "$bin/lmx_commander.sqlite"
    strip --strip-unneeded "$bin/c2m" "$bin/liblmxlibraries.so"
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
    export NC_FONT_TTF=/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf
    sh "$native/gui/build_sdl.sh" "$dest/window"
    sh "$native/gui/build_font_linux.sh" "$dest/window"
    sh "$native/gui/build_image.sh" "$dest/window"
    build_commander graphics window 1
fi
LMX_KIT_TARGET=glibc sh docs/com.mtk.map/http/network/kit/licenses.sh "$dest" linux
grep -Fq 'c-ares' "$dest/licenses/DB-NOTICES.txt"
cp "$work/mir/LICENSE" "$dest/licenses/MIR.txt"
cp /usr/share/doc/libatomic1/copyright "$dest/licenses/libatomic.txt"
cp /usr/share/common-licenses/GPL-3 "$dest/licenses/GPL-3.txt"
python3 -B "$here/x11.py" "$dest"
if [[ -d $dest/window ]]; then
    if [[ $LMX_NO_AUDIO == 0 ]]; then bash "$here/alsa.sh" "$dest"; fi
    cp /usr/share/doc/fonts-dejavu-core/copyright "$dest/licenses/DejaVu.txt"
fi
cp "$here/README.md" "$dest/"
mkdir -p "$out"
mv -T "$dest" "$out/LMX-MIR"
