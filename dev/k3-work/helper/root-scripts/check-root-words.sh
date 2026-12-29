#!/bin/sh
# Check a product after build.sh: in WSL for the linux product, under Git Bash for the win32 product (lmx.exe, LM3_TARGET=win). A constant return
# alone cannot test the C call table. The product reads its paths from standard input: under Git Bash they must be Windows paths (cygpath -m), and
# a win32 product writes CRLF line ends (the C runtime's text mode), so its output loses the CR before the comparison. Prints ok or FAIL per check.
PRODUCT=${1:?usage: check.sh PRODUCT}
HERE=$(cd "$(dirname "$0")" && pwd)
case $(uname -s) in MINGW*|MSYS*|CYGWIN*) HERE=$(cygpath -m "$HERE") ;; esac
fail=0
tmp=$(mktemp) || exit 2
trap 'rm -f "$tmp"' EXIT
# run SCRIPT: the product's exit code in $code, its output without CR in $out
run() {
    printf '%s\n' "$1" | "$PRODUCT" > "$tmp" 2>/dev/null; code=$?
    out=$(tr -d '\r' < "$tmp")
}
run "$HERE/checks/answer.lm3"
if [ "$out" = "7" ] && [ "$code" = 0 ]; then echo "ok: answer (output 7, exit 0)"; else echo "FAIL: answer: output [$out] exit $code"; fail=1; fi
run "$HERE/checks/refusal.lm3"
if [ "$out" = "a return: of this form is not interpreted yet" ] && [ "$code" = 1 ]; then echo "ok: refusal (the sentence, exit 1)"; else echo "FAIL: refusal: output [$out] exit $code"; fail=1; fi
run "$HERE/checks/none.lm3"
if [ "$out" = "lm3: the file cannot be read" ] && [ "$code" = 1 ]; then echo "ok: missing file (the sentence, exit 1)"; else echo "FAIL: missing file: output [$out] exit $code"; fail=1; fi
run "$HERE/checks/door.lm3"
if [ "$out" = "$(printf "ok\n0")" ] && [ "$code" = 0 ]; then echo "ok: C door (puts, exit 0)"; else echo "FAIL: C door: output [$out] exit $code"; fail=1; fi
run "$HERE/checks/root_c.lm3"
if [ "$out" = "lm3: this runner starts the last method of the text; a line of the root after it is not run: put it into a method, or run the text by the Commander" ] && [ "$code" = 1 ]; then echo "ok: a C line of the root after the last group (the sentence, exit 1)"; else echo "FAIL: a C line of the root after the last group: output [$out] exit $code"; fail=1; fi
run "$HERE/checks/root_call.lm3"
if [ "$out" = "lm3: this runner starts the last method of the text; a line of the root after it is not run: put it into a method, or run the text by the Commander" ] && [ "$code" = 1 ]; then echo "ok: a call of a method at the root (the sentence, exit 1)"; else echo "FAIL: a call of a method at the root: output [$out] exit $code"; fail=1; fi
exit $fail
