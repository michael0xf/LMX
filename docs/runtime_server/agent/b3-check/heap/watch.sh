#!/bin/sh
# Use the inputs from a normal calculator build. Only the temporary copy is instrumented.
set -eu
[ "$#" = 4 ] && [ -f "$2/src/modules/published.lm2" ] && [ ! -e "$3" ] || {
    echo "usage: sh $0 TOOL CALCULATOR NEW_OUTPUT_DIRECTORY COUNT" >&2
    exit 2
}
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$3/probe"
out=$(cd "$3" && pwd)
probe=$out/probe
cp "$2/src/program.lm2" "$probe/"
cp "$here/meter.lm2" "$probe/"
modules="model.lm2 published.lm2 values.lm2 arguments.lm2 external.lm2 jobs.lm2 statements.lm2 lookup.lm2 owner.lm2 server.lm2 tools.lm2 wire.lm2"
for file in $modules; do
    cp "$2/src/modules/$file" "$probe/"
done
sed '
    /ticket :int AgentOwner\\serial$/a\
            AgentMeter.reading\\snapshot("pre_mail")
    /^            Exchange\\item_end\\turned(me 1)$/i\
            AgentMeter.reading\\snapshot("queued")
    /^            if: .*ticket % 32.*Collection\\/i\
            AgentMeter.reading\\snapshot("pre_gc")
    /^            return: AgentOwner\\ready$/i\
            AgentMeter.reading\\snapshot("post_gc")
' "$2/src/modules/owner.lm2" >"$probe/owner.lm2"
[ "$(grep -c 'AgentMeter.reading' "$probe/owner.lm2")" = 4 ] || {
    echo 'Check the measurement points in owner.lm2' >&2
    exit 2
}
APPLICATION_ROOT=$probe PROGRAM=program.lm2 MODULES="$modules meter.lm2" \
    APP_PACKAGE=docs/runtime_server/native LMX_AGENT=0 \
    sh lmx-dev/libraries/mcp/build.sh "$1" "$out/server"
python3 -B "$here/../client.py" "$out/server" --state-only "$4" 2>"$out/stats" || {
    tail -30 "$out/stats" >&2
    exit 1
}
awk '
    /^iter=/ {sample = $0}
    /^Total \(incl. mmap\):/ {total = 1}
    total && /^in use bytes/ {
        print sample, "total=" $NF
        total = 0
        n++
    }
    END {if (n < 4) exit 2}
' "$out/stats"
