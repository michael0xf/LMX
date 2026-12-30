#!/bin/sh
set -eu
sdk=$(cd "$1" && pwd)
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
export LD_LIBRARY_PATH="$sdk${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export DYLD_LIBRARY_PATH="$sdk${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}"
swiftc -I . -Xcc -I"$sdk" -L "$sdk" -llmx LMX.swift main.swift -o "$dir/check"
"$dir/check"
