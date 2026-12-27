#!/bin/sh
# Shared by all release packers. Inspect the actual C frontend, not the
# executable name: cross compilers and compiler wrappers often have aliases.
require_release_gcc() {
    if [ "$#" != 1 ] || ! command -v "$1" >/dev/null 2>&1; then
        printf 'GCC not found: %s\n' "${1:-}" >&2
        return 2
    fi
    if ! "$1" -std=c99 -E -x c - <<'CHECK_GCC' | grep -qx LMX_GCC_FRONTEND
#if !defined(__GNUC__) || !defined(__GNUC_MINOR__) || !defined(__GNUC_PATCHLEVEL__) || \
    defined(__clang__) || defined(__TINYC__) || defined(__INTEL_COMPILER) || defined(__NVCOMPILER)
#error Release builds require GCC
#else
LMX_GCC_FRONTEND
#endif
CHECK_GCC
    then
        printf 'Release builds require GCC. Check the compiler selected by %s.\n' "$1" >&2
        return 2
    fi
}
