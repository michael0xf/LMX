#!/bin/sh
# tcc-try.sh (helper, 28 December 2026; opus's order: the Linux wheel's tcc builds hello.c with NO flags on Ubuntu).
# Options in opus's order: (a) the wheel's own lib folder, the system include and library folders given, and the start files given by full path
# with -nostdlib; (b) the pinned tcc of the Ubuntu jammy package (extracted by us earlier) with its own lib folder. Each step: its exit code, the
# first words, and a run of the binary. Through tools/lmx_dev/room_wsl.sh only.
set -u
TREE=/tmp/k3-install-test/tcc-hand/unpacked/tccbox-2025.10.27.data/purelib/tccbox/tcc_dist
T=$TREE/bin/tcc
PIN=${PIN:-$HOME/.local/opt/lmx-tcc-jammy/root}
PT=$PIN/usr/bin/tcc
H=/tmp/k3-install-test/linux-out/hello.c
M=/usr/lib/x86_64-linux-gnu
I=/usr/include/x86_64-linux-gnu
W=/tmp/k3-helper-tcc-try
rm -rf "$W"
mkdir -p "$W" || exit 2
cp "$H" "$W/hello.c" || exit 2
cd "$W" || exit 2
step() {
    name=$1
    shift
    rm -f "$name" "$name.out" "$name.run"
    "$@" > "$name.out" 2>&1
    code=$?
    echo "== $name: exit $code"
    head -n 4 "$name.out" | cut -c1-200
    if [ -x "$name" ]; then
        ./"$name" > "$name.run" 2>&1
        rc=$?
        echo "   run: exit $rc, first line: $(head -n 1 "$name.run")"
    else
        echo "   no binary"
    fi
}
echo "== version"
"$T" -v
echo "== system files"
ls -l $M/crt1.o $M/crti.o $M/crtn.o $M/libc.so $I/bits/libc-header-start.h /lib64/ld-linux-x86-64.so.2 2>&1
echo "== the wheel's own lib folder"
ls "$TREE/lib/tcc/include/stddef.h" "$TREE/lib/tcc/libtcc1.a" 2>&1
echo "== the pinned tcc"
"$PT" -v 2>&1 | head -n 2
ls -l "$PIN/usr/lib/x86_64-linux-gnu/tcc" 2>&1 | head -n 3
step e0 "$T" hello.c -o e0
step e1 "$T" -I"$I" -L"$M" -nostdlib "$M/crt1.o" "$M/crti.o" hello.c -lc "$M/crtn.o" -o e1
step e2 "$T" -B"$TREE/lib/tcc" -I"$I" -L"$M" -nostdlib "$M/crt1.o" "$M/crti.o" hello.c -lc "$M/crtn.o" -o e2
step p0 "$PT" hello.c -o p0
step p1 "$PT" -B"$PIN/usr/lib/x86_64-linux-gnu/tcc" hello.c -o p1
echo "== done"
