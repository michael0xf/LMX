#!/bin/sh
# From the checkout root: PROGRAM=... MODULES="..." sh lmx-dev/libraries/mcp/build.sh TOOL OUT
set -eu
[ "$#" = 2 ] && [ -n "${PROGRAM:-}" ] || {
    echo "PROGRAM=path MODULES='...' sh lmx-dev/libraries/mcp/build.sh TOOL OUT" >&2
    exit 2
}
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
