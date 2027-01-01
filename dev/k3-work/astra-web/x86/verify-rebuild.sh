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
# Compile the x86 host profile, then replay the extracted native recipe.
sh "$root/dev/k3-work/astra-web/x86/core.sh" "$PWD/x86"
x86/host/lmx LMX/SRC/recipe.lm2 LMX/SRC LMX/SRC/tool.lm2 check
cmp check/lmx.lmx LMX/TOOL/LMX.LMX
echo "Verified src bootstrap and reproduced the shipped x86 Tool graph."
