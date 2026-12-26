#!/bin/sh
# From the checkout root: PROGRAM=... MODULES="..." sh lmx-dev/libraries/mcp/build.sh TOOL OUT
set -eu
[ "$#" = 2 ] && [ -n "${PROGRAM:-}" ] || {
    echo "PROGRAM=path MODULES='...' sh lmx-dev/libraries/mcp/build.sh TOOL OUT" >&2
    exit 2
}
# The existing catalogue and the Commander handler stay independent of
# the embedded listener. Only the explicit agent profile adds its modules.
if [ "${LMX_AGENT:-0}" = 1 ]; then
    if [ "${LMX_CATALOGUE_SOURCE:-1}" != 1 ]; then
        echo "LMX_AGENT=1 requires a private build catalogue with source lines" >&2
        exit 2
    fi
    MODULES="${MODULES:-} lmx-dev/libraries/door/json/values.lm2"
    for file in lookup owner server tools wire; do
        MODULES="$MODULES lmx-dev/libraries/mcp/agent/$file.lm2"
    done
    APP_PACKAGE=docs/runtime_server/native
    export APP_PACKAGE
fi
set -f
packages="door mcp db"
for package in ${EXTRA_PACKAGES:-}; do
    case " $packages " in
        *" $package "*) ;;
        *) packages="$packages $package" ;;
    esac
done
MODULES=${MODULES-} EXTRA_PACKAGES=$packages BUILD_CATALOGUE=1 LMX_CATALOGUE_SOURCE=${LMX_CATALOGUE_SOURCE:-1} \
    exec sh docs/com.mtk.map/http/app/check/build.sh "$@"
