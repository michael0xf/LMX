#!/usr/bin/env bash
# Build and ship the replaceable ALSA client, its matching source and presets.
set -euo pipefail
dest=$(realpath "${1:?usage: alsa.sh LMX-MIR}")
bin=$dest/window
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
name=alsa-lib-1.2.14.tar.bz2
archive=${MIR_ALSA_TARBALL:-}
if [[ -z $archive ]]; then
    archive=$work/$name
    curl -fsSL --retry 2 "https://www.alsa-project.org/files/pub/lib/$name" -o "$archive" ||
        curl -fsSL --retry 2 https://deb.debian.org/debian/pool/main/a/alsa-lib/alsa-lib_1.2.14.orig.tar.bz2 -o "$archive"
fi
echo "be9c88a0b3604367dd74167a2b754a35e142f670292ae47a2fdef27a2ee97a32  $archive" | sha256sum -c -
cp "$archive" "$dest/licenses/$name"
cp "$0" "$dest/licenses/alsa-build.sh"
mkdir "$work/src"
tar xjf "$archive" --strip-components=1 -C "$work/src"
cd "$work/src"
cp COPYING "$dest/licenses/alsa-LGPL-2.1.txt"
./configure --prefix=/usr --libdir=/usr/lib/x86_64-linux-gnu --disable-static \
    --disable-python --disable-dependency-tracking
make -j"${JOBS:-2}"
make DESTDIR="$work/stage" install
cp -L "$work/stage/usr/lib/x86_64-linux-gnu/libasound.so.2" "$bin/"
strip --strip-unneeded "$bin/libasound.so.2"
cp -a "$work/stage/usr/share/alsa" "$bin/"

# Use the JIT's actual loader and the packaged configuration. Opening the
# null PCM exercises the ALSA backend without accessing an audio device.
cat > "$work/probe.c" <<'C'
extern void *dlopen(const char *, int);
extern void *dlsym(void *, const char *);
int main(void) {
    void *lib = dlopen("libasound.so.2", 2 /* RTLD_NOW */), *pcm = 0;
    if (!lib) return 1;
    int (*open_pcm)(void **, const char *, int, int) = dlsym(lib, "snd_pcm_open");
    int (*close_pcm)(void *) = dlsym(lib, "snd_pcm_close");
    if (!open_pcm || !close_pcm || open_pcm(&pcm, "null", 0, 0)) return 2;
    return close_pcm(pcm);
}
C
unset ALSA_CONFIG_PATH LD_DEBUG_OUTPUT
ALSA_CONFIG_DIR="$bin/alsa" LD_DEBUG=libs "$bin/c2m" -w "$work/probe.c" -eg 2>"$work/loader.log" ||
    { cat "$work/loader.log" >&2; exit 1; }
grep -Fq "calling init: $bin/libasound.so.2" "$work/loader.log"
echo "PASS MIR ALSA: packaged libasound.so.2, null playback device"
