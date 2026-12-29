#!/usr/bin/env bash
# Linux. Exercise the actual sends and receive callbacks with delayed test actions.
set -euo pipefail
ulimit -s 65536
tool=$(realpath "${1:?usage: service-turns.sh TOOL}")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here"/../../../../.. && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
for file in mcp/agent/owner mcp/agent/jobs mcp/actions/actions api/actions; do
    file="lmx-dev/libraries/$file.lm2"
    mkdir -p "$(dirname "$file")"
    cp "$root/$file" "$file"
done
if git apply --check --reverse "$here/services.patch" 2>/dev/null; then
    echo 'Testing the patched services in the checkout.'
else
    git apply "$here/services.patch"
fi
mkdir -p src/modules bin
printf 'recipe:\n    start: full\n    packages: modules\n    product: "lmx.c"\n    checks:\n' >src/recipe.lm2
printf 'ServiceTiming.run()\n' >src/program.lm2
# Only the mail, not the network or catalogue, is under test.
awk '/^AgentSlots:/ { skip=1 } /^AgentOwner:/ { skip=0 } /^    request:/ { exit } !skip' \
    lmx-dev/libraries/mcp/agent/owner.lm2 >src/modules/owner.lm2
awk '/^include:/ { print } /^McpTurn:/ { mail=1 } /^McpDelivery:/ { exit } mail' \
    lmx-dev/libraries/mcp/actions/actions.lm2 >src/modules/turn.lm2
awk '/^    table:/ { skip=1 } /^    receive:/ { skip=0 } /^    action:/ && done { exit }
     /^AppActions:/ { done=1 } !skip' lmx-dev/libraries/api/actions.lm2 >src/modules/api.lm2
awk '/<dyad.h>|^    import: http/ { next } /^    value:/ { skip=1 } /^    launch:/ { skip=0 }
     /^    connection:/ { exit } !skip' lmx-dev/libraries/mcp/agent/jobs.lm2 >src/modules/jobs.lm2
cp "$here/guest.lm2" src/modules/
runtime=docs/runtime_server/native
mkdir -p "$runtime"
cp "$root/$runtime"/{dispatch,wire,stdio}.lm2 "$runtime"
if ! git apply --check --reverse "$here/runtime.patch" 2>/dev/null; then
    git apply "$here/runtime.patch"
fi
# Keep the complete transport and the RPC entry. Exclude HTTP endpoints.
cp "$runtime"/{wire,stdio}.lm2 src/modules/
awk '/^    import: http/ { next } /^    port:/ { skip=1 } /^    rpc:/ { skip=0 }
     /^    effect:/ { exit } !skip' "$runtime/dispatch.lm2" >src/modules/dispatch.lm2
cp "$here/delay.lm2" "$here/elapsed-rpc.lm2" src/modules/
cat >provider.py <<'PYTHON'
import json
import sys
import time
for line in sys.stdin:
    time.sleep(1.2)
    print(json.dumps({"jsonrpc": "2.0", "id": json.loads(line)["id"], "result": {}}), flush=True)
PYTHON
timeout 400 "$tool" "$PWD/src/recipe.lm2" "$PWD/src" "$PWD/src/program.lm2" "$PWD/bin" >log 2>&1 || { cat log >&2; exit 1; }
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$tool")/lmx.build" ""
json=$root/third_party/lmx_c99_compact/vendor/cjson
${CC:-gcc} $CFLAGS -I"$json" -I"$root/third_party/sljit/sljit_src" -o bin/lmx bin/lmx.c "$json/cJSON.c" $LIBS
timeout 90 "$PWD/bin/lmx" >run.log 2>&1 || { cat run.log >&2; exit 1; }
cat run.log
grep -Fq 'PASS service turns' run.log
