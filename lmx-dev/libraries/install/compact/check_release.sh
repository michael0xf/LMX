#!/bin/sh
# Exercise a freshly built native test release, including a separate C
# host calling the shared library repeatedly with the original toy fixture.
set -eu
unset LMX_APP_DIR
[ "$#" = 1 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../.." && pwd -P)
zips=$(cd "$1" && pwd -P)
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' INT TERM HUP
unset UNZIP UNZIPOPT ZIPINFO ZIPINFOOPT
mkdir "$stage/Test kit" "$stage/only" "$stage/home"
cd "$stage/Test kit"
. "$root/docs/com.mtk.map/http/network/kit/digest.sh"
for kind in Loader Tool Embedded; do
    set -- "$zips"/LMX-"$kind"-*.zip
    [ "$#" = 1 ] && [ -f "$1" ] || exit 2
    sum=$(digest "$1")
    grep -Fx "$sum  $(basename "$1")" "$zips/SHA256SUMS" >/dev/null
    unzip -q "$1"
done
test -f LMX/TEST-ONLY.txt && test -f LMX-Embedded/TEST-ONLY.txt || exit 2
suffix=
export HOME="$stage/home"
sh "$here/check_sdk.sh" "$PWD/LMX-Embedded"
case $(uname -s) in
    Linux) set -- -L. '-Wl,-rpath,$ORIGIN' -llmx ;;
    Darwin) set -- -L. -llmx ;;
    MINGW*|MSYS*|CYGWIN*)
        suffix=.exe; set -- liblmx.dll.a
        export USERPROFILE="$(cygpath -w "$HOME")"
        root=$(cygpath -w "$root") ;;
    *) exit 2 ;;
esac
if [ "$(uname -s)-$(uname -m)" = Linux-x86_64 ]; then
    test -s LMX/licenses/musl.txt
    readelf -W -l -d -V LMX/lmx >"$stage/elf"
    if grep -Eq 'INTERP|NEEDED|GLIBC_' "$stage/elf"; then
        echo 'The Linux x86-64 loader must be statically linked with musl.' >&2
        exit 1
    fi
fi
cp "LMX/lmx$suffix" "$stage/only/renamed$suffix"
(cd "$stage/only"; PATH='' "./renamed$suffix" check; PATH='' "./renamed$suffix" about >notice)
tr -d '\r' <"$stage/only/notice" >"$stage/notice"
tr -d '\r' <LMX/licenses/LMX.txt >"$stage/license"
cmp "$stage/license" "$stage/notice"
# Running from another directory must not redirect data to the host profile
# or CWD. A directory named window has no special meaning for the loader.
mkdir "$stage/only/window"
bin="$stage/only/window/renamed$suffix"
mv "$stage/only/renamed$suffix" "$bin"
PATH='' "$bin" install list >/dev/null
test -s "$stage/only/window/data/modules/modules.v2.lmx"
test ! -e "$stage/only/data"
test ! -e data
test ! -e "$HOME/data"
if LMX_APP_DIR=relative PATH='' "$bin" install list; then exit 1; fi
if [ -z "$suffix" ]; then
    ln -s "$HOME" "$stage/only/data"
    if LMX_APP_DIR="$stage/only" PATH='' "$bin" install list; then exit 1; fi
    test ! -e "$HOME/modules"
fi
PATH='' "LMX-Tool/check$suffix"
[ ! -e .lmx-tool-check ] && [ ! -e "$HOME/.lmx-modules" ] || exit 1
mv LMX-Tool/lmx.lmx saved
if PATH='' "LMX-Tool/check$suffix"; then echo 'Missing graph accepted' >&2; exit 1; fi
mv saved LMX-Tool/lmx.lmx
mkdir .lmx-tool-check
if PATH='' "LMX-Tool/check$suffix"; then echo 'Existing scratch directory accepted' >&2; exit 1; fi
rmdir .lmx-tool-check
cd LMX-Embedded
cp "$here/api_example.c" .
"${SDK_CC:-${CC:-gcc}}" -std=c99 api_example.c "$@" -o "loader-example$suffix"
PATH='' "./loader-example$suffix" "$root"
[ -d data/modules ] && [ ! -e data/modules/toy@1 ] && [ ! -e "$HOME/.lmx-modules" ] || exit 1
echo 'PASS: standalone loader, Tool translation and refusals, repeated SDK calls.'
