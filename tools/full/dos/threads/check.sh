#!/bin/sh
# Additional FreeDOS runtime checks against the finished static archives.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
dos="$root/dev/k3-work/astra-web/x86/dos"
libs=$(cd "${1:?directory with libpthread.a and libSDL3.a}" && pwd)
cc=${DOS_CC:-${CC:-i586-pc-msdosdjgpp-gcc}}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
test_guest() {
    name=$1
    expected=$2
    shift 2
    "$cc" -std=gnu99 -march=i386 -Os -Wall -Wextra -Werror -DLMX_DOS_FULL_THREADS=1 \
        -I"$dos/threads" "$@" "$libs/libpthread.a" -lemu -lm -o "$work/$name.exe"
    MEM=${MEM:-16} TIMEOUT=${TIMEOUT:-120} sh "$dos/threads/boot.sh" "$name" "$work/$name.exe" \
        >"$work/log" || { cat "$work/log"; exit 1; }
    cat "$work/log"
    grep -q "$expected" "$work/log"
}
test_guest sched 'PASS join once recursive broadcast semaphore rwlock TLS atomics' "$here/check.c"
test_guest video 'PASS SDL3 .* display keyboard and timer' \
    -I"$root/third_party/lmx_c99_compact/vendor/sdl3/include" -I"$dos/video" \
    "$here/checkvideo.c" "$libs/libSDL3.a"
