#!/usr/bin/env bash
# Build the pinned SDL3 C99 view with the DOS private video driver.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
dos=$(cd "$here/../../../../dev/k3-work/astra-web/x86/dos" && pwd)
cc=${DOS_CC:-${CC:-i586-pc-msdosdjgpp-gcc}}
ar=${DOS_AR:-${AR:-$("$cc" -print-prog-name=ar)}}
mkdir -p "${1:?output directory}"
cd "$1"
out=$PWD
work=$(mktemp -d "$out/.sdl.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
cd "$work"
"${CMAKE:-cmake}" -P "$here/sdl.cmake"
mkdir obj
cd sdl3
dirs=(. atomic audio audio/disk camera camera/dummy cpuinfo dialog dialog/dummy
    events io io/generic filesystem filesystem/posix filesystem/unix gpu
    joystick joystick/virtual haptic haptic/dummy hidapi locale locale/unix
    main main/generic misc misc/dummy power process process/dummy render
    render/software sensor sensor/dummy stdlib storage storage/generic
    thread thread/pthread time time/unix timer timer/unix tray tray/dummy
    video video/yuv2rgb libm loadso/dummy)
export here dos cc work
# Each path has its own archive member even if two directories use the
# same basename. Do not pick up objects from a different SDL configuration.
for dir in "${dirs[@]}"; do
    for file in src/"$dir"/*.c; do
        if [[ -f "$file" ]]; then printf '%s\0' "$file"; fi
    done
done | xargs -0 -n1 -P"${JOBS:-4}" bash -c '
    "$cc" -march=i386 -Os -std=gnu99 -DLMX_DOS_FULL_THREADS=1 \
        -I"$dos/threads" -I"$here" -Iinclude -Isrc \
        -c "$1" -o "$work/obj/${1//\//_}.o"
' _
opts=(-march=i386 -Os -std=gnu99 -DLMX_DOS_FULL_THREADS=1
      -I"$dos/threads" -I"$here" -Iinclude -Isrc -I"$dos/video")
"$cc" "${opts[@]}" -Wall -Wextra -Werror -c "$here/sdlvideo.c" -o "$work/obj/sdlvideo.o"
"$cc" "${opts[@]}" -c "$dos/video/video.c" -o "$work/obj/dosvideo.o"
"$ar" rcs "$work/libSDL3.a" "$work"/obj/*.o
mv "$work/libSDL3.a" "$out/"
