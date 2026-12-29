#!/bin/sh
# World Wide Mix, translated by the tool u2 over the tree f40 (mac-haiku, 30 December 2026; mac-opus's request for fable_pc's count).
# The entry is docs/com.mtk.map/http/shared/program.lm2 (one line, wwm.start\run()); its package is the library lmx-dev/libraries/wwm.
# The tool and the tree are only read. The C is not compiled. Output: build/mac-haiku/apps-immutable/wwm/product/lmx.c
ROOT=$(git rev-parse --show-toplevel) || exit 2
cd "$ROOT" || exit 2
W=build/mac-haiku/apps-immutable/wwm
TOOL=$ROOT/build/texts/mc/u2/lmx
rm -rf "$W"; mkdir -p "$W/product" || exit 2
export LMX_LIBRARIES=$ROOT/third_party/lmx_c99_compact/vendor LMX_PREPARE_TOOL=$TOOL LMX_DEV_TOOLS=$ROOT/tools/lmx_dev LMX_PACKAGES=$ROOT/lmx-dev/libraries LMX_CASE_PACKAGES=wwm LMX_CASE_WAY=short
sh tools/lmx_dev/prepare_case.sh build/texts/mc/f40 "$W/sources" docs/com.mtk.map/http/shared/program.lm2 - > "$W/prep.out" 2>&1 || { echo "PREPARE refused: $(grep -v '^$' $W/prep.out | tail -n 1 | cut -c1-200)"; exit 3; }
(cd "$W" && "$TOOL" sources/recipe.lm2 sources sources/program.lm2 product > tool.out 2> tool.err)
echo "tool exit: $?; tool first lines: $(head -n 2 $W/tool.err | tr '\n' ' ' | cut -c1-200)"
test -f "$W/product/lmx.c" && echo "C: $(wc -l < $W/product/lmx.c | tr -d ' ') lines"
