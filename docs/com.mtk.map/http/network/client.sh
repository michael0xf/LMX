#!/bin/sh
# Shared source list for the POSIX and Windows panel and agent clients.
# No owner event loop, language translator, document model or key provisioner.
set -eu
[ "$#" = 2 ] || exit 2
network=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$network/../../../.." && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
mkdir "$2"
out=$(cd "$2" && pwd -P)
modules=$out/src/modules
lib=$root/lmx-dev/libraries
vendor=$root/third_party/lmx_c99_compact/vendor
secure=$network/../shared/secure
mkdir -p "$modules" "$out/src/crypto" "$out/objects"
cp "$network/program.lm2" "$out/"
cp "$network/win/transport.lm2" "$lib/door/json/values.lm2" "$lib/wwm/fields.lm2" \
    "$secure/link.lm2" "$network/../../rights/sodium.lm2" "$modules/"
{
    echo 'include: "<port_tree_client.h>"'
    sed -n '/^MixDirectory:$/p; /^    valid:$/,/^    list:$/ { /^    list:$/!p; }' "$lib/wwm/directory.lm2"
} >"$modules/directory.lm2"
{
    sed -n '1,/^    start:$/ { /^    start:$/!p; }' "$network/tree.lm2"
    printf '%s\n' '    start:' '        return: int' '        run:' \
        '            mode :@char c.getenv("LMX_TREE_MODE")' \
        '            if: mode = 0 || (c.strcmp(mode "panel") != 0 && c.strcmp(mode "agent") != 0 && c.strcmp(mode "admin") != 0 && c.strcmp(mode "layout") != 0)' \
        '                return: 2' \
        '            if: c.lmx_tree_binary() = 0 || setup\load(mode) = 0' \
        '                return: 2'
    sed -n '/^            if: c.strcmp(mode "layout") = 0$/,/^TreeOwner:/ { /^TreeOwner:/!p; }; /^TreeProxy:/,$p' "$network/tree.lm2"
} | sed -e 's/c.getenv("LMX_TREE_CHANNEL")/c.lmx_tree_key_path(0)/g' \
        -e 's/c.getenv("LMX_MIX_KEYS")/c.lmx_tree_key_path(1)/g' >"$modules/tree.lm2"
if [ "${TARGET:-}" = win ]; then
    {
        echo 'include: "<port_tree_keys.h>"'
        sed -n '1,/^    trust:$/ { /<port_operations.h>\|<unistd.h>\|<fcntl.h>\|^    trust:$/!p; }' "$secure/keys.lm2"
        cat "$network/win/parts.lm2"
        sed -n '/^    registry:$/,/^# Local operator/ { /^# Local operator/!p; }' "$secure/keys.lm2" |
            sed -e 's/dir :int$/dir :@/' \
                -e 's/dir :int MixPins\\trust\\directory(keys)/if: start\\ready() = 0\n                return: 0\n            dir :@ c.lmx_pins_open(keys 0)/' \
                -e 's/if: dir < 0/if: dir = 0/' \
                -e 's/c.close(dir)/c.lmx_pins_close(dir)/'
    } >"$modules/keys.lm2"
else
    sed '/^# Local operator/,$d' "$secure/keys.lm2" >"$modules/keys.lm2"
fi
cp "$lib/crypto/crypto.lm2" "$out/src/crypto/"
# the copies of wwm's files and of the programs that name it, in the joined form of this build: no include of a source, `MixWire.x` as one root package
joined() {
    for file in "$@"; do
        sed -E -e '/^include: "[A-Za-z_]*\.lm2"$/d' \
            -e 's/(@?)([a-z_]+)\.(Mix[A-Za-z]*|MapDocumentMessage)\\/\1\3./g' \
            -e 's/@([a-z_]+)\.(Mix[A-Za-z]*|MapDocumentMessage)/@\2/g' \
            "$file" >"$file.joined" && mv "$file.joined" "$file" || exit 2
    done
}
joined "$modules/"*.lm2
sed 's/^    packages: modules$/& crypto/' "$root/docs/com.mtk.map/validation/native/recipe.lm2" > "$out/recipe.lm2"
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out"
if [ "${TARGET:-}" = win ]; then exit 0; fi
cd "$root"
. tools/lmx_dev/target_row.sh
. tools/lmx_dev/packages.sh
LMX_LIBRARIES=$vendor
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$tool.build" "${ATOMIC:-}"
if [ "$(uname -s)" = Darwin ]; then CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE"; fi
: >"$out/rows"
packages_write "$lib/crypto" crypto "$out/rows" || exit 2
packages_apply "$out/rows" || exit 2
CC=${CC:-tcc}
objects=
for source in $LMX_CSOURCES; do
    object=$out/objects/$(basename "$source").o
    "$CC" $CFLAGS -std=c99 -c "$source" -o "$object"
    objects="$objects $object"
done
"$CC" $CFLAGS -std=c99 -I"$network/win" -I"$lib/wwm" -I"$vendor/cjson" \
    -I"$network/../../lmx_commander/native" "$out/lmx.c" "$vendor/cjson/cJSON.c" \
    $objects $LIBS -o "$out/lmx"
