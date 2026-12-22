#!/bin/sh
# The check of a clean clone (docs/spec/CORE.md 0.6): the C of the kernel alone (seed/linux/lmx.c), a C compiler and the sources make
# the tool, and the tool writes that C again, twice. The binary carries the part of its graph it reads (kernel/imprint.lm2): no text
# stands beside it. No build/, no Python, no bootstrap.
#
#   sh tools/build_from_seed.sh [<seed folder; seed/linux>] [<sources; src>] [<out folder, not there yet; build/seed>]
#
# The sources: a folder laid out by component (tool/recipe.lm2, tool/tool-program.lm2, kernel/<component>/) or the flat one
# (recipe.lm2, tool-program.lm2, kernel/).
#
# The C compiler is $CC (tcc where it is not named), with $CFLAGS and $LIBS. The project's checks use TinyCC 0.9.27, the package
# tcc 0.9.27+git20200814.62c30a4a-1 of Ubuntu jammy, unpacked without installing:
#   apt-get download tcc && dpkg-deb -x tcc_0.9.27+git20200814.62c30a4a-1_amd64.deb ~/.local/opt/lmx-tcc-jammy/root
# and then CC="$HOME/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc -B$HOME/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc".
#
# Exit: 0 SEED REPRODUCES ITSELF; 1 a difference (the first one is said); 2 a step failed or a file is not there.
# The products stay: <out>/2/lmx is the tool the acceptance takes (tools/lmx_dev/acceptance_by_tool_wsl.sh <checkout> <out>/2/lmx …).
set -u
SEED=${1:-seed/linux}
SOURCES=${2:-src}
OUT=${3:-build/seed}
CC=${CC:-tcc}
CFLAGS=${CFLAGS:--DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1}
if [ -z "${LIBS:-}" ]
then
    LIBS=-latomic
    [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ] && LIBS=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi

# the three inputs of the tool, by the layout of the sources
if [ -f "$SOURCES/tool/recipe.lm2" ]
then
    RECIPE="$SOURCES/tool/recipe.lm2"
    FOLDER="$SOURCES/kernel"
    PROGRAM="$SOURCES/tool/tool-program.lm2"
else
    RECIPE="$SOURCES/recipe.lm2"
    FOLDER="$SOURCES"
    PROGRAM="$SOURCES/tool-program.lm2"
fi
for file in "$SEED/lmx.c" "$RECIPE" "$PROGRAM"
do
    [ -f "$file" ] || { echo "not there: $file"; exit 2; }
done
[ -d "$FOLDER" ] || { echo "not there: $FOLDER"; exit 2; }
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/1" "$OUT/2" "$OUT/3" || exit 2
here=$(pwd)
absolute() { case "$1" in /*) printf '%s\n' "$1" ;; *) printf '%s/%s\n' "$here" "$1" ;; esac; }
SEED=$(absolute "$SEED"); RECIPE=$(absolute "$RECIPE"); FOLDER=$(absolute "$FOLDER"); PROGRAM=$(absolute "$PROGRAM"); OUT=$(absolute "$OUT")

# a step: its name, its command; its time and its greatest resident set where /usr/bin/time is there; a step that fails ends the script
step() {
    what=$1
    shift
    if [ -x /usr/bin/time ]
    then
        /usr/bin/time -f "%e %M" -o "$OUT/time" "$@"
        code=$?
        read -r seconds peak <<END
$(tail -n 1 "$OUT/time")
END
        echo "$what: exit $code, $seconds s, peak $peak KiB"
    else
        "$@"
        code=$?
        echo "$what: exit $code"
    fi
    [ "$code" = 0 ] || exit 2
}

# the C a tool wrote into $1 against the seed's
same() {
    [ -f "$1/lmx.c" ] || { echo "not written: $1/lmx.c"; exit 2; }
    if ! cmp -s "$SEED/lmx.c" "$1/lmx.c"
    then
        echo "DIFFERENCE: the C of the seed and of $1"
        cmp "$SEED/lmx.c" "$1/lmx.c"
        exit 1
    fi
    echo "the C of $1 is the seed's, byte for byte"
}

step "the seed's C compiled" $CC $CFLAGS -o "$OUT/1/lmx" "$SEED/lmx.c" $LIBS -pthread
step "the seed's tool on the sources" "$OUT/1/lmx" "$RECIPE" "$FOLDER" "$PROGRAM" "$OUT/2"
same "$OUT/2"
step "that product compiled" $CC $CFLAGS -o "$OUT/2/lmx" "$OUT/2/lmx.c" $LIBS -pthread
step "that product's tool on the sources" "$OUT/2/lmx" "$RECIPE" "$FOLDER" "$PROGRAM" "$OUT/3"
same "$OUT/3"
echo "SEED REPRODUCES ITSELF"
