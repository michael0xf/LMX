#!/bin/sh
# The Winsock client and the Linux owner exchange the same LMX messages.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh win/build.sh TOOL NEW_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
network=$here/..
root=$(cd "$network/../../../.." && pwd)
tool=$(realpath "$1")
mkdir "$2"
out=$(cd "$2" && pwd)
modules=$out/src/modules
mkdir -p "$modules" "$out/src/crypto" "$out/objects"
lib=$root/lmx-dev/libraries
vendor=$root/third_party/lmx_c99_compact/vendor
cp "$network/program.lm2" "$here/transport.lm2" "$lib/door/json/values.lm2" "$lib/wwm/fields.lm2" "$modules/"
mv "$modules/program.lm2" "$out/"
{
    echo 'include: "<port_tree_client.h>"'
    sed -n '/^MixDirectory:$/p; /^    valid:$/,/^    list:$/ { /^    list:$/!p; }' "$lib/wwm/directory.lm2"
} >"$modules/directory.lm2"
{
    sed -n '1,/^    # Publish a copy/ { /^    # Publish a copy/!p; }' "$network/tree.lm2"
    printf '%s\n' '    start:' '        return: int' '        run:' \
        '            mode :@char c.getenv("LMX_TREE_MODE")' \
        '            if: mode = 0 || (c.strcmp(mode "panel") != 0 && c.strcmp(mode "agent") != 0 && c.strcmp(mode "admin") != 0)' \
        '                return: 2' \
        '            if: c.lmx_tree_binary() = 0 || setup\load(mode) = 0' \
        '                return: 2'
    sed -n '/^            line :\[65538\]char$/,/^TreeOwner:/ { /^TreeOwner:/!p; }; /^TreeProxy:/,$p' "$network/tree.lm2"
} | sed -e 's/c.getenv("LMX_TREE_CHANNEL")/c.lmx_tree_key_path(0)/g' \
        -e 's/c.getenv("LMX_MIX_KEYS")/c.lmx_tree_key_path(1)/g' >"$modules/tree.lm2"
secure=$network/../shared/secure
cp "$secure/link.lm2" "$network/../../rights/sodium.lm2" "$modules/"
# Keep a single registry, pair validation and channel protocol on all hosts.
# Only the local file descriptors and file operations differ.
{
    echo 'include: "<port_tree_keys.h>"'
    sed -n '1,/^    trust:$/ { /<port_operations.h>\|<unistd.h>\|<fcntl.h>\|^    trust:$/!p; }' "$secure/keys.lm2"
    cat "$here/parts.lm2"
    sed -n '/^    registry:$/,/^# Local operator/ { /^# Local operator/!p; }' "$secure/keys.lm2" |
        sed -e 's/dir :int$/dir :@/' \
            -e 's/dir :int MixPins\\trust\\directory(keys)/if: start\\ready() = 0\n                return: 0\n            dir :@ c.lmx_pins_open(keys 0)/' \
            -e 's/if: dir < 0/if: dir = 0/' \
            -e 's/c.close(dir)/c.lmx_pins_close(dir)/'
} >"$modules/keys.lm2"
cp "$lib/crypto/crypto.lm2" "$out/src/crypto/"
sed 's/^    packages: modules$/& crypto/' "$root/docs/com.mtk.map/validation/native/recipe.lm2" > "$out/recipe.lm2"
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out"
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) compiler=${CC:-tcc} ;;
    *) compiler=${CC:-x86_64-win32-tcc} ;;
esac
# Match the Windows target even when cross-compiling on a POSIX host.
. "$root/tools/lmx_dev/packages.sh"
packages_machine() { printf 'win'; }
LMX_LIBRARIES=$vendor
CFLAGS= LIBS= LMX_CSOURCES=
: > "$out/rows"
packages_write "$lib/crypto" crypto "$out/rows" || exit 2
packages_apply "$out/rows"
objects=
for source in $LMX_CSOURCES; do
    object=$out/objects/$(basename "$source" .c).o
    "$compiler" $CFLAGS -std=c99 -c "$source" -o "$object"
    objects="$objects $object"
done
CFLAGS="$CFLAGS -std=c99 -Werror -Wimplicit-function-declaration"
"$compiler" $CFLAGS -Wl,-stack=8388608 -I"$here" -I"$lib/wwm" -I"$vendor/cjson" \
    "$here/pins_advapi32.def" "$out/lmx.c" "$vendor/cjson/cJSON.c" \
    $objects $LIBS -lws2_32 -o "$out/lmx.exe"
"$compiler" $CFLAGS -municode "$here/keytool.c" "$here/pins_advapi32.def" \
    $objects $LIBS -o "$out/mix-keytool.exe"
if [ "${BUILD_NETWORK_TEST:-0}" = 1 ]; then
    "$compiler" $CFLAGS "$here/test_network_keys.c" "$here/pins_advapi32.def" \
        $objects $LIBS -o "$out/test_network_keys.exe"
fi
