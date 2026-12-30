#!/bin/sh
# Host arithmetic plus explicit DPMI tests. No files persist in the checkout.
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d "${TMPDIR:-/tmp}/lmx-video.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' HUP INT TERM
"${HOSTCC:-cc}" -std=c99 -O2 -Wall -Wextra -Werror test.c -o "$dir/raster"
"$dir/raster"
if [ "${1:-}" = --host ]; then exit 0; fi
: "${CWSDPMI:?Set CWSDPMI to the absolute path of CWSDPMI.EXE, or run with --host}"
"${DOS_CC:-i586-pc-msdosdjgpp-gcc}" -std=gnu99 -march=i386 -Os -Wall -Wextra -Werror \
    test.c -o "$dir/vtest.exe"
cp "$CWSDPMI" "$dir/CWSDPMI.EXE"
cd "$dir"
export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
for machine in vgaonly vesa_oldvbe svga_s3; do
    arg=vesa
    if [ "$machine" = vgaonly ]; then arg=vga; fi
    cat >video.conf <<CONF
[dosbox]
machine=$machine
memsize=16
[cpu]
core=normal
cputype=386
cycles=max
[mixer]
nosound=true
[midi]
mpu401=none
CONF
    rm -f RESULT
    echo "$machine"
    timeout 45 "${DOSBOX:-dosbox}" -conf video.conf -c "mount c \"$dir\"" -c "c:" \
        -c "vtest $arg > result" -c exit >box.log 2>&1 || { cat box.log; exit 1; }
    cat RESULT
    [ "$(grep -c ' PASS' RESULT)" = 2 ]
done
