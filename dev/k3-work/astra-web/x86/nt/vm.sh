#!/bin/sh
# Standalone NT4 test machine. Never mount host partitions or share a directory.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
usage() {
    echo "usage: vm.sh create DIR GUI_DIR TEST_DIR | probe DIR | init DIR | install DIR BOOTABLE_ISO | run DIR" >&2
    exit 2
}
[ "$#" -ge 2 ] || usage
mode=$1
vm=$2
if [ "$mode" = init ]; then
    [ "$#" = 2 ] || usage
    cd "$vm"
    test -s lmx.raw
    # noclobber prevents replacing a disk that already contains a system.
    (set -C; : > nt4.raw)
    truncate -s 2G nt4.raw
    exit 0
fi
if [ "$mode" = create ]; then
    [ "$#" = 4 ] || usage
    gui=$(cd "$3" && pwd)
    testdir=$(cd "$4" && pwd)
    sh "$here/check.sh" "$gui/lmx.exe" gui
    sh "$here/check.sh" "$testdir/lmx.exe" console
    test -s "$gui/lmx.lmx"
    test -s "$testdir/lmx.lmx"
    # Refuse any existing VM, even if one of its disks appears to be missing.
    mkdir "$vm"
    cd "$vm"
    truncate -s 2G nt4.raw
    truncate -s $((128 * 16 * 63 * 512)) lmx.raw
    printf 'drive z: file="lmx.raw" partition=1\n' > mtools.conf
    MTOOLSRC="$PWD/mtools.conf" mpartition -I -c -t 128 -h 16 -s 63 z:
    disk=lmx.raw@@32256
    mformat -i "$disk" -v LMXTEST -T $((128 * 16 * 63 - 63)) -h 16 -s 63 -H 63 ::
    mmd -i "$disk" ::GUI ::TEST
    mcopy -i "$disk" "$gui/lmx.exe" "$gui/lmx.lmx" ::GUI/
    mcopy -i "$disk" "$testdir/lmx.exe" "$testdir/lmx.lmx" ::TEST/
    printf '%s\r\n' '@echo off' 'cd \TEST' 'LMX.EXE >RESULT.TXT 2>&1' \
        'if errorlevel 1 goto failed' 'echo PASS>>RESULT.TXT' 'type RESULT.TXT' \
        'cd ..\GUI' 'LMX.EXE' 'goto done' ':failed' 'echo FAIL>>RESULT.TXT' \
        'type RESULT.TXT' ':done' > run.cmd
    mcopy -i "$disk" run.cmd ::RUN.CMD
    rm mtools.conf run.cmd
    exit 0
fi
qemu=${QEMU_I386:-qemu-system-i386}
case "$mode" in
    install)
        [ "$#" = 3 ] || usage
        iso=$(realpath "$3")
        test -s "$iso"
        set -- -boot once=d,order=c -cdrom "$iso" ;;
    run)
        [ "$#" = 2 ] || usage
        set -- -boot order=c ;;
    probe)
        [ "$#" = 2 ] || usage
        : "${FREEDOS_BOOT:?set FREEDOS_BOOT to a FreeDOS test floppy}"
        tmp=$(mktemp -d)
        trap 'rm -rf "$tmp"' EXIT
        trap 'exit 1' HUP INT TERM
        cp "$FREEDOS_BOOT" "$tmp/boot.img"
        chmod u+w "$tmp/boot.img"
        printf '%s\r\n' 'SHELL=\FREEDOS\BIN\COMMAND.COM \FREEDOS\BIN /E:2048 /P=\FDAUTO.BAT' |
            mcopy -o -i "$tmp/boot.img" - ::FDCONFIG.SYS
        printf '%s\r\n' '@echo off' 'for %%D in (C D E) do if exist %%D:\RUN.CMD set D=%%D:' \
            'if not exist %D%\GUI\LMX.EXE goto end' 'if not exist %D%\GUI\LMX.LMX goto end' \
            'if not exist %D%\TEST\LMX.EXE goto end' 'if not exist %D%\TEST\LMX.LMX goto end' \
            'echo Found %D% GUI and TEST pairs >A:\OK.TXT' ':end' 'A:\FREEDOS\BIN\FDAPM WARMBOOT' |
            mcopy -o -i "$tmp/boot.img" - ::FDAUTO.BAT
        set -- -boot order=a -no-reboot -display none -monitor none -serial none \
            -drive "file=$tmp/boot.img,if=floppy,format=raw" ;;
    *) usage ;;
esac
cd "$vm"
test -s nt4.raw && test -s lmx.raw || exit 1
diskopts=
if [ "$mode" = probe ]; then diskopts=,snapshot=on; fi
set -- -machine pc,acpi=off,usb=off -cpu pentium2 -smp 1 -m 256 -vga cirrus -nic none \
    -drive file=nt4.raw,format=raw,if=ide,index=0"$diskopts" -drive file=lmx.raw,format=raw,if=ide,index=1"$diskopts" "$@"
if [ "$mode" = probe ]; then
    # Test only the firmware and FAT transport. The probe never executes PE.
    timeout -k 2 45 "$qemu" "$@"
    mtype -i "$tmp/boot.img" ::OK.TXT
else
    exec "$qemu" "$@"
fi
