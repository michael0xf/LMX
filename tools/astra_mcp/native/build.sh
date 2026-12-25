#!/bin/sh
# POSIX. From a checkout: sh tools/astra_mcp/native/build.sh TOOL_DIRECTORY NEW_OUTPUT
set -eu
[ "$#" = 2 ] && [ -x "$1/lmx" ] && [ ! -e "$2" ] || exit 2
P=tools/astra_mcp/native
N=docs/runtime_server/native
MODULES="$P/files.lm2 $P/registry.lm2 $P/rules.lm2 $P/checks.lm2 $P/index.lm2 $P/query.lm2 $P/walk.lm2 $P/closure.lm2 $P/bootstrap.lm2 $P/provider.lm2"
MODULES="$MODULES lmx-dev/libraries/catalogue/catalogue_store.lm2 $N/params.lm2"
export MODULES
PROGRAM="$P/program.lm2" APP_PACKAGE="$P" EXTRA_PACKAGES="ai sqlite" BUILD_CATALOGUE=0 \
    sh docs/com.mtk.map/http/app/check/build.sh "$1/lmx" "$2"
