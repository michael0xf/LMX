#!/bin/sh
# A resumed x86 build must use the same client ABI and library manifest.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
exec sh "$here/build-native.sh" full x86_64 "${1:-/tmp/lmx-android-native}"
