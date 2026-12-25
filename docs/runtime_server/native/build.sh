#!/bin/sh
# Build the POSIX application with the standard HTTP, mcp and SQLite packages.
# Usage from the repository root: sh docs/runtime_server/native/build.sh TOOL_DIR OUT
set -eu
[ "$#" = 2 ] && [ ! -e "$2" ] || exit 2
N=docs/runtime_server/native
C=docs/com.mtk.map/lmx_commander
E=$C/examples
V=docs/com.mtk.map/validation/temporary
MODULES="$C/document.lm2 $C/list.lm2 $E/article.lm2 $E/service.lm2 $E/demo.lm2 $E/mcp_handler.lm2 $E/graph.lm2 $E/catalogue.lm2"
MODULES="$MODULES $N/owner.lm2 lmx-dev/libraries/door/json/values.lm2 $N/params.lm2 $N/stdio.lm2 $N/wire.lm2 $N/events.lm2 $N/discover.lm2 $N/dispatch.lm2 $N/server.lm2"
export MODULES
PROGRAM="$N/program.lm2" APP_PACKAGE="$N" EXTRA_PACKAGES="door mcp sqlite" BUILD_CATALOGUE=1 \
    sh docs/com.mtk.map/http/app/check/build.sh "$1/lmx" "$2"
# the application's build.sqlite is written by the common build step above (lmx-dev/libraries/catalogue); no interpreter
# process is needed for graph access, SQLite or the HTTP application at run time.
sh "$V/commander_catalogue.sh" "$1" "$2"
cp "$E/keys.lmx" "$E/endpoint.md" "$N/session.md" docs/runtime_server/src/text_api.lmx "$2/"
# The optional development session can be enabled at launch without installing a second toolchain.
sh tools/astra_mcp/native/build.sh "$1" "$2/astra"
