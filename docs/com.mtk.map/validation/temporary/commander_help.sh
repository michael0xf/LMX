#!/bin/sh
# From the repository root. Build the actual help service and its L2 client.
set -eu
[ "$#" -eq 2 ] && [ ! -e "$2" ] || { echo 'commander_help.sh TOOL_DIRECTORY NEW_DIRECTORY' >&2; exit 2; }
V=docs/com.mtk.map/validation/temporary
case ${TARGET:-$(uname -s)} in
    Linux|Darwin|linux|mac)
        sh docs/runtime_server/native/build.sh "$1" "$2"
        ;;
    *)
        C=docs/com.mtk.map/lmx_commander
        E=$C/examples
        MODULES="$C/document.lm2 $C/list.lm2 $E/article.lm2 $E/service.lm2 $E/demo.lm2 $E/mcp_handler.lm2 $E/graph.lm2 $E/catalogue.lm2" \
            PROGRAM="$E/program.lm2" EXTRA_PACKAGES="door mcp db" BUILD_CATALOGUE=1 \
            sh docs/com.mtk.map/http/app/check/build.sh "$1/lmx" "$2"
        sh "$V/commander_catalogue.sh" "$1" "$2"
        cp "$E/keys.lmx" "$E/endpoint.md" "$2/"
        ;;
esac
C_INCLUDE_PATH="$PWD/third_party/lmx_c99_compact/vendor/sqlite3" \
    sh lmx-dev/libraries/check/build.sh "$1/lmx" "$2/check" 'CommanderHelp.start\run()' \
    "$V/../host.lm2" "$V/../rewrite.lm2" "$V/help_http.lm2" \
    "$V/help_messages.lm2" "$V/help_catalogue.lm2" "$V/commander_help.lm2"
app=$2/product/lmx
driver=$2/check/product/lmx
if [ -f "$app.exe" ]; then app=$app.exe; fi
if [ -f "$driver.exe" ]; then driver=$driver.exe; fi
exec sh "$V/help_run.sh" "$driver" "$app" "$2"
