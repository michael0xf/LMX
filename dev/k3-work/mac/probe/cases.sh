#!/bin/sh
# cases by the tool of a generations folder, built with the switches of every target:  sh cases.sh <gen folder> <file>:<Module> …
S=$(pwd)/build/mac
mkdir -p "$S"
G=$(cd "$1" && pwd) || exit 2; shift
for c in "$@"; do
    f=${c%%:*}; m=${c#*:}
    W=$(mktemp -d "$S/case.XXXXXX") || exit 2
    mkdir -p "$W/p"
    sh tools/lmx_dev/prepare_case.sh "$G/sources" "$W/src" "$G/sources/tests/$f.lm2" "$m\\run" > /dev/null || { echo "$f: not prepared"; continue; }
    ( cd "$W/p" && "$G/3/lmx" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" "$W/p" > out 2>&1 ) || { echo "$f translate: $(head -4 "$W/p/out")"; continue; }
    "$HOME/.local/opt/lmx-tcc-mac/bin/tcc" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -o "$W/p/lmx" "$W/p/lmx.c" || { echo "$f: not built ($W/p/lmx.c)"; continue; }
    "$W/p/lmx"
    echo "$f run exit $?"
    grep -B1 -A1 'lm_none' "$W/p/lmx.c" | head -8
done
