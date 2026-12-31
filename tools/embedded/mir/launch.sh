#!/usr/bin/env bash
set -eu
here=$(dirname "$(realpath "$0")")
ulimit -s 65536
args=(-L"$here" -llmxlibraries "$here/commander.bmir")
if [[ -f "$here/sdl.bmir" ]]; then
    args+=(-lSDL3 -lncfont -lnc_image "$here/sdl.bmir")
fi
# Eager code generation before starting any worker threads. With -el,
# concurrent first calls could race while c2m was compiling a function.
exec "$here/c2m" -w "${args[@]}" -O0 -eg "$@"
