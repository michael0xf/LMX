#!/bin/sh
# From the project root. Python and OpenSSL create the fixtures only.
set -eu
unset LMX_APP_DIR
[ "$#" = 1 ] || { echo "Usage: sh $0 TOOL" >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
lib=$PWD/lmx-dev/libraries
here=$lib/install/tests
work=$(mktemp -d "${TMPDIR:-/tmp}/lmx-archives.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
(
    cd "$work"
    mkdir "test home"
    python3 -B "$here/archive_fixture.py"
    openssl genpkey -algorithm Ed25519 -out key.pem
    openssl pkey -in key.pem -pubout -outform DER -out pub.der
    tail -c 32 pub.der | od -An -v -tx1 | tr -d ' \n' > pub.hex
    openssl pkeyutl -sign -rawin -inkey key.pem -in body -out sig
    { printf '# ed25519 '; od -An -v -tx1 sig | tr -d ' \n'; printf '\n'; cat body; } > modules.lmx
)
INSTALL_LIST="$work/modules.lmx" INSTALL_PUB="$work/pub.hex" \
    sh "$lib/install/build.sh" "$tool" "$work/loader"
case $(uname -s) in Darwin) CC=${CC:-clang}; export CC;; esac
sh "$lib/check/build.sh" "$tool" "$work/check" 'ArchiveCheck.start\run()' \
    "$here/loader_check.lm2" "$here/archive_check.lm2"
cd "$work"
export HOME="$PWD/test home" CHECK_LOADER="$PWD/loader/product/lmx"
case $(uname -s) in
    MSYS*|MINGW*|CYGWIN*)
        export USERPROFILE="$(cygpath -w "$HOME")"
        CHECK_LOADER=$(cygpath -w "$CHECK_LOADER.exe")
        ;;
esac
PATH='' "$work/check/product/lmx"
test -d "$work/loader/product/data/modules"
test ! -e "$work/test home/.lmx-modules"
