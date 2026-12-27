#!/bin/sh
# Run from the root. openssl and Python 3 serve only the local TLS fixture.
# Link the same vendor objects as the loader. Test with an empty PATH.
set -eu
[ "$#" = 1 ] || { echo "Usage: sh $0 TOOL" >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
lib=$PWD/lmx-dev/libraries
pkg=$lib/install
work=$(mktemp -d "${TMPDIR:-/tmp}/lmx-https.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
mkdir -p "$work/src/install" "$work/src/modules" "$work/product" "$work/server"
cp "$pkg/transport.lm2" "$work/src/install/install.lm2"
cp "$pkg/tests/transport_check.lm2" "$work/src/modules/"
sed 's/packages: modules/packages: modules install/' \
    docs/com.mtk.map/validation/native/recipe.lm2 > "$work/recipe.lm2"
printf '%s\n' 'CheckTransport.start\run()' >"$work/program.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/product"
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" "${ATOMIC:-}"
suffix=
case $(uname -s) in
    Darwin) compiler=clang ;;
    MINGW*|CYGWIN*|MSYS*) compiler=tcc; suffix=.exe ;;
    *) compiler=tcc ;;
esac
cc=${CC:-$compiler}
vendor=$PWD/third_party/lmx_c99_compact/vendor
mkdir "$work/other"
(cd "$work/server" && . "$pkg/tests/ca.sh")
(cd "$work/other" && . "$pkg/tests/ca.sh")
INSTALL_CA_FILE="$work/server/ca.pem" CC="$cc" sh "$pkg/https/build.sh" "$work/https"
"$cc" $CFLAGS -DCURL_STATICLIB -I"$work/https" -I"$pkg" -I"$vendor/curl/include" \
    -o "$work/product/lmx$suffix" "$work/product/lmx.c" $(cat "$work/https/libs") $LIBS
cd "$work/server"
python3 "$pkg/tests/https_fixture.py" "$work/product/lmx$suffix"
