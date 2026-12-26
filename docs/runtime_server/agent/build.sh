#!/bin/sh
# From the repository root. Build a pair with the same model and C compiler.
set -eu
[ "$#" = 2 ] && [ ! -e "$2" ] || { echo "usage: build.sh TOOL NEW_DIRECTORY" >&2; exit 2; }
N=docs/runtime_server/agent
mkdir -p "$2"
sh lmx-dev/libraries/mcp/agent/generator/build.sh "$1" "$2/host"
LMX_AGENT_GENERATOR=$(cd "$2/host/product" && pwd)/lmx
export LMX_AGENT_GENERATOR
for name in calculator stock relay; do
    model="$N/examples/$name/model.lm2"
    LMX_AGENT=1 PROGRAM="$N/program.lm2" MODULES="$model" \
        sh lmx-dev/libraries/mcp/build.sh "$1" "$2/$name"
    packages=
    if [ "$name" = stock ]; then packages=db; fi
    PROGRAM="$N/plain-program.lm2" MODULES="$model $N/plain.lm2 $N/examples/$name/use.lm2" EXTRA_PACKAGES="$packages" \
        sh docs/com.mtk.map/http/app/check/build.sh "$1" "$2/$name-plain"
done
