#!/bin/sh
# dev/k3-work/mac-haiku/mix/syntax_commit.sh (mac-haiku, 23 December 2026, for opus's table READ-BY-THE-KERNEL-20261223.md): the native
# syntax checker of kernel 539cefe6e, built on this Mac the way tools/lmx_dev/syntax_build_wsl.sh builds it on WSL; then every .lmx file of
# docs/com.mtk.map/src, examples and p0 AS IT IS IN THAT COMMIT (git archive and ls-tree of the commit, not the working tree: those files
# differ between the commit and main). The checker's source is lmx-dev/kernel-3 of the commit; the tool is build/mac-haiku/tool539/b/lmx,
# built from the same commit's seed by run539.sh; TinyCC gets the flags of the Mac's tool build. One start checks all the files, each by
# the kernel's Reader alone: nothing of a checked file is translated or run. Nothing in docs/com.mtk.map is written.
#   sh dev/k3-work/mac-haiku/mix/syntax_commit.sh <work folder, outside the checkout> <out file, under build/mac-haiku/>
# From the root of the checkout. The out file gets a header (the commit, hashes, the files in order), then the checker's own lines:
# `### <number> <code>` and, for each file, what it says (the codes are those of tests/syntax_check.lm2 of the commit).
set -u
ROOT=$(pwd)
W=${1:?work folder, outside the checkout}
OUT=${2:?out file}
COMMIT=${COMMIT:-539cefe6e}
TOOL=${TOOL:-$ROOT/build/mac-haiku/tool539/b/lmx}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
SHIM="$ROOT/dev/k3-work/mac/mac_shim.h"
# the program line that syntax_build_wsl.sh uses when the pin gives none
PROGRAM='SyntaxCheck\launched\run(Thread\item_to_ref_lmx\launch(Thread\ref_lmx\current()))'

rm -rf "$W" && mkdir -p "$W/src" "$W/docs" "$W/sources/kernel" "$W/sources/test" "$W/product" || exit 2
git -C "$ROOT" archive "$COMMIT" lmx-dev/kernel-3 | tar -x -C "$W/src" || { echo "no export of $COMMIT"; exit 2; }
git -C "$ROOT" archive "$COMMIT" docs/com.mtk.map | tar -x -C "$W" || { echo "no docs of $COMMIT"; exit 2; }
FILES=$(git -C "$ROOT" ls-tree -r --name-only "$COMMIT" docs/com.mtk.map | grep -E '^docs/com\.mtk\.map/(src|examples|p0)/[^/]+\.lmx$' | sort)
[ -n "$FILES" ] || { echo "no Mix files in $COMMIT"; exit 2; }
echo "Mix files of $COMMIT: $(echo "$FILES" | grep -c .)"

# 1. the checker's sources and recipe, as syntax_build_wsl.sh writes them
K="$W/src/lmx-dev/kernel-3"
cp "$K"/kernel/*.lm2 "$W/sources/kernel/" || exit 2
cp "$K/tests/syntax_check.lm2" "$W/sources/test/" || exit 2
printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$W/sources/recipe.lm2" || exit 2
printf '%s\n' "$PROGRAM" > "$W/sources/program.lm2" || exit 2
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" \
    || { echo "no tool of $COMMIT with its text at $TOOL: run dev/k3-work/mac-haiku/examples-batch/run539.sh first"; exit 2; }

# 2. the tool translates the checker (no checked file is read by the tool here)
( cd "$W" && perl -e 'alarm 900; exec @ARGV' "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2>&1
if [ ! -f "$W/product/lmx.c" ] || [ ! -f "$W/product/lmx.lmx" ]; then
    echo "the tool did not translate the checker; its last lines:"; tail -n 6 "$W/tool.out"; exit 2
fi

# 3. TinyCC builds it; its text goes beside the binary under its own name
"$TCC" -pthread -D_GNU_SOURCE -include "$SHIM" -o "$W/syntax_check_539" "$W/product/lmx.c" > "$W/tcc.out" 2>&1 \
    || { echo "TinyCC refused the checker; its last lines:"; tail -n 6 "$W/tcc.out"; exit 2; }
cp "$W/product/lmx.lmx" "$W/syntax_check_539.lmx" || exit 2

# 4. one start checks every file, in the order of the header
LIST=""
for f in $FILES; do LIST="$LIST $W/$f"; done
{
    echo "# kernel $COMMIT: the native SyntaxCheck built on this Mac by mac-haiku, 23 December 2026 (tests/syntax_check.lm2 of the commit)"
    echo "# tool  $(shasum -a 256 "$TOOL" | cut -c1-64)  $TOOL (from the seed of $COMMIT)"
    echo "# checker $(shasum -a 256 "$W/syntax_check_539" | cut -c1-64)  text $(shasum -a 256 "$W/syntax_check_539.lmx" | cut -c1-64)"
    echo "# files of $COMMIT, in this order:"
    for f in $FILES; do echo "# $f"; done
} > "$OUT" || exit 2
perl -e 'alarm 900; exec @ARGV' "$W/syntax_check_539" $LIST >> "$OUT" 2>&1
echo "checker exit $? (0 where every file got its line; the codes are in $OUT)"
