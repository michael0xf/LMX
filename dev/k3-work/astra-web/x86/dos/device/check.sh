#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d "${TMPDIR:-/tmp}/lmx-device.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' HUP INT TERM
: "${CWSDPMI:?Absolute path to CWSDPMI.EXE required}"
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
flags='-std=gnu99 -march=i386 -Os -Wall -Wextra -Werror -DLMX_DOS_SMOKE'
"$cc" $flags -c ../threads/threads.c -o "$dir/threads.o"
"$cc" $flags test.c "$dir/threads.o" -lemu -o "$dir/text.exe"
"$cc" $flags -DLMX_DOS_VIDEO test.c ../video/video.c "$dir/threads.o" -lemu -o "$dir/gui.exe"
if [ -n "${FREEDOS_BOOT:-}" ]; then
    for test in text gui; do
        DOS_RESULT=PANEL.OK MEM=16 sh ../threads/boot.sh "$test no-mouse" "$dir/$test.exe"
    done
fi
cp "$CWSDPMI" "$dir/CWSDPMI.EXE"
cd "$dir"
export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
for test in text gui; do
    cat >box.conf <<CONF
[dosbox]
machine=vesa_oldvbe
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
    rm -f PANEL.OK OUT
    timeout 45 "${DOSBOX:-dosbox}" -conf box.conf -c "mount c \"$dir\"" -c "c:" \
        -c "$test > out" -c exit >box.log 2>&1 || { cat box.log; exit 1; }
    grep -F 'DOS device OK' OUT
    grep -F '5 frames Tab Enter Backspace Tab Esc OK' PANEL.OK
done
