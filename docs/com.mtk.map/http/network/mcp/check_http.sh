#!/bin/sh
set -eu
[ "$#" = 4 ] || { echo 'usage: sh check_http.sh TOOL TREE CLIENT MCP_BUILD' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
cases=$here/../checks
build=$(cd "$4" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh lmx-dev/libraries/check/build.sh "$1" "$work/check" 'MixHttp.start\run()' \
    "$cases/mix.lm2" "$cases/mix_session.lm2" "$cases/machine.lm2" "$cases/session.lm2" \
    lmx-dev/libraries/check/mcp/mcp_probe.lm2 "$here/check_http.lm2"
printf '%s\n' '#!/bin/sh' 'exec python3 -I -B "$CHECK_ADAPTER" "$CHECK_CLIENT"' > "$work/stdio"
chmod +x "$work/stdio"
CHECK_EXE="$(realpath "$2")" CHECK_CLIENT="$(realpath "$3")" CHECK_ADAPTER="$here/agent.py" \
    CHECK_HTTP="$build/product/lmx" CHECK_CATALOGUE="$build/build.sqlite" CHECK_WORK="$work" \
    "$work/check/product/lmx" < "$here/http.jsonl"
