#!/bin/sh
# Exercise a freshly built native test release, including a separate C
# host calling the shared library repeatedly with the original toy fixture.
set -eu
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
test -f LMX-Loader/TEST-ONLY.txt && test -f LMX-Embedded/TEST-ONLY.txt || exit 2
suffix=
export HOME="$stage/home"
case $(uname -s) in
    Linux) cc=cc; set -- -L. '-Wl,-rpath,$ORIGIN' -llmx_loader ;;
    Darwin) cc=clang; set -- -L. -llmx_loader ;;
    MINGW*|MSYS*|CYGWIN*)
        suffix=.exe; cc=tcc; set -- lmx_loader.def
        export USERPROFILE="$(cygpath -w "$HOME")"
        root=$(cygpath -w "$root") ;;
    *) exit 2 ;;
esac
cp "LMX-Loader/lmx-loader$suffix" "$stage/only/renamed$suffix"
(cd "$stage/only"; PATH='' "./renamed$suffix" check)
PATH='' "LMX-Embedded/check$suffix"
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
"${SDK_CC:-$cc}" -std=c99 api_example.c "$@" -o "example$suffix"
PATH='' "./example$suffix" "$root"
[ ! -e "$HOME/.lmx-modules/toy@1" ]
echo 'PASS: standalone loader, Tool translation and refusals, repeated SDK calls.'
