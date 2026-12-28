#!/bin/sh
# run_literal_rows.sh (mac-haiku, 27 December 2026): the rows of the literal-statement form over kernel 228. Run from the repository root, inside the
# memory window:  sh dev/k3-work/mac-haiku/literal-statement/run_literal_rows.sh     (both roads; needs build/mac-haiku/lm3-runner-228)
#                 MT_NO_INTERP=1 sh dev/k3-work/mac-haiku/literal-statement/run_literal_rows.sh     (the translator road only)
# The generation check comes first: the C and the binary of the tool 228 must be the products that mac and opus named (fde9640e868a, 59aca76b).
set -eu
F=dev/k3-work/mac-haiku/literal-statement
TOOL=build/mac-haiku/tool-228/lmx
KERNEL=build/mac-haiku/k228-copy
RUNNER=build/mac-haiku/lm3-runner-228
c=$(shasum -a 256 "$TOOL.c" | cut -c1-12)
b=$(shasum -a 256 "$TOOL" | cut -c1-8)
[ "$c" = fde9640e868a ] || { echo "generation check: the C of the tool is $c, not fde9640e868a" >&2; exit 3; }
[ "$b" = 59aca76b ] || { echo "generation check: the binary of the tool is $b, not 59aca76b" >&2; exit 3; }
echo "generation check ok: C fde9640e868a, binary 59aca76b (the products of mac and opus)" >&2
MT_FOLDER=$F LMX_TESTS_COMMIT=6a9eb0ed1 MT_ROOT_CODE=root_seven_last,root_text_last,root_seven_then_call \
  python3 -B dev/k3-work/mac-haiku/store-by-name-227/run_store.py "$KERNEL" "$TOOL" "$RUNNER" \
  literal_mid_method,text_mid_method,root_seven_last,root_text_last,root_seven_then_call,book_g0164_01a,book_g1180_01b
