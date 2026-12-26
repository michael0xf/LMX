#!/bin/sh
# The reader and emitter run only on the build host.
set -eu
[ "$#" = 2 ] || exit 2
gen=lmx-dev/libraries/mcp/agent/generator
unset TARGET APPLICATION_ROOT
CC=${HOSTCC:-${CC:-tcc}} BUILD_CATALOGUE=0 APP_PACKAGE=docs/runtime_server/native \
    EXTRA_PACKAGES="door db" MODULES="$gen/publish.lm2 $gen/invoke.lm2 $gen/branches.lm2 $gen/failures.lm2" \
    PROGRAM="$gen/program.lm2" sh docs/com.mtk.map/http/app/check/build.sh "$1" "$2"
