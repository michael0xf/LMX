#!/bin/sh
# The generations of the kernel on macOS (the Mac's form of tools/lmx_dev/generations_wsl.sh, while that one is Linux's):
# the seed's tool translates lmx-dev/kernel-3 with the files of dev/k3-work/mac laid over it, then each product translates
# the same sources again; products 2 and 3 are compared byte for byte.
# A change the seed's tool cannot translate goes in two steps: the files named in dev/k3-work/mac/FIRST (one path a line,
# under kernel-3) are laid over main alone, the seed's tool translates that, and the tool so made translates all of it.
#   sh dev/k3-work/mac/mac_generations.sh <out folder, not there yet> [<seed folder; seed/linux>]
# Run from the root of the checkout. TCC: ~/.local/opt/lmx-tcc-mac/bin/tcc where it is not named.
# Exit: 0 the fixed point holds; 1 it does not; 2 a step did not end as it should.
set -u
OUT=${1:-}
SEED=${2:-seed/linux}
MINE=${TEXTS_FOLDER:-dev/k3-work/texts}   # a slice that goes alone stands in a folder of its own, with its BASE, kernel-3 and ACCEPTANCE-ROWS.tsv
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
[ -n "$OUT" ] && [ -d lmx-dev/kernel-3 ] && [ -f "$SEED/lmx.c" ] && [ -x "$TCC" ] || { sed -n '7,8p' "$0"; exit 2; }
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
# the kernel of the checkout may have moved on while this build waited for its place: files laid over another kernel do not build
git diff --quiet "$(cat "$MINE/BASE")" HEAD -- lmx-dev/kernel-3/kernel || { echo "the kernel of main is no longer that of $MINE/BASE: lay the files again"; exit 2; }
mkdir -p "$OUT/sources" "$OUT/1" "$OUT/2" "$OUT/3" "$OUT/4" || exit 2
OUT=$(cd "$OUT" && pwd)
SHIM=$(pwd)/dev/k3-work/mac/mac_shim.h
cp -R lmx-dev/kernel-3/. "$OUT/sources/" || exit 2
[ ! -d "$MINE/kernel-3" ] || cp -R "$MINE/kernel-3/." "$OUT/sources/" || exit 2

# the tool itself is built by `clang -O1` where there is a clang: it translates about 2.6 times faster than as TinyCC builds it, and writes the
# same C (mac-opus, 26 December 2026); TinyCC is the spare, and builds the products of the cases, which test it (mac_acceptance.sh)
CLANG=${CLANG-$(command -v clang || true)}
compile() {  # <the C> <the binary> [<the compiler's own arguments>]
    c=$1; to=$2; shift 2
    if [ -n "$CLANG" ]; then "$CLANG" -std=gnu99 -O1 -w -D_GNU_SOURCE "$@" -o "$to" "$c" -lpthread -lm
    else "$TCC" -pthread -D_GNU_SOURCE "$@" -o "$to" "$c"; fi
}
build() {  # <the C> <the binary>; macOS has no libatomic: the atomic functions are in TinyCC's own libtcc1
    # the shim is for a C written before `mac:` (an older seed): the C that has the branch needs none
    if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$1"; then   # the directive, not the table's own text
        compile "$1" "$2" || { echo "not built: $1"; exit 2; }
    else
        compile "$1" "$2" -include "$SHIM" || { echo "not built: $1"; exit 2; }
    fi
}
translate() {  # <the tool> <the folder of the product> <what> [<the sources; all of them>]
    from=${4:-$OUT/sources}
    ( cd "$2" && /usr/bin/time -l "$1" "$from/recipe.lm2" "$from" "$from/tool-program.lm2" "$2" > run.out 2> run.err )
    code=$?
    echo "--- $3: exit $code, $(awk '/ real /{print $1 " s"}' "$2/run.err"), $(awk '/maximum resident set size/{printf "%d MiB", $1/1048576; exit}' "$2/run.err")"
    head -10 "$2/run.out" | cut -c1-300
    [ "$code" = 0 ] && [ -f "$2/lmx.c" ] || { head -10 "$2/run.err" | cut -c1-300; echo "$3: no C"; exit 2; }
}

# generation 1: the seed's C. A seed older than the atomic functions of a fixed size declares libatomic's forms, which
# this TinyCC has as builtins of another form: in the COPY that is built here, and only there, they are bound by name.
sed -E -e 's/^void __atomic_(load|store|exchange)\((size_t size[^;]*)\);/void lmx_seed_\1(\2) __asm__("___atomic_\1");/' \
       -e 's/__atomic_(load|store|exchange)\(sizeof/lmx_seed_\1(sizeof/g' "$SEED/lmx.c" > "$OUT/1/seed-copy.c" || exit 2
build "$OUT/1/seed-copy.c" "$OUT/1/lmx"
# the tool reads its text beside it, under its own name (<binary>.lmx)
[ ! -f "$SEED/lmx.lmx" ] || cp "$SEED/lmx.lmx" "$OUT/1/lmx.lmx" || exit 2
TOOL=$OUT/1/lmx
if [ -f "$MINE/FIRST" ]; then
    mkdir -p "$OUT/first-sources" "$OUT/0" || exit 2
    cp -R lmx-dev/kernel-3/. "$OUT/first-sources/" || exit 2
    while IFS= read -r file; do
        [ -z "$file" ] && continue
        # a file whose first step is not its last stands in $MINE/step1/ as the first step has it
        from=$MINE/kernel-3/$file
        [ ! -f "$MINE/step1/$file" ] || from=$MINE/step1/$file
        cp "$from" "$OUT/first-sources/$file" || exit 2
    done < "$MINE/FIRST"
    translate "$TOOL" "$OUT/0" "the first step, by the seed's tool" "$OUT/first-sources"
    sed -E -e 's/^void __atomic_(load|store|exchange)\((size_t size[^;]*)\);/void lmx_seed_\1(\2) __asm__("___atomic_\1");/' \
           -e 's/__atomic_(load|store|exchange)\(sizeof/lmx_seed_\1(sizeof/g' "$OUT/0/lmx.c" > "$OUT/0/copy.c" || exit 2
    build "$OUT/0/copy.c" "$OUT/0/lmx"
    TOOL=$OUT/0/lmx
fi
translate "$TOOL" "$OUT/2" "product 1"
build "$OUT/2/lmx.c" "$OUT/2/lmx"
translate "$OUT/2/lmx" "$OUT/3" "product 2, by product 1"
build "$OUT/3/lmx.c" "$OUT/3/lmx"
translate "$OUT/3/lmx" "$OUT/4" "product 3, by product 2"

for n in 2 3 4; do
    echo "$n: C $(shasum -a 256 "$OUT/$n/lmx.c" | cut -c1-16) ($(wc -c < "$OUT/$n/lmx.c" | tr -d ' ') bytes)"
done
if cmp -s "$OUT/3/lmx.c" "$OUT/4/lmx.c" && { [ ! -f "$OUT/3/lmx.lmx" ] || cmp -s "$OUT/3/lmx.lmx" "$OUT/4/lmx.lmx"; }; then
    echo "=== GENERATIONS EQUAL"
else
    echo "=== GENERATIONS DIFFER"; exit 1
fi
