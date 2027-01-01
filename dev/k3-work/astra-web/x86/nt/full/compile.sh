#!/bin/bash
# Only the platform package options and native OS libraries belong here.
set -eu
app=$root/docs/com.mtk.map/http/app
. "$root/tools/lmx_dev/packages.sh"
LMX_LIBRARIES=$vendor
packages_machine() { printf '%s' win; }
mkdir -p "$dir/headers"
: > "$dir/rows"
packages_write "$app" http "$dir/rows" || exit 2
for pkg in db crypto install; do
    packages_write "$lib/$pkg" "$pkg" "$dir/rows" || exit 2
done
sh "$app/prepare.sh" "$vendor" "$dir/prepared/dyad" "$dir/rows"
CFLAGS="-DLMX_NAV_SERVERS -DNDEBUG -DNC_TERM_KEYBOARD -I$dir/headers -I$full -I$here/win -I$lib/db"
LIBS=
LMX_CSOURCES=
packages_apply "$dir/rows" || exit 2
objects=("$dir"/ssh/*.o)
package_object() {
    local obj=$dir/package-${#objects[@]}.o
    "$CC" $CFLAGS -std=c99 -c "$1" -o "$obj"
    objects+=("$obj")
}
python3 "$full/db-provider.py" "$lib/db/clients" > "$dir/db-provider.c"
package_object "$dir/db-provider.c"
for file in $LMX_CSOURCES; do package_object "$file"; done
. "$lib/commander/database.sh"
compile_db_sources "$lib/db" package_object
"$WINDOWS_AR" rcs "$dir/packages.a" "${objects[@]}"
CFLAGS="$CFLAGS -I$dir/ssh/include -I$vendor/mbedtls/include -I$lib/install/https -DLIBSSH2_STATIC
 $(cat "$dir/libs/cflags") -I$dir -I$dir/https -I$here"
declare -p CFLAGS LIBS > "$dir/params"
