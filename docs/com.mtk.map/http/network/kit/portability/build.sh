#!/bin/sh
# Build the host checker once, including for a cross build. Run the C99
# checks on actual objects made with this host's compiler and package rows.
set -eu
[ "$#" = 2 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
work=$2
mkdir "$work"
work=$(cd "$work" && pwd -P)
unset C99_TARGET TARGET
export LC_ALL=C
CC=${HOSTCC:-${CC:-tcc}}
export CC
sh lmx-dev/libraries/check/build.sh "$tool" "$work/driver" \
    'Dependencies.start\run()' "$here/dependencies.lm2"
sh "$here/inputs.sh" "$tool.build" "$work" > "$work/jobs"
C99_CC="$CC" C99_OBJECT="$work/package.o" "$work/driver/product/lmx" < "$work/jobs"
