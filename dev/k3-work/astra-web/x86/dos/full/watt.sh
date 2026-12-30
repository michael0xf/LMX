#!/bin/sh
# Linux cross-build. Input is the GitHub source tarball for gvanem/Watt-32
# commit 9dab1c237f5e3b2c3139aaf4248236cb6dec570c.
set -eu
[ "$#" = 2 ] || { echo "usage: watt.sh WATT32.tar.gz OUT_DIR" >&2; exit 2; }
: "${CWSDPMI:?set CWSDPMI to CWSDPMI.EXE from csdpmi7b.zip}"
: "${DOSBOX:=dosbox}"
here=$(cd "$(dirname "$0")" && pwd)
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
archive=$1
digest=dd9e100c594957b6c9781f300eed8cfc51403895c2fa6cc0454b591f06c87daa
[ "$(sha256sum < "$archive" | cut -d' ' -f1)" = "$digest" ] ||
    { echo 'Unexpected Watt-32 source archive' >&2; exit 1; }
mkdir -p "$2"
out=$(cd "$2" && pwd)
tmp=$(mktemp -d "$out/.watt.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
mkdir "$tmp/dos" "$tmp/src"
tar -xzf "$archive" --strip-components=1 -C "$tmp/src"

# The error numbers and messages depend on the target libc. Generate
# both with the very same cross compiler and DOS extender as Commander.
cp "$CWSDPMI" "$tmp/dos/CWSDPMI.EXE"
"$cc" -march=i386 -Os -I"$tmp/src/inc" "$tmp/src/util/errnos.c" -o "$tmp/dos/derr.exe"
(
    cd "$tmp/dos"
    export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
    timeout -k 2s 40s "$DOSBOX" -c 'mount c .' -c 'c:' \
        -c 'derr -s > syserr.c' -c 'derr -e > djgpp.err' -c 'exit'
)
cd "$tmp/src/src"
# The pinned archive includes mkmake, mkdep and bin2c for Linux x86-64.
if [ "$(uname -m)" != x86_64 ]; then make -BC ../util linux; fi
DJGPP_PREFIX=${cc%-gcc} sh configur.sh djgpp
test -s djgpp.mak && test -s build/djgpp/watt32.dep
grep -q 'ERRNO_VENDOR_VERSION' "$tmp/dos/DJGPP.ERR"
grep -q '__syserr000' "$tmp/dos/SYSERR.C"
cp "$tmp/dos/DJGPP.ERR" ../inc/sys/djgpp.err
cp "$tmp/dos/SYSERR.C" build/djgpp/syserr.c
sed -i 's/^CFLAGS = -O3 -g /CFLAGS = -march=i386 -Os /' djgpp.mak
grep -q '^CFLAGS = -march=i386 -Os ' djgpp.mak
# No network boot in Commander. DJGPP already provides ffs() and no
# Watt-32 user calls the optional helper. Omit both from the static lib.
sed -i '/^[[:space:]]*#define USE_TFTP$/d' config.h
sed -i '/^#include "tftp.h"$/d' pcdhcp.c
grep -q '^int W32_CALL _w32_ffs (int i)' misc.c
sed -i '1307,1357d' misc.c
sed -i 's/$(OBJPATH)tftp[.]obj[ ]*//g' djgpp.mak
make -j"${JOBS:-2}" -f djgpp.mak AR="${DOS_AR:-ar} rs"
test -s ../lib/libwatt.a
# Derive notices from the headers actually used by the compiler.
set --
while read -r object; do
    unit=${object##*/}
    case $unit in
        cpumodel.o) set -- "$@" cpumodel.S ;;
        *) set -- "$@" "${unit%.o}.c" ;;
    esac
done < build/djgpp/ar.arg
"$cc" -MM -march=i386 -Os -I. -I../inc -DWATT32_BUILD "$@" > "$tmp/inputs"
python3 "$here/net/watt_notices.py" "$tmp/inputs" > "$tmp/WATT.TXT"
mv "$tmp/WATT.TXT" "$out/"
mkdir -p "$out/lib" "$out/inc"
cp -R ../inc/. "$out/inc/"
mv ../lib/libwatt.a "$out/lib/"
