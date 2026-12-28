#!/bin/sh
# tcc-hand-linux-paths.sh (helper, 28 December 2026): the tcc of the Linux wheel that tcc-hand-linux.sh unpacked, with the system's multiarch paths
# given EXPLICITLY (crt1.o, crti.o and bits/libc-header-start.h are under /usr/lib/x86_64-linux-gnu and /usr/include/x86_64-linux-gnu, which the
# wheel's tcc does not search by default). The first run without these paths failed; this one shows whether the paths are the only difference.
# Through tools/lmx_dev/room_wsl.sh only.
set -u
X=/tmp/k3-install-test/tcc-hand
OUT=/tmp/k3-install-test/linux-out
T="$X/unpacked/tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/bin/tcc"
[ -x "$T" ] || { echo "no tcc from the wheel at $T: run tcc-hand-linux.sh first"; exit 2; }
echo "system files:"
ls /usr/lib/x86_64-linux-gnu/crt1.o /usr/lib/x86_64-linux-gnu/crti.o /usr/include/x86_64-linux-gnu/bits/libc-header-start.h 2>&1
rm -f "$X/hello_tcc_paths"
"$T" -B/usr/lib/x86_64-linux-gnu -I/usr/include/x86_64-linux-gnu -L/usr/lib/x86_64-linux-gnu -o "$X/hello_tcc_paths" "$OUT/hello.c" > "$X/compile_paths.out" 2>&1
echo "compile exit $?"
head -n 4 "$X/compile_paths.out"
if [ -x "$X/hello_tcc_paths" ]; then "$X/hello_tcc_paths"; echo "run exit $?"; else echo "no binary to run"; fi
echo "== done"
