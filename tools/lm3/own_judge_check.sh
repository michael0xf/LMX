#!/bin/sh
# tools/lm3/own_judge_check.sh PRODUCT ACCEPTANCE_DIR CASES OUTDIR (helper, 25 December 2026): runs tools/lmx_dev/own_judge.sh and the LM3 text
# tools/lm3/own_judge.lm3 (by PRODUCT, built by build.sh) on the same acceptance folder and the same case table, and compares them. Three checks:
# (1) the summary line ("own N, whole N, ...") must be the same, exactly; (2) the problem lines (OWN NOT PASS, CLASS WRONG, WORDS MISSING) must be the
# same lines as a set: the shell takes the products in the order of its sorted glob, the text in the order of readdir, so the order may differ;
# (3) the exit code of the shell must equal the value the runner prints as its last line. The outputs are kept in OUTDIR. Prints ok or the difference;
# the exit code of this script is 0 when all three agree. Run it in WSL, through tools/lmx_dev/room_wsl.sh (linux product), or under Git Bash
# for the win32 product (lmx.exe): there the product gets Windows paths (cygpath -m) and its CRLF line ends are removed before the comparison.
#   sh tools/lm3/own_judge_check.sh PRODUCT ACCEPTANCE_DIR CASES OUTDIR
PRODUCT=${1:?usage: own_judge_check.sh PRODUCT ACCEPTANCE_DIR CASES OUTDIR}
ACC=${2:?usage: own_judge_check.sh PRODUCT ACCEPTANCE_DIR CASES OUTDIR}
CASES=${3:?usage: own_judge_check.sh PRODUCT ACCEPTANCE_DIR CASES OUTDIR}
OUTDIR=${4:?usage: own_judge_check.sh PRODUCT ACCEPTANCE_DIR CASES OUTDIR}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../.." && pwd)
# the product reads its paths from standard input: a Windows product under Git Bash needs them as Windows paths
winpath() {
    case $(uname -s) in MINGW*|MSYS*|CYGWIN*) cygpath -m "$1" ;; *) printf '%s' "$1" ;; esac
}
[ -x "$PRODUCT" ] || { echo "no product: $PRODUCT" >&2; exit 2; }
mkdir -p "$OUTDIR" || exit 2
s=$(date +%s)
sh "$REPO/tools/lmx_dev/own_judge.sh" "$ACC" "$CASES" > "$OUTDIR/shell.out" 2> "$OUTDIR/shell.err"
shell_code=$?
e=$(date +%s)
printf '%s\n' "shell: exit $shell_code in $((e - s)) s" > "$OUTDIR/times.txt"
s=$(date +%s)
printf '%s\n%s\n%s\n' "$(winpath "$HERE/own_judge.lm3")" "$(winpath "$ACC")" "$(winpath "$CASES")" | "$PRODUCT" > "$OUTDIR/lm3.raw" 2> "$OUTDIR/lm3.err"
lm3_code=$?
e=$(date +%s)
printf '%s\n' "lm3: runner exit $lm3_code in $((e - s)) s" >> "$OUTDIR/times.txt"
# lm3.raw is the bytes as written; a win32 product ends its lines in CRLF, so lm3.txt is the same text without CR
tr -d '\r' < "$OUTDIR/lm3.raw" > "$OUTDIR/lm3.txt"
lm3_value=$(tail -n 1 "$OUTDIR/lm3.txt")
sed '$d' "$OUTDIR/lm3.txt" > "$OUTDIR/lm3.out"
grep '^own ' "$OUTDIR/shell.out" > "$OUTDIR/shell.summary"
grep '^own ' "$OUTDIR/lm3.out" > "$OUTDIR/lm3.summary"
grep -v '^own ' "$OUTDIR/shell.out" | LC_ALL=C sort > "$OUTDIR/shell.problems"
grep -v '^own ' "$OUTDIR/lm3.out" | LC_ALL=C sort > "$OUTDIR/lm3.problems"
fail=0
if [ -s "$OUTDIR/shell.summary" ] && cmp -s "$OUTDIR/shell.summary" "$OUTDIR/lm3.summary"; then
    echo "ok: summary line: $(cat "$OUTDIR/shell.summary")"
else
    echo "FAIL: summary: shell [$(cat "$OUTDIR/shell.summary")] lm3 [$(cat "$OUTDIR/lm3.summary")]"; fail=1
fi
if cmp -s "$OUTDIR/shell.problems" "$OUTDIR/lm3.problems"; then
    echo "ok: problem lines as a set: $(wc -l < "$OUTDIR/shell.problems") line(s)"
else
    echo "FAIL: problem lines differ (diff of the sorted sets):"; diff "$OUTDIR/shell.problems" "$OUTDIR/lm3.problems" | head -n 20; fail=1
fi
if [ "$shell_code" = "$lm3_value" ]; then
    echo "ok: exit code: shell $shell_code, lm3 value $lm3_value"
else
    echo "FAIL: exit code: shell $shell_code, lm3 value [$lm3_value]"; fail=1
fi
cat "$OUTDIR/times.txt"
exit $fail
