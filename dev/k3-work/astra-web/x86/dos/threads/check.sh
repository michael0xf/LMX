#!/bin/sh
# Cross-build the scheduler and run its isolated stress test in FreeDOS.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT TERM HUP
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
set -- -std=gnu99 -march=i386 -O2 -Wall -Wextra -Werror -I"$here"
"$cc" "$@" -c "$here/threads.c" -o "$out/scheduler.o"
"$cc" "$@" -fsanitize-coverage=trace-pc -c "$here/check.c" -o "$out/check.o"
"$cc" -march=i386 "$out/check.o" "$out/scheduler.o" -lemu -o "$out/check.exe"
for emu in 0 1; do
    DOS_NO_387=$emu MEM=16 sh "$here/boot.sh" check "$out/check.exe" >"$out/test.log" ||
        { cat "$out/test.log"; exit 1; }
    cat "$out/test.log"
    grep -q '^PASS preemption' "$out/test.log"
    if [ "$emu" = 1 ]; then grep -q '^387=0' "$out/test.log"; fi
done
