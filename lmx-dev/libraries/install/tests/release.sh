#!/bin/sh
# Run at the repository root with two real release archives. Nothing is
# downloaded from a publisher. Only the optional loopback test needs TLS tools.
set -eu
[ "$#" = 3 ] || { echo 'usage: LMX_VERSION=226 sh tests/release.sh TOOL COMMANDER.zip PLAYER.zip' >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
pkg=$PWD/lmx-dev/libraries/install
portable=$PWD/third_party/lmx_c99_compact/portable
version=${LMX_VERSION:?need LMX_VERSION}
case "${3##*/}" in
    "LMX-Player-$version-"*.zip) platform=${3##*/}; platform=${platform#LMX-Player-"$version"-} ;;
    *) echo 'Expected a player ZIP for this version.' >&2; exit 2 ;;
esac
[ "${2##*/}" = "LMX-Commander-$version-$platform" ] || exit 2
umask 077
work=$(mktemp -d)
work=$(cd "$work" && pwd -P)
server=
cleanup() {
    if [ -n "$server" ]; then kill "$server" 2>/dev/null || :; wait "$server" 2>/dev/null || :; fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
mkdir "$work/unused home" "$work/only the loader" "$work/from disk" "$work/network"
# Simulate a subsequent update by adding one inert file to a private copy.
update=$version.1
second="LMX-Player-$update-$platform"
cp "$3" "$work/$second"
(cd "$work"; echo test >revision.txt; zip -q -X "$second" revision.txt)
next=$(awk '$1=="serial:" {print $2+1; exit}' "$pkg/modules.v2.lmx")
LMX_SERIAL=${LMX_SERIAL:-$next} LMX_TEST_RELEASE=1 \
    sh "$pkg/prepare.sh" "$work/media" "$2" "$3" "$work/$second"
cp "$work/media/modules.unsigned" "$work/body"
if [ "${LMX_CHECK_HTTPS:-0}" = 1 ]; then
    here=$PWD
    cd "$work"
    . "$pkg/tests/ca.sh"
    mkdir -p server/primary server/mirror
    cp "media/apps/${2##*/}" server/primary/commander.zip
    cp "media/apps/${3##*/}" server/mirror/player.zip
    cp "media/apps/$second" server/primary/update.zip
    python3 -B "$pkg/tests/https_fixture.py" --serve >server.log 2>&1 &
    server=$!
    n=0
    until [ -s origin ]; do
        n=$((n+1))
        [ "$n" -lt 15 ] && kill -0 "$server" || exit 1
        sleep 1
    done
    # Only the three app records are used. The primary lacks the first player.
    awk -v url="$(cat origin)" -v rev="$update" '
        $1=="name:" {app=$2; gsub(/"/,"",app)}
        $1=="version:" {v=$2; gsub(/"/,"",v); if(app=="player" && v==rev) app="update"}
        $1=="kind:" {enabled=($2=="\"app\"")}
        enabled && ($1=="primary:" || $1=="mirror:") {
            k=$1; sub(/:$/,"",k); print "        " $1 " \"" url "/" k "/" app ".zip\""; next
        }
        {print}' media/modules.unsigned >body
    cd "$here"
fi
sh "$portable/sign_fixture.sh" "$tool" "$work"
INSTALL_LIST="$work/modules.lmx" INSTALL_PUB="$work/test.pub" \
    sh "$pkg/build.sh" "$tool" "$work/build" loader
sh lmx-dev/libraries/check/build.sh "$tool" "$work/driver" 'ReleaseCheck.start\run()' "$pkg/tests/release_check.lm2"
cp "$work/build/product/lmx" "$work/only the loader/lmx"
export HOME="$work/unused home"
unset LMX_APP_DIR
export CHECK_LOADER="$work/only the loader/lmx" CHECK_VERSION="$version" CHECK_UPDATE="$update"
cd "$work/only the loader"
PATH='' "$CHECK_LOADER" check
# Deliberately keep the accepted list with its monotonic serial on removal.
verify_clean() {
    test ! -e "$HOME/.lmx-modules"
    test ! -e "$work/only the loader/data"
    cmp "$work/modules.lmx" "$1/data/modules/modules.v2.lmx"
    [ "$(find "$1/data/modules" -mindepth 1 | wc -l)" -eq 1 ]
}
CHECK_FOLDER="$work/media" LMX_APP_DIR="$work/from disk" PATH='' "$work/driver/product/lmx"
verify_clean "$work/from disk"
if [ -n "$server" ]; then
    [ ! -s "$work/requests.log" ]
    unset CHECK_FOLDER
    LMX_APP_DIR="$work/network" CURL_CA_BUNDLE="$work/ca.pem" NO_PROXY='*' no_proxy='*' PATH='' "$work/driver/product/lmx"
    verify_clean "$work/network"
    printf '%s\n' /primary/commander.zip /primary/player.zip /mirror/player.zip /primary/update.zip \
        >"$work/expected"
    cmp "$work/requests.log" "$work/expected"
fi
