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
    agent=lmx-dev/libraries/mcp/agent
    work=$(mktemp -d)
    trap 'rm -rf "$work"' EXIT
    trap 'exit 1' INT HUP TERM
    work=$(cd "$work" && pwd)
    generator=${LMX_AGENT_GENERATOR:-}
    if [ -z "$generator" ]; then
        sh "$agent/generator/build.sh" "$1" "$work/host"
        generator=$work/host/product/lmx
    fi
    generator=$(cd "$(dirname "$generator")" && pwd)/$(basename "$generator")
    sources=${APPLICATION_ROOT:-.}
    models=
    set -f
    cp "$sources/$PROGRAM" "$work/entry.lm2"
    cp lmx-dev/libraries/door/json/values.lm2 "$work/"
    agentModules="published.lm2 values.lm2"
    for file in arguments external jobs statements lookup owner server tools wire; do
        cp "$agent/$file.lm2" "$work/"
        agentModules="$agentModules $file.lm2"
    done
    : > "$work/source.lm2"
    : > "$work/published.lm2"
    for module in ${MODULES:-}; do
        name=$(basename "$module")
        if [ -e "$work/$name" ]; then
            echo "duplicate model: $name" >&2
            exit 2
        fi
        cp "$sources/$module" "$work/"
        cat "$work/$name" >> "$work/source.lm2"
        printf '\n' >> "$work/source.lm2"
        models="$models $name"
    done
    (cd "$work" && "$generator" > published.lm2)
    PROGRAM=entry.lm2
    APPLICATION_ROOT=$work
    export APPLICATION_ROOT
    MODULES="$models $agentModules"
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
    sh docs/com.mtk.map/http/app/check/build.sh "$@"
