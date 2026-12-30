#!/bin/sh
# Linux test fixture. The temporary signing key belongs to this test only.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh player/check.sh TOOL' >&2; exit 2; }
tool=$(realpath "$1")
player=$(cd "$(dirname "$0")" && pwd -P)
native=$(dirname "$player")
root=$(cd "$native/../../../.." && pwd -P)
. "$root/docs/com.mtk.map/http/network/kit/digest.sh"
stage=$(mktemp -d "${TMPDIR:-/tmp}/lmx-player.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' HUP TERM INT
unset TARGET LMX_TEST_AUDIO NC_SDL LMX_NO_AUDIO LMX_NO_GRAPHICS
cd "$root"
LMX_TEST_AUDIO=1 sh "$player/build.sh" nographics "$tool" "$stage/audio"
sh "$player/build.sh" nographics noaudio "$tool" "$stage/silent"
"$stage/audio/lmx_player" --check
"$stage/silent/lmx_player" --check
test ! -e "$stage/silent/licenses/miniaudio.txt"
test -s "$stage/audio/licenses/miniaudio.txt"
home="$stage/"'Test home $ player'
mkdir -p "$home/Left" "$home/Right"
# Silent MP3 frames only. No system codec, audio hardware or network.
LC_ALL=C awk 'BEGIN {for (i=0;i<230;i++) {
    printf "%c%c%c%c",255,251,16,196
    for (j=0;j<100;j++) printf "%c",0
}}' > "$home/Left/2.mp3"
cp "$home/Left/2.mp3" "$home/Left/10.MP3"
ln -s 2.mp3 "$home/Left/alias.mp3"
touch "$home/Left/Left.txt" "$home/Right/other.mp3"
printf '%s\n' '1  2.mp3' '2  10.MP3' > "$stage/expected"
for exe in "$stage/audio/lmx_player" "$stage/silent/lmx_player"; do
    "$exe" --list "$home/Left" > "$stage/list"
    cmp "$stage/list" "$stage/expected"
done
(
    cd "$stage/audio"
    zip -Xq9 "$stage/player.zip" lmx_player lmx_player.lmx licenses/*
    cd "$stage"
    cat >body <<LIST
catalogue:
    format: 1
    serial: 1
    date: "2026-12-27"
    module:
        name: "player"
        version: "1"
        kind: "app"
        platform: "any"
        needs: "-"
        bytes: $(wc -c <player.zip | tr -d ' ')
        path: "player.zip"
        primary: "https://example.invalid/player.zip"
        mirror: "-"
        sha256: "$(digest player.zip)"
        license: "MIT"
        lmx: 226
        archive: "zip"
        entry: "lmx_player"
LIST
    openssl genpkey -algorithm Ed25519 -out test.pem
    openssl pkey -in test.pem -pubout -outform DER -out public.der
    tail -c 32 public.der | od -An -v -tx1 | tr -d ' \n' > public.hex
    openssl pkeyutl -sign -rawin -inkey test.pem -in body -out sig
    { printf '# ed25519 '; od -An -v -tx1 sig | tr -d ' \n'; printf '\n'; cat body; } > modules.lmx
)
sh lmx-dev/libraries/check/pty/build.sh "$tool" "$stage/pty" 'PlayerCheck.start\run()' \
    "$native/tests/panels.lm2" "$player/check.lm2"
player_screen() {
    CHECK_EXE="$1" CHECK_WORK="$home" CHECK_PLAYER_MODE="$2" "$stage/pty/product/lmx"
}
player_screen "$stage/audio/lmx_player" direct
LMX_DB_CLIENTS=0 INSTALL_LIST="$stage/modules.lmx" INSTALL_PUB="$stage/public.hex" \
    sh "$native/build.sh" nographics "$tool" "$stage/commander"
exe=$stage/commander/lmx_commander
player_screen "$exe" missing
test ! -e "$home/data/modules/player@1"
LMX_APP_DIR="$home" HOME="$home" PATH='' "$exe" install add player 1 --from "$stage" --yes
test -d "$home/data/modules/player@1"
player_screen "$exe" installed
LMX_APP_DIR="$home" HOME="$home" PATH='' "$exe" install remove player 1 --yes
test ! -e "$home/data/modules/player@1"
player_screen "$exe" missing
echo 'PASS standalone player, local install, Commander playback and removal'
