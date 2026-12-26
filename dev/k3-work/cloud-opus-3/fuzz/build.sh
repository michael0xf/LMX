#!/bin/sh
# build.sh <door> [<out folder>]: translates one door with the kernel's tool and compiles it twice, plain and with the address and undefined sanitizers.
#   <out>/<door>/plain   gcc -O1        <out>/<door>/asan   gcc -O1 -fsanitize=address,undefined over a kernel whose arena leaves poisoned bytes between its pieces
# TOOL: the kernel's tool with lmx.c, lmx.lmx and lmx.build beside it. Exit: 0 both built; 2 not.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
DOOR=${1:?door}
OUT=${2:-$REPO/build/cloud-opus-3}
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
T=$REPO/lmx-dev/kernel-3
[ -x "$TOOL" ] || { echo "no tool: $TOOL" >&2; exit 2; }
make_one() { # <variant> <kernel folder>
    W=$OUT/$DOOR/$1.d
    rm -rf "$W"; mkdir -p "$W/sources/test" "$W/sources/kernel" || exit 2
    cp "$2"/*.lm2 "$W/sources/kernel/" && cp "$HERE/spoil.lm2" "$HERE/shrink.lm2" "$HERE/alike.lm2" "$HERE/grow.lm2" "$HERE/$DOOR.lm2" "$T/tests/pair.lm2" "$T/tests/list_rows.lm2" "$T/tests/test_file.lm2" "$W/sources/test/" || exit 2
    # the comparer asks alike.lm2 about two TYPEs and two pointers; each place is found by its text, once
    perl -0777 -i -pe 'sub once { my ($f, $t) = @_; my $n = () = /\Q$f\E/g; die "pair: found $n times: $f\n" if $n != 1; s/\Q$f\E/$t/; }
        once("if: other != type\n", "if: other != type && Alike\\type\\same(arena type other) = 0\n");
        once("(cast: (int) (x_string = y_string)) && x_pointed\@ = y_pointed\@", "(cast: (int) (x_string = y_string)) && Alike\\pointed\\same(arena x_pointed\@ y_pointed\@) != 0");' "$W/sources/test/pair.lm2" || return 2
    printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$W/sources/recipe.lm2"
    entry=$(printf '%s' "$DOOR" | cut -c1 | tr a-z A-Z)$(printf '%s' "$DOOR" | cut -c2-)
    printf '%s.run()\n' "$entry" > "$W/sources/program.lm2"
    ( cd "$W" && "$TOOL" sources/recipe.lm2 "$W/sources" "$W/sources/program.lm2" "$W" > tool.out 2>&1 ) || { echo "the tool refused $DOOR:"; grep -v '^tool: text' "$W/tool.out" | head -n 12; return 2; }
}
# two C structures of the system by a name of one word
mkdir -p "$OUT/$DOOR"; printf '#include <sys/resource.h>\ntypedef struct rlimit rlimit_t;\ntypedef struct rusage rusage_t;\n' > "$OUT/$DOOR/words.h"
S="-pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -g -w -include $OUT/$DOOR/words.h"
# ONLY=try KERNEL=<folder>: one plain program over a copy of the kernel, to check a cause on it
if [ "${ONLY:-}" = try ]; then make_one try "${KERNEL:?a kernel folder}" && gcc -O1 $S -o "$OUT/$DOOR/try.d/lmx" "$OUT/$DOOR/try.d/lmx.c" -latomic -lm && echo "built try"; exit $?; fi
( make_one plain "$T/kernel" && gcc -O1 $S -o "$OUT/$DOOR/plain.d/lmx" "$OUT/$DOOR/plain.d/lmx.c" -latomic -lm && echo "built plain" ) & A=$!
( rm -rf "$OUT/$DOOR/kernel.asan"; mkdir -p "$OUT/$DOOR/kernel.asan" && cp "$T"/kernel/*.lm2 "$OUT/$DOOR/kernel.asan/" && sh "$HERE/arena_gaps.sh" "$OUT/$DOOR/kernel.asan/arena.lm2" \
  && make_one asan "$OUT/$DOOR/kernel.asan" && gcc -O1 $S -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize=alignment -o "$OUT/$DOOR/asan.d/lmx" "$OUT/$DOOR/asan.d/lmx.c" -latomic -lm && echo "built asan" ) & B=$!
wait $A; a=$?; wait $B; b=$?
[ $a = 0 ] && [ $b = 0 ] || exit 2
