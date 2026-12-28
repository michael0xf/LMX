#!/bin/sh
# The memory of the tool's start on macOS, with no build (mac, 28 December): the tool with no arguments loads its graph and ends.
#   sh dev/k3-work/mac/memory/measure.sh TOOL [TOOL ...]      e.g. build/mac/g230/3/lmx, then the tool of the name table
# For each TOOL: the heap while the graph is loaded (the tool is stopped under lldb at its first write to the terminal and `heap`
# counts it - at exit everything is already released), then the peak footprint, the largest resident set and the wall time of
# three starts (/usr/bin/time -l). It writes nothing beside the tool.
ulimit -s 65520 2>/dev/null
for given in "$@"; do
    folder=$(cd "$(dirname "$given")" && pwd) || exit 1
    tool="$folder/$(basename "$given")"
    [ -x "$tool" ] || { echo "no tool: $given" >&2; exit 1; }
    echo "== $tool"
    (cd "$folder" && lldb -b -o 'breakpoint set -n __write_nocancel' -o run -o 'script import os; os.system("heap %d 2>&1" % lldb.process.GetProcessID())' -o 'process kill' -- "$tool" 2>&1) |
        awk '/^All zones: [0-9]+ nodes/ || /^Physical footprint/ { print substr($0, 1, 200); seen = 1 } END { if (!seen) print "no heap count: the stop was not reached" }'
    for run in 1 2 3; do
        (cd "$folder" && /usr/bin/time -l "$tool" 2>&1 >/dev/null) | awk '
            /real/ { real = $1 }
            /maximum resident set size/ { rss = $1 }
            /peak memory footprint/ { peak = $1 }
            END { printf "start: %s s, resident %.1f MB, peak footprint %.1f MB\n", real, rss / 1e6, peak / 1e6 }'
    done
done
