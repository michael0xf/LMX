#!/bin/sh
# The WinHTTP client and the Linux owner exchange the same LMX messages.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh win/build.sh TOOL NEW_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
network=$here/..
root=$(cd "$network/../../../.." && pwd)
tool=$(realpath "$1")
mkdir "$2"
out=$(cd "$2" && pwd)
modules=$out/src/modules
mkdir -p "$modules"
lib=$root/lmx-dev/libraries
vendor=$root/third_party/lmx_c99_compact/vendor
cp "$network/program.lm2" "$here/transport.lm2" "$lib/door/json/values.lm2" "$lib/wwm/fields.lm2" "$modules/"
mv "$modules/program.lm2" "$out/"
{
    echo 'include: "<port_tree_client.h>"'
    sed -n '/^MixDirectory:$/p; /^    valid:$/,/^    list:$/ { /^    list:$/!p; }' "$lib/wwm/directory.lm2" |
        sed 's/return: c\.inet_pton.*/return: c.lmx_tree_ipv4(text)/'
} >"$modules/directory.lm2"
{
    sed -n '/^include: "<sodium\/utils.h>"$/!p' "$network/tree.lm2" |
        sed -n '1,/^            if: TreeProxy.client/ { /TreeProxy.client/!p; }'
    printf '%s\n' '            return: c.getenv("LMX_TREE_CHANNEL") = 0 && MixDirectory.local\allowed(Settings\ip) && MixDirectory.valid\key(Settings\token)'
    sed -n '/^    unpack:$/,/^    channel:$/ { /^    channel:$/!p; }' "$network/tree.lm2" | sed '/if: TreeProxy/d; /return: TreeProxy/d'
    cat "$here/parts.lm2"
    sed -n '/^    admission:$/,/^    # Publish a copy/ { /^    # Publish a copy/!p; }' "$network/tree.lm2"
    printf '%s\n' '    start:' '        return: int' '        run:' \
        '            mode :@char c.getenv("LMX_TREE_MODE")' \
        '            if: mode = 0 || (c.strcmp(mode "panel") != 0 && c.strcmp(mode "agent") != 0)' \
        '                return: 2' \
        '            if: c.lmx_tree_binary() = 0 || setup\load(mode) = 0' \
        '                return: 2'
    sed -n '/^            line :\[65538\]char$/,$p' "$network/tree.lm2" |
        sed -e '/^TreeOwner:/,$d' -e '/if: TreeProxy.*rootKeys/d' -e '/sodium_free(TreeProxy/d' -e '/MixLink.endpoints/d' -e 's/c\.sodium_memzero(input n)/c.memset(input 0 n)/' \
            -e 's/c\.sodium_memzero(text c\.strlen(text))/c.memset(text 0 c.strlen(text))/'
} >"$modules/tree.lm2"
"$tool" "$root/docs/com.mtk.map/validation/native/recipe.lm2" "$out/src" "$out/program.lm2" "$out"
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) compiler=${CC:-tcc} ;;
    *) compiler=${CC:-x86_64-win32-tcc} ;;
esac
"$compiler" -Wimplicit-function-declaration -Werror -std=c99 -Wl,-stack=8388608 \
    -I"$here" -I"$vendor/cjson" "$out/lmx.c" "$vendor/cjson/cJSON.c" -o "$out/lmx.exe"
