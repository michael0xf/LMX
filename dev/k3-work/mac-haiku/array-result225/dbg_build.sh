#!/bin/sh
# dbg_build.sh (mac-haiku, 27 December 2026): a debug build (-g -O0) of the plain 225 tool's C (build/mac-haiku/tool225/lmx.c), for lldb.
# The flags are those of run_case_full.py's clang step, with -g added. Output: build/mac-haiku/dbg225/lmx. Run from the repository root.
set -u
D=build/mac-haiku/dbg225
mkdir -p "$D" || exit 2
cp build/mac-haiku/tool225/lmx.c "$D/lmx.c" || exit 2
clang -std=gnu99 -g -O0 -w -o "$D/lmx" "$D/lmx.c" -lpthread -lm
echo "dbg build exit $?"
