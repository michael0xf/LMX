#!/bin/sh
# Repack an existing full Linux x86-64 kit. Only the tiny launcher is relinked.
# The new manifest intentionally has no window component or GUI dispatch.
set -eu
usage() {
    echo 'usage: LMX_VERSION=VERSION sh terminal-linux.sh FULL_ZIP_OR_LMX_DIRECTORY NEW_DIRECTORY' >&2
    exit 2
}
[ "$#" = 2 ] || usage
case ${LMX_VERSION:-} in ''|[!A-Za-z0-9]*|*[!A-Za-z0-9._-]*) usage ;; esac
[ "${#LMX_VERSION}" -le 64 ] || usage
[ "$(uname -s)-$(uname -m)" = Linux-x86_64 ] || usage
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
native=$here/../../../lmx_commander/native
case "$1" in /*) src=$1 ;; *) src=$PWD/$1 ;; esac
if [ -d "$src/LMX/terminal" ]; then src=$src/LMX; fi
[ -d "$src/terminal" ] || [ -f "$src" ] || usage
[ ! -e "$2" ] && [ ! -L "$2" ] || { echo 'Use a new output directory.' >&2; exit 2; }
out=$(cd "$(dirname "$2")" && pwd -P)/$(basename "$2")
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=946684800
unset ZIP ZIPOPT UNZIP UNZIPOPT ZIPINFO ZIPINFOOPT
unset LMX_APP_DIR LMX_KIT_HOME LMX_CHECK_WINDOW LMX_BUNDLED_MUSL SDL_RUNTIME
umask 022
export TARGET=linux LMX_KIT_TARGET=linux LMX_KIT_VERSION=$LMX_VERSION
export CC="$here/release-cc.sh" LMX_KIT_CC="${MUSL_CC:-musl-gcc}" LMX_KIT_NO_ATOMIC=1
. "$here/release-gcc.sh"
require_release_gcc "$LMX_KIT_CC"
cd "$root"
tmp=$(mktemp -d "$(dirname "$out")/.lmx-terminal.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
export TMPDIR=$tmp HOME=$tmp/home
kit=$tmp/LMX
mkdir -p "$HOME" "$tmp/client/objects" "$kit" "$tmp/dist"
# Never copy a profile, installed modules, private keys, or the old launcher.
set -- check/lmx check/lmx.lmx client/lmx client/lmx.lmx pair/lmx-pair pair/lmx-pair.lmx \
       terminal/lmx terminal/lmx.lmx terminal/lmx.sqlite tree/lmx tree/lmx.lmx
for file do
    if [ -d "$src" ]; then
        [ -f "$src/$file" ] && [ ! -L "$src/$file" ] || { echo "Invalid component: $file" >&2; exit 2; }
        mkdir -p "$kit/${file%/*}"
        cp "$src/$file" "$kit/$file"
    else
        unzip -q "$src" "LMX/$file" -d "$tmp"
    fi
    [ -f "$kit/$file" ] && [ -s "$kit/$file" ] && [ ! -L "$kit/$file" ] || exit 2
done
[ "$(dd if="$kit/terminal/lmx.sqlite" bs=1 skip=68 count=4 2>/dev/null)" = LMXD ] || {
    echo 'Expected the local LMX SQLite catalogue.' >&2; exit 2; }
# Build the launcher's object set from the same source list as the full kit.
# No original client build directory, C++ compiler or SDL runtime is required.
(
    . "$root/tools/lmx_dev/packages.sh"
    packages_machine() { echo linux; }
    LMX_LIBRARIES=third_party/lmx_c99_compact/vendor
    CFLAGS= LIBS= LMX_CSOURCES=
    packages_write lmx-dev/libraries/crypto crypto "$tmp/rows" || exit 2
    packages_apply "$tmp/rows" || exit 2
    i=0
    for file in $LMX_CSOURCES; do
        i=$((i+1))
        "$CC" -std=c99 -D_GNU_SOURCE $CFLAGS -c "$file" -o "$tmp/client/objects/$i.o"
    done
    [ "$i" -gt 0 ]
)
sh "$here/finish.sh" "$kit" "$tmp/client"
# When repacking outside packages.sh, use the notice from the source kit.
if [ -d "$src" ]; then
    if [ -f "$src/licenses/ca-roots.txt" ] && [ ! -L "$src/licenses/ca-roots.txt" ]; then
        cp "$src/licenses/ca-roots.txt" "$kit/licenses/"
    fi
elif unzip -Z1 "$src" | grep -Fxq LMX/licenses/ca-roots.txt; then
    unzip -p "$src" LMX/licenses/ca-roots.txt > "$kit/licenses/ca-roots.txt"
fi
for lang in ru en; do
    sed "s/@VERSION@/$LMX_VERSION/g" "$here/terminal/README.$lang.md.in" > "$kit/README.$lang.md"
done
[ ! -e "$kit/window" ] && [ ! -e "$kit/licenses/window" ] && [ ! -e "$kit/licenses/SDL3.txt" ] || exit 1
for notice in DB-NOTICES musl LMX sqlite3 miniaudio curl libsodium; do
    test -s "$kit/licenses/$notice.txt"
done
find "$kit" -type f -exec chmod 644 {} +
for app in lmx terminal/lmx client/lmx tree/lmx pair/lmx-pair check/lmx; do
    chmod 755 "$kit/$app"
done
sh "$here/check-musl.sh" "$kit"
name=LMX-Terminal-$LMX_VERSION-linux-x86_64.zip
(
    cd "$tmp"
    find LMX -type f -exec touch -t 200001010000.00 {} +
    find LMX -type f | sort > ordered
    zip -q -X -9 "dist/$name" -@ < ordered
    zip -Tq "dist/$name"
    unzip -q "dist/$name" -d 'unpacked kit'
    diff -qr LMX 'unpacked kit/LMX'
)
# Exercise only the extracted copy. The archive itself never acquires data/.
kit="$tmp/unpacked kit/LMX"
[ "$("$kit/lmx" version)" = "LMX $LMX_VERSION" ]
"$kit/lmx" help > "$tmp/help"
if grep -iq window "$tmp/help"; then echo 'GUI commands in terminal help' >&2; exit 1; fi
if "$kit/lmx" window > "$tmp/reject" 2>&1; then exit 1; fi
grep -q 'Terminal edition' "$tmp/reject"
mv "$kit/terminal/lmx.sqlite" "$tmp/saved.sqlite"
if "$kit/lmx" check > "$tmp/missing" 2>&1; then echo 'Missing catalogue accepted' >&2; exit 1; fi
grep -Fq 'terminal/lmx.sqlite' "$tmp/missing"
mv "$tmp/saved.sqlite" "$kit/terminal/lmx.sqlite"
"$CC" -std=c99 -I"$native" "$native/tests/keyboard_cells.c" -o "$tmp/cells"
"$tmp/cells"
python3 -B "$native/tests/keyboard_terminal.py" "$kit/lmx"
sh "$here/check-db.sh" "$kit"
sh "$here/check-scripts.sh" "$kit"
(cd "$tmp"; env -i LC_ALL=C PATH='' HOME="$HOME" TERM=dumb "$kit/lmx" check) > "$tmp/checked"
cat "$tmp/checked"
grep -Fq 'OK: bundled module list' "$tmp/checked"
(cd "$tmp/dist"; sha256sum "$name" > SHA256SUMS; sha256sum -c SHA256SUMS; cat SHA256SUMS)
mv "$tmp/dist" "$out"
