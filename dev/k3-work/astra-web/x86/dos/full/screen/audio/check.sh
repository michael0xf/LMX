#!/bin/sh
# Usage: audio/check.sh LIBS_DIR. QEMU_I386 additionally checks the actual
# output waveform, not just DSP-ready status or a playback timer.
set -eu
[ "$#" = 1 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd)
native=$here/../../../../../../../../docs/com.mtk.map/lmx_commander/native
threads=$here/../../../threads
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
: "${DOS_CC:=i586-pc-msdosdjgpp-gcc}"
"$DOS_CC" -std=gnu99 -march=i386 -Os -Werror -s -I"$native" -I"$threads" \
    "$here/check.c" "$threads/threads.c" "$1/local.a" -lm -lemu -o "$tmp/test.exe"
set -- "$tmp/test.exe"
if command -v ffmpeg >/dev/null 2>&1; then
    ffmpeg -v error -f lavfi -i anoisesrc=d=2:r=44100:a=0.2:s=31 -ac 2 "$tmp/test.mp3"
    set -- "$@" "$tmp/test.mp3"
fi
irq=7
if [ -n "${QEMU_I386:-}" ]; then
    irq=5
    cat > "$tmp/guest" <<'SH'
#!/bin/sh
exec "$SB_QEMU" "$@" -device sb16,audiodev=dsp,iobase=0x220,irq=5,dma=1 \
    -audiodev "wav,id=dsp,path=$SB_WAVE"
SH
    chmod +x "$tmp/guest"
    export SB_QEMU="$QEMU_I386" SB_WAVE="$tmp/test.wav" QEMU_I386="$tmp/guest"
fi
MEM=16 sh "$threads/boot.sh" "test $irq" "$@" > "$tmp/log" || { cat "$tmp/log"; exit 1; }
grep 'Sound Blaster PCM, IRQ, DMA PASS' "$tmp/log"
if [ -f "$tmp/test.mp3" ]; then grep 'MP3 pause, seek, resume PASS' "$tmp/log"; fi
if [ "$irq" = 5 ]; then
    python3 - "$tmp/test.wav" <<'PY'
import array, sys, wave
with wave.open(sys.argv[1]) as f:
    assert f.getsampwidth()==2
    samples=array.array('h',f.readframes(f.getnframes()))[::f.getnchannels()]
    if sys.byteorder!='little': samples.byteswap()
    assert max(samples)>5000 and min(samples)<-5000
    assert sum(abs(s)>1024 for s in samples)>f.getframerate()
    print("Sound Blaster waveform PASS")
PY
fi
