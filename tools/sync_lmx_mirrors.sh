#!/bin/sh
# The public entry point is a symlink. Keep paths relative to the actual checkout.
set -eu
script=$0
while [ -L "$script" ]; do
    link=$(readlink "$script")
    case "$link" in
        /*) script=$link ;;
        *) script=$(dirname "$script")/$link ;;
    esac
done
exec python3 -B "$(dirname "$script")/sync_lmx_mirrors.py" "$@"
