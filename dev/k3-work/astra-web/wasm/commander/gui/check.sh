#!/bin/sh
# Run after build.sh. This specifically exercises the Node driver, even in a
# check build containing the upstream dummy driver for native event scripts.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh check.sh WASI_STAGE ABI_FULL' >&2; exit 2; }
gui=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$gui/../../../../../.." && pwd)
out=$(cd "$1/gui" && pwd)
abi=$(cd "$2" && pwd)
"${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
    -mllvm -wasm-use-legacy-eh=true -std=gnu11 -O1 -g0 -fno-lto -fno-sanitize=undefined \
    -I"$root/third_party/lmx_c99_compact/vendor/sdl3/include" \
    -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_MMAN \
    -D_WASI_EMULATED_PROCESS_CLOCKS "$gui/test.c" "$out"/SDL*.o "$out"/imKStoUCS.o \
    "$out/node_window.o" "$abi/libSDL3.a" -lwasi-emulated-signal -lwasi-emulated-getpid \
    -lwasi-emulated-mman -lwasi-emulated-process-clocks -Wl,--stack,8388608 -Wl,-s \
    -o "$out/display-check.wasm"
node --no-warnings "$gui/test.mjs" "$out/display-check.wasm"

# The same inlined bindings as the generated window. A captured stream
# verifies gain and queue accounting independently of physical audio hardware.
"${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
    -mllvm -wasm-use-legacy-eh=true -std=gnu11 -O1 -g0 -fno-lto -fno-sanitize=undefined \
    -D_GNU_SOURCE -DNC_GUI -DNC_AUDIO -DNC_SDL_TEST -D_WASI_EMULATED_SIGNAL \
    -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_MMAN -D_WASI_EMULATED_PROCESS_CLOCKS \
    -I"$gui" -I"$gui/../include" -I"$root/docs/com.mtk.map/lmx_commander/native" \
    -I"$root/third_party/lmx_c99_compact/vendor/miniaudio" -include "$gui/../include/host.h" \
    "$gui/test_audio.c" -lwasi-emulated-signal -lwasi-emulated-mman -lwasi-emulated-getpid \
    -lwasi-emulated-process-clocks -Wl,--stack,8388608 -Wl,-s -o "$out/audio-check.wasm"
set --
if command -v ffmpeg >/dev/null; then
    ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=44100:cl=stereo -t 2 "$out/silence.mp3"
    set -- "$out/silence.mp3"
fi
node --no-warnings "$gui/test_audio.mjs" "$out/audio-check.wasm" "$@"
