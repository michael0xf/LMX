#!/bin/sh
set -eu
sdk=$(cd "$1" && pwd)
cd "$(dirname "$0")"
export CGO_ENABLED=1
export CGO_CFLAGS="\"-I$sdk\""
export CGO_LDFLAGS="\"-L$sdk\""
export LD_LIBRARY_PATH="$sdk${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export DYLD_LIBRARY_PATH="$sdk${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}"
go test -count=1 -v .
