#!/bin/sh
set -eu
unset LMX_APP_DIR
here=$(cd "$(dirname "$0")" && pwd -P)
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
mkdir "$dir/home"
sh "$here/../build.sh" "$1" "$dir/host" test-host
case $(uname -s) in
    MSYS*|CYGWIN*|MINGW*)
        USERPROFILE=$(cygpath -w "$dir/home") TEST_SOURCE=$(cygpath -w "$PWD") PATH='' "$dir/host/product/lmx.exe" ;;
    *) HOME="$dir/home" TEST_SOURCE="$PWD" PATH='' "$dir/host/product/lmx" ;;
esac
test -d "$dir/host/product/data/modules"
test ! -e "$dir/home/.lmx-modules"
