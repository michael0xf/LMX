#!/bin/sh
# Run from a checkout. The description is data, never a shell fragment.
set -eu
[ "$#" = 3 ] || { echo "build.sh TOOL DESCRIPTION.lmx OUT" >&2; exit 2; }
tool=$1
description=$2
out=$3
[ -f "$description" ] || { echo "no description: $description" >&2; exit 2; }
[ ! -e "$out" ] || { echo "output already exists: $out" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
work=$(cd "$work" && pwd)
generator=${SERVICE_GENERATOR:-}
if [ -z "$generator" ]; then
    sh lmx-dev/libraries/service/generator/build.sh "$tool" "$work/compiler"
    generator=$work/compiler/product/lmx
fi
generator=$(cd "$(dirname "$generator")" && pwd)/$(basename "$generator")
cp "$description" "$work/service.lmx"
# A service description cannot enable an agent or select an extra module.
if [ -n "${SERVICE_ACTIONS:-}" ]; then
    cp "$SERVICE_ACTIONS" "$work/service_actions.lm2"
    (cd "$work" && SERVICE_ACTIONS=1 "$generator" > generated.lm2)
    CC=${CC:-gcc} APPLICATION_ROOT="$work" MODULES="generated.lm2 service_actions.lm2" \
        PROGRAM=program.lm2 EXTRA_PACKAGES=service LMX_ACTIONS=1 \
        sh lmx-dev/libraries/mcp/build.sh "$tool" "$out"
else
    unset SERVICE_ACTIONS
    (cd "$work" && "$generator" > generated.lm2)
    CC=${CC:-gcc} APPLICATION_ROOT="$work" MODULES=generated.lm2 PROGRAM=program.lm2 \
        EXTRA_PACKAGES="db service" APP_PACKAGE= \
        sh docs/com.mtk.map/http/app/check/build.sh "$tool" "$out"
fi
cp "$work/service.lmx" "$out/service.lmx"
if [ ! -f "$out/src/program.lm2" ]; then
    cp "$work/program.lm2" "$out/src/program.lm2"
fi
