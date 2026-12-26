#!/bin/sh
# Check a product after build.sh in WSL. A constant return alone cannot test the C call table.
PRODUCT=${1:?usage: check.sh PRODUCT}
HERE=$(cd "$(dirname "$0")" && pwd)
fail=0
out=$(printf '%s\n' "$HERE/checks/answer.lm3" | "$PRODUCT" 2>/dev/null); code=$?
if [ "$out" = "7" ] && [ "$code" = 0 ]; then echo "ok: answer (output 7, exit 0)"; else echo "FAIL: answer: output [$out] exit $code"; fail=1; fi
out=$(printf '%s\n' "$HERE/checks/refusal.lm3" | "$PRODUCT" 2>/dev/null); code=$?
if [ "$out" = "a return: of this form is not interpreted yet" ] && [ "$code" = 1 ]; then echo "ok: refusal (the sentence, exit 1)"; else echo "FAIL: refusal: output [$out] exit $code"; fail=1; fi
out=$(printf '%s\n' "$HERE/checks/none.lm3" | "$PRODUCT" 2>/dev/null); code=$?
if [ "$out" = "lm3: the file cannot be read" ] && [ "$code" = 1 ]; then echo "ok: missing file (the sentence, exit 1)"; else echo "FAIL: missing file: output [$out] exit $code"; fail=1; fi
out=$(printf "%s\n" "$HERE/checks/door.lm3" | "$PRODUCT" 2>/dev/null); code=$?
if [ "$out" = "$(printf "ok\n0")" ] && [ "$code" = 0 ]; then echo "ok: C door (puts, exit 0)"; else echo "FAIL: C door: output [$out] exit $code"; fail=1; fi
exit $fail
