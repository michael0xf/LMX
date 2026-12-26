#!/bin/sh
# tools/lm3/check.sh PRODUCT (helper, 25 December 2026): three checks of a product of the runner, each with a script of checks/: an answer (checks/answer.lm3
# returns 7: the output is 7 and the exit code 0); a refusal (checks/refusal.lm3 has a bare return:, which the interpreter does not take: the refusal
# sentence and exit code 1); a missing file (checks/none.lm3 does not exist: the runner says it cannot read it, exit code 1). Each check prints ok or
# the difference. The exit code of this script is 0 when all three pass. Run it in WSL, after build.sh, on the product it built.
PRODUCT=${1:?usage: check.sh PRODUCT}
HERE=$(cd "$(dirname "$0")" && pwd)
fail=0
out=$(printf '%s\n' "$HERE/checks/answer.lm3" | "$PRODUCT" 2>/dev/null); code=$?
if [ "$out" = "7" ] && [ "$code" = 0 ]; then echo "ok: answer (output 7, exit 0)"; else echo "FAIL: answer: output [$out] exit $code"; fail=1; fi
out=$(printf '%s\n' "$HERE/checks/refusal.lm3" | "$PRODUCT" 2>/dev/null); code=$?
if [ "$out" = "a return: of this form is not interpreted yet" ] && [ "$code" = 1 ]; then echo "ok: refusal (the sentence, exit 1)"; else echo "FAIL: refusal: output [$out] exit $code"; fail=1; fi
out=$(printf '%s\n' "$HERE/checks/none.lm3" | "$PRODUCT" 2>/dev/null); code=$?
if [ "$out" = "lm3: the file cannot be read" ] && [ "$code" = 1 ]; then echo "ok: missing file (the sentence, exit 1)"; else echo "FAIL: missing file: output [$out] exit $code"; fail=1; fi
exit $fail
