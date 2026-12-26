#!/bin/sh
# dev/k3-work/cloud-sonnet-1/doc/build.sh TOOL OUT : the program doc.lm2 (check() of tools/lmx_dev/doc_examples.py in LMX), built by
# tools/lm3/build.sh. TOOL is the kernel tool with its companion files (TOOL.c, TOOL.lmx, lmx.build, COMMIT); OUT is the program.
# The packages: crypto and process of lmx-dev/libraries, json of tools/lm3/pkg/json; they are read from this checkout.
set -eu
[ $# -eq 2 ] || { echo "usage: build.sh TOOL OUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../../.." && pwd)
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
out=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")
work=$(mktemp -d /tmp/cloud-sonnet-1-build.XXXXXX)
trap 'rm -rf "$work"' EXIT
mkdir "$work/pkg" "$work/src"
cp -R "$repo/lmx-dev/libraries/crypto" "$repo/lmx-dev/libraries/process" "$repo/tools/lm3/pkg/json" "$work/pkg/"
# the program is one folder: the shared modules beside it
cp "$here/doc.lm2" "$here/unitext.lm2" "$here/unicode.lm2" "$here/../common/common.lm2" "$here/../common/fences.lm2" "$here/../json/json_out.lm2" "$work/src/"
LM3_PROGRAM="$work/src/doc.lm2" LM3_ENTRY='Doc\run' LM3_CASE_PACKAGES="crypto process json" LM3_PACKAGE_DIR="$work/pkg" \
    sh "$repo/tools/lm3/build.sh" "$tool" "$out"
