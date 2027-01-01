#!/usr/bin/env bash
# Translate the five L2 adapters using the Tool shipped in this kit.
set -euo pipefail
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
kit=$(cd "$here/../../.." && pwd)
platform_flags=(-std=c99)
ext=so
if [[ $(uname -s) == Darwin ]]; then
    ext=dylib
    platform_flags=(-std=gnu11 -D_DARWIN_C_SOURCE -Wl,-stack_size,0x4000000)
fi
# The source tree checker may override the three kit paths.
tool=${1:-"$kit/LMX-Tool/lmx"}
library=${2:-"$here/../liblmx_full.$ext"}
settings=${3:-"$kit/core/tools/lmx_dev/target_row.sh"}
for file in "$tool" "$tool.build" "$library" "$settings"; do
    [[ -f $file ]] || { echo "Missing kit file: $file" >&2; exit 1; }
done
work=$(mktemp -d "${TMPDIR:-/tmp}/lmx-full.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
"$tool" "$here/src/recipe.lm2" "$here/src" "$here/src/program.lm2" "$work"
# Every tested method must be registered in the generated LMX program table.
grep 'lm_program_rows\[.*\] =' "$work/lmx.c" > "$work/rows"
while IFS= read -r method; do
    grep -Fq "$method" "$work/rows" || { echo "Missing L2 method: $method" >&2; exit 1; }
done < "$here/methods.txt"
source "$settings"
lmx_target "$tool.build" ""
read -r -a switches <<< "$CFLAGS"
# The macOS row may have no extra libraries. Its Bash 3 treats an empty
# array as unset under nounset. Always keep the library itself in the array.
read -r -a extras <<< "$LIBS"
libs=("$library")
if [[ -n $LIBS ]]; then libs+=("${extras[@]}"); fi
directory=$(dirname "$library")
"${CC:-cc}" "${switches[@]}" "${platform_flags[@]}" -I"$here/include" \
    -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
    -o "$work/lmx" "$work/lmx.c" -Xlinker -rpath -Xlinker "$directory" "${libs[@]}"
cp "$here/sample.zip" "$work/"
printf 'invalid' > "$work/invalid.zip"
cd "$work"
if [[ $ext == dylib ]]; then
    export DYLD_LIBRARY_PATH="$directory${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}"
else
    export LD_LIBRARY_PATH="$directory${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi
# No UCX monitoring socket is needed by this client.
UCX_VFS_ENABLE=n ./lmx
echo "L2 adapters passed: SQLite, LZ4, Zstandard, miniz ZIP validation, cglm inline."
