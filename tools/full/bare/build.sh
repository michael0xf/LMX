#!/usr/bin/env bash
# Retain every compiled archive for the corresponding Full distribution.
set -euo pipefail
target=${1:?target}
out=${2:?absolute build directory}
: "${CC:?}" "${AR:?}" "${NM:?}"
case "$target" in
    freedos-x86|wasm-wasi-node) ;;
    *) echo "Unknown target $target" >&2; exit 2 ;;
esac
[[ "$out" == /* ]]
mkdir -p "$out"
# Ask the Linux recipe for the whole source list and C99 rewrites. No host
# objects are built or copied. Both targets have a 32-bit size_t. Use the
# bundled generator for this actual width instead of the host's width.
env -u CC -u AR -u NM -u CFLAGS -u LDFLAGS cmake -S tools/full -B "$out/recipe" -G Ninja \
    -DHAVE_LMX_MPDEC_SIZEOF_SIZE_T:INTERNAL=TRUE -DLMX_MPDEC_SIZEOF_SIZE_T:INTERNAL=4 \
    -DCMAKE_C_COMPILER=/usr/bin/cc -DCMAKE_BUILD_TYPE=MinSizeRel \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_EXPORT_COMPILE_COMMANDS=ON \
    >"$out/configure.log" 2>&1 || { tail -60 "$out/configure.log"; exit 1; }
if [[ $target == freedos-x86 ]]; then
    work=$(dirname "$out")
    bash tools/full/dos/build.sh "$work"
fi
python3 -B tools/full/bare/check.py "$target" "$out"
