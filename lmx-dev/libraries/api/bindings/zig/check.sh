#!/bin/sh
set -eu
sdk=$(cd "$1" && pwd)
cd "$(dirname "$0")"
export LD_LIBRARY_PATH="$sdk${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export DYLD_LIBRARY_PATH="$sdk${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}"
zig test check.zig -lc -I "$sdk" -L "$sdk" -llmx
