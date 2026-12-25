#!/bin/sh
# The catalogue program: build.sh TOOL OUT — the LMX tool of this machine and a new folder; the product is OUT/product/lmx, run in the folder of an application's build.
# From the repository root. CC is the C compiler.
set -eu
[ $# = 2 ] && [ ! -e "$2" ] || exit 2
M=docs/runtime_server/native/catalogue
MODULES="$M/catalogue_store.lm2" PROGRAM="$M/program.lm2" EXTRA_PACKAGES=sqlite sh docs/com.mtk.map/http/app/check/build.sh "$1" "$2"
