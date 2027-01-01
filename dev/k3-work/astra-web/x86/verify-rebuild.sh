#!/bin/sh
# From the WSL build host, with a checked Full ZIP and an absolute GCC path.
# Example: sh verify-rebuild.sh LMX-233-r24-freedos-x86.zip "$gcc" /tmp/fresh
set -eu
[ "$#" = 3 ] || { echo 'usage: verify-rebuild.sh FULL.zip GCC NEW_FOLDER' >&2; exit 2; }
root=$(cd "$(dirname "$0")/../../../.." && pwd)
archive=$(realpath "$1")
cc=$(realpath "$2")
test -x "$cc"
mkdir "$3"
cd "$3"
ulimit -s 65536
unzip -q "$archive" 'LMX/SRC/*' 'LMX/TOOL/*' 'LMX/SOURCE.ZIP'
mkdir bootstrap
unzip -q LMX/SOURCE.ZIP -d bootstrap
# The ZIP supplies only LMX sources. Use the matching checkout for the
# bootstrap compiler and build scripts, and keep all products in this folder.
CC="$cc" sh "$root/tools/build_from_seed.sh" "$root/seed/linux" "$PWD/bootstrap/src" "$PWD/host"
mkdir check
base=LMX/SRC/verified
program="$base/tool/tool-program.lm2"
if ! test -f "$program"; then program="$base/tool/tool.lm2"; fi
host/2/lmx "$base/tool/recipe.lm2" "$base/kernel" "$program" check
cmp check/lmx.c "$root/seed/linux/lmx.c"
cmp check/lmx.lmx "$root/seed/linux/lmx.lmx"
echo "Verified archive sources and graph against the bootstrap seed."
