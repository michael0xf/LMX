#!/bin/sh
# Run from a source tree or an extracted Embedded SDK. Run npm install in
# bindings/node first, or point LMX_NODE_MODULES at an existing node_modules.
set -eu
library=${1:-${LMX_LIBRARY:-}}
if [ -z "$library" ] || [ ! -f "$library" ]; then
    echo "Usage: $0 path/to/liblmx.so" >&2
    exit 2
fi
case $library in
    /*) LMX_LIBRARY=$library ;;
    *) LMX_LIBRARY=$PWD/$library ;;
esac
export LMX_LIBRARY
cd "$(dirname "$0")"
python3 -B generate_scripts.py --check

modules=${LMX_NODE_MODULES:-$PWD/node/node_modules}
export NODE_PATH="$modules${NODE_PATH:+:$NODE_PATH}"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${NODE:-node}" node/test.js
"${TSC:-$modules/.bin/tsc}" --strict --target es2022 --module node16 \
    --typeRoots "$modules/@types" --types node --outDir "$tmp" node/test.ts
cp node/index.js node/abi.js "$tmp"
"${NODE:-node}" "$tmp/test.js"
echo 'PASS TypeScript'
"${RUBY:-ruby}" ruby/test.rb
"${PHP:-php}" -d ffi.enable=true php/test.php
(cd luajit && "${LUAJIT:-luajit}" test.lua)
"${JULIA:-julia}" --startup-file=no julia/test.jl
