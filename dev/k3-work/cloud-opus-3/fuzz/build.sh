#!/bin/sh
# build.sh <door> [<out folder>]: translates one door with the kernel's tool and compiles it twice, plain and with the address and undefined sanitizers.
#   <out>/<door>/plain   gcc -O1        <out>/<door>/asan   gcc -O1 -fsanitize=address,undefined over a kernel whose arena leaves poisoned bytes between its pieces
# KERNEL: another kernel folder, a copy with a change, to check a cause on it; give it an out folder of its own, and the same OUT to run.sh, shrink.sh and grow.sh.
# ONLY=plain: the plain program alone.
# TOOL: the kernel's tool with lmx.c, lmx.lmx and lmx.build beside it. Exit: 0 both built; 2 not.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
DOOR=${1:?door}
OUT=${2:-$REPO/build/cloud-opus-3}
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
T=$REPO/lmx-dev/kernel-3
K=${KERNEL:-$T/kernel}
[ -x "$TOOL" ] || { echo "no tool: $TOOL" >&2; exit 2; }
# what a door needs beside the kernel: its packages, its own modules, the C of its libraries
PACKS=; MODULES=; CSOURCES=; L=$REPO/lmx-dev/libraries; V=$REPO/third_party/lmx_c99_compact/vendor
case $DOOR in
    door1) ;;
    door3) PACKS='door mcp'; MODULES="$HERE/door3.lm2 $L/door/json/values.lm2"; CSOURCES="$V/cjson/cJSON.c -I$V/cjson" ;;
    door4) MODULES="$HERE/door4.lm2 $REPO/docs/com.mtk.map/http/app/http.lm2"; CSOURCES="$V/llhttp/src/api.c $V/llhttp/src/http.c $V/llhttp/src/llhttp.c $V/dyad/src/dyad.c -I$V/llhttp/include -I$V/dyad/src" ;;
    door5) MODULES="$HERE/door5.lm2 $REPO/docs/com.mtk.map/p0/native/text.lm2 $REPO/docs/com.mtk.map/http/address.lm2" ;;
    door6) MODULES="$HERE/door6.lm2 $L/service/generator/model.lm2 $L/service/generator/emit.lm2"; CSOURCES="-I$V/sqlite3 -ldl" ;;
    door7) PACKS='door'; MODULES="$HERE/door7.lm2 $HERE/door4.lm2 $REPO/docs/com.mtk.map/http/app/http.lm2 $L/door/json/values.lm2"; CSOURCES="$V/cjson/cJSON.c -I$V/cjson $V/llhttp/src/api.c $V/llhttp/src/http.c $V/llhttp/src/llhttp.c $V/dyad/src/dyad.c -I$V/llhttp/include -I$V/dyad/src" ;;
    *) echo "no such door: $DOOR" >&2; exit 2 ;;
esac
make_one() { # <variant> <kernel folder>
    W=$OUT/$DOOR/$1.d
    rm -rf "$W"; mkdir -p "$W/sources/test" "$W/sources/kernel" || exit 2
    cp "$2"/*.lm2 "$W/sources/kernel/" && cp "$HERE/spoil.lm2" "$HERE/shrink.lm2" "$HERE/alike.lm2" "$HERE/grow.lm2" "$HERE/round.lm2" "$HERE/door1.lm2" $MODULES "$T/tests/pair.lm2" "$T/tests/list_rows.lm2" "$T/tests/test_file.lm2" "$W/sources/test/" || exit 2
    for p in $PACKS; do mkdir -p "$W/sources/$p" && cp "$L/$p"/*.lm2 "$W/sources/$p/" || return 2; done
    # the comparer asks alike.lm2 about two TYPEs and two pointers; each place is found by its text, once
    perl -0777 -i -pe 'sub once { my ($f, $t) = @_; my $n = () = /\Q$f\E/g; die "pair: found $n times: $f\n" if $n != 1; s/\Q$f\E/$t/; }
        once("if: other != type\n", "if: other != type && Alike\\type\\same(arena type other) = 0\n");
        once("(cast: (int) (x_string = y_string)) && x_pointed\@ = y_pointed\@", "(cast: (int) (x_string = y_string)) && Alike\\pointed\\same(arena x_pointed\@ y_pointed\@) != 0");' "$W/sources/test/pair.lm2" || return 2
    printf 'recipe:\n    components: kernel\n    packages: %s\n    product: "lmx.c"\n    checks:\n' "$PACKS test" > "$W/sources/recipe.lm2"
    entry=$(printf '%s' "$DOOR" | cut -c1 | tr a-z A-Z)$(printf '%s' "$DOOR" | cut -c2-)
    printf '%s.run()\n' "$entry" > "$W/sources/program.lm2"
    ( cd "$W" && "$TOOL" sources/recipe.lm2 "$W/sources" "$W/sources/program.lm2" "$W" > tool.out 2>&1 ) || { echo "the tool refused $DOOR:"; grep -v '^tool: text' "$W/tool.out" | head -n 12; return 2; }
}
# C structures of the system by a name of one word, and the question about leaks, which only a sanitizer answers
mkdir -p "$OUT/$DOOR"; printf '#include <sys/resource.h>\ntypedef struct rlimit rlimit_t;\ntypedef struct rusage rusage_t;\n#include <netinet/in.h>\ntypedef struct sockaddr_in sockaddr_in_t;\n#ifdef __SANITIZE_ADDRESS__\nint __lsan_do_recoverable_leak_check(void);\n#else\n#define __lsan_do_recoverable_leak_check() 0\n#endif\n' > "$OUT/$DOOR/words.h"
S="-pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -g -w -include $OUT/$DOOR/words.h"
( make_one plain "$K" && gcc -O1 $S -o "$OUT/$DOOR/plain.d/lmx" "$OUT/$DOOR/plain.d/lmx.c" $CSOURCES -latomic -lm && echo "built plain" ) & A=$!
[ "${ONLY:-}" = plain ] && { wait $A; exit $?; }
( rm -rf "$OUT/$DOOR/kernel.asan"; mkdir -p "$OUT/$DOOR/kernel.asan" && cp "$K"/*.lm2 "$OUT/$DOOR/kernel.asan/" && sh "$HERE/arena_gaps.sh" "$OUT/$DOOR/kernel.asan/arena.lm2" \
  && make_one asan "$OUT/$DOOR/kernel.asan" && gcc -O1 $S -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize=alignment -o "$OUT/$DOOR/asan.d/lmx" "$OUT/$DOOR/asan.d/lmx.c" $CSOURCES -latomic -lm && echo "built asan" ) & B=$!
wait $A; a=$?; wait $B; b=$?
[ $a = 0 ] && [ $b = 0 ] || exit 2
