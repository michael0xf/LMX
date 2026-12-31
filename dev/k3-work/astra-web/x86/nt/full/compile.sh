#!/bin/bash
# Sourced in the same private tree as the translation.
set -eu
app=$root/docs/com.mtk.map/http/app
target=win
host=linux
profile=full
sound=disabled
with_db=0
port=$here/win
CFLAGS="-DNDEBUG -DNC_TERM_KEYBOARD -I$dir/headers -I$full -I$port"
LIBS=
LMX_CSOURCES=
mkdir -p "$dir/headers"
: > "$dir/rows"
# Apply the same package definitions and third-party source selection as native.
awk '/^vendor=/{take=1}
     /^sh .*ssh_build.sh|^CC=.*tables\/build.sh|^    CC=.*pdf\/build.sh/{next}
     /^entry=/{exit}
     take' "$here/build.sh" > "$dir/deps.inc"
. "$dir/deps.inc"
CFLAGS="$CFLAGS -I$vt/include -DDECNUMDIGITS=34 -I$vendor/decnumber -I$vendor/cjson -I$vendor/miniz
 -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES
 -I$dir -I$dir/https -I$here"
for source in "$vendor/cjson/cJSON.c" "$vendor"/miniz/{miniz,miniz_tinfl,miniz_zip}.c "$vendor"/decnumber/{decNumber,decContext}.c; do
    obj=$dir/$(basename "$source").o
    "$CC" $CFLAGS -std=c99 -c "$source" -o "$obj"
    objects="$objects $obj"
done
# Like FreeDOS local.a, keep the application dependencies in a single
# target archive. Each front end selects its own transitive dependencies.
# The platform adapters, generated LMX host and subsystem stay outside.
"$WINDOWS_AR" rcs "$dir/commander.a" $objects
declare -p CFLAGS LIBS > "$dir/params"
