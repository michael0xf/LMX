#!/usr/bin/env bash
# Prepare a private SDK for a single run. Archives may be cached outside Git.
set -euo pipefail
[[ $(uname -sm) == 'Linux x86_64' ]]
root=$(cd "$(dirname "$0")/../.." && pwd)
cd "$root"
dest=$(realpath -m "${1:?usage: freedos.sh NEW_SDK_DIRECTORY}")
cache=${LMX_DOWNLOADS:-${XDG_CACHE_HOME:-$HOME/.cache}/lmx/freedos}
mkdir -p "$cache"
mkdir "$dest"
fetch() {
    local hash=$1 url=$2 file="$cache/${2##*/}"
    if [[ ! -f $file ]]; then
        local tmp
        tmp=$(mktemp "$cache/.download.XXXXXXXX")
        if ! curl --fail --show-error --silent --location --proto '=https' --retry 3 --max-time 300 "$url" -o "$tmp" ||
           ! echo "$hash  $tmp" | sha256sum -c -; then
            rm -f "$tmp"
            return 1
        fi
        mv "$tmp" "$file"
    fi
    echo "$hash  $file" | sha256sum -c -
}
watt=9dab1c237f5e3b2c3139aaf4248236cb6dec570c
fetch 8464f17017d6ab1b2bb2df4ed82357b5bf692e6e2b7fee37e315638f3d505f00 https://github.com/andrewwutw/build-djgpp/releases/download/v3.4/djgpp-linux64-gcc1220.tar.bz2
fetch 4557dfb6c161d326680ae5fa71f0098ac49425a1b11b90a020b83162eb705dda https://www.delorie.com/pub/djgpp/current/v2/djdev205.zip
fetch deacda0488e1cdd7c4a9f32fab45662b34c0ed6b2d7d4d13bc07041b62004a8c https://www.delorie.com/pub/djgpp/current/v2misc/csdpmi7b.zip
fetch 45b1fa7c52dd996c3bfa5e352ffcd410781b952a6ad629f15a4c9ec4bbaefc5a https://www.ibiblio.org/pub/micro/pc-stuff/freedos/files/distributions/1.4/FD14-FloppyEdition.zip
fetch dd9e100c594957b6c9781f300eed8cfc51403895c2fa6cc0454b591f06c87daa "https://codeload.github.com/gvanem/Watt-32/tar.gz/$watt"
tar --no-same-owner -xjf "$cache/djgpp-linux64-gcc1220.tar.bz2" -C "$dest"
unzip -p "$cache/csdpmi7b.zip" bin/CWSDPMI.EXE > "$dest/CWSDPMI.EXE"
unzip -p "$cache/FD14-FloppyEdition.zip" 144m/x86BOOT.img > "$dest/boot.img"
cp "$cache/$watt" "$dest/watt.tar.gz"
cp "$cache/djdev205.zip" "$cache/csdpmi7b.zip" "$dest/"
sh lmx-dev/libraries/install/https/release-ca.sh "$dest"
{
    printf 'export PATH=%q/djgpp/bin:$PATH\n' "$dest"
    printf 'export %s=%q\n' CWSDPMI "$dest/CWSDPMI.EXE" FREEDOS_BOOT "$dest/boot.img" \
        WATT_TAR_GZ "$dest/watt.tar.gz" DJDEV_ZIP "$dest/djdev205.zip" INSTALL_CA_FILE "$dest/mozilla.pem" INSTALL_CA_NOTICE "$dest/ca-roots.txt"
    echo 'export DOS_CC=i586-pc-msdosdjgpp-gcc QEMU_I386=qemu-system-i386'
} > "$dest/env.sh"
source "$dest/env.sh"
"$DOS_CC" --version
echo '#include <stdio.h>
int main(void) { puts("LMX-DOS-READY"); return 0; }' |
    "$DOS_CC" -march=i386 -x c - -o "$dest/READY.EXE"
for cmd in dosbox nasm mcopy mpartition mformat mtype "$QEMU_I386"; do command -v "$cmd"; done
sh dev/k3-work/astra-web/x86/dos/threads/boot.sh ready "$dest/READY.EXE" | tee "$dest/test.log"
grep -q '^LMX-DOS-READY' "$dest/test.log"
echo "SDK ready: source $dest/env.sh"
