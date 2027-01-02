#!/bin/sh
# Boot FreeDOS, mount only disposable disk images, check the guest status.
# Usage: boot.sh "lmx arguments" path/to/lmx.exe path/to/lmx.lmx ...
set -eu
: "${FREEDOS_BOOT:?set FREEDOS_BOOT to the FreeDOS 1.4 144m/x86BOOT.img}"
if [ "${DOS_STANDALONE:-0}" != 1 ]; then
    : "${CWSDPMI:?set CWSDPMI to CWSDPMI.EXE from csdpmi7b.zip}"
fi
: "${DOSBOX:=dosbox}"
[ "$#" -ge 2 ] || { echo "usage: boot.sh COMMAND FILE..." >&2; exit 2; }
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP

# Optional integration test with an isolated guest-only responder.
# No host listener, outbound routing or arbitrary shell arguments.
if [ -n "${NE2000_COM:-}" ]; then
    : "${QEMU_I386:?NE2000_COM requires QEMU_I386}"
    : "${LMX_NE2000_SERVER:?set LMX_NE2000_SERVER to the local test responder}"
    test -f "$LMX_NE2000_SERVER" && test -x "$LMX_NE2000_SERVER" || exit 2
    ln -s "$(realpath "$LMX_NE2000_SERVER")" "$tmp/serve"
fi

# The FreeDOS floppy boots A:. CWSDPMI -s- disables disk paging.
cp "$FREEDOS_BOOT" "$tmp/fd.img"
chmod u+w "$tmp/fd.img"
if [ -n "${NOISE_SYS:-}" ]; then
    mcopy -o -i "$tmp/fd.img" "$NOISE_SYS" ::NOISE.SYS
fi
{
    printf '%s\r\n' 'FILES=40'
    if [ -n "${NOISE_SYS:-}" ]; then
        printf '%s\r\n' 'DEVICE=A:\NOISE.SYS /o /d'
    fi
    printf '%s\r\n' 'SHELL=\FREEDOS\BIN\COMMAND.COM \FREEDOS\BIN /E:2048 /P=\FDAUTO.BAT'
} | mcopy -o -i "$tmp/fd.img" - ::FDCONFIG.SYS
{
    printf '%s\r\n' '@echo off' 'ver /r > a:\ver.txt'
    if [ "${DOS_NO_387:-0}" = 1 ]; then printf '%s\r\n' 'set 387=N'; fi
    if [ "${DOS_STANDALONE:-0}" != 1 ]; then
        printf '%s\r\n' 'a:\cwsdpmi -p -s-' 'if errorlevel 1 goto finish'
    fi
    printf '%s\r\n' 'c:'
    if [ -n "${NE2000_COM:-}" ]; then
        printf '%s\r\n' 'ne2000 0x60 9 0x300 >a:\nic.txt' 'if errorlevel 1 goto finish'
    fi
    printf '%s\r\n' \
        "$1 > a:\\out.txt" 'if errorlevel 1 goto finish' 'echo OK > a:\done.txt' \
        ':finish' 'a:\freedos\bin\fdapm warmboot'
} | mcopy -o -i "$tmp/fd.img" - ::FDAUTO.BAT
shift
if [ "${DOS_STANDALONE:-0}" != 1 ]; then
    mcopy -i "$tmp/fd.img" "$CWSDPMI" ::CWSDPMI.EXE
fi

# FAT16 disk C: for the kernel executable, graph and application data.
# DOSBox and mtools must use the same CHS geometry, with track zero
# reserved for the MBR. All writes target the temporary image.
# The two Full kits exceed the default 63 MiB disk when unpacked.
cylinders=${DOS_CYLINDERS:-128}
case "$cylinders" in ''|*[!0-9]*|0*) echo "Invalid DOS_CYLINDERS" >&2; exit 2 ;; esac
[ "$cylinders" -ge 128 ] && [ "$cylinders" -le 1024 ] || exit 2
truncate -s $((cylinders * 16 * 63 * 512)) "$tmp/disk.img"
printf 'drive z: file="%s/disk.img" partition=1\n' "$tmp" > "$tmp/mtools"
HOME="$tmp" MTOOLSRC="$tmp/mtools" mpartition -I -c -a -t "$cylinders" -h 16 -s 63 z:
disk="$tmp/disk.img@@32256"
mformat -i "$disk" -T $((cylinders * 16 * 63 - 63)) -h 16 -s 63 -H 63 ::
mcopy -s -i "$disk" "$@" ::
if [ -n "${NE2000_COM:-}" ]; then
    mcopy -i "$disk" "$NE2000_COM" ::NE2000.COM
fi
if [ -n "${DOS_RESULT:-}" ] && mdir -i "$disk" "::$DOS_RESULT" >/dev/null 2>&1; then
    echo "Guest result already present in input: $DOS_RESULT" >&2
    exit 2
fi

cd "$tmp"
if [ -n "${QEMU_I386:-}" ]; then
    # DOSBox 0.74 has a 63 MiB ceiling. QEMU's oldest x86 model is 486.
    set -- -nic none
    if [ -n "${NE2000_COM:-}" ]; then
        set -- -netdev "user,id=lm,restrict=on,guestfwd=tcp:10.0.2.100:8080-cmd:./serve" \
               -device ne2k_isa,netdev=lm,iobase=0x300,irq=9
    fi
    set -- "$QEMU_I386" -machine pc -cpu 486 -m "${MEM:-128}" -boot a \
        -display none -serial none -monitor none -parallel none "$@" -no-reboot \
        -drive if=floppy,format=raw,file=fd.img -drive if=ide,format=raw,file=disk.img
else
    printf '%s\n' '[dosbox]' "memsize=${MEM:-63}" '[cpu]' 'core=normal' \
        'cputype=386' 'cycles=max' '[mixer]' 'nosound=true' '[midi]' 'mpu401=none' > dosbox.conf
    export SDL_VIDEODRIVER=${SDL_VIDEODRIVER:-dummy} SDL_AUDIODRIVER=dummy
    set -- "$DOSBOX" -conf dosbox.conf \
        -c "imgmount 2 disk.img -size 512,63,16,$cylinders -t hdd -fs none" \
        -c 'boot fd.img'
fi
if ! timeout -k 2s "${TIMEOUT:-100}s" "$@" >boot.log 2>&1; then
    cat boot.log >&2
    mtype -i fd.img ::OUT.TXT >&2 || :
    exit 1
fi
mtype -i fd.img ::VER.TXT
if [ -n "${NE2000_COM:-}" ]; then mtype -i fd.img ::NIC.TXT; fi
mtype -i fd.img ::OUT.TXT
mtype -i fd.img ::DONE.TXT | grep -q '^OK'
if [ -n "${DOS_RESULT:-}" ]; then mtype -i disk.img@@32256 "::$DOS_RESULT"; fi
# Export only a successful guest volume to a new absolute path.
if [ -n "${DOS_EXPORT_DISK:-}" ]; then
    case "$DOS_EXPORT_DISK" in /*) ;; *) exit 2 ;; esac
    ln disk.img "$DOS_EXPORT_DISK" || ( set -C; cat disk.img > "$DOS_EXPORT_DISK" )
fi
