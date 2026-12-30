#!/bin/sh
# Boot FreeDOS, mount only disposable disk images, check the guest status.
# Usage: boot.sh "lmx arguments" path/to/lmx.exe path/to/lmx.lmx ...
set -eu
: "${FREEDOS_BOOT:?set FREEDOS_BOOT to the FreeDOS 1.4 144m/x86BOOT.img}"
: "${CWSDPMI:?set CWSDPMI to CWSDPMI.EXE from csdpmi7b.zip}"
: "${DOSBOX:=dosbox}"
[ "$#" -ge 2 ] || { echo "usage: boot.sh COMMAND FILE..." >&2; exit 2; }
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP

# The FreeDOS floppy boots A:. CWSDPMI -s- disables disk paging.
cp "$FREEDOS_BOOT" "$tmp/fd.img"
chmod u+w "$tmp/fd.img"
printf '%s\r\n' 'FILES=40' 'SHELL=\FREEDOS\BIN\COMMAND.COM \FREEDOS\BIN /E:2048 /P=\FDAUTO.BAT' |
    mcopy -o -i "$tmp/fd.img" - ::FDCONFIG.SYS
{
    printf '%s\r\n' '@echo off' 'ver /r > a:\ver.txt'
    if [ "${DOS_NO_387:-0}" = 1 ]; then printf '%s\r\n' 'set 387=N'; fi
    printf '%s\r\n' 'a:\cwsdpmi -p -s-' 'if errorlevel 1 goto finish' 'c:' \
        "$1 > a:\\out.txt" 'if errorlevel 1 goto finish' 'echo OK > a:\done.txt' \
        ':finish' 'a:\freedos\bin\fdapm warmboot'
} | mcopy -o -i "$tmp/fd.img" - ::FDAUTO.BAT
shift
mcopy -i "$tmp/fd.img" "$CWSDPMI" ::CWSDPMI.EXE

# FAT16 disk C: for the kernel executable, graph and application data.
# DOSBox and mtools must use the same CHS geometry, with track zero
# reserved for the MBR. All writes target the temporary image.
truncate -s $((128 * 16 * 63 * 512)) "$tmp/disk.img"
printf 'drive z: file="%s/disk.img" partition=1\n' "$tmp" > "$tmp/mtools"
HOME="$tmp" MTOOLSRC="$tmp/mtools" mpartition -I -c -a -t 128 -h 16 -s 63 z:
disk="$tmp/disk.img@@32256"
mformat -i "$disk" -T $((128 * 16 * 63 - 63)) -h 16 -s 63 -H 63 ::
mcopy -s -i "$disk" "$@" ::
if [ -n "${DOS_RESULT:-}" ] && mdir -i "$disk" "::$DOS_RESULT" >/dev/null 2>&1; then
    echo "Guest result already present in input: $DOS_RESULT" >&2
    exit 2
fi

cd "$tmp"
if [ -n "${QEMU_I386:-}" ]; then
    # DOSBox 0.74 has a 63 MiB ceiling. QEMU's oldest x86 model is 486.
    set -- "$QEMU_I386" -machine pc -cpu 486 -m "${MEM:-128}" -boot a \
        -display none -serial none -monitor none -parallel none -nic none -no-reboot \
        -drive if=floppy,format=raw,file=fd.img -drive if=ide,format=raw,file=disk.img
else
    printf '%s\n' '[dosbox]' "memsize=${MEM:-63}" '[cpu]' 'core=normal' \
        'cputype=386' 'cycles=max' '[mixer]' 'nosound=true' '[midi]' 'mpu401=none' > dosbox.conf
    export SDL_VIDEODRIVER=${SDL_VIDEODRIVER:-dummy} SDL_AUDIODRIVER=dummy
    set -- "$DOSBOX" -conf dosbox.conf \
        -c 'imgmount 2 disk.img -size 512,63,16,128 -t hdd -fs none' \
        -c 'boot fd.img'
fi
if ! timeout -k 2s "${TIMEOUT:-100}s" "$@" >boot.log 2>&1; then
    cat boot.log >&2
    mtype -i fd.img ::OUT.TXT >&2 || :
    exit 1
fi
mtype -i fd.img ::VER.TXT
mtype -i fd.img ::OUT.TXT
mtype -i fd.img ::DONE.TXT | grep -q '^OK'
if [ -n "${DOS_RESULT:-}" ]; then mtype -i disk.img@@32256 "::$DOS_RESULT"; fi
