#!/bin/sh
# From the checkout root. The program under test always runs outside it.
set -eu
[ "$#" -ge 1 ] || { echo 'protocol.sh TOOL [live parse report cancel]' >&2; exit 2; }
tool=$1
shift
[ "$#" -gt 0 ] || set -- live parse report cancel
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
sh lmx-dev/libraries/check/build.sh "$tool" "$work/check" 'AstraStdio.start\run()' "$here/protocol.lm2" lmx-dev/libraries/check/mcp/mcp_probe.lm2
export CHECK_ENTRY="$here/../entry.py" CHECK_PYTHON="$(command -v python3)"
if command -v sha256sum >/dev/null 2>&1; then
    export CHECK_SHA='["sha256sum"]'
else
    export CHECK_SHA='["shasum","-a","256"]'
fi
for name in "$@"; do
    echo "Astra MCP $name"
    folder=$(mktemp -d "$work/session.XXXXXX")
    export CHECK_WORK="$(cd "$folder" && pwd -P)"
    case "$name" in
        live|parse) ;;
        report)
            dst="$folder/build/lmx_dev/docs-checks/20261208-000000-0123456789ab"
            mkdir -p "$dst"
            cp "$here/report.json" "$dst/report.json" ;;
        cancel)
            mkdir -p "$folder/tools/lmx_dev"
            cp "$here/worker.txt" "$folder/tools/lmx_dev/worker.py" ;;
        *) echo "Unknown scenario $name" >&2; exit 2 ;;
    esac
    "$work/check/product/lmx" <"$here/$name.jsonl"
done
