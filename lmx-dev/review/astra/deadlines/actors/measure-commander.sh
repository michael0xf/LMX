#!/usr/bin/env bash
# Linux. Use this as CC for a private native/build.sh build.
set -euo pipefail
[[ $# -gt 0 ]] || exit 2
args=()
for arg in "$@"; do
    if [[ $arg == */product/lmx.c ]]; then
        private=$(dirname "$arg")/timed.c
        python3 "$(dirname "$0")/measure.py" "$arg" "$private"
        arg=$private
    fi
    args+=("$arg")
done
exec "${REAL_CC:-tcc}" "${args[@]}"
