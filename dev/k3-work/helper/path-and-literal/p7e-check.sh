#!/bin/sh
# p7e-check.sh TAR PATCHED LAYOUT (helper, 27 December 2026; item 7 for 228, the candidate p7e on the 228 interpreter): a copy of the 226 commit (TAR) with the
# candidate interpreter PATCHED and its layout LAYOUT (the state field of the root's mark), the conditional rows and the length rows (add_cases.py,
# add_len_cases.py; the copy only), and the fast check with the named cases: the two untaken rows, interpreter_check and the two length rows (with and
# without a comment). The repository is only read; the copy is under /tmp.
set -u
TAR=$1
PATCHED=$2
LAYOUT=$3
ROWS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/conditional-type
LEN=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/path-and-literal
T=/tmp/k3-helper-p7e/tree
NAME=helper-p7e
rm -rf /tmp/k3-helper-p7e && mkdir -p "$T" || exit 2
tar -x -f "$TAR" -C "$T" || exit 2
cp "$PATCHED" "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" || exit 2
cp "$LAYOUT" "$T/lmx-dev/kernel-3/kernel/layout.lm2" || exit 2
cp "$ROWS/untaken-taken.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_taken.lm2" || exit 2
cp "$ROWS/untaken-other.lm2" "$T/lmx-dev/kernel-3/tests/cond_untaken_other.lm2" || exit 2
cp "$ROWS/common-name-0.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_0.lm2" || exit 2
cp "$ROWS/common-name-1.lm2" "$T/lmx-dev/kernel-3/tests/cond_common_1.lm2" || exit 2
python3 -B "$ROWS/add_cases.py" "$T" || exit 2
python3 -B "$LEN/add_len_cases.py" "$T" || exit 2
echo "candidate interpreter sha256: $(sha256sum "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" | cut -c1-64)"
rm -rf /tmp/k3-coder-fast-$NAME
LMX_CASE_WAY=short bash "$T/tools/lmx_dev/fast_check_wsl.sh" "$NAME" "$T" - cond_untaken_taken cond_untaken_other interpreter_check len_comment len_plain
