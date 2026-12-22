#!/bin/sh
# The tool from the seed, and the proof that the seed writes itself. The seed of linux is two files: the C of generation 2 (lmx.c) and
# the text of the kernel's graph beside it (lmx.lmx), which the binary reads when it starts. Nothing else is needed but the sources of
# the kernel and a C compiler: no build/, no lmx-dev/bootstrap, no python.
#
#   sh build_from_seed.sh [<seed folder; seed/linux>] [<sources; lmx-dev/kernel-3>] [<out folder, not there yet; build/seed>]
#
# The C compiler is $CC (tcc where it is not named), with $CFLAGS and $LIBS. The project's tests use TinyCC 0.9.27, the package
# tcc 0.9.27+git20200814.62c30a4a-1 of Ubuntu jammy, unpacked without installing:
#   apt-get download tcc && dpkg-deb -x tcc_0.9.27+git20200814.62c30a4a-1_amd64.deb ~/.local/opt/lmx-tcc-jammy/root
# and then CC="$HOME/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc -B$HOME/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc".
#
# Steps: the seed's C is compiled; the tool it gives, started beside the seed's text, writes the C and the text of the kernel from the
# sources; both are compared with the seed byte for byte; that product is compiled and does it once more.
# Exit: 0 SEED REPRODUCES ITSELF; 1 a difference (the first one is said); 2 a step failed or a file is not there.
set -u
SEED=${1:-seed/linux}
SOURCES=${2:-lmx-dev/kernel-3}
OUT=${3:-build/seed}
CC=${CC:-tcc}
CFLAGS=${CFLAGS:--DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1}
if [ -z "${LIBS:-}" ]
then
    LIBS=-latomic
    [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ] && LIBS=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi

for file in "$SEED/lmx.c" "$SEED/lmx.lmx" "$SOURCES/recipe.lm2" "$SOURCES/tool-program.lm2"
do
    [ -f "$file" ] || { echo "not there: $file"; exit 2; }
done
[ -d "$SOURCES/kernel" ] || { echo "not there: $SOURCES/kernel"; exit 2; }
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/1" "$OUT/2" "$OUT/3" || exit 2
SEED=$(cd "$SEED" && pwd) && SOURCES=$(cd "$SOURCES" && pwd) && OUT=$(cd "$OUT" && pwd) || exit 2

# a step: its name, its command; its time and its greatest resident set where /usr/bin/time is there; a step that fails ends the script
step() {
    what=$1
    shift
    if [ -x /usr/bin/time ]
    then
        /usr/bin/time -f "%e %M" -o "$OUT/time" "$@"
        code=$?
        read -r seconds peak <<EOF
$(tail -n 1 "$OUT/time")
EOF
        echo "$what: exit $code, $seconds s, peak $peak KiB"
    else
        "$@"
        code=$?
        echo "$what: exit $code"
    fi
    [ "$code" = 0 ] || exit 2
}

# the two files a tool wrote into $1 against the seed's
same() {
    for name in lmx.c lmx.lmx
    do
        [ -f "$1/$name" ] || { echo "not written: $1/$name"; exit 2; }
        if ! cmp -s "$SEED/$name" "$1/$name"
        then
            echo "DIFFERENCE: $name of the seed and of $1"
            cmp "$SEED/$name" "$1/$name"
            exit 1
        fi
    done
    echo "the C and the text of $1 are the seed's, byte for byte"
}

step "the seed's C compiled" $CC $CFLAGS -o "$OUT/1/lmx" "$SEED/lmx.c" $LIBS -pthread
cp "$SEED/lmx.lmx" "$OUT/1/lmx.lmx" || exit 2
step "the seed's tool on the sources" "$OUT/1/lmx" "$SOURCES/recipe.lm2" "$SOURCES" "$SOURCES/tool-program.lm2" "$OUT/2"
same "$OUT/2"
step "that product compiled" $CC $CFLAGS -o "$OUT/2/lmx" "$OUT/2/lmx.c" $LIBS -pthread
step "that product's tool on the sources" "$OUT/2/lmx" "$SOURCES/recipe.lm2" "$SOURCES" "$SOURCES/tool-program.lm2" "$OUT/3"
same "$OUT/3"
echo "SEED REPRODUCES ITSELF"
