#!/usr/bin/env bash
# TEMPORARY — сборка и проверка примера справочника Commander на Linux из корня LMX.
# Arguments: Tool directory and a new output directory outside the source tree.
set -eu
APP=docs/com.mtk.map/http/app
C=docs/com.mtk.map/lmx_commander
E=$C/examples
T=$(realpath "$1")
P=$(realpath -m "$2")
test ! -e "$P" && test -x "$T/lmx" || exit 2
VENDOR=third_party/lmx_c99_compact/vendor
HTTP="$VENDOR/llhttp"
NET="$VENDOR/dyad/src"
mkdir -p "$P/src/modules" "$P/out"
cp "$APP/http.lm2" "$C/document.lm2" "$C/list.lm2" "$E/article.lm2" "$E/service.lm2" "$E/demo.lm2" "$P/src/modules/"
"$T/lmx" "$PWD/$APP/check/recipe.lm2" "$P/src" "$PWD/$E/program.lm2" "$P/out"
. tools/lmx_dev/target_row.sh
lmx_target "$T/lmx.build" ""
gcc $CFLAGS -O0 -I"$HTTP/include" -I"$NET" -o "$P/out/lmx" \
    "$P/out/lmx.c" "$HTTP"/src/*.c "$NET/dyad.c" $LIBS
python3 -B docs/com.mtk.map/validation/temporary/commander_help.py "$P/out/lmx"
