#!/bin/sh
# From the checkout root, just for this sample. The SDK has no generator
# dependency. The host generator is the one used by other MCP applications.
set -eu
[ "$#" = 2 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
mkdir "$2"
out=$(cd "$2" && pwd -P)
gen=${LMX_AGENT_GENERATOR:-}
if [ -z "$gen" ]; then
    HOSTCC=${HOSTCC:-gcc} sh lmx-dev/libraries/mcp/agent/generator/build.sh "$1" "$out/generator"
    gen=$out/generator/product/lmx
fi
gen=$(cd "$(dirname "$gen")" && pwd -P)/$(basename "$gen")
# Select just the parameterless integer group from the canonical adapter.
# AgentAccess, not this slice, determines what a client may call.
awk '
    /^                empty_to_int:$/ { group=""; active=1; next }
    active && /^                ---$/ {
        if (group ~ /return: c[.]sqlite3_libversion_number[(][)]/) {
            print "SQLite:\n    info:"
            printf "%s", group
            found++
        }
        active=0
    }
    active && !/^[ ]*#/ { group=group substr($0,13) "\n" }
    END { if (found != 1) exit 2 }
' docs/core_catalog/bindings/db.lm2 >"$out/source.lm2"
cat "$here/actions.lm2" >>"$out/source.lm2"
(cd "$out" && "$gen" >published.lm2)
cat "$out/source.lm2" "$out/published.lm2" >"$out/application.lm2"
LMX_EMBEDDED_ACTIONS="$out/application.lm2" sh lmx-dev/libraries/install/build.sh "$1" "$out/sdk" sdk
