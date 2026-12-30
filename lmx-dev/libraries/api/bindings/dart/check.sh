#!/bin/sh
set -eu
sdk=$(cd "$1" && pwd)
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R lib example pubspec.yaml "$tmp/"
cd "$tmp"
if [ -n "${DART_FFI_PATH:-}" ]; then
    printf 'dependency_overrides:\n  ffi:\n    path: "%s"\n' "$DART_FFI_PATH" >pubspec_overrides.yaml
    dart pub get --offline
else
    dart pub get
fi
dart analyze
case $(uname -s) in
    Darwin) lib=liblmx.dylib ;;
    MINGW*|MSYS*|CYGWIN*) lib=lmx.dll; sdk=$(cygpath -w "$sdk") ;;
    *) lib=liblmx.so ;;
esac
dart run example/check.dart "$sdk/$lib"
