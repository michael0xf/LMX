#!/bin/sh
# TEMPORARY — сборка и проверка справочника через общий сценарий HTTP (CC, ATOMIC, TARGET).
# From the repository root. Arguments: Tool directory and a new output directory.
set -eu
[ $# = 2 ] && [ ! -e "$2" ] || exit 2
V=docs/com.mtk.map/validation/temporary
case ${TARGET:-$(uname -s)} in
    Linux|Darwin|linux|mac)
        sh docs/runtime_server/native/build.sh "$1" "$2"
        exec python3 -B "$V/commander_help.py" "$2/product/lmx" "$2/keys.sqlite"
        ;;
esac
C=docs/com.mtk.map/lmx_commander
E=$C/examples
MODULES="$C/document.lm2 $C/list.lm2 $E/article.lm2 $E/service.lm2 $E/demo.lm2 $E/mcp_handler.lm2 $E/graph.lm2 $E/catalogue.lm2" \
    PROGRAM="$E/program.lm2" EXTRA_PACKAGES="door mcp sqlite" BUILD_CATALOGUE=1 \
    sh docs/com.mtk.map/http/app/check/build.sh "$1/lmx" "$2"
# build.sqlite is written by the common build step above (lmx-dev/libraries/catalogue)
sh "$V/commander_catalogue.sh" "$1" "$2"
cp "$E/keys.lmx" "$E/endpoint.md" "$2/"
EXE=
case ${TARGET:-$(uname -s)} in win|MINGW*|MSYS*|CYGWIN*) EXE=.exe ;; esac
python3 -B "$V/commander_help.py" "$2/product/lmx$EXE" "$2/keys.sqlite"
