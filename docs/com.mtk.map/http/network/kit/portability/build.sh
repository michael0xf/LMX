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
case $(uname -s) in
    Darwin) CC=${HOSTCC:-${CC:-clang}} ;;
    Linux)
        cc=${HOSTCC:-${CC:-tcc}}
        unset LMX_KIT_NO_ATOMIC
        if "$cc" -std=c99 "$here/atomics.c" -o "$work/link" 2>"$work/link.log"; then
            export LMX_KIT_NO_ATOMIC=1
        elif [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
            export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
        fi
        export LMX_KIT_CC="$cc" LMX_KIT_TARGET=linux
        CC=$here/../release-cc.sh ;;
    *) echo 'Run the checker on Linux or macOS.' >&2; exit 2 ;;
esac
export CC
sh lmx-dev/libraries/check/build.sh "$tool" "$work/driver" \
    'Dependencies.start\run()' "$here/dependencies.lm2" "$here/c99.lm2"
sh "$here/inputs.sh" "$tool.build" "$work" > "$work/jobs"
# These objects verify C99 compilation only. They are discarded after each
# probe and never linked into a release.
LMX_C99_PROBE=1 C99_CC="$CC" C99_OBJECT="$work/package.o" "$work/driver/product/lmx" < "$work/jobs"
