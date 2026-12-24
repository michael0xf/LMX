#!/bin/sh
# helper, 24 December 2026: the tool of the green copy, by generations_wsl.sh of that copy's tree (as build-tool.sh does for today's main).
# Output: /tmp/k3-helper-type-rows/green/gen (the tool is gen/b/3/lmx); the log is /tmp/k3-helper-type-rows/green/gen.log.
G=/tmp/k3-helper-type-rows/green
mkdir -p "$G/gen" || exit 2
cd "$G/tree" || exit 2
sh tools/lmx_dev/generations_wsl.sh "$G/tree" "$G/gen" > "$G/gen.log" 2>&1
echo "generations exit $?" >> "$G/gen.log"
echo "green build done"
