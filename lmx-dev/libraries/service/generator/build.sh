#!/bin/sh
# Build the host-side LMX generator with the same Tool as the application.
set -eu
[ "$#" = 2 ] || { echo "generator/build.sh TOOL OUT" >&2; exit 2; }
gen=lmx-dev/libraries/service/generator
unset TARGET APPLICATION_ROOT
CC=${HOSTCC:-${CC:-gcc}} BUILD_CATALOGUE=0 APP_PACKAGE= EXTRA_PACKAGES=db \
    MODULES="$gen/model.lm2 $gen/emit.lm2" PROGRAM="$gen/program.lm2" \
    sh docs/com.mtk.map/http/app/check/build.sh "$1" "$2"
