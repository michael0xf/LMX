#!/bin/sh
# Older x86 object sets predate the server-client ABI. Rebuild them together.
set -eu
exec sh "$(dirname "$0")/continue-full-x86.sh" "$@"
