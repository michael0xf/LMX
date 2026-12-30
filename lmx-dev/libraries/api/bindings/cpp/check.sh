#!/bin/sh
set -eu
sdk=$(cd "$1" && pwd)
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-c++}" -std=c++11 -pedantic-errors -Wall -Wextra -Werror -I"$sdk" check.cpp \
    -L"$sdk" -Wl,-rpath,"$sdk" -llmx -o "$tmp/test"
"$tmp/test"
