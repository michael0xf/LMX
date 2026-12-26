#!/bin/sh
# build.sh TOOL KERNELFOLDER OUT: the judge program (judge.lm2) over that kernel, translated by TOOL (lmx.lmx, lmx.c and lmx.build beside it); OUT/judge is the program
set -u
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../../../.." && pwd)
TOOL=$1; K=$2; W=$3; F=$REPO/dev/k3-work/cloud-opus-3/fuzz; T=$K/../tests
rm -rf "$W"; mkdir -p "$W/sources/test" "$W/sources/kernel" || exit 2
cp "$K"/*.lm2 "$W/sources/kernel/" && cp "$HERE/judge.lm2" "${ALIKE:-$F/alike.lm2}" "$T/pair.lm2" "$T/list_rows.lm2" "$T/test_file.lm2" "$W/sources/test/" || exit 2
# the comparer asks alike.lm2 about two TYPEs and two pointers (as cloud-opus-3's build.sh does)
perl -0777 -i -pe 'sub once { my ($f, $t) = @_; my $n = () = /\Q$f\E/g; die "pair: found $n times: $f\n" if $n != 1; s/\Q$f\E/$t/; }
    once("if: other != type\n", "if: other != type && Alike\\type\\same(arena type other) = 0\n");
    once("(cast: (int) (x_string = y_string)) && x_pointed\@ = y_pointed\@", "(cast: (int) (x_string = y_string)) && Alike\\pointed\\same(arena x_pointed\@ y_pointed\@) != 0");' "$W/sources/test/pair.lm2" || exit 2
printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$W/sources/recipe.lm2"
printf 'Judge.run()\n' > "$W/sources/program.lm2"
( cd "$W" && ulimit -s 65520 && "$TOOL" sources/recipe.lm2 "$W/sources" "$W/sources/program.lm2" "$W" > tool.out 2>&1 ) || { echo "the tool refused:"; grep -v '^tool: text' "$W/tool.out" | tail -8 | cut -c1-250; exit 2; }
clang -std=gnu99 -O1 -w -o "$W/judge" "$W/lmx.c" -lpthread -lm || exit 2
[ ! -f "$W/lmx.lmx" ] || cp "$W/lmx.lmx" "$W/judge.lmx"
echo "built $W/judge"
